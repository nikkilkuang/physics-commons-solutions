"""Training of the correction table: python train.py --skim skim_trainval.npz --task /task --manifest training_manifest.json --out DIR [--seed k]

Steps (deterministic: --seed is accepted for the interface and recorded; random numbers are used only in a check of the written tables, `tables.oddness`):
  1. read the per-muon inputs of the declared train_runs (bsc/data.py), apply the public Rochester table;
  2. fit, on the Z peak by maximum likelihood (bsc/model.py, bsc/lineshape.py), the beam-spot coefficient c(eta, pt, relPtErr, dxyErr) and one
     additive curvature constant b(eta) per eta bin of the Rochester table (the same for both charges and any pt); b(eta), and the effect of the mean
     offset of dxybs in every (eta, phi) cell of the Rochester table (measured without masses), are added to the additive constants of
     that table, which stays the first table;
  3. write c * sign(dxybs) * reach(|dxybs|) as a sum of three tables (bsc/tables.py; bin edges from the stored setting layout.json, made by make_layout.py);
     reach is |dxybs| up to 5 times its expected spread, then constant, and falls to zero between 12 and 18 times;
  4. one global scale factor from the J/psi, Upsilon(1S) and Z peaks (bsc/scale.py).
What the partner muon is used for: the pair mass, which is the target of the fits, with its expected resolution and background fraction (they depend on both muons), and
the selection of the pairs that enter the fit of c. Nothing else of the pair or the partner is used.
Files used from the task package: dimuon.py (table application, pair mass, peak fits, constants), reference/rochester_2016bUL.json, and split.json only to
refuse a manifest that lists test runs. Settings: settings.json and layout.json; fixed constants of the noise model of a typical pair and of the line shape stand at the
top of bsc/tables.py and in bsc/lineshape.py. Needs scipy >= 1.12.
"""
import argparse
import copy
import json
import os
import resource
import sys
import time

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):       # the last digits of the sums depend on the number of threads: always the same number
    os.environ[_v] = os.environ.get("TRAIN_THREADS", "4")
import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from bsc import data, lineshape, model, scale, tables  # noqa: E402

T0 = time.time()


def log(s):
    print(f"[{time.time() - T0:6.1f} s] {s}", flush=True)


def load_task(path):
    sys.path.insert(0, path)
    import dimuon
    return dimuon, json.load(open(os.path.join(path, "reference", "rochester_2016bUL.json")))


def prepare(D, roch, skim, runs, cfg):
    mu = data.load_declared(skim, runs)
    pt = data.apply_doc(D, roch, mu)
    m = data.mass(D, mu, pt)
    lo, hi = cfg["z_set"]
    z = data.stack(mu, (m > lo) & (m < hi), pt)
    log(f"{len(m)} pairs in {len(runs)} declared runs, {z['pt'].shape[1]} in the Z set")
    return mu, pt, m, z


def fit_model(D, z, cfg, roch):
    """the coefficient c, the Rochester table with updated additive constants, and the line shape used"""
    c, first, shape = cfg["model"], copy.deepcopy(roch["tables"][0]), lineshape.Shape(D.GAMMA_Z)
    ref = model.Reference(z, c)
    coef = model.Coefficient(ref, c)
    assert [f["name"] for f in first["features"]] == ["eta", "phi"]
    eta, phi = (f["edges"] for f in first["features"])
    prompt = np.all(np.abs(z["dxybs"]) < c["fit_max_pull"] * coef.d_error(z["dxyErr"]), 0)
    z = {k: v[:, prompt] for k, v in z.items()}                         # pairs with a displaced muon tell nothing about c
    log(f"{prompt.sum()} pairs with |dxybs| below {c['fit_max_pull']:g} expected widths for both muons are used in the fit of c")
    fit = model.ZFit(D, z, shape, coef, eta, c["b_eta_sd"])
    edges = np.array(c["resolution_abseta_edges"])
    su = 0.5 * np.sqrt(((c["resolution_start"] * z["relPtErr"]) ** 2).sum(0))
    th = None
    for _ in range(2):                                                  # first a fixed resolution scale, then the per-pair resolution from the fitted line shape
        th, m = fit.fit(su, th=th, tol=1.0, log=log)
        su, k = fit.resolution(m, edges)
        fit.place(th)                                                   # from now on the pt dependence of c is taken at the corrected pt, whose error hardly depends on dxybs
    log("resolution scale k(|eta|): " + " ".join(f"{v:.3f}" for v in k))
    log("widening with |dxybs| / expected width: " + " ".join(f"{u:g}:{np.exp(v):.2f}" for u, v in zip(coef.uk, coef.lw))
        + "; background fraction: " + " ".join(f"{u:g}:{np.exp(v):.3f}" for u, v in zip(coef.uk, coef.lf)))
    coef.theta, _, coef.h = fit.split(th)
    cell, d0 = model.mean_offset(z, coef, eta, phi)                     # mean dxybs per (eta, phi) cell: no mass enters
    shift = -np.repeat(fit.mean_coefficient(m, su), len(phi) - 1) * d0 * c["subtract_offset"]
    log(f"mean dxybs per (eta, phi) cell: rms {np.sqrt(np.mean(d0 ** 2)) * 1e4:.2f} um; its effect through c, removed from b(eta, phi): rms {np.sqrt(np.mean(shift ** 2)) * 1e5:.2f}e-5 / GeV")
    fit.k0 = fit.k0 + shift[cell]
    for _ in range(2):
        th, m = fit.fit(su, th=th, log=log)
        pt1 = fit.corrected(th)
        fit.place(th)
    dpt = np.abs(fit.corrected(th) / pt1 - 1)
    log(f"placing the muons once more at their corrected pt changes this pt by {np.sqrt(np.mean(dpt ** 2)):.1e} (rms), {dpt.max():.1e} (largest)")
    log("mean of charge * dxybs per |eta| bin, taken out in the fit (% of the expected width): " + " ".join(f"{100 * v:+.1f}" for v in fit.odd))
    coef.p_eff = fit.p_eff
    coef.theta, b, coef.h = fit.split(th)
    coef.b = b = b * 1e-5
    log("additive constants b(eta) relative to Rochester (1e-5 / GeV): " + " ".join(f"{v * 1e5:+.2f}" for v in b))
    log("factor on c, h(eta): " + " ".join(f"{e:+.1f}:{v:+.3f}" for e, v in zip(coef.fk, coef.h)))
    first["b"] = ((np.array(first["b"]).reshape(len(b), -1) + b[:, None]).ravel() + shift).tolist()
    return coef, [first], shape


def muon_arrays(mu, pt, m, z_set):
    """per-muon inputs of all declared pairs: x, |dxybs|, charge * sign(dxybs), and a flag for the muons of the Z set"""
    x = {k: np.concatenate([a[k] for a in mu]) for k in ("relPtErr", "dxyErr")}
    eta = np.concatenate([a["eta"] for a in mu])
    x["abseta"], x["side"] = np.abs(eta), np.where(eta < 0, -1.0, 1.0)
    x["pt"] = np.concatenate(pt)
    d, q = (np.concatenate([a[k] for a in mu]) for k in ("dxybs", "charge"))
    return x, np.abs(d), np.where(d < 0, -q, q), np.tile((m > z_set[0]) & (m < z_set[1]), 2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skim", required=True)
    ap.add_argument("--task", required=True)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--settings", default=os.path.join(HERE, "settings.json"))
    ap.add_argument("--layout", default=None, help="bin-edge file (default: the one named in the settings)")
    a = ap.parse_args()
    cfg = json.load(open(a.settings))
    layout = json.load(open(a.layout or os.path.join(HERE, cfg["tables"]["layout"])))
    runs = data.declared_runs(a.manifest, a.task, layout)
    D, roch = load_task(a.task)
    mu, pt, m, z = prepare(D, roch, a.skim, runs, cfg)
    coef, first, shape = fit_model(D, z, cfg, roch)
    pt = data.apply_doc(D, dict(roch, tables=first), mu)

    x, ad, sgn, isz = muon_arrays(mu, pt, m, cfg["z_set"])
    extra = np.where(isz, 1.0, cfg["tables"]["other_muon_weight"])
    tf = tables.SumOfTables(layout, cfg["tables"], coef, shape.info)
    tf.fit(x, ad, sgn, extra, log=log)
    worst = tf.make_safe(x, ad, extra, log=log)
    tf.limit_b(x, ad, extra, log=log)
    tf.quality(x, ad, sgn, isz, log=log)
    a0, info = scale.global_scale(D, mu, m, lambda a0: {"format": D.TABLE_FORMAT, "tables": first + tf.tables(a0)}, log=log)
    tabs = tf.tables(a0)
    odd, low = tables.oddness(D, tabs), tf.check_document(D, tabs, log=log)
    log("largest |dk(d) + dk(-d)| / |k| per beam-spot table: " + " ".join(f"{v:.1e}" for v in odd))
    if low < 0.1 or max(odd) > 1e-9:
        raise SystemExit("table refused: a curvature could change its sign, or a table is not odd in dxybs")
    doc = {"format": D.TABLE_FORMAT,
           "description": "Rochester UL2016 + beam-spot constraint with a per-track coefficient c(eta, pt, relPtErr, dxyErr) of dxybs "
                          "(sum of tables; constant for |dxybs| above %g times its expected spread, zero above %g times) + one global scale factor" % (cfg["tables"]["cap_pull"], cfg["tables"]["fade_pull"][1]),
           "tables": first + tabs}
    log("largest |b| %.4f, |c| %.3f" % (max(max(map(abs, t["b"])) for t in tabs), max(max(map(abs, v)) for t in tabs for v in t["linear"].values())))
    D.validate_table_doc(doc)
    os.makedirs(a.out, exist_ok=True)
    json.dump(doc, open(os.path.join(a.out, "corrections.json"), "w"))
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6
    nb = [len(t["a"]) for t in doc["tables"]]
    log(f"wrote {a.out}/corrections.json: bins per table {nb}, total {sum(nb)}; peak RSS {rss:.2f} GB")
    json.dump({"seed": a.seed, "train_runs": runs, "a0": a0, "peaks": info, "max_dk_over_k": worst, "min_k_ratio_corners": low, "oddness": odd, "bins": nb, "peak_rss_gb": rss,
               "representation_rms": tf.rms, "representation_loss_2lnL_per_1e6_pairs": tf.loss, "wall_s": time.time() - T0,
               "nodes": coef.theta.tolist(), "eta_factor": coef.h.tolist(), "b_eta": coef.b.tolist(), "ln_widening": coef.lw.tolist(), "ln_background": coef.lf.tolist(), "effective_parameters": coef.p_eff},
              open(os.path.join(a.out, "train_info.json"), "w"))


if __name__ == "__main__":
    main()

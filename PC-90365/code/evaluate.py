"""Background-only evaluation of an exported model (never used by train.py; needs the held-out suite of build_suite.py).

  python evaluate.py <model.onnx> <suite dir> [--members members.pt] [--out report.json] [--scores heldout_scores.npy]

Uses the ONNX file only (as check.py does), except for J_LOGO, which needs the class ratios of the networks (members.pt): J on the generic perturbation suite, closure (unedited events), stress tests, the score
distribution on held-out background, and the nuisance checks: rotation in phi / reflection in eta, float representation.
"""
import argparse
import json
import math
import os
import sys

import numpy as np
import onnxruntime as ort

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def logo(path, D, suite, threads):
    """J_LOGO (plan.md section 4) of the ensemble: each group is scored by the composite without the classes of that group."""
    import torch
    import export
    import nets
    import synth
    import trainlib
    torch.set_num_threads(threads)
    z = torch.load(path)
    cls, alpha, mode = z["config"]["classes"], z["config"]["alpha"], z["config"].get("weights", "class")
    lr = {}
    for st in z["members"]:
        net = nets.SetNet(len(cls) + 1, **z["config"]["net"])
        net.load_state_dict(st)
        for k in ["bkg"] + suite.FAMILIES:
            lr[k] = lr.get(k, 0.0) + trainlib.logratios(net.eval(), D[k]) / len(z["members"])
    pb, sf = {}, {}
    for g, fs in suite.GROUPS.items():
        c = [i for i, f in enumerate(cls) if f not in fs]
        comb = export.PowerMean(1, alpha, synth.class_weights([cls[i] for i in c], mode))     # n_class = 1: the inputs are log r_f
        f = lambda v: comb(torch.from_numpy(v[:, c])).numpy()
        b = f(lr["bkg"])
        for k in fs:
            pb[k], sf[k] = b, f(lr[k])
    r = suite.metrics({"bkg": b, **sf}, per_family_bkg=pb)
    fp, suite.FPRS = suite.FPRS, (1e-4,)
    r4 = suite.metrics({"bkg": b, **sf}, per_family_bkg=pb)
    suite.FPRS = fp
    return {"J_LOGO": r["J"], "J_LOGO_sigma": r["J_sigma"], "J_LOGO_at_1e-4": r4["J"], "logo_tpr_percent_at_1e-5": r["tpr_1e-5_percent"]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("model")
    ap.add_argument("suite")
    ap.add_argument("--members", default="")
    ap.add_argument("--out", default="")
    ap.add_argument("--scores", default="", help="file for the scores of the held-out background (.npy, float32, order of the data file)")
    ap.add_argument("--threads", type=int, default=4)
    a = ap.parse_args()
    os.environ["L1AD_SUITE"] = a.suite
    import suite
    so = ort.SessionOptions()
    so.intra_op_num_threads = a.threads
    sess = ort.InferenceSession(a.model, so, providers=["CPUExecutionProvider"])

    def score(x, bs=131_072):
        return np.concatenate([sess.run(None, {"x": np.array(x[i:i + bs], dtype=np.float32)})[0].reshape(-1)
                               for i in range(0, len(x), bs)]).astype(np.float64)
    D = suite.load()
    s = {k: score(v) for k, v in D.items()}
    if a.scores:
        np.save(a.scores, s["bkg"].astype(np.float32))
    r = suite.metrics(s)
    thr = suite.thresholds(s["bkg"])
    n = len(s["bkg"])
    out = {"model": os.path.abspath(a.model), "n_heldout_background": n, "J_all": r["J"], "J_all_sigma": r["J_sigma"],
           "tpr_percent_at_1e-5": r["tpr_1e-5_percent"],
           "stress_and_closure_tpr_percent_at_1e-5": {k: 100 * float((s[k] > thr[1]).mean()) for k in suite.STRESS},
           "threshold_1e-5": thr[1]}
    q = [0, 0.001, 0.01, 0.05, 0.25, 0.5, 0.75, 0.95, 0.99, 0.999, 0.9999, 0.99999, 1]
    out["heldout_background_score_quantiles"] = {str(p): float(v) for p, v in zip(q, np.quantile(s["bkg"], q))}
    h, e = np.histogram(s["bkg"], bins=100)
    out["heldout_background_score_histogram"] = {"edges": e.tolist(), "counts": h.tolist()}
    # nuisance checks on the most anomalous 20,000 and 20,000 random held-out events
    rng = np.random.default_rng(1)
    top = np.sort(np.concatenate([np.argpartition(-s["bkg"], 20_000)[:20_000], rng.integers(0, n, 20_000)]))
    x = np.array(D["bkg"][top], dtype=np.float64)
    ref = s["bkg"][top]
    on = x[:, 0::3] > 0
    al = rng.uniform(-math.pi, math.pi, len(x))
    y = x.copy()
    y[:, 2::3] = np.where(on, (x[:, 2::3] + al[:, None] + math.pi) % (2 * math.pi) - math.pi, 0)
    y[:, 1::3] = -x[:, 1::3]
    d = np.abs(score(y.astype(np.float32)) - ref)
    out["rotation_reflection_abs_change"] = {"median": float(np.median(d)), "p99": float(np.quantile(d, 0.99)), "max": float(d.max())}
    y = x.copy()
    y[:, 0::3] *= 1 + rng.uniform(-1e-4, 1e-4, on.shape)
    y[:, 1::3] += on * rng.uniform(-1e-4, 1e-4, on.shape)
    y[:, 2::3] += on * rng.uniform(-1e-4, 1e-4, on.shape)
    s2 = score(y.astype(np.float32))
    d = np.abs(s2 - ref)
    out["float_representation_jitter_1e-4_abs_change"] = {"median": float(np.median(d)), "p99": float(np.quantile(d, 0.99)),
                                                          "max": float(d.max()), "crossing_1e-5_threshold":
                                                          int(((s2 > thr[1]) != (ref > thr[1])).sum())}
    # smoothness: does a detector-size jitter (0.01 in eta and phi, 1 % in pT) remove the highest background events from the top?
    o = np.argsort(-s["bkg"], kind="stable")[:200]
    x = np.repeat(np.array(D["bkg"][np.sort(o)], dtype=np.float64), 20, 0)
    on = x[:, 0::3] > 0
    x[:, 0::3] *= 1 + rng.uniform(-0.01, 0.01, on.shape)
    x[:, 1::3] += (on & (np.arange(19) > 0)) * rng.uniform(-0.01, 0.01, on.shape)
    x[:, 2::3] += on * rng.uniform(-0.01, 0.01, on.shape)
    med = np.median(score(x.astype(np.float32)).reshape(200, 20), 1)
    t4 = float(np.sort(s["bkg"])[::-1][int(1e-4 * n)])
    own = s["bkg"][np.sort(o)]
    out["jitter_top200_background"] = {"median_change": float(np.median(med - own)), "largest_drop": float((own - med).max()),
                                       "above_1e-5_before_after": [int((own > thr[1]).sum()), int((med > thr[1]).sum())],
                                       "above_1e-4_before_after": [int((own > t4).sum()), int((med > t4).sum())]}
    out["closure_I_over_background_rate"] = {f"{f:.0e}": float((s["I"] > np.sort(s["bkg"])[::-1][int(f * n)]).mean() / f)
                                             for f in (1e-5, 1e-4, 1e-3, 1e-2)}
    if a.members:
        out.update(logo(a.members, D, suite, a.threads))
    print(json.dumps({k: v for k, v in out.items() if k != "heldout_background_score_histogram"}, indent=1))
    if a.out:
        json.dump(out, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()

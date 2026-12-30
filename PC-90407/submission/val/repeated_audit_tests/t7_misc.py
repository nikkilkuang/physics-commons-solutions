"""Checks of single sentences of the README with the final table and its smooth function: even part, behaviour beyond 12-18 widths, response with other reach, tunepRelPt, shape of g. No S, no likelihood."""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[v] = "2"
import sys, json, copy; sys.path.insert(0, "/task"); CODE = "/workspace/work/c6_repo"; sys.path.insert(0, CODE); sys.dont_write_bytecode = True
import numpy as np, dimuon as D, train as TR
from bsc import model, data, lineshape, tables
J = lambda p: json.load(open(p)); cfg = J(CODE + "/settings.json"); _, roch = TR.load_task("/task"); sp = J("/task/split.json"); SK = "/data/public/skim_trainval.npz"; TR.log = lambda s: None
FIN = J("/workspace/runs/final_c6_seed1/corrections.json"); inf = J("/workspace/runs/final_c6_seed1/train_info.json"); runs = sorted(sp["train"]["runs"] + sp["validation"]["runs"])
mu, pt, m, z = TR.prepare(D, roch, SK, runs, cfg); ref = model.Reference(z, cfg["model"]); co = model.Coefficient(ref, cfg["model"]); co.theta, co.h, co.lw, co.lf = (np.array(inf[q]) for q in ("nodes", "eta_factor", "ln_widening", "ln_background"))
sh = lineshape.Shape(D.GAMMA_Z); tf = tables.SumOfTables(J(CODE + "/layout.json"), cfg["tables"], co, sh.info); first = {"format": D.TABLE_FORMAT, "tables": FIN["tables"][:1]}; a0 = FIN["tables"][-1]["a"][0]
zs = (m > 70) & (m < 110); F = [{k: v[zs] for k, v in q.items()} for q in mu]; f = {k: np.concatenate([q[k] for q in F]) for k in F[0]}; k1 = f["charge"] / D.apply_tables(first, f)
def kt(s): return f["charge"] / D.apply_tables(FIN, dict(f, dxybs=s * f["dxybs"])) / a0
kp, kn = kt(1.), kt(-1.); dk = (kp - k1); ev = .5 * (kp + kn) - k1; w = np.abs(f["dxybs"]) / co.d_error(f["dxyErr"]); rk = dk / k1; ek = ev / k1; pb = 1 / np.abs(k1)
print(f"even part of the correction / k: rms all muons {ek.std():.2e}; |d| below 5 widths {ek[w < 5].std():.2e}; median |.| {np.median(abs(ek)):.1e}; mean {ek.mean():+.1e};   correction itself rms {rk.std():.2e}")
x = {"abseta": np.abs(f["eta"]), "side": np.where(f["eta"] < 0, -1., 1.), "pt": pb, "relPtErr": f["relPtErr"], "dxyErr": f["dxyErr"]}; tgt = tf.target(x, np.abs(f["dxybs"])) * pb; app = np.abs(rk)
c0 = np.maximum(co.value(f["eta"], pb, f["relPtErr"], f["dxyErr"]), 0) * pb * co.d_error(f["dxyErr"])       # |dk/k| for one expected width of dxybs
print("table beyond the cap, muons of the Z set: |d| in widths | muons | intended reach (widths) | reach realised by the table (widths, mean) | mean |dk|/(relPtErr k) of the table | intended")
sg = np.sign(rk * np.sign(f["dxybs"] * f["charge"]) ) 
for lo, hi in ((3, 5), (5, 8), (8, 12), (12, 15), (15, 18), (18, 25), (25, 50), (50, 1e9)):
    t = (w >= lo) & (w < hi); print(f"  {lo:>4}-{hi:<6g} {t.sum():7d}  {(tgt[t] / c0[t]).mean():6.2f}   {(sg[t] * app[t] / c0[t]).mean():6.2f}   {(app[t] / f['relPtErr'][t]).mean():.3f}   {(tgt[t] / f['relPtErr'][t]).mean():.3f}   share with |dk| > 0.5 sigma_k: {(app[t] > .5 * f['relPtErr'][t]).mean():.2f}")
for lo, hi in ((0, 20), (20, 30), (30, 50), (50, 1e4)): t = (w > 18) & (f["dxyErr"] * 1e4 >= lo) & (f["dxyErr"] * 1e4 < hi); print(f"   beyond 18 widths, dxyErr {lo}-{hi:g} um: {t.sum()} muons, mean |dk|/sigma_k {(app[t] / f['relPtErr'][t]).mean():.3f}")
# response of the smooth function with the reach of c5 and c6 and of c4 (constant beyond 6 widths, no fade)
def resp(tf_):
    def k2(p): xx = dict(x, pt=p); return 1 / p + f["charge"] * np.sign(f["dxybs"]) * tf_.target(xx, np.abs(f["dxybs"]))
    h = .05; return (np.log(1 / k2(pb * np.exp(h))) - np.log(1 / k2(pb * np.exp(-h)))) / (2 * h) - 1
c6 = copy.deepcopy(cfg["tables"]); c6["cap_pull"], c6["fade_pull"] = 6.0, [1e6, 2e6]; tf6 = tables.SumOfTables(J(CODE + "/layout.json"), c6, co, sh.info); val = np.tile(np.isin(np.load(SK)["run"], sp["validation"]["runs"])[zs], 2)
for lab, tt in (("reach of c5 and c6", tf), ("reach of c4, coefficient of c6", tf6)):
    r = resp(tt); print(f"response - 1 (1e-4) of the smooth function, {lab}:", " ".join(f"{n} {1e4 * r[t].mean():+.1f}+-{1e4 * r[t].std() / t.sum() ** .5:.1f} (V {1e4 * r[t & val].mean():+.1f})" for n, t in (("pt 50-65", (pb > 50) & (pb < 65)), ("rel > .04", f["relPtErr"] > .04), ("all", pb > 0))))
with np.load(SK) as q: tp = np.concatenate([q[f"mu{i}_tunepRelPt"][zs] for i in (1, 2)])
u, n = np.unique(tp, return_counts=True); o = np.argsort(-n)[:5]; print("tunepRelPt most frequent values:", [(float(u[i]), round(n[i] / len(tp), 5)) for i in o])
print("g(|eta|, pt, r = 0):"); P = np.array([15, 20, 25, 30, 35, 40, 45, 50, 60, 80, 110.])
def g(e, p, r): rel = np.exp(r + co.ref.f(np.stack([np.clip(np.full_like(p, e), co.ref.ec[0], co.ref.ec[-1]), np.clip(np.log(p), co.ref.lp[0] - .3, co.ref.lp[-1] + .5)], -1))); return co.value(np.full_like(p, e), p, rel, np.full_like(p, 16e-4)) / co.scale(p, rel, np.full_like(p, 16e-4)) / co.factor(np.full_like(p, e))
for e in (.3, 1.0, 1.4, 1.8, 2.2): print(f"  |eta| {e}: " + " ".join(f"{int(a)}:{b:.2f}" for a, b in zip(P, g(e, P, 0.))) + "   | pt 45, r = -.1 0 .1 .2 .4 .6 .9: " + " ".join(f"{g(e, np.array([45.]), r)[0]:.2f}" for r in (-.1, 0, .1, .2, .4, .6, .9)))

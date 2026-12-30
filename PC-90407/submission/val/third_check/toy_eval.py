"""Own simulation, step 3: fitted coefficient against the known one and against the fit at the true pt; does it move single muons, at a given true pt, towards the usual momenta?  usage: toy_eval.py TOY"""
import sys, os, numpy as np
t = sys.argv[1]; E = np.array([10, 25, 30, 35, 38, 41, 44, 47, 50, 54, 58, 63, 70, 85, 300.]); F = {}
for h in ("true", "corrected", "measured"):
    p = f"/tmp/audit3/fit_{t}_{h}.npz"
    if os.path.exists(p): F[h] = dict(np.load(p))
z = next(iter(F.values())); q, d, tp, rp, eta = z["charge"], z["dxybs"], z["tpt"], z["rpt"], z["eta"]; wt = (z["ctrue"] * np.sqrt(0.5 * z["dxyErr"] ** 2 + 1e-6) * rp) ** 2 / (z["relPtErr"] ** 2 + 0.0165 ** 2)          # size of the correction squared x information of the muon
def prof(v, x, w): i = np.clip(np.searchsorted(E, x.ravel(), side="right") - 1, 0, len(E) - 2); return np.bincount(i, (w * v).ravel(), minlength=len(E) - 1) / np.bincount(i, w.ravel(), minlength=len(E) - 1)
fm = lambda v, k=1: " ".join(f"{x:+6.{k}f}" for x in v)
print("classes of pt from      ", " ".join(f"{int(e):6d}" for e in E[:-1]))
for h, r in F.items(): print(f"{h:10s} fitted / true c - 1 (%), classes of the measured pt: {fm(100 * (prof(r['c'] / z['ctrue'] - 1, rp, wt)))} | all {100 * ((wt * (r['c'] / z['ctrue'] - 1)).sum() / wt.sum()):+.2f}")
if "true" in F:
    for h in F:
        if h != "true": print(f"{h:10s} fitted / (fit at the true pt) - 1 (%)              : {fm(100 * prof(F[h]['c'] / F['true']['c'] - 1, rp, wt))} | all {100 * ((wt * (F[h]['c'] / F['true']['c'] - 1)).sum() / wt.sum()):+.2f}")
    for lo, hi in ((0, .9), (.9, 1.6), (1.6, 2.4)):
        s = (abs(eta) >= lo) & (abs(eta) < hi); print(f"corrected / true-pt fit, |eta| {lo}-{hi}: {fm(100 * prof(F['corrected']['c'][s] / F['true']['c'][s] - 1, rp[s], wt[s]))}")
c1 = lambda c: q / rp + c * d
pull = np.abs(d) / np.sqrt(0.5 * z["dxyErr"] ** 2 + 1e-6); ok = (pull < 5) & (np.abs(tp / rp - 1) < 0.5)
odd = np.zeros_like(d); a = np.clip((np.abs(eta) / 0.1).astype(int), 0, 23) * 2 + (q > 0); mean = np.bincount(a[ok], (d / np.sqrt(0.5 * z["dxyErr"] ** 2 + 1e-6))[ok], minlength=48) / np.bincount(a[ok], minlength=48); dc = d - mean[a] * np.sqrt(0.5 * z["dxyErr"] ** 2 + 1e-6)
one = np.ones_like(tp)
print("\nmean shift of ln pt by the dxybs term (1e-4), dxybs relative to its mean, at a given TRUE pt; error about", fm(1e4 / np.sqrt(np.bincount(np.clip(np.searchsorted(E, tp[ok], side='right') - 1, 0, 13), minlength=14)) * 0.0085))
for h, r in list(F.items()) + [("true c", dict(c=z["ctrue"]))]: s = -np.log(np.abs(1 + r["c"] * dc * q * rp)); print(f"  {h:10s} {fm(1e4 * prof(s[ok], tp[ok], one[ok]))}")
print("rms error of ln pt of single muons after / before the correction, classes of the true pt")
b = np.log(rp / tp)
for h, r in list(F.items()) + [("true c", dict(c=z["ctrue"])), ("single", dict(c=z["csingle"]))]: s = -np.log(np.abs(1 + r["c"] * dc * q * rp)); print(f"  {h:10s} {' '.join(f'{x:6.4f}' for x in np.sqrt(prof((b + s)[ok] ** 2, tp[ok], one[ok]) / prof(b[ok] ** 2, tp[ok], one[ok])))}")
print("response of the corrected pt to the true pt: mean ln(pt' / pt_true) (1e-4) per class of the true pt")
for h, r in F.items(): s = -np.log(np.abs(1 + r["c"] * dc * q * rp)); print(f"  {h:10s} {fm(1e4 * prof((b + s)[ok], tp[ok], one[ok]))}")
print(f"  before     {fm(1e4 * prof(b[ok], tp[ok], one[ok]))}")

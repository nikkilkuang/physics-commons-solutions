"""Sensitivity of the fitted coefficient: ratio of the applied corrections of a variant to those of the final settings, on the same held-out pairs of the 35 train runs (tools/modelcv3.py), in classes; muons within 5 widths, weight = squared size of the correction relative to the momentum.
S and 2 ln L of the same files: tools/mcv2cmp.py. For the audit only, nothing is chosen. usage: compare.py F.npz ... (base.npz is the reference)"""
import sys, numpy as np
O = "/workspace/work/check4/sens/"; A = np.load(O + "base.npz"); ca, pt, eta, rel, pull = (A[k] for k in ("corr", "pt", "eta", "rel", "pull")); ok = pull < 5; ae = np.abs(eta)
med = {}; ea = np.array([0, .3, .6, .9, 1.1, 1.3, 1.5, 1.7, 1.9, 2.1, 2.2, 2.3, 2.41]); ep = np.array([0, 25, 32, 38, 43, 48, 55, 70, 1e4]); i = (np.clip(np.searchsorted(ea, ae, side="right") - 1, 0, 11) * 8 + np.clip(np.searchsorted(ep, pt, side="right") - 1, 0, 7)); r = np.empty_like(rel)
for k in np.unique(i): t = i == k; r[t] = np.log(rel[t] / np.median(rel[t]))
C = {"measured pt (GeV)": (pt, [12, 25, 30, 35, 38, 41, 44, 47, 50, 54, 58, 63, 70, 85, 1e4]), "|eta|": (ae, [0, .4, .8, 1.2, 1.6, 2.0, 2.2, 2.41]), "r = ln(relPtErr / median)": (r, [-9, -.06, 0, .06, .16, .4, 9])}
w = pt ** 2 * ok
print("change of the correction in %% against the final settings; rms: of the difference of ln pt, all muons within 5 widths, in 1e-4 (the correction itself: %.1f)" % (1e4 * np.sqrt((w * ca ** 2).sum() / ok.sum())))
for f in sys.argv[1:]:
    B = np.load(O + f); assert np.array_equal(A["key"], B["key"]); cb = B["corr"]; print(f"\n{f[:-4]}: all {100 * ((w * ca * cb).sum() / (w * ca ** 2).sum() - 1):+.2f} %, rms {1e4 * np.sqrt((w * (cb - ca) ** 2).sum() / ok.sum()):.2f}")
    for n, (x, e) in C.items():
        j = np.clip(np.searchsorted(e, x, side="right") - 1, 0, len(e) - 2).ravel(); a, b = (np.bincount(j, (w * ca * v).ravel(), minlength=len(e) - 1) for v in (cb, ca)); print(f"  {n:26s}" + " ".join(f"{lo:g}:{100 * (p / q - 1):+.2f}" for lo, p, q in zip(e[:-1], a, b)))

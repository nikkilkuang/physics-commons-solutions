"""Which coefficient do the badly measured tracks want? Peak position of the pair mass against charge * dxybs (in expected widths) for three fits that differ only in the classes in which the mean of dxybs is taken out in the fit.
A right coefficient gives the same peak position in every class of dxybs, whatever the mean of dxybs is. Held-out pairs of the 35 train runs. Diagnostics only.
The line through the points also has an own mean: it says whether the tracks are measured too low or too high on average."""
import numpy as np
from scipy.optimize import minimize
from scipy.special import voigt_profile
O = "/workspace/work/check4/sens/"; F = {n: np.load(O + n + ".npz") for n in ("base", "centre_r", "centre_r_dxe")}; A = F["base"]
pt, eta, rel, pull, ch, kb, corr, dxe, m = (A[k] for k in ("pt", "eta", "rel", "pull", "charge", "kb", "corr", "dxe", "m")); ae = np.abs(eta); m0 = m * np.sqrt(np.prod(np.abs(kb + corr) / np.abs(kb), 1)); qd = pull * np.sign(ch * corr); both = np.all(pull < 5, 1)
M = {"before": m0, **{n: (assert_ := f["m"]) for n, f in F.items()}}
for f in F.values(): assert np.array_equal(f["key"], A["key"])
ea = np.array([0, .3, .6, .9, 1.1, 1.3, 1.5, 1.7, 1.9, 2.1, 2.2, 2.3, 2.41]); ep = np.array([0, 25, 32, 38, 43, 48, 55, 70, 1e4]); i = np.clip(np.searchsorted(ea, ae, side="right") - 1, 0, 11) * 8 + np.clip(np.searchsorted(ep, pt, side="right") - 1, 0, 7); r = np.empty_like(rel)
for k in np.unique(i): t = i == k; r[t] = np.log(rel[t] / np.median(rel[t]))
def peak(x):
    x = x[(x > 80) & (x < 100)]; g = np.linspace(80, 100, 401)
    def f(p, y=x): s = np.exp(p[1]); fb = 1 / (1 + np.exp(-p[2])); v = voigt_profile(g - p[0], s, 1.2478); v = (1 - fb) * v / np.trapezoid(v, g) + fb / 20; return -np.log(np.interp(y, g, v)).sum() + .5 * ((p[1] - np.log(1.8)) / .7) ** 2 + .5 * ((p[2] + 3) / 1.5) ** 2
    b = minimize(f, [90.9, np.log(1.8), -3.], method="Nelder-Mead", options=dict(maxiter=2000, xatol=1e-4, fatol=1e-4)); h = .1; c = (f([b.x[0] + h, *b.x[1:]]) + f([b.x[0] - h, *b.x[1:]]) - 2 * b.fun) / h ** 2; return b.x[0], max(c, 1e-9) ** -.5
E = [-5, -2.5, -1.5, -.8, -.3, .3, .8, 1.5, 2.5, 5]
S = {"0.9 < |eta| < 1.7, r > 0.4": (ae > .9) & (ae < 1.7) & (r > .4), "1.2 < |eta| < 2.0, r > 0.4": (ae > 1.2) & (ae < 2) & (r > .4), "0.9 < |eta| < 1.7, r > 0.4, pt < 38": (ae > .9) & (ae < 1.7) & (r > .4) & (pt < 38), "0.9 < |eta| < 1.7, r > 0.4, dxyErr > 20 um": (ae > .9) & (ae < 1.7) & (r > .4) & (dxe > 20e-4),
     "|eta| > 1.2, 0.16 < r < 0.4": (ae > 1.2) & (r > .16) & (r < .4), "all other muons, |eta| 1.2-1.6": (ae > 1.2) & (ae < 1.6) & (r < .4)}
for name, C in S.items():
    C = C & both[:, None]; print(f"\n{name}: {C.sum()} muons; change of the coefficient against the final settings: " + ", ".join(f"{n} {100 * ((pt ** 2 * corr * f['corr'])[C].sum() / (pt ** 2 * corr ** 2)[C].sum() - 1):+.1f} %" for n, f in F.items() if n != "base"))
    print("  peak position (GeV) in classes of charge * dxybs / width: " + " ".join(f"{a:g}..{b:g}" for a, b in zip(E[:-1], E[1:])) + "   | line: value at 0, slope per width, chi2/7")
    xs = np.array([qd[C & (qd > a) & (qd <= b)].mean() if (C & (qd > a) & (qd <= b)).sum() else np.nan for a, b in zip(E[:-1], E[1:])])
    for n, mm in M.items():
        P = np.array([peak(mm[(C & (qd > a) & (qd <= b)).any(1)]) for a, b in zip(E[:-1], E[1:])]); w = 1 / P[:, 1] ** 2; X = np.stack([np.ones(9), xs], 1); V = np.linalg.inv(X.T @ (w[:, None] * X)); c = V @ X.T @ (w * P[:, 0]); ch2 = (w * (P[:, 0] - X @ c) ** 2).sum()
        print(f"  {n:13s} " + " ".join(f"{a:6.2f}({e:.2f})" for a, e in P) + f"   | {c[0]:.2f} +- {V[0, 0] ** .5:.2f}, {c[1]:+.3f} +- {V[1, 1] ** .5:.3f}, {ch2:.1f}", flush=True)

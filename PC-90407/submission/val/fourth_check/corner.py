"""The corner 0.9 < |eta| < 1.7, r > 0.4, where charge * dxybs has a mean of about -0.5 widths: is the momentum of these tracks really biased, or is this an effect of the momentum spectrum? Held-out pairs of the 35 train runs (base.npz: final settings, smooth function).
Peak position of the pair mass (truncated likelihood fit of a Breit-Wigner x Gaussian with free width) before and after the correction. Diagnostics only."""
import numpy as np, sys
from scipy.optimize import minimize
from scipy.special import voigt_profile
O = "/workspace/work/check4/sens/"; A = np.load(O + "base.npz"); print({k: A[k].shape for k in A.files})
m, pt, eta, rel, pull, ch, kb, corr, dxe, phi = (A[k] for k in ("m", "pt", "eta", "rel", "pull", "charge", "kb", "corr", "dxe", "phi")); ae = np.abs(eta); k1 = np.abs(kb + corr); m0 = m * np.sqrt(np.prod(k1 / np.abs(kb), 1))     # mass with the first table only (Rochester + b)
sd = np.sqrt(.5 * dxe ** 2 + 1e-6); qd = pull * np.sign(ch * corr)
ea = np.array([0, .3, .6, .9, 1.1, 1.3, 1.5, 1.7, 1.9, 2.1, 2.2, 2.3, 2.41]); ep = np.array([0, 25, 32, 38, 43, 48, 55, 70, 1e4]); i = np.clip(np.searchsorted(ea, ae, side="right") - 1, 0, 11) * 8 + np.clip(np.searchsorted(ep, pt, side="right") - 1, 0, 7); r = np.empty_like(rel)
for k in np.unique(i): t = i == k; r[t] = np.log(rel[t] / np.median(rel[t]))
def peak(x):
    x = x[(x > 80) & (x < 100)]; n = len(x)
    if n < 60: return np.nan, np.nan, np.nan, n
    g = np.linspace(80, 100, 401)
    def f(p, y=x): s = np.exp(p[1]); fb = 1 / (1 + np.exp(-p[2])); v = voigt_profile(g - p[0], s, 1.2478); v = (1 - fb) * v / np.trapezoid(v, g) + fb / 20; return -np.log(np.interp(y, g, v)).sum()
    b = minimize(f, [91., np.log(1.5), -3.], method="Nelder-Mead"); h = .1; c = (f([b.x[0] + h, *b.x[1:]]) + f([b.x[0] - h, *b.x[1:]]) - 2 * b.fun) / h ** 2; return b.x[0], c ** -.5 if c > 0 else np.nan, np.exp(b.x[1]), n
both = np.all(pull < 5, 1)
def line(name, t, other=None):
    t = t & both[:, None]; p = t.any(1); a, e, s, n = peak(m0[p]); a1, e1, s1, _ = peak(m[p]); z = qd[t]
    print(f"{name:44s} muons {t.sum():7d}  mean q d / s_d {z.mean():+.3f} +- {z.std() / max(len(z), 1) ** .5:.3f} (rms {z.std():.2f})  relPtErr {np.median(rel[t]):.4f}  pt {np.median(pt[t]):.1f}   peak before {a:.2f} +- {e:.2f} (width {s:.2f})   after {a1:.2f} +- {e1:.2f} (width {s1:.2f})", flush=True)
line("all", np.ones_like(ae, bool))
for lo, hi in ((0, .9), (.9, 1.2), (1.2, 1.35), (1.35, 1.5), (1.5, 1.7), (1.7, 2.0), (2.0, 2.4)): line(f"|eta| {lo}-{hi}, r > 0.4", (ae >= lo) & (ae < hi) & (r > .4))
c = (ae > .9) & (ae < 1.7)
for lo, hi in ((-9, 0), (0, .16), (.16, .3), (.3, .4), (.4, .6), (.6, .8), (.8, 1.2), (1.2, 9)): line(f"|eta| 0.9-1.7, r {lo} to {hi}", c & (r > lo) & (r <= hi))
C = c & (r > .4)
for lo, hi in ((0, 12), (12, 15), (15, 20), (20, 30), (30, 1000)): line(f"corner, dxyErr {lo}-{hi} um", C & (dxe * 1e4 > lo) & (dxe * 1e4 <= hi))
for lo, hi in ((10, 25), (25, 32), (32, 38), (38, 43), (43, 50), (50, 500)): line(f"corner, pt {lo}-{hi}", C & (pt > lo) & (pt <= hi))
for q in (-1, 1): line(f"corner, charge {q:+d}", C & (ch == q))
for s in (-1, 1): line(f"corner, sign of eta {s:+d}", C & (np.sign(eta) == s))
for lo, hi in ((-5, -2), (-2, -1), (-1, 0), (0, 1), (1, 2), (2, 5)): line(f"corner, q d / s_d {lo} to {hi}", C & (qd > lo) & (qd <= hi))
h = np.histogram(phi[C & both[:, None]], np.linspace(-np.pi, np.pi, 17))[0]; print("corner, muons in 16 bins of phi:", h)

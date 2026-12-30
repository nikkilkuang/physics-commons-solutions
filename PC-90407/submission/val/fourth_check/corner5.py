"""The long, badly measured tracks at 0.9 < |eta| < 1.7 with the held-out tables of proxy W (all 46 runs, every run scored with a table fitted without it): position of the Z peak before and after the correction, by number of tracker layers, and against charge * dxybs.
'before' = Rochester only (task's table). Reference: the other muons at the same |eta|. Diagnostics only; nothing is chosen with it."""
src = open("/workspace/work/check4/toy/rest_quality.py").read(); exec(src[:src.index('if sys.argv[1] == "data":')])
from scipy.optimize import minimize
from scipy.special import voigt_profile
f = np.load("/data/public/skim_trainval.npz"); f = {k: f[k] for k in f.files}; fe, m0, pred, ch, pull = load(f); R0 = quality(f, fe, pull, m0); m1 = np.full(len(m0), np.nan)
for k in range(5):
    p = f"/workspace/runs/W_c6/fold{k}"; s = ~np.isin(f["run"], L(p + "/training_manifest.json")["train_runs"]); m1[s] = D.corrected_mass(D.subset(f, s), L(p + "/corrections.json"))[0]
g = lambda q: np.stack([np.asarray(x[q], float) for x in fe]); ae, lay, qd = np.abs(g("eta")), g("nTrackerLayers"), g("dxybs") / np.sqrt(.5 * g("dxyErr") ** 2 + 1e-6) * ch; win = (m0 > 60) & (m0 < 120) & pull.all(0); assert np.isfinite(m1).all()
def peak(x):
    x = x[(x > 80) & (x < 100)]; e = np.linspace(80, 100, 401)
    def fn(p, y=x): s = np.exp(p[1]); fb = 1 / (1 + np.exp(-p[2])); v = voigt_profile(e - p[0], s, 1.2478); v = (1 - fb) * v / np.trapezoid(v, e) + fb / 20; return -np.log(np.interp(y, e, v)).sum() + .5 * ((p[1] - np.log(1.8)) / .7) ** 2 + .5 * ((p[2] + 3) / 1.5) ** 2
    b = min((minimize(fn, [c, np.log(1.8), -3.], method="Nelder-Mead", options=dict(maxiter=2000, xatol=1e-4, fatol=1e-4)) for c in (88., 91.)), key=lambda q: q.fun); h = .1; c = (fn([b.x[0] + h, *b.x[1:]]) + fn([b.x[0] - h, *b.x[1:]]) - 2 * b.fun) / h ** 2; return b.x[0], max(c, 1e-9) ** -.5
A = (ae > .9) & (ae < 1.7) & win; bad = A & (R0 > .4); E5 = [-5, -1.5, -.5, .5, 1.5, 5]
print(f"muons with r > 0.4 at 0.9 < |eta| < 1.7: {bad.sum()} of {(win & np.ones_like(bad)).sum()} ({100 * bad.sum() / (win & np.ones_like(bad)).sum():.2f} %), 10 or more layers: {(bad & (lay >= 10)).sum()} ({100 * (bad & (lay >= 10)).sum() / (win & np.ones_like(bad)).sum():.2f} %)")
for n, s in (("r > 0.4, 10 or more layers", bad & (lay >= 10)), ("r > 0.4, 12 or more layers", bad & (lay >= 12)), ("r > 0.4, 9 or fewer layers", bad & (lay <= 9)), ("r > 0.4, all", bad), ("r < 0.4, 10 or more layers", A & (R0 < .4) & (lay >= 10)), ("r < 0.4, all", A & (R0 < .4))):
    a, b = peak(m0[s.any(0)]), peak(m1[s.any(0)]); print(f"{n:28s} muons {s.sum():7d}  mean charge * dxybs {qd[s].mean():+.2f} +- {qd[s].std() / s.sum() ** .5:.2f} widths   peak before {a[0]:.2f} +- {a[1]:.2f}   after {b[0]:.2f} +- {b[1]:.2f} GeV")
    for t, m in (("before", m0), ("after", m1)):
        P = np.array([peak(m[(s & (qd > lo) & (qd <= hi)).any(0)]) for lo, hi in zip(E5[:-1], E5[1:])]); xs = np.array([qd[s & (qd > lo) & (qd <= hi)].mean() for lo, hi in zip(E5[:-1], E5[1:])]); w = 1 / P[:, 1] ** 2; X = np.stack([np.ones(5), xs], 1); C = np.linalg.inv(X.T @ (w[:, None] * X)); c = C @ X.T @ (w * P[:, 0])
        print(f"      {t:7s} in classes of charge * dxybs {E5} widths: " + " ".join(f"{u:.2f}({v:.2f})" for u, v in P) + f"   slope {c[1]:+.3f} +- {C[1, 1] ** .5:.3f} GeV per width", flush=True)

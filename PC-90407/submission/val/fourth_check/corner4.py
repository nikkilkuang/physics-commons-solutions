"""How much of the fall of the mean shift by dxybs with the predicted pt (README section 2, point 2) comes from the badly measured long tracks at 0.9 < |eta| < 1.7 (corner2.txt, corner3.txt)? Data and definitions of work/check4/toy/offset_only.py (its V[0] = a, V[1] = b).
The slope is calculated again without these muons; errors from 25 Poisson resamples of the pairs."""
src = open("/workspace/work/check4/toy/offset_only.py").read(); exec(src[:src.index("def run(wt):")])
ae = np.abs(g("eta")); lay = g("nTrackerLayers"); C = {"all muons": np.ones(pred.shape, bool), "without r > 0.4 at 0.9 < |eta| < 1.7": ~((R0 > .4) & (ae > .9) & (ae < 1.7)), "without r > 0.4 at any |eta|": ~(R0 > .4), "without r > 0.16 at any |eta|": ~(R0 > .16),
    "without r > 0.4 and 10 or more layers at 0.9 < |eta| < 1.7": ~((R0 > .4) & (ae > .9) & (ae < 1.7) & (lay >= 10))}
def slope(y, ww, q): ww, xx, y = ww[q], lp[q], y[q]; xm = (ww * xx).sum() / ww.sum(); return (ww * (xx - xm) * y).sum() / (ww * (xx - xm) ** 2).sum()
def run(wt): return {n: (slope(V[0], wt, u & c), slope(V[1], wt, u & c)) for n, c in C.items()}
first = run(np.ones(pred.shape)); rr = np.random.default_rng(6); B = [run(rr.poisson(1.0, len(m0)).astype(float)[pair]) for _ in range(25)]
print("slope of the mean shift by dxybs in 1e-4 per unit of ln(predicted pt), 25-70 GeV, pairs of 81-101 GeV, held-out tables of W. a: as it is; b: with the predicted pt inside c")
for n, c in C.items(): a, b_ = first[n]; sa, sb = (np.std([q[n][j] for q in B], ddof=1) for j in (0, 1)); da = np.std([q[n][0] - q["all muons"][0] for q in B], ddof=1); print(f"  {n:62s} muons left out {100 * (u & ~c).sum() / u.sum():6.3f} %   a {a:+.2f} +- {sa:.2f} (change {a - first['all muons'][0]:+.2f} +- {da:.2f})   b {b_:+.2f} +- {sb:.2f}")
e = [25, 32, 38, 43, 48, 55, 70]
for n, c in (("r > 0.4 at 0.9 < |eta| < 1.7", ~C["without r > 0.4 at 0.9 < |eta| < 1.7"]), ("all others", C["without r > 0.4 at 0.9 < |eta| < 1.7"])): print(f"  mean shift (1e-4) in classes of the predicted pt {e}, {n}: " + "  ".join(f"{V[0][t & c & (pred > lo) & (pred < hi)].mean():+.1f} ({(t & c & (pred > lo) & (pred < hi)).sum()})" for lo, hi in zip(e[:-1], e[1:])))
# what is left when these muons are taken out and the mean of charge * dxybs is taken in classes of |eta| and predicted pt only, as in the third check
bad = (R0 > .4) & (ae > .9) & (ae < 1.7); print("remainder with the third check's definition ((b) minus c times the mean of dxybs in classes of |eta| and predicted pt; errors from 25 Poisson resamples)")
for n, q in (("all muons", pull), ("without r > 0.4 at 0.9 < |eta| < 1.7", pull & ~bad)): o, e_ = measure(V, fe, q, m0, pred, ch, R0, 25); print(f"  {n:40s} " + "  ".join(f"{k}: {o[k]:+.2f} +- {e_[k]:.2f}" for k in ("a", "b", "c", "d: |eta|", "(b)-(d), |eta|", "(c)-(d), |eta|", "(b)-(d), |eta|, dxyErr")))

"""Fourth check: part of the slope that comes from the mean of charge * dxybs / s_d when this mean is taken only in classes of |eta| and track quality r (and dxyErr), WITHOUT classes of the predicted pt, so that nothing of the pair enters the mean.
Same data and definitions as rest_quality.py; errors from 25 Poisson resamples of the pairs. Also prints the mean offset itself in classes of r."""
src = open("/workspace/work/check4/toy/rest_quality.py").read(); exec(src[:src.index('if sys.argv[1] == "data":')])
f = np.load("/data/public/skim_trainval.npz"); f = {k: f[k] for k in f.files}; fe, m0, pred, ch, pull = load(f); V = np.zeros((3,) + pred.shape); w = (m0 > 70) & (m0 < 110)
for k in range(5):
    p = f"/workspace/runs/W_c6/fold{k}"; s = ~np.isin(f["run"], L(p + "/training_manifest.json")["train_runs"]); V += fill(L(p + "/corrections.json"), fe, pred, pull & (s & w))
R0 = quality(f, fe, pull, m0); g = lambda q: np.stack([np.asarray(x[q], float) for x in fe]); M = np.stack([m0, m0]); s_d = np.sqrt(.5 * g("dxyErr") ** 2 + 1e-6)
b = lambda e, x: np.clip(np.searchsorted(e, x, side="right") - 1, 0, len(e) - 2); wide = pull & (M > 70) & (M < 110); t = pull & (M > 81) & (M < 101); dd = g("dxybs") / s_d * ch
base, ir, iD, ip = b(EA, np.abs(g("eta"))), b(ER, R0), b(ED, g("dxyErr")), b(E, pred); lp = np.log(pred); nE = len(E) - 1; pair = np.tile(np.arange(len(m0)), (2, 1)); u = (lp > np.log(25)) & (lp < np.log(70)) & t
def run(wt):
    def slope(y): ww, xx = wt[u], lp[u]; xm = (ww * xx).sum() / ww.sum(); return (ww * (xx - xm) * y[u]).sum() / (ww * (xx - xm) ** 2).sum()
    o = {"a": slope(V[0]), "b": slope(V[1])}
    for n, c in {"|eta|": base, "|eta|, r": base + 12 * ir, "|eta|, r, dxyErr": base + 12 * ir + 72 * iD}.items():
        cp = c * nE + ip; N = int(cp.max()) + 1; F = np.bincount(cp[t], (wt * dd * V[0])[t], N) / np.maximum(np.bincount(cp[t], (wt * dd * dd)[t], N), 1e-9); K = int(c.max()) + 1
        m = np.bincount(c[wide], (wt * dd)[wide], K) / np.maximum(np.bincount(c[wide], wt[wide], K), 1e-9); o["offset in " + n] = slope(F[cp] * m[c]); o["(b) - that, " + n] = o["b"] - o["offset in " + n]
    return o
first = run(np.ones(pred.shape)); r = np.random.default_rng(6); B = [run(r.poisson(1.0, len(m0)).astype(float)[pair]) for _ in range(25)]
print("data, held-out tables of W, pairs 81-101 GeV; mean of charge * dxybs / s_d from the pairs of 70-110 GeV, without classes of pt"); [print(f"  {k:36s} {first[k]:+.2f} +- {np.std([q[k] for q in B], ddof=1):.2f}") for k in first]
print("mean of charge * dxybs in % of the expected width, classes of r", ER.tolist())
for n, s in (("|eta| < 0.9", base < 3), ("0.9 - 1.7", (base >= 3) & (base < 7)), ("> 1.7", base >= 7)): print(f"  {n:12s} " + "  ".join(f"{100 * dd[wide & s & (ir == j)].mean():+.1f}({100 * dd[wide & s & (ir == j)].std() / (wide & s & (ir == j)).sum() ** .5:.1f})" for j in range(6)))

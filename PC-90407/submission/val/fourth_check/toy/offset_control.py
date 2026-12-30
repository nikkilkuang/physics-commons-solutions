"""Fourth check: control for offset_only.py on simulated samples, where the mean of dxybs depends on |eta| only: classes of r and dxyErr must not change the result. usage: offset_control.py SEED ..."""
import sys, subprocess, os
src = open("/workspace/work/check4/toy/rest_quality.py").read(); exec(src[:src.index('if sys.argv[1] == "data":')])
OUT = []
for seed in sys.argv[1:]:
    p = f"/workspace/work/check4/toy/o{seed}.npz"; subprocess.run([sys.executable, "/workspace/submission/val/third_check/toy_make.py", p, seed], check=True, stdout=subprocess.DEVNULL); f = np.load(p); f = {k: f[k] for k in f.files}
    for q in (p, p.replace(".npz", "_truth.npz")): os.remove(q)
    fe, m0, pred, ch, pull = load(f); doc = L("/workspace/submission/corrections.json"); V = fill(doc, fe, pred, pull & (m0 > 70) & (m0 < 110))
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
    OUT.append(run(np.ones(pred.shape))); print("seed", seed, "  ".join(f"{k} {v:+.2f}" for k, v in OUT[-1].items()), flush=True)
print("mean of", len(OUT), "simulated samples +- error of the mean"); [print(f"  {k:36s} {np.mean([o[k] for o in OUT]):+.2f} +- {np.std([o[k] for o in OUT], ddof=1) / len(OUT) ** .5:.2f}") for k in OUT[0]]

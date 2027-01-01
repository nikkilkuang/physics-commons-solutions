"""Stationarity of the maximizer of B0(alpha;.): residual r_a = alpha (log f_a - 2 G_a - 1) - mean, on all bins. usage: kkt0.py alpha N"""
import sys, json, numpy as np
from bound0 import B0
al, N = float(sys.argv[1]), int(sys.argv[2]); R = [json.loads(l) for l in open('../runs/ubmax.jsonl')]; h = np.array(max([r for r in R if r['p'] == 200 and r['alpha'] == al and r['l'] == 0], key=lambda r: r['B'][0])['f']); f = np.r_[h, h[1:-1][::-1]]; f /= f.mean()
S = 8; Gs = []; V = []
for s in range(S): v, e, D, G, _ = B0(f, al, N//S, np.random.default_rng(100+s)); Gs.append(G); V.append(v)
Gs = np.array(Gs); g = al*(np.log(np.maximum(f, 1e-12))-2*Gs-1); a = np.arange(10, 101); w = np.where((a == 100), 1, 2)*f[a]/200; r = g[:, a]-(g[:, a]*w).sum(1)[:, None]; m = r.mean(0); e = r.std(0, ddof=1)/S**.5
print("alpha=%.2f B0=%.4f(%.4f); residual of the gradient p dB0/df_a on bins 10..100: rms %.3f (noise %.3f), max |r| %.3f at bin %d; bins 10-15: %s" % (al, np.mean(V), np.std(V, ddof=1)/S**.5, np.sqrt((w*m*m).sum()), np.sqrt((w*e*e).sum()), np.abs(m).max(), a[np.argmax(np.abs(m))], np.round(m[:6], 3)))
print("first-order bound on the gain available from redistributing weight: max_a r_a = %.3f" % m.max())

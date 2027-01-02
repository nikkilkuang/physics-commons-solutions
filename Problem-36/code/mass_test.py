"""how early can founders be cut?  mass_test.py N OUT.npz [generic|FAM,FAM..]: F every 10 iterations of N random founders without the spacing limit"""
import os, sys, json, time
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, evo5, gen, starts, collections
from evo5 import Pool, make_step, le
N = int(sys.argv[1]); fams = None if sys.argv[3] == 'generic' else sys.argv[3].split(','); B = 256; EA = le.Engine(ngk=256, nq=96, nphi=16, nth=36, ng=128, M0=5.345, K0=5.24, dcc=0.0); EB = le.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, M0=5.345, K0=5.24, dcc=0.0); PA, PB = Pool(EA, B), Pool(EB, B); sA, sB = make_step(EA), make_step(EB); rng = np.random.default_rng(5); T, X, FM = [], [], []
for a in range(0, N, B):
    jobs = []
    for i in range(B):
        fam = gen.generic_family(rng) if fams is None else fams[(a + i) % len(fams)]; p = starts.draw_params(rng); p['big'] = float(rng.choice([0.0, 0.5, 1.0])); c, cur = gen.random_start(rng, fam, p); jobs.append((np.r_[c.ravel(), cur[1:]], dict(tr=[]), 0)); FM.append(fam)
    tr = []; PA.clear(); PA.load(range(B), jobs)
    for _ in range(10): PA.dispatch(sA); tr.append(PA.collect().copy())
    Y = np.asarray(PA.s['x']); PB.clear(); PB.load(range(B), [(Y[i], dict(tr=[]), 0) for i in range(B)])
    for _ in range(20): PB.dispatch(sB); tr.append(PB.collect().copy())
    T.append(np.array(tr).T); X.append(np.asarray(PB.s['x']))
T = np.concatenate(T); X = np.concatenate(X); FM = np.array(FM); np.savez(sys.argv[2], T=T, x=X, fam=FM); f = T[:, -1]; f = np.where(np.isfinite(X).all(1), f, 9e8)
print('final F quantiles 0 0.5% 1% 5% 10% 50%:', np.round(np.quantile(f, [0, .005, .01, .05, .1, .5]), 2)); good = f <= np.quantile(f, 0.02)
for it in (20, 30, 40, 60, 80, 100, 150, 200): g = np.where(np.isfinite(T[:, it // 10 - 1]), T[:, it // 10 - 1], 9e8); r = np.argsort(np.argsort(g)) / len(g); print('iteration %3d: the final best 2%% have rank (fraction) median %.2f, 75%% %.2f, 90%% %.2f, max %.2f' % ((it,) + tuple(np.quantile(r[good], [.5, .75, .9, 1]))))
cl = np.array([gen.canon(x)[1] if v < 1e8 else '-' for x, v in zip(X, f)])
for k, n in collections.Counter(cl).most_common(9): g = np.sort(f[cl == k]); print('%-10s n %5d best %.2f 1%% %.2f 5%% %.2f' % (k, n, g[0], np.quantile(g, .01), np.quantile(g, .05)))
bk = np.array([gen.big_key(q) for q in FM])
for k, n in collections.Counter(bk).most_common(20): g = np.sort(f[bk == k]); print('big %-3s n %5d best %.2f 1%% %.2f 5%% %.2f' % (k, n, g[0], np.quantile(g, .01), np.quantile(g, .05)), FM[bk == k][np.argsort(f[bk == k])[:4]].tolist())

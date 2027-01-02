"""how do the best funnels rank when one limit is relaxed, and what do they become when it is restored?   limit_test.py ARCHIVE.npz OUT.npz nfunnels NAME=v1,v2,...  (NAME: dcc, M0, K0, L0; the levels are visited in this order, then backwards to the true limit)"""
import os, sys, json, time
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, evo5, gen
from evo5 import Pool, make_step, le
z = np.load(sys.argv[1]); M = json.loads(str(z['meta'])); n = int(sys.argv[3]); name, lv = sys.argv[4].split('='); lv = [float(v) for v in lv.split(',')]; seen = {}
for i in np.argsort([m['F'] for m in M]):
    if M[i]['fid'] not in seen and len(seen) < n: seen[M[i]['fid']] = i
idx = list(seen.values()); X0 = z['x'][idx]; F0 = np.array([M[i]['F'] for i in idx]); true = dict(M0=5.345, K0=5.24, L0=24.085, dcc=0.0953); D0 = gen.desc(X0); rk = lambda a: np.argsort(np.argsort(a)); eng = {}
def opt(X, v, nch=24):
    if v not in eng: E = le.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, **dict(true, **{name: v})); eng[v] = (E, make_step(E), Pool(E, 192))
    E, step, P = eng[v]; X = X.copy(); F = np.zeros(len(X))
    for a in range(0, len(X), 192):
        m = min(192, len(X) - a); P.clear(); P.load(range(m), [(X[a + i], dict(tr=[]), 0) for i in range(m)])
        for _ in range(nch): P.dispatch(step); f = P.collect()
        X[a:a + m] = np.asarray(P.s['x'])[:m]; F[a:a + m] = f[:m]
    return X, F
def report(tag, X, F):
    d = np.array([gen.ddist(a, b[None])[0] for a, b in zip(gen.desc(X), D0)]); print('%-14s best %s  median gain %.2f  rank corr. with true %.2f  ranks (true) of its best ten %s  moved > 0.25: %.2f' % (tag, np.round(np.sort(F)[:6], 2), np.median(F0 - F), np.corrcoef(rk(F), rk(F0))[0, 1], rk(F0)[np.argsort(F)[:10]].tolist(), np.mean(d > 0.25)), flush=True)
X, R = X0, {}
for v in lv: X, F = opt(X, v); R['x_%g' % v], R['F_%g' % v] = X, F; report('%s %g' % (name, v), X, F)
for v in lv[-2::-1] + [true[name]]: X, F = opt(X, v); report('back %s %g' % (name, v), X, F)
R['x_back'], R['F_back'] = X, F; print('restored: better than before by > 0.02: %.3f, by > 0.1: %.3f; best %s' % (np.mean(F < F0 - 0.02), np.mean(F < F0 - 0.1), np.round(np.sort(F)[:8], 3)), 'before', np.round(np.sort(F0)[:8], 3))
np.savez(sys.argv[2], x0=X0, F0=F0, **R)

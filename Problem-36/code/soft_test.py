"""the known funnels in the landscape with soft spacing: soft_test.py ARCHIVE.npz n WEIGHT"""
import os, sys, json
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false'); sys.path.insert(0, '/workspace/code')
import numpy as np, evo5, gen
evo5.SOFT = float(sys.argv[3]); from evo5 import Pool, make_step, le
z = np.load(sys.argv[1]); M = json.loads(str(z['meta'])); n = int(sys.argv[2]); seen = {}
for i in np.argsort([m['F'] for m in M]):
    if M[i]['fid'] not in seen and len(seen) < n: seen[M[i]['fid']] = i
idx = list(seen.values()); F0 = np.array([M[i]['F'] for i in idx]); X = z['x'][idx]; E = le.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, M0=5.345, K0=5.24); step = make_step(E); P = Pool(E, 192); F = np.zeros(len(X)); Y = X.copy()
for a in range(0, len(X), 192):
    m = min(192, len(X) - a); P.clear(); P.load(range(m), [(X[a + i], dict(tr=[]), 0) for i in range(m)])
    for _ in range(30): P.dispatch(step); f = P.collect()
    F[a:a + m] = f[:m]; Y[a:a + m] = np.asarray(P.s['x'])[:m]
rk = lambda a: np.argsort(np.argsort(a)); print('soft weight %g: best %s  median gain %.2f  rank correlation with the true limits %.2f  true ranks of its best ten %s; soft F of the best ten true ones %s' % (evo5.SOFT, np.round(np.sort(F)[:8], 2), np.median(F0 - F), np.corrcoef(rk(F), rk(F0))[0, 1], rk(F0)[np.argsort(F)[:10]].tolist(), np.round(F[:10], 2)))

"""how do the best funnels rank when the length limit is changed?  level_test.py ARCHIVE.npz OUT.npz nfunnels"""
import os, sys, json, time
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, evo5, gen
from evo5 import Pool, make_step, le
z = np.load(sys.argv[1]); M = json.loads(str(z['meta'])); n = int(sys.argv[3]); seen = {}
for i in np.argsort([m['F'] for m in M]):
    if M[i]['fid'] not in seen and len(seen) < n: seen[M[i]['fid']] = i
idx = list(seen.values()); X0 = z['x'][idx]; F0 = np.array([M[i]['F'] for i in idx]); R = {24.085: (X0, F0)}
for path in ((22.0, 20.0, 18.0), (26.0, 28.0, 31.0)):
    X = X0.copy()
    for L in path:
        E = le.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, M0=5.345, K0=5.24, L0=L); step = make_step(E); P = Pool(E, 192); F = np.zeros(len(X)); t = time.time()
        for a in range(0, len(X), 192):
            m = min(192, len(X) - a); P.clear(); P.load(range(m), [(X[a + i], dict(tr=[]), 0) for i in range(m)])
            for _ in range(24): P.dispatch(step); f = P.collect()
            X[a:a + m] = np.asarray(P.s['x'])[:m]; F[a:a + m] = f[:m]
        R[L] = (X.copy(), F.copy()); print('L', L, 'best', np.round(np.sort(F)[:5], 2), 'time', round(time.time() - t), flush=True)
rk = lambda a: np.argsort(np.argsort(a))
for L in sorted(R): F = R[L][1]; ok = F < 0; print('L %5.1f  rank correlation with 24.1 m: %.2f; ranks at 24.1 m of its best ten: %s; ranks there of our best ten: %s' % (L, np.corrcoef(rk(F), rk(F0))[0, 1], rk(F0)[np.argsort(F)[:10]].tolist(), rk(F)[:10].tolist()), 'mean dF/dL to 24.1: %.2f' % (np.median((F0 - F) / (24.085 - L)) if L != 24.085 else 0))
np.savez(sys.argv[2], **{'x%.0f' % L: R[L][0] for L in R}, **{'F%.0f' % L: R[L][1] for L in R})

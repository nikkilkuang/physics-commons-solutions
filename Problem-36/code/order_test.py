"""how much does the Fourier order limit the best designs?  order_test.py ARCHIVE.npz nfunnels   (orders above 16 are not admissible; this is a diagnosis only)"""
import os, sys, json
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false'); sys.path.insert(0, '/workspace/code')
import numpy as np, evo5
from evo5 import Pool, make_step, le
z = np.load(sys.argv[1]); M = json.loads(str(z['meta'])); n = int(sys.argv[2]); seen = {}
for i in np.argsort([m['F'] for m in M]):
    if M[i]['fid'] not in seen and len(seen) < n: seen[M[i]['fid']] = i
idx = list(seen.values()); F0 = np.array([M[i]['F'] for i in idx])
for order in (12, 14, 16, 18, 20, 24):
    E = le.Engine(order=order, ngk=512, nq=128, nphi=20, nth=48, ng=192, M0=5.345, K0=5.24, d4=0.98 * (1 if order <= 16 else 4)); step = make_step(E); P = Pool(E, len(idx)); K = 2 * order + 1; c = np.zeros((len(idx), 4, 3, K)); c0 = z['x'][idx][:, :396].reshape(-1, 4, 3, 33); k = min(K, 33); c[..., :k] = c0[..., :k]
    P.clear(); P.load(range(len(idx)), [(np.r_[c[i].ravel(), z['x'][idx[i]][396:]], dict(tr=[]), 0) for i in range(len(idx))])
    for _ in range(40): P.dispatch(step); F = P.collect()
    print('order %d: F of the best funnels %s   median change %.3f' % (order, np.round(F[:8], 3), np.median(F - F0)), flush=True)

"""reconnected closed designs: recon_closed.py OUT.npz DMAX PHIMAX      parents: end designs of the long descents at the true limits (deep_d, deep_e, hop_b, hop_t, gr_a), different ones only
OUT: descents with the coarse engine at the true limits (x, F) and without the coil-coil limit (xg, Fg)"""
import os, sys, glob, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen, reconnect, prelm, deepstat
out, dmax, pmax = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); A = []
for d in ('runs/deep_d', 'runs/deep_e'): R, X = deepstat.load(d); A += [(r['phi'], x, '%s:%d' % (d, r['id'])) for r, x in zip(R, X) if r['phi'] < pmax and r['viol'] < 1e-3]
for d in ('runs/hop_b', 'runs/hop_t', 'runs/gr_a'):
    for f in sorted(glob.glob(d + '/min_*.npz')): z = np.load(f); r = f.split('min_')[-1][:-4]; A += [(float(p), x, '%s:%s:%d' % (d, r, k)) for k, (x, p) in enumerate(zip(z['x'], z['phi'])) if p < pmax]
A.sort(key=lambda a: a[0]); D = gen.desc(np.array([a[1] for a in A])); keep = []
for i in range(len(A)):
    if not keep or gen.ddist(D[i], D[np.array(keep)]).min() > 0.01: keep.append(i)
print(len(A), 'designs,', len(keep), 'different ones', flush=True); X, S, P = [], [], []
for i in keep:
    for s, y in reconnect.reconnections(A[i][1], dmax)[:12]:
        if gen.lengths(y[None])[0].sum() < 26.5: X.append(y); S.append('reconnection (%s) of %s' % (s, A[i][2])); P.append(A[i][0])
X = np.array(X); P = np.array(P); S = np.array(S); print(len(X), 'reconnected', flush=True); E = prelm.PreLM(256); Q = dict(x0=X, parent=P, src=S)
for g, a, b in ((False, 'x', 'F'), (True, 'xg', 'Fg')): r = [E.run(X[k:k + 256], ghost=g, n=(60, 90)) for k in range(0, len(X), 256)]; Q[a] = np.concatenate([u[0] for u in r]); Q[b] = np.concatenate([u[1] for u in r]); print('ghost' if g else 'true limits', 'F quantiles', np.round(np.percentile(Q[b], [0, 1, 5, 25, 50]), 2), 'F - parent', np.round(np.percentile(Q[b] - P, [0, 1, 5, 25, 50]), 2), flush=True)
np.savez(out, **Q)
for k in np.argsort(Q['F'])[:12]: print('true ', round(Q['F'][k], 3), round(P[k], 3), S[k])
for k in np.argsort(Q['Fg'])[:25]: print('ghost', round(Q['Fg'][k], 3), round(P[k], 3), S[k])

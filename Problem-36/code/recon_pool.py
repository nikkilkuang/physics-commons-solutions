"""pool of reconnected designs: recon_pool.py OUT.npz DMAX DIR...      all ghost minima of the directories -> all reconnections (reconnect.py) -> coarse descent without the coil-coil limit (prelm.py)"""
import os, sys, glob, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen, reconnect, prelm
out, dmax = sys.argv[1], float(sys.argv[2]); X, S, P, T = [], [], [], []
for f in sorted(f for d in sys.argv[3:] for f in glob.glob(d + '/gmin_*.npz')):
    z = np.load(f); r = f.split('gmin_')[-1][:-4]; n0 = len(X)
    for k, x in enumerate(z['x']):
        R = reconnect.reconnections(x, dmax)
        if len(R) > 12: R = [R[i] for i in np.random.default_rng(k).choice(len(R), 12, replace=False)]
        for s, y in R:
            if gen.lengths(y[None])[0].sum() < 27: X.append(y); S.append('reconnection (%s) of %s:g%s:%d' % (s, os.path.dirname(f), r, k)); P.append(float(z['phi'][k])); T.append(s.split()[0])
X = np.array(X); P = np.array(P); T = np.array(T); print(len(X), 'designs', flush=True); E = prelm.PreLM(256); Y, F = [], []
for a in range(0, len(X), 256): y, f = E.run(X[a:a + 256]); Y.append(y); F.append(f); print(a, np.round(np.percentile(f, [0, 25, 50, 75]), 2), flush=True)
Y, F = np.concatenate(Y), np.concatenate(F); o = np.argsort(F); np.savez(out, x=Y[o], F=F[o], src=np.array(S)[o], parent=P[o], kind=T[o], x0=X[o], group=np.array(['-'] * len(o)))
for t in np.unique(T): m = T[o] == t; print(t, m.sum(), 'F - value of the parent: quartiles', np.round(np.percentile((F[o] - P[o])[m], [0, 25, 50, 75]), 2), ' below -22.5:', (F[o][m] < -22.5).sum())
for i in range(min(25, len(o))): print(round(F[o[i]], 3), round(P[o[i]], 3), S[o[i]])

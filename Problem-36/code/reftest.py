"""other reference coils for the best arrangement at the full limits.  The currents of coils 2-4 are limited to 0.5 ... 1.5 times the current of the FIRST coil; another first coil allows other ratios (e.g. 1/3 between the two
large coils instead of 1/2).  The best closed designs are restarted with every coil as the reference and several currents, and followed with the batched polisher without any threshold.   reftest.py OUT.npz NIT NPAR"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, deep, varpar
out, nit, npar = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); V = varpar.parents()[:npar]; X, T = [], []          # order of the coils: 0 large 1, 1 outer small, 2 large 2, 3 inner small
for p, x in enumerate(V):
    c = x[:396].reshape(4, 3, 33); u = np.r_[1.0, x[396:]]
    for r, ts in ((3, (0.68, 0.75, 0.85, 1.0)), (1, (0.8, 1.0, 1.2)), (2, (0.68,)), (0, (1.0,))):
        for t in ts:
            for low in ((0, 1) if r in (1, 3) else (0,)):                       # low: the second large coil starts at its new lower limit
                v = u.copy(); v[r] = t; v = np.clip(v, 0.502 * t, 1.498 * t); v[r] = t
                if low: v[2] = 0.502 * t
                q = [r] + [k for k in range(4) if k != r]; X.append(np.r_[c[q].ravel(), (v[q] / v[r])[1:]]); T.append((p, r, t, low))
X = np.array(X); n = len(X); B = 128; print(n, 'starts', flush=True); D = deep.Deep(); R = []; t0 = time.time()
for b in range(0, n, B):
    L = list(range(b, min(b + B, n))); S = D.init(np.array([X[i] for i in L] + [X[L[0]]] * (B - len(L)))); h = []
    for it in range(0, nit, 50): S, H = D.run(S, 50); h.append(np.asarray(H['phi'][-1])[:len(L)])
    R.append((np.asarray(S['x'])[:len(L)], h[-1], np.asarray(H['viol'][-1])[:len(L)], np.array(h).T)); print('batch', b // B, '%.0f s' % (time.time() - t0), np.round(np.sort(h[-1])[:5], 4), flush=True)
x, phi, vi, h = (np.concatenate([r[k] for r in R]) for k in range(4)); np.savez(out, x=x, phi=phi, viol=vi, h=h, tag=np.array(T), x0=X)
for r, nm in ((0, 'large 1'), (1, 'outer small'), (2, 'large 2'), (3, 'inner small')):
    i = np.array([k for k in range(n) if T[k][1] == r]); i = i[np.argsort(phi[i])][:8]; print('reference %s:' % nm)
    for k in i: q = [r] + [z for z in range(4) if z != r]; cur = np.r_[1.0, x[k][396:]]; v = np.empty(4); v[q] = cur; print('   phi %.4f viol %.1e  currents relative to large 1: outer %.3f large2 %.3f inner %.3f   start %s' % (phi[k], vi[k], v[1] / v[0], v[2] / v[0], v[3] / v[0], T[k]), np.round(h[k][[0, 1, 3, 7, 15]] if len(h[k]) > 15 else h[k], 3))

"""reconnection of a coil with its own mirror image.  If coil A passes its stellarator-symmetric image A' at the parameters p and q (A(p) ~ T A(q), hence also A(q) ~ T A(p)), the two crossings can be replaced by
avoided crossings: with the arcs a1 = A(p..q), a2 = A(q..p) the coil a1 + T(a2 reversed) and its image carry the same current pattern (same field), but nothing crosses any more.  Likewise two coils i, j of
nearly equal current that pass each other at two places (same symmetry operation): i' = a1 + T b2, j' = a2 + T b1.  No continuous change leads from one design to the other, so these are new start designs."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen
M = 1024; tt = np.arange(M) * 2 * np.pi / M; _B = np.zeros((M, 33)); _B[:, 0] = 1; _k = np.arange(1, 17); _B[:, 1::2] = np.sin(np.outer(tt, _k)); _B[:, 2::2] = np.cos(np.outer(tt, _k)); _F = _B.T * 2 / M; _F[0] /= 2


def smoothfit(P, n=3):
    """closed polygon (any spacing) -> smooth curve with arc-length parameter, order 16 (corners rounded by n passes of a short filter)"""
    d = np.linalg.norm(np.roll(P, -1, 0) - P, axis=1); P = P[d > 1e-6]; d = np.linalg.norm(np.roll(P, -1, 0) - P, axis=1); s = np.r_[0, np.cumsum(d)]; u = np.arange(M) * s[-1] / M; Q = np.vstack([P, P[:1]]); g = np.stack([np.interp(u, s, Q[:, a]) for a in range(3)], 1); w = max(1, int(0.04 / s[-1] * M)); K = np.ones(2 * w + 1) / (2 * w + 1)
    for _ in range(n): g = np.stack([np.convolve(np.r_[g[-w:, a], g[:, a], g[:w, a]], K, 'valid') for a in range(3)], 1)
    return (_F @ g).T


def arc(P, a, b):
    """points of the closed polygon from index a forward to index b"""
    n = len(P); m = (b - a) % n; return P[(a + np.arange(m + 1)) % n]


def reconnections(x, dmax=0.08, dcur=0.25):
    """list of (description, new design) for all admissible reconnections of the design x"""
    c = x[:396].reshape(4, 3, 33); cur = np.r_[1.0, x[396:]]; out = []; g = [(ci @ _B.T).T for ci in c]; f = M // gen.N; K = [k for k in gen.contacts(c, dmax)]; near = lambda a, b: min((a - b) % gen.N, (b - a) % gen.N)
    for k in K:
        i, j, G, p, q = k['i'], k['j'], k['G'], k['p'], k['q']
        if i == j and G in (2, 3) and near(p, q) > 6:                                                             # own mirror image, off the symmetry axis
            T = gen.T4[G]; A = g[i]; a1, a2 = arc(A, p * f, q * f), arc(A, q * f, p * f); d = c.copy(); d[i] = smoothfit(np.vstack([a1, (a2 * T)[::-1]])); out.append(('self %d G%d p%d q%d d%.3f' % (i, G, p, q, k['d']), np.r_[d.ravel(), x[396:]]))
    for a in range(len(K)):
        for b in range(a + 1, len(K)):
            k, l = K[a], K[b]; i, j, G = k['i'], k['j'], k['G']
            if i == j or (l['i'], l['j'], l['G']) != (i, j, G) or abs(np.log(cur[i] / cur[j])) > dcur or near(k['p'], l['p']) < 5 or near(k['q'], l['q']) < 5: continue
            im = (gen.image(c[j], G) @ _B.T).T; s = -1 if gen.S4[G] < 0 else 1; q1, q2 = (s * k['q'] * f) % M, (s * l['q'] * f) % M; A = g[i]; a1, a2 = arc(A, k['p'] * f, l['p'] * f), arc(A, l['p'] * f, k['p'] * f); b1, b2 = arc(im, q1, q2), arc(im, q2, q1); d = c.copy(); e = np.sqrt(cur[i] * cur[j]); u = cur.copy(); u[[i, j]] = e
            d[i] = smoothfit(np.vstack([a1, b2])); d[j] = smoothfit(np.vstack([b1, a2])); u = u / u[0]; out.append(('pair %d-%d G%d p%d,%d q%d,%d d%.3f,%.3f' % (i, j, G, k['p'], l['p'], k['q'], l['q'], k['d'], l['d']), np.r_[d.ravel(), np.clip(u[1:], 0.5, 1.5)]))
    return out


if __name__ == '__main__':
    import glob, collections; n = collections.Counter()
    for f in sorted(f for d in sys.argv[1:] for f in glob.glob(d + '/gmin_*.npz')):
        z = np.load(f)
        for k, x in enumerate(z['x']):
            R = reconnections(x); n[len(R)] += 1
            if R and z['phi'][k] < -23.3: print(f, k, round(float(z['phi'][k]), 3), np.round(np.r_[1, x[396:]], 2), np.round(gen.lengths(x[None])[0], 2), [(r[0], np.round(gen.lengths(r[1][None])[0], 2).tolist()) for r in R][:4])
    print('number of reconnections per design', dict(n))

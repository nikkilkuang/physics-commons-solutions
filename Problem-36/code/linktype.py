"""linking pattern of a design: ltype(x) -> for every pair of its four coils the sorted linking numbers of the first coil with the four images of the second one (with itself: three images).  Order of the coils: large ones (longer than 5.5 m) by current, largest first, then the small ones.
A coil may be replaced by its stellarator-symmetric image run through backwards: the same coil set, but its linking numbers with the other coils change their sign.  The pattern is the smallest one under these changes.
python linktype.py [CLOSINGS.npz]      groups the end designs of semi_close.py by this pattern (lowest value, iterations, number of start minima)"""
import os, sys
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, '/task')
import numpy as np, coilbase as cb
B = cb.basis(384)[0]; Rz = lambda k: np.diag([(-1.0) ** k, (-1.0) ** k, 1.0]); IM = [Rz(k) @ (np.diag([1.0, -1.0, -1.0]) if s else np.eye(3)) for k in range(2) for s in (0, 1)]


def link(a, b):
    """Gauss integral of two closed polygons (midpoint rule)"""
    da, db = np.roll(a, -1, 0) - a, np.roll(b, -1, 0) - b; r = (a + da / 2)[:, None] - (b + db / 2)[None]; return float(((r * np.cross(da[:, None], db[None])).sum(-1) / (r * r).sum(-1) ** 1.5).sum() / (4 * np.pi))


def ltype(x):
    c = x[:396].reshape(4, 3, 33); cur = np.r_[1.0, x[396:]]; g = np.einsum('nk,ijk->inj', B, c); L = np.linalg.norm(np.roll(g, -1, 1) - g, axis=2).sum(1); o = sorted(np.where(L > 5.5)[0], key=lambda k: -cur[k]) + sorted(np.where(L <= 5.5)[0], key=lambda k: -cur[k])
    R = {(a, b): [int(round(link(g[o[a]], g[o[b]] @ M.T))) for m, M in enumerate(IM) if a != b or m] for a in range(4) for b in range(a, 4)}
    return min(tuple(tuple(sorted(s[a] * s[b] * v for v in q)) for (a, b), q in R.items()) for s in ((1, i, j, k) for i in (1, -1) for j in (1, -1) for k in (1, -1)))


def groups(f, top=-22.3):
    """[(lowest value, its iterations, pattern, set of start minima, values of all), ...] lowest first"""
    z = np.load(f); T = {}
    for i in np.argsort(z['phi']):
        if z['phi'][i] > top: break
        if z['viol'][i] < 3e-3: T.setdefault(ltype(z['x'][i]), []).append(int(i))
    return sorted([(float(z['phi'][v[0]]), int(z['its'][v[0]]), t, {int(z['fam'][i]) for i in v}, [float(z['phi'][i]) for i in v]) for t, v in T.items()])


if __name__ == '__main__':
    import json; s = json.load(open('/workspace/submission/coils.json')); t0 = ltype(np.r_[np.array(s['coils']).ravel(), np.array(s['currents'])[1:]])
    for p, n, t, m, v in groups(sys.argv[1] if len(sys.argv) > 1 else '/workspace/runs/th_calib/semi_close_low.npz'): print('%.4f  J %.4e  %4d iterations  from %2d minima  %s large-large %s %s %s' % (p, np.exp(p), n, len(m), 'SUBMITTED' if t == t0 else '         ', t[0], t[1], t[4]))

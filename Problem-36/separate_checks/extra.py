"""Evaluator: (1) largest distance from an interior point of a plasma cross-section to the boundary curve of that cross-section
(upper bound on the distance of an interior point to the 3D boundary); (2) orientation of the two small coils at their closest approach.
usage: python -I extra.py COILS_JSON TARGET_JSON"""
import sys, json
import numpy as np
from scipy.optimize import minimize

sub = json.load(open(sys.argv[1])); C = np.array(sub['coils']); I = np.array(sub['currents'])
MODES = np.array(json.load(open(sys.argv[2]))['modes'])
k = np.arange(1, 17)


def g(c, t, d=0):
    t = np.atleast_1d(t); a = np.outer(t, k) + d * np.pi / 2
    v = (np.sin(a) * k ** d) @ c[:, 1::2].T + (np.cos(a) * k ** d) @ c[:, 2::2].T
    return v + (c[:, 0] if d == 0 else 0)


# (1) cross-sections at 16 toroidal angles over a half period; interior grid points; distance to the boundary polygon (4096 points)
th = np.arange(4096) * 2 * np.pi / 4096
worst = 0.0
for phi in np.linspace(0, np.pi / 2, 16):
    R = np.zeros_like(th); Z = np.zeros_like(th)
    for m, n, rc, zs in MODES:
        a = m * th - 2 * n * phi; R += rc * np.cos(a); Z += zs * np.sin(a)
    Rc, Zc = R.mean(), Z.mean()
    # interior points: scaled copies of the boundary about its centroid (star-shaped sections)
    best = 0.0
    for s in np.linspace(0.0, 0.99, 100):
        P = np.stack([Rc + s * (R[::16] - Rc), Zc + s * (Z[::16] - Zc)], -1)
        D = np.sqrt(((P[:, None, :] - np.stack([R, Z], -1)[None]) ** 2).sum(-1)).min(1)
        best = max(best, float(D.max()))
    worst = max(worst, best)
print('largest distance of an interior cross-section point to its boundary curve: %.4f m (clearance limit 0.2 m)' % worst)

# (2) small coils 3 and 4 (index 2, 3) at their closest approach
m = 4096; t = np.arange(m) * 2 * np.pi / m
A, B = g(C[2], t), g(C[3], t)
D = np.sqrt(((A[:, None] - B[None]) ** 2).sum(-1)); i, j = np.unravel_index(np.argmin(D), D.shape)
r = minimize(lambda u: float(np.linalg.norm(g(C[2], u[0])[0] - g(C[3], u[1])[0])), [t[i], t[j]], method='Nelder-Mead', options=dict(xatol=1e-13, fatol=1e-16))
s, u = r.x
ta, tb = g(C[2], s, 1)[0], g(C[3], u, 1)[0]
cosang = float(ta @ tb / np.linalg.norm(ta) / np.linalg.norm(tb))
fac = 8.913763084410496  # normalisation of check.py (flux factor)
Ia, Ib = I[2] * 1e5 * fac, I[3] * 1e5 * fac
print('closest approach coil3-coil4: %.7f m; cos(angle between I*tangent) = %+.4f; currents %.3f MA and %.3f MA; '
      'straight-filament force per length at that distance %.2f MN/m (%s)' % (r.fun, cosang, Ia / 1e6, Ib / 1e6, 2e-7 * Ia * Ib / r.fun / 1e6,
                                                                          'repulsive' if cosang < 0 else 'attractive'))
# fraction of coil 4 within 0.12 m of coil 3
d4 = D.min(0); print('fraction of coil 4 within 0.12 m of coil 3: %.2f; within 0.2 m: %.2f' % (np.mean(d4 < 0.12), np.mean(d4 < 0.2)))

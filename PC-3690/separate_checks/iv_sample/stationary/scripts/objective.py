"""Reviewer implementation of E3-hat and Wilson on deformations of D5 / D5* (float64 + mpmath
constants), with the analytic derivative along the flow  Xdot = X^2 - I - C X.

Formulas: split sums (A),(B) of solution.md at lambda = 1 (as in review_code/anchors.py):
  F(M,1)  = -5/6 + sum_{v/+-} [J_1(pi M[v]) + J_{3/2}(pi M^{-1}[v])]
  xi5 xi4 E3(H) = xi2(-1/5 - c) - xi2' + F(H,1) - F(G,1)/4
                  + sum_{L in G} (2/A) J_4(2 pi A) + sum_{L in H} (2/A) J_{-1}(2 pi A),  G = H^{-1}
  xi5 E1(H) = -1/5 - c + sum_{v in H/+-} J_{5/2}(pi q) + sum_{w in G/+-} J_0(pi q)
  Wilson(H) = zeta5 (E1(H) + pi/15 E3(H)).
Plane sums run over ALL rank-two sublattices (enumerated once at the reference, deduplicated
by row Hermite normal form of integer coordinates, then re-measured in the deformed metric).
"""
import math
from pathlib import Path

import mpmath as mp
import numpy as np

mp.mp.dps = 30
CACHE = Path(__file__).resolve().parent.parent / 'out' / 'lattice_cache.npz'

xi = lambda z: mp.pi ** (-mp.mpf(z) / 2) * mp.gamma(mp.mpf(z) / 2) * mp.zeta(z)
XI2, XI4, XI5 = float(xi(2)), float(xi(4)), float(xi(5))
XI2P = float(mp.diff(xi, 2))
CXI = float((mp.euler - mp.log(4 * mp.pi)) / 2)
ZETA5 = float(mp.zeta(5))
PI = math.pi
ACUT = 5.6
C4 = 4.0 ** 0.2            # normalisation: D5* ambient norms * 4^(1/5), D5 ambient norms * 4^(-1/5)

# ---------------- kernels J_u(x) = x^-u Gamma(u,x) and derivatives ----------------
NCF = 400


def E1(x):
    """Exponential integral by modified Lentz continued fraction (x >= 1)."""
    x = np.asarray(x, float)
    assert x.min() >= 1.0
    b = x + 1.0; c = np.full_like(x, 1e300); d = 1.0 / b; h = d.copy()
    for i in range(1, NCF if x.min() < 3.5 else 90):
        an = -float(i * i); b = b + 2.0
        d = 1.0 / (an * d + b); c = b + an / c
        de = c * d; h = h * de
    return h * np.exp(-x)


_erfc = np.vectorize(math.erfc)


def gamma_half(x, k):
    """Gamma(k + 1/2, x) for k = 0, 1, 2."""
    g = math.sqrt(PI) * _erfc(np.sqrt(x))
    a = 0.5
    for _ in range(k):
        g = a * g + x ** a * np.exp(-x); a += 1
    return g


def J(u, x):
    x = np.asarray(x, float)
    if u == 1:
        return np.exp(-x) / x
    if u == 0:
        return E1(x)
    if u == 4:
        return np.exp(-x) * (x ** 3 + 3 * x ** 2 + 6 * x + 6) / x ** 4
    if u == -1:
        return np.exp(-x) - x * E1(x)
    if u == 1.5:
        return gamma_half(x, 1) / x ** 1.5
    if u == 2.5:
        return gamma_half(x, 2) / x ** 2.5
    raise ValueError(u)


def dJ(u, x):
    """d/dx J_u(x) = -(u/x) J_u(x) - e^{-x}/x."""
    x = np.asarray(x, float)
    return -(u / x) * J(u, x) - np.exp(-x) / x


# ---------------- reference enumeration (integers) ----------------
def lattice(kind):
    """Integer generator rows (ambient coords; D5* doubled) and the ambient scale factor f."""
    if kind == 'D5':
        return np.array([[1, -1, 0, 0, 0], [0, 1, -1, 0, 0], [0, 0, 1, -1, 0], [0, 0, 0, 1, -1], [0, 0, 0, 1, 1]]), 1
    return np.array([[2, 0, 0, 0, 0], [0, 2, 0, 0, 0], [0, 0, 2, 0, 0], [0, 0, 0, 2, 0], [1, 1, 1, 1, 1]]), 2


def norm_scale(kind):
    """normalised norm = scale * |ambient|^2  (ambient = integer/f)."""
    return (1 / C4 if kind == 'D5' else C4)


def vectors(kind, qmax):
    B, f = lattice(kind)
    sc = norm_scale(kind) / f ** 2           # on integer representatives
    K = int(math.isqrt(int(qmax / sc))) + 1
    out = []
    r = np.arange(-K, K + 1)
    for a in r:
        for b in r:
            g = np.array(np.meshgrid(r, r, r, indexing='ij')).reshape(3, -1).T
            y = np.hstack([np.full((len(g), 1), a), np.full((len(g), 1), b), g])
            if kind == 'D5':
                ok = (y.sum(1) % 2 == 0)
            else:
                par = y % 2
                ok = (par == par[:, :1]).all(1)
            n = (y * y).sum(1) * sc
            ok &= (n > 0) & (n <= qmax)
            out.append(y[ok])
    return np.vstack(out)


def hnf2(a, b):
    a = list(map(int, a)); b = list(map(int, b)); rows = [a, b]; r = 0
    for col in range(5):
        if r == 2:
            break
        while True:
            nz = [i for i in range(r, 2) if rows[i][col] != 0]
            if len(nz) <= 1:
                break
            i0 = min(nz, key=lambda i: abs(rows[i][col]))
            rows[r], rows[i0] = rows[i0], rows[r]
            for i in range(r + 1, 2):
                q = rows[i][col] // rows[r][col]
                rows[i] = [x - q * y for x, y in zip(rows[i], rows[r])]
        nz = [i for i in range(r, 2) if rows[i][col] != 0]
        if nz:
            if nz[0] != r:
                rows[r], rows[nz[0]] = rows[nz[0]], rows[r]
            if rows[r][col] < 0:
                rows[r] = [-x for x in rows[r]]
            for i in range(r):
                q = rows[i][col] // rows[r][col]
                rows[i] = [x - q * y for x, y in zip(rows[i], rows[r])]
            r += 1
    return tuple(rows[0] + rows[1])


def planes(kind, Amax):
    B, f = lattice(kind)
    sc = norm_scale(kind) / f ** 2
    Binv = np.linalg.inv(B.astype(float))
    qmin = 1.3195 if kind == 'D5s' else 1.5157
    umax = 2 * Amax / math.sqrt(3)
    vmax = (4 / 3) * Amax ** 2 / qmin + 1e-9
    V = vectors(kind, vmax)
    nV = (V * V).sum(1)
    U = V[nV * sc <= umax + 1e-12]
    # one of +-u
    first = np.array([r[np.nonzero(r)[0][0]] > 0 for r in U])
    U = U[first]
    coordsV = np.rint(V @ Binv).astype(np.int64)
    assert (coordsV @ B == V).all()
    A2max = (Amax / sc) ** 2            # in integer units
    seen = {}
    for u in U:
        nu = int(u @ u)
        dots = V @ u
        sel = (nV >= nu) & (2 * np.abs(dots) <= nu) & (nu * nV - dots * dots <= A2max) & (nu * nV - dots * dots > 0)
        cu = np.rint(u @ Binv).astype(np.int64)
        for j in np.nonzero(sel)[0]:
            key = hnf2(cu, coordsV[j])
            if key not in seen:
                seen[key] = (u, V[j])
    P = np.array([np.vstack(v) for v in seen.values()])   # (n,2,5) integer reps
    return P


def build(qmax=24.0, Amax=7.0):
    if CACHE.exists():
        z = np.load(CACHE)
        if float(z['qmax']) == qmax and float(z['Amax']) == Amax:
            return {k: z[k] for k in z.files}
    d = dict(qmax=qmax, Amax=Amax)
    for kind in ('D5', 'D5s'):
        d['v_' + kind] = vectors(kind, qmax)
        d['p_' + kind] = planes(kind, Amax)
    np.savez(CACHE, **d)
    return d


# ---------------- objective on (kind, ambient metric M) ----------------
def pieces(data, kind, M, Md):
    """Lattice sums for H = (kind, M) and dual G = (other, M^-1); values and t-derivatives."""
    other = 'D5s' if kind == 'D5' else 'D5'
    Mi = np.linalg.inv(M); Mid = -Mi @ Md @ Mi
    out = {}
    for tag, kd, Q, Qd in (('H', kind, M, Md), ('G', other, Mi, Mid)):
        B, f = lattice(kd)
        sc = norm_scale(kd) / f ** 2
        v = data['v_' + kd].astype(float)
        q = sc * np.einsum('ni,ij,nj->n', v, Q, v)
        qd = sc * np.einsum('ni,ij,nj->n', v, Qd, v)
        P = data['p_' + kd].astype(float)
        G = np.einsum('nai,ij,nbj->nab', P, Q, P)
        Gd = np.einsum('nai,ij,nbj->nab', P, Qd, P)
        det = G[:, 0, 0] * G[:, 1, 1] - G[:, 0, 1] ** 2
        detd = Gd[:, 0, 0] * G[:, 1, 1] + G[:, 0, 0] * Gd[:, 1, 1] - 2 * G[:, 0, 1] * Gd[:, 0, 1]
        A = sc * np.sqrt(det); Ad = sc * detd / (2 * np.sqrt(det))
        keep = A <= ACUT        # e^{-2 pi ACUT} negligible
        out[tag] = (q, qd, A[keep], Ad[keep])
    return out


def vsum(u, q, qd):
    """sum over v/+- of J_u(pi q) and its t-derivative (arrays hold both signs)."""
    x = PI * q
    return 0.5 * J(u, x).sum(), 0.5 * (dJ(u, x) * PI * qd).sum()


def psum(u, A, Ad):
    x = 2 * PI * A
    val = (2 / A) * J(u, x)
    der = (-2 / A ** 2) * J(u, x) * Ad + (2 / A) * dJ(u, x) * 2 * PI * Ad
    return val.sum(), der.sum()


def objectives(data, kind, M, Md):
    p = pieces(data, kind, M, Md)
    qH, qdH, AH, AdH = p['H']; qG, qdG, AG, AdG = p['G']
    FH = np.add(vsum(1, qH, qdH), vsum(1.5, qG, qdG)); FH[0] += -5 / 6
    FG = np.add(vsum(1, qG, qdG), vsum(1.5, qH, qdH)); FG[0] += -5 / 6
    e3 = np.array([XI2 * (-0.2 - CXI) - XI2P, 0.0]) + FH - FG / 4 + np.add(psum(4, AG, AdG), psum(-1, AH, AdH))
    e3 = e3 / (XI5 * XI4)
    e1 = np.array([-0.2 - CXI, 0.0]) + np.add(vsum(2.5, qH, qdH), vsum(0, qG, qdG))
    e1 = e1 / XI5
    W = ZETA5 * (e1 + PI / 15 * e3)
    return dict(E3=e3, E1=e1, Wilson=W, minq=(float(qH.min()), float(qG.min())), minA=(float(AH.min()), float(AG.min())))


def flow(X):
    C = np.trace(X - np.linalg.inv(X)) / 5
    return X @ X - np.eye(5) - C * X


def at(data, obj, rev, X):
    """Objective and its derivative along the flow, for orientation rev (rev=0: H=(D5*,X);
    rev=1: H=(D5,X^-1))."""
    Xd = flow(X)
    if rev == 0:
        r = objectives(data, 'D5s', X, Xd)
    else:
        Xi = np.linalg.inv(X)
        r = objectives(data, 'D5', Xi, -Xi @ Xd @ Xi)
    return r[obj], r

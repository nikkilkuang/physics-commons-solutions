"""Kerr metric in the horizon-penetrating harmonic chart X^a=(T,X,Y,Z) (Cook & Scheel 1997), as jets.

T   = v - r - 2M ln(r-r_-)            (v,phit: ingoing Kerr coordinates)
X+iY= (r-M+ia) e^{i phit} sin(theta),   Z=(r-M) cos(theta)
The metric is the pull-back of the Kerr-Schild form eta + 2H l l.
"""

import numpy as np
from jets import JetSpace, Jet


def harmonic_metric(S, X0, M, a, vars_=(0, 1, 2, 3), logf=np.log, sqrtf=np.sqrt, newton=6):
    """S: JetSpace; X0: 4 base-point arrays (T,X,Y,Z); vars_[k]: jet variable index of X^k (None: constant).
    returns dict with jets: g[4][4] (covariant components in the chart X), r, and Kerr-Schild coordinates x[4]"""
    co = [S.var(vars_[k], X0[k]) if vars_[k] is not None else S.const(X0[k], X0[k]) for k in range(4)]
    T, X, Y, Z = co
    rm = M - sqrtf(M * M - a * a)
    b = X * X + Y * Y + Z * Z - a * a
    # R^2 = (b+sqrt(b^2+4a^2Z^2))/2, solved by Newton iteration on jets
    b0 = b.v
    R0 = sqrtf((b0 + sqrtf(b0 * b0 + 4 * a * a * Z.v * Z.v)) / 2)
    R = S.const(0, R0) + R0
    for _ in range(newton):
        F = R * R * R * R - b * R * R - Z * Z * (a * a)
        dF = R * R * R * 4 - b * R * 2
        R = R - F / dF
    r = R + M
    den = (R * R + a * a).inv()
    # x+iy = (X+iY)(r+ia)/(R+ia) ;  (r+ia)(R-ia) = rR+a^2 + ia(R-r) = rR+a^2 - i a M
    p, q = (r * R + a * a) * den, den * (-a * M)
    x = X * p - Y * q
    y = X * q + Y * p
    z = Z * r / R
    t = T + (r - rm).log(logf) * (2 * M)
    H = (r * r * r * M) / (r * r * r * r + z * z * (a * a))
    d2 = (r * r + a * a).inv()
    l = [S.const(1, R0), (r * x + y * a) * d2, (r * y - x * a) * d2, z / r]
    xs = [t, x, y, z]
    dx = [[xs[m].diff(vars_[k]) if vars_[k] is not None else S.const(0, R0) for k in range(4)] for m in range(4)]
    if vars_[0] is None:  # stationary: dt_KS/dT = 1 exactly
        dx[0][0] = S.const(1, R0)
    L = [sum((l[m] * dx[m][k] for m in range(4)), S.const(0, R0)) for k in range(4)]
    eta = [-1, 1, 1, 1]
    g = [[None] * 4 for _ in range(4)]
    for i in range(4):
        for j in range(i, 4):
            g[i][j] = g[j][i] = sum((dx[m][i] * dx[m][j] * eta[m] for m in range(4)), S.const(0, R0)) + L[i] * L[j] * H * 2
    return dict(g=g, r=r, R=R, X=co, x=xs)


def inverse4(S, g):
    """inverse of a symmetric 4x4 matrix of jets by Gauss-Jordan elimination with a fixed pivot order (Z,Y,X,T)"""
    n = 4
    zero = g[0][0] * 0
    A = [[g[i][j] for j in range(n)] + [zero + (1 if i == j else 0) for j in range(n)] for i in range(n)]
    for p in (3, 2, 1, 0):
        piv = A[p][p].inv()
        A[p] = [e * piv for e in A[p]]
        for i in range(n):
            if i != p:
                f = A[i][p]
                A[i] = [e - f * w for e, w in zip(A[i], A[p])]
    return [[A[i][n + j] for j in range(n)] for i in range(n)]


def christoffel(S, g, gi, vars_=(0, 1, 2, 3)):
    zero = g[0][0] * 0
    dg = [[[g[i][j].diff(vars_[k]) if vars_[k] is not None else zero for k in range(4)] for j in range(4)] for i in range(4)]
    Gl = [
        [
            [
                (
                    (dg[c][a][b] + dg[c][b][a] - dg[a][b][c]) * 0.5
                    if not zero.c.dtype == object
                    else (dg[c][a][b] + dg[c][b][a] - dg[a][b][c]) / 2
                )
                for b in range(4)
            ]
            for a in range(4)
        ]
        for c in range(4)
    ]
    return [[[sum((gi[c][d] * Gl[d][a][b] for d in range(4)), zero) for b in range(4)] for a in range(4)] for c in range(4)]

"""Theorem 1 for a Lagrangian with derivatives of the curvature (Section 11.2): L = c (nabla R)^2, D=4, spherical symmetry, exact computer algebra (sympy).
Metric -2 e^a du dv + r^2 dOmega; background a(uv), r(uv) with Killing horizon u=0, xi/kappa = v d_v - u d_u; arbitrary polynomial perturbation.
theta^m = P(D_b h^bm - D^m h) - h^mb D_b P + h D^m P + 2c D^m R dR,  P = -2c Box R (direct variation of L);  Q as for f(R) with f'/(16 pi) -> P.
F = 2 pi int(Q - xi.B) = 4 pi int (1 - khat)(P dA).  Checks dF/de = 2 pi int(dQ - xi.theta) at fixed xi for moving surface and frame."""

import sympy as sp

u, v, e = sp.symbols("u v e")
R_ = sp.Rational
c = 1
X = (u, v)
a0 = R_(2, 5) * u * v - R_(1, 3) * (u * v) ** 2 + R_(1, 7) * (u * v) ** 3
r0 = 1 - R_(1, 4) * u * v + R_(1, 5) * (u * v) ** 2 + R_(1, 9) * (u * v) ** 3
h1 = (
    R_(1, 3)
    + u / 2
    - v / 5
    + u * v / 3
    + R_(2, 7) * v**2
    - u * v**2 / 6
    + v**3 / 11
    + u**2 * v / 4
    + u**2 * v**2 / 9
    + u**2 / 3
    + v**4 / 13
    + u**3 * v**2 / 5
    + u**2 * v**3 / 8
)
h2 = (
    R_(1, 5)
    - u / 3
    + R_(2, 7) * v
    + u * v / 4
    - v**2 / 9
    + u * v**2 / 5
    + v**3 / 7
    + u**2 * v / 3
    + u**2 * v**2 / 6
    + u**2 / 4
    - v**4 / 15
    + u**3 * v / 7
    + u**2 * v**3 / 9
    + u**3 * v**3 / 10
)


def scal(a, r):  # Ricci scalar and box for the warped metric
    guv = -sp.exp(-a)
    box = lambda f: 2 * guv * (sp.diff(f, u, v) + (sp.diff(r, u) * sp.diff(f, v) + sp.diff(r, v) * sp.diff(f, u)) / r)
    R2 = 2 * sp.exp(-a) * sp.diff(a, u, v)  # curvature of -2 e^a du dv
    boxr = 2 * guv * sp.diff(r, u, v)
    return R2 - 4 * boxr / r + 2 / r**2 * (1 - 2 * guv * sp.diff(r, u) * sp.diff(r, v)), box


def ser(f):
    return f.subs(e, 0), sp.diff(f, e).subs(e, 0)


v0 = R_(6, 5)
pt = {u: 0, v: v0}


def P_of(a, r):
    S, box = scal(a, r)
    return -2 * c * box(S), S


a, r = a0 + e * h1, r0 + e * h2
P, S = P_of(a, r)
# direct check of the curvature formula against the full 4D Ricci scalar at one point
th = sp.symbols("th")
co = (u, v, th, sp.symbols("ph"))
g4 = sp.zeros(4)
g4[0, 1] = g4[1, 0] = -sp.exp(a0)
g4[2, 2] = r0**2
g4[3, 3] = r0**2 * sp.sin(th) ** 2
gi = g4.inv()
Gam = [
    [
        [
            sum(gi[i, l] * (sp.diff(g4[l, j], co[k]) + sp.diff(g4[l, k], co[j]) - sp.diff(g4[j, k], co[l])) for l in range(4)) / 2
            for k in range(4)
        ]
        for j in range(4)
    ]
    for i in range(4)
]
Ric = lambda j, k: sum(
    sp.diff(Gam[i][j][k], co[i])
    - sp.diff(Gam[i][j][i], co[k])
    + sum(Gam[i][i][l] * Gam[l][j][k] - Gam[i][k][l] * Gam[l][j][i] for l in range(4))
    for i in range(4)
)
q = {u: R_(1, 3), v: R_(4, 5), th: 1}
R4 = sum(gi[j, k] * Ric(j, k) for j in range(4) for k in range(4) if gi[j, k] != 0)
print("4D Ricci scalar check:", sp.N((R4 - scal(a0, r0)[0]).subs(q), 20, chop=True))
# F on a round surface at (v0+e s, e t) with khat = (v0 + e w) d_v ; per unit solid angle: 4 pi * ( r^2 P - khat^v d_v(r^2 P) )
s, t, w = R_(3, 7), R_(-2, 5), R_(5, 8)
r2P = r**2 * P
f0 = r2P
f1 = sp.diff(r2P, v)


def at(f, order):  # d/de along the moving point
    d = sp.diff(f, e) + s * sp.diff(f, v) + t * sp.diff(f, u)
    return (d if order else f).subs(e, 0).subs(pt)


F0 = 4 * sp.pi * (at(f0, 0) - v0 * at(f1, 0))
dF = 4 * sp.pi * (at(f0, 1) - v0 * at(f1, 1) - w * at(f1, 0))
# HWZ: Q[xi] with xi fixed.  2 pi Q = 2 pi r^2 n_cd(-E^{cdef}D_e xi_f - 2 D_f E^{cdef} xi_e), E = P/2 (gg-gg), n = k^l, k=d_v, l=e^{-a} d_u
xiv, xiu = v, -u
gm = -sp.exp(a)
xl_u, xl_v = gm * xiv, gm * xiu  # lower components
Duv = (sp.diff(xl_v, u) - sp.diff(xl_u, v)) / 2  # D_[u xi_v]
n_up_vu = sp.exp(-a)  # n^{ab} = k^a l^b - l^a k^b : n^{vu}
# n_cd E^{cdef}T_ef = P n^{ef}T_[ef] ;  -2 n_cd xi_e D_f E^{cdef} = -2 n^{ef} xi_e D_f P   (n^{ef} antisymmetrised over both slots)
Q = r**2 * (-P * 2 * n_up_vu * (-Duv) - 2 * n_up_vu * (xl_v * sp.diff(P, u) - xl_u * sp.diff(P, v)))
Q0, dQ = (z.subs(pt) for z in ser(Q))
# theta: h_uv = d/de(-e^a) , h_AB = 2 r h2 (unit sphere metric)
P0, S0 = P_of(a0, r0)
dS = sp.diff(S, e).subs(e, 0)
guv = -sp.exp(-a0)
huv = -sp.exp(a0) * h1
tr = 2 * h1 + 4 * h2 / r0
# D_b h^b_v for a warped metric: h^b_v = diag(h1,h1) in (u,v), h^A_B = (2 h2/r) delta
divh_v = sp.diff(h1, v) + 2 * sp.diff(r0, v) / r0 * (h1 - 2 * h2 / r0)
th_v = P0 * (divh_v - sp.diff(tr, v)) - h1 * sp.diff(P0, v) + tr * sp.diff(P0, v) + 2 * c * sp.diff(S0, v) * dS
# (xi.theta) pulled back to the sphere = -(xi_m Theta^m) r^2 = -(xi^v Theta_v) r^2 on u=0 ; so -xi.theta = + v Theta_v r^2
hwz = 2 * sp.pi * (dQ + (v * th_v * r0**2).subs(pt))
print("F0 = %s,  2 pi Q0 = %s" % (sp.N(F0, 18), sp.N(2 * sp.pi * Q0, 18)))
print("dF/de = %s\nHWZ   = %s\ndifference = %s" % (sp.N(dF, 20), sp.N(hwz, 20), sp.N(dF - hwz, 20, chop=True)))
print(
    "control: without xi.theta, difference = %s ; other generator khat=(v0+1/3) d_v at e=0: difference = %s"
    % (sp.N(dF - 2 * sp.pi * dQ, 8), sp.N(dF - 4 * sp.pi / 3 * at(f1, 1) - hwz, 8))
)

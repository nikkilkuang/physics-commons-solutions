"""(I3): moments (A.4) for two exact, non-symmetric ends.
End i = exact boosted Schwarzschild (m_i, v_i)  +  slowly decaying pure-gauge tails of rate q = 0.6
        (h = L_X delta with X ~ |x|^{1-q}, K = Hess phi with phi ~ |x|^{1-q}); so mu_i, J_i are in L^1 but not zero.
Checks Lambda*int F_0 -> 16 pi dE + eta_0 c, Lambda*int F_1 -> 8 pi dP, first/rotational moments = o(1/Lambda),
|c| <= 8 pi, sign of c, cushion inequality |dw|+|ddw| <= C psi, and rho_0 >= 2|j_0|."""
import numpy as np, sympy as sp
np.seterr(all='ignore')
q = 0.6
x = sp.symbols('x1:4', real=True); t = sp.symbols('t', real=True)

def boosted(m, v, x0):
    v = sp.Matrix(v); v2 = (v.T * v)[0]; ga = 1 / sp.sqrt(1 - v2)
    Lv = sp.eye(3) + (ga - 1) / v2 * v * v.T
    X = Lv * (sp.Matrix(x) - sp.Matrix(x0)) + ga * v * t; R = sp.sqrt((X.T * X)[0])
    ps = 1 + m / (2 * R); N = (2 - ps) / ps
    g = sp.Matrix(3, 3, lambda i, j: -N ** 2 * ga ** 2 * v[i] * v[j] + ps ** 4 * (Lv * Lv)[i, j])
    be = sp.Matrix(3, 1, lambda i, _: -N ** 2 * ga ** 2 * v[i] + ps ** 4 * ga * (Lv * v)[i])
    g00 = -N ** 2 * ga ** 2 + ps ** 4 * ga ** 2 * v2
    return g, be, g00, float(ga)

def end(m, v, A, b, x0, B, Cq):
    g, be, g00, ga = boosted(m, v, x0)
    r = sp.sqrt(sum(c ** 2 for c in x))
    Xf = [r ** (-q) * sum(A[i][j] * x[j] for j in range(3)) + r ** (-1 - q) * sum(B[i][j] * x[i] * x[j] + B[j][i] * x[j] ** 2 for j in range(3)) for i in range(3)]
    hg = sp.Matrix(3, 3, lambda i, j: sp.diff(Xf[i], x[j]) + sp.diff(Xf[j], x[i]))
    ph = r ** (-q) * sum(b[i] * x[i] for i in range(3)) + r ** (-1 - q) * sum(Cq[i][j] * x[i] * x[j] for i in range(3) for j in range(3))
    Kg = sp.Matrix(3, 3, lambda i, j: sp.diff(ph, x[i], x[j]))
    parts = dict(g=g.subs(t, 0) + hg, be=be.subs(t, 0), g00=g00.subs(t, 0), gt=sp.diff(g, t).subs(t, 0), g_only=g.subs(t, 0), Kg=Kg)
    flat = lambda M: [M[i, j] for i in range(3) for j in range(3)]
    f_g = sp.lambdify(x, flat(parts['g']), 'numpy', cse=True)
    f_dg = sp.lambdify(x, [sp.diff(e, c) for c in x for e in flat(parts['g'])], 'numpy', cse=True)
    f_g0 = sp.lambdify(x, flat(parts['g_only']), 'numpy', cse=True)
    f_dg0 = sp.lambdify(x, [sp.diff(e, c) for c in x for e in flat(parts['g_only'])], 'numpy', cse=True)
    f_gt = sp.lambdify(x, flat(parts['gt']), 'numpy', cse=True)
    f_b = sp.lambdify(x, list(parts['be']), 'numpy', cse=True)
    f_db = sp.lambdify(x, [sp.diff(e, c) for c in x for e in parts['be']], 'numpy', cse=True)
    f_00 = sp.lambdify(x, parts['g00'], 'numpy', cse=True)
    f_Kg = sp.lambdify(x, flat(Kg), 'numpy', cse=True)
    def ev(P):                       # P (n,3) -> g (n,3,3), dg (n,3,3,3), K (n,3,3)
        n = len(P); a = P.T
        S = lambda L, sh: np.stack([np.broadcast_to(np.asarray(e, float), (n,)) for e in L], -1).reshape((n,) + sh)
        gg = S(f_g(*a), (3, 3)); dg = S(f_dg(*a), (3, 3, 3))
        g0 = S(f_g0(*a), (3, 3)); d0 = S(f_dg0(*a), (3, 3, 3)); gt = S(f_gt(*a), (3, 3)); bb = S(f_b(*a), (3,)); db = S(f_db(*a), (3, 3)); g0_ = np.broadcast_to(f_00(*a), (n,))
        gi = np.linalg.inv(g0); bu = np.einsum('nij,nj->ni', gi, bb); al = np.sqrt(np.einsum('ni,ni->n', bu, bb) - g0_)
        low = 0.5 * (np.einsum('nadb->ndab', d0) + np.einsum('nbda->ndab', d0) - d0)
        Db = db - np.einsum('ndab,nd->nab', low, bu)
        K = (gt - Db - np.swapaxes(Db, 1, 2)) / (2 * al)[:, None, None]       # K = g(D n, .), n future
        return gg, dg, K + S(f_Kg(*a), (3, 3))
    P4 = m * ga * np.array([1.0, *map(float, v)])
    return ev, P4

A1 = [[.3, -.2, .1], [.4, .1, -.3], [.2, .5, -.1]]; A2 = [[-.1, .2, .3], [.1, -.4, .2], [-.3, .1, .25]]
v1 = [sp.Rational(3, 10), sp.Rational(1, 10), -sp.Rational(1, 5)]
end1, P1 = end(1.0, v1, A1, [.3, -.1, .2], [1.0, 2.0, -1.5], A2, A1)
# second end: momentum P1 + dP, energy E1 + dE with dE > |dP|
dP = np.array([0.12, -0.2, 0.09]); dE = np.linalg.norm(dP) + 0.15
P2 = P1 + np.array([dE, *dP]); m2 = np.sqrt(P2[0] ** 2 - P2[1:] @ P2[1:]); v2 = [sp.Float(c, 30) for c in P2[1:] / P2[0]]
end2, P2b = end(m2, v2, A2, [-.2, .25, .1], [-2.0, .5, 1.0], A1, A2)
assert np.allclose(P2, P2b)
eta0 = dE - np.linalg.norm(dP)

step = lambda z: np.where(z <= 0, 0, np.where(z >= 1, 1, np.exp(-1 / np.clip(z, 1e-9, 1)) / (np.exp(-1 / np.clip(z, 1e-9, 1)) + np.exp(-1 / np.clip(1 - z, 1e-9, 1)))))
psi1 = lambda s: step((s - .45) / .07); psi3 = lambda s: step((.9 - s) / .1)
gx, gw = np.polynomial.legendre.leggauss(80)
def quad(f, a, b): y = a + (b - a) * (gx + 1) / 2; return np.sum(gw * f(y)) * (b - a) / 2
def cush(s):
    d1 = -(quad(lambda z: z * z * psi1(z), .45, min(s, .52)) + (max(s, .52) ** 3 - .52 ** 3) / 3) / s ** 2 if s > .45 else 0.
    d3 = (quad(lambda z: z * z * psi3(z), max(s, .8), .9) + max(0, .8 ** 3 - s ** 3) / 3) / s ** 2 if s < .9 else 0.
    return d1, d3
# w1, w3 at the nodes of the annulus via integration of w'
def wval(s):
    w1 = quad(lambda z: np.array([cush(a)[0] for a in z]), .45, s); w3 = -quad(lambda z: np.array([cush(a)[1] for a in z]), s, .9)
    return w1, w3
c = -8 * 4 * np.pi * .49 * (cush(.7)[1] - cush(.7)[0])
print(f"cushions: (w3'-w1')(0.7) = {cush(.7)[1]-cush(.7)[0]:.4f} <= 1/2,  c = {c:.4f} (negative), |c|/(8 pi) = {abs(c)/8/np.pi:.4f}")

# quadrature on {0.59<s<0.66}
ns = 48; a, b = .59, .66
sx, sw = np.polynomial.legendre.leggauss(ns); S = a + (b - a) * (sx + 1) / 2; SW = sw * (b - a) / 2
z = (S - a) / (b - a)
th = sp.symbols('z'); e = sp.exp(-1 / th) / (sp.exp(-1 / th) + sp.exp(-1 / (1 - th)))
ch0, ch1, ch2 = [sp.lambdify(th, sp.diff(e, th, k), 'numpy') for k in range(3)]
C0, C1, C2 = ch0(z), ch1(z) / (b - a), ch2(z) / (b - a) ** 2
ct, cw = np.polynomial.legendre.leggauss(16); ph = np.arange(32) * 2 * np.pi / 32
N3 = np.array([[np.sqrt(1 - u * u) * np.cos(f), np.sqrt(1 - u * u) * np.sin(f), u] for u in ct for f in ph]); W3 = np.repeat(cw, 32) * 2 * np.pi / 32
Wv = np.array([wval(s_) for s_ in S]); Wd = np.array([cush(s_) for s_ in S])
I3 = np.eye(3)
for Lam in (1e2, 1e3, 1e4, 1e5, 1e6, 1e8):
    m0 = 0; m1 = np.zeros(3); k0 = np.zeros(3); k1 = np.zeros(3)
    for i, s in enumerate(S):
        pts = Lam * s * N3; dh = 0; h = 0; K = 0
        for sgn, ev, wi, wdi in ((-1, end1, Wv[i, 0], Wd[i, 0]), (1, end2, Wv[i, 1], Wd[i, 1])):
            g, dg, k = ev(pts); u = 1 + eta0 / Lam * wi; du = eta0 / Lam * wdi * N3
            ht = u ** 4 * (g - I3) + (u ** 4 - 1) * I3
            dht = u ** 4 * Lam * dg + np.einsum('nc,nab->ncab', 4 * u ** 3 * du, g)
            h = h + sgn * ht; dh = dh + sgn * dht; K = K + sgn * u ** 2 * Lam * k
        dchi = C1[i] * N3; ddchi = C2[i] * np.einsum('na,nb->nab', N3, N3) + C1[i] / s * (I3 - np.einsum('na,nb->nab', N3, N3))
        trh = np.einsum('naa->n', h); dtr = np.einsum('ncaa->nc', dh)
        F0 = 2 * np.einsum('ni,njij->n', dchi, dh) + np.einsum('nij,nij->n', ddchi, h) - 2 * np.einsum('nk,nk->n', dchi, dtr) - np.einsum('nii->n', ddchi) * trh
        F1 = np.einsum('nj,nij->ni', dchi, K) - dchi * np.einsum('naa->n', K)[:, None]
        w = SW[i] * s * s * W3; y = s * N3
        m0 += w @ F0; m1 += w @ (y * F0[:, None]); k0 += w @ F1; k1 += w @ np.cross(y, F1)
    pred = 16 * np.pi * dE + eta0 * c
    # correction densities: a0, a, b, c' for a radial phi_0 supported in (.59,.66); <s^2> between .59^2 and .66^2 -> worst case
    s2 = .59 ** 2; a_ = 3 * m1 / s2; c_ = 1.5 * k1 / s2; ymax = .66
    lower = m0 - np.linalg.norm(a_) * ymax - 2 * (np.linalg.norm(k0) + np.linalg.norm(c_) * ymax)
    print(f"Lam={Lam:8.0e}: Lam*M0 = {Lam*m0:9.4f} (pred {pred:8.4f})  Lam*|M1| = {Lam*np.linalg.norm(m1):8.4f}  Lam*F1 - 8pi dP = {np.linalg.norm(Lam*k0-8*np.pi*dP):8.4f}  Lam*|rot| = {Lam*np.linalg.norm(k1):8.4f}   Lam*(rho0-2|j0|)/phi0 >= {Lam*lower:8.3f}  [8 pi eta0 = {8*np.pi*eta0:.3f}]")
print("(the tails are pure gauge, so the visible errors of the moments are O(1/Lambda) here; for general tails (A.4) only claims o(1).)")

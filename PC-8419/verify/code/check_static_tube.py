#!/usr/bin/env python3
"""Theorem 4 (ii): facts about the static slice X = {t = 0} through the bifurcation sphere that are used in section 9.

gamma_0 = d rho^2 + r(rho)^2 sigma,  r'' = f'(r)/2,  r(0) = r_+,  r'(0) = 0  (rho = 0: bifurcation sphere; rho < 0: second exterior), K_0 = 0.

(1) Computer algebra: R = -6; the sectional curvature of planes containing d/d rho is -(1+M/r^3); N = dr/d rho (the lapse, positive for rho > 0,
    negative for rho < 0) satisfies  Hess N - (Lap N) gamma - N Ric = 0  for all rho, also at rho = 0.
(2) Dimension of the space of KIDs on a small set.  For K_0 = 0 a KID is a pair (N, X): N as in (1), X a Killing field of gamma_0.  Both equations
    are prolonged to linear transport equations for (N, dN) (rank 4) and (X, dX) (rank 6); local solutions correspond to the vectors which are fixed by
    the holonomy of all small loops.  The common null space of (holonomy - 1) for six random triangles is read off from the singular values.
    Expected: 1 and 3, for base points on the bifurcation sphere and on both sides of it.  Control: M = 0 (hyperbolic space), expected 4 and 6.
(3) D = distance from p.  D*H >= 1 is needed on a thin tube about the radial segment from p through rho = 0 into the second exterior region
    (H = mean curvature of the level sets of D with respect to grad D).  Control: "thin" is essential; for M = 0.05, r(p) = 1 and the angle 0.1 the
    geodesic narrowly misses the bifurcation sphere, winds around it and has conjugate points.
(4) Size in H^s x H^(s-1) of functions that saturate (9.1): h = exp(-|x|^2) (eps/rho^)^kappa, k = h/rho^, rho^ = (eps^2+|x|^2)^(1/2).  Expected rate
    eps^(3/2-s) for 1 <= s < 3/2 if kappa > 1/2; control: kappa < 1/2 gives eps^kappa at s = 1.  The norms for real s are computed exactly up to a
    double integral: h is a superposition of Gaussians, whose scalar products in the homogeneous space of order s are elementary.
Prints PASS or FAIL."""
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp, trapezoid
from scipy.special import gammaln
ok = True
def report(name, cond, txt):
    global ok; ok &= bool(cond); print(('  ok   ' if cond else 'FAIL   ') + name + ': ' + txt)

# ------------------------------------------------------------------ (1)
rho, th, ph, M = sp.symbols('rho theta phi M', positive=True)
R = sp.Function('r')(rho)
f = lambda x: 1 - 2*M/x + x**2
x = [rho, th, ph]; g = sp.diag(1, R**2, R**2*sp.sin(th)**2); gi = g.inv()
Gam = [[[sum(gi[a, d]*(sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d])) for d in range(3))/2 for c in range(3)] for b in range(3)] for a in range(3)]
def riem(a, b, c, d):   # R^a_{bcd}
    return sp.diff(Gam[a][b][d], x[c]) - sp.diff(Gam[a][b][c], x[d]) + sum(Gam[a][c][e]*Gam[e][b][d] - Gam[a][d][e]*Gam[e][b][c] for e in range(3))
Ric = sp.Matrix(3, 3, lambda b, d: sum(riem(a, b, a, d) for a in range(3)))
s = sp.Symbol('s', positive=True); q = sp.Symbol('q', real=True)      # s = r, q = r' ; q^2 = f(s)
def red(e):
    e = e.subs(sp.Derivative(R, (rho, 3)), sp.diff(f(s), s, 2)*q/2).subs(sp.Derivative(R, (rho, 2)), sp.diff(f(s), s)/2).subs(sp.Derivative(R, rho), q).subs(R, s)
    return sp.simplify(sp.expand(sp.simplify(e)).subs(q**3, q*f(s)).subs(q**2, f(s)))
scal = red(sum(gi[a, a]*Ric[a, a] for a in range(3)))
K1 = red((g[0, 0]*riem(0, 1, 0, 1))/(g[0, 0]*g[1, 1]))
N = sp.diff(R, rho)
Hess = sp.Matrix(3, 3, lambda a, b: sp.diff(N, x[a], x[b]) - sum(Gam[c][a][b]*sp.diff(N, x[c]) for c in range(3)))
Lap = sum(gi[a, a]*Hess[a, a] for a in range(3))
E = (Hess - Lap*g - N*Ric).applyfunc(red)
report('(1) scalar curvature', scal == -6, str(scal))
report('(1) curvature of planes containing d_rho', sp.simplify(K1 + 1 + M/s**3) == 0, str(K1))
report('(1) N = dr/d rho is a KID for all rho', E == sp.zeros(3, 3), 'all components vanish')

# ------------------------------------------------------------------ (2) and (3): numerics
def rplus(m): return float(max(z.real for z in np.roots([1, 0, 1, -2*m]) if abs(z.imag) < 1e-9))
class Profile:
    """rho -> (r, r'); for M = 0: r = sinh(rho), hyperbolic space (used away from rho = 0)."""
    def __init__(s, m):
        s.m = m; s.rp = rplus(m) if m > 0 else 1.
        if m > 0: s.p = solve_ivp(lambda t, y: [y[1], m/y[0]**2 + y[0]], [0, 5], [s.rp, 0], rtol=1e-12, atol=1e-13, dense_output=True, method='DOP853').sol
    def __call__(s, t):
        if s.m == 0: return np.sinh(t), np.cosh(t)
        y = s.p(abs(t)); return y[0], np.sign(t)*y[1]
def geom(P, X):
    """metric, Gamma^a_bc and R_abcd (R_ijij = K g_ii g_jj) at X = (rho, u, v);  sigma = 4(du^2+dv^2)/(1+u^2+v^2)^2"""
    r, r1 = P(X[0]); r2 = P.m/r**2 + r
    w = 2/(1 + X[1]**2 + X[2]**2); a, b = -X[1]*w, -X[2]*w                  # a, b: derivatives of log w
    g = np.array([1, r*r*w*w, r*r*w*w]); G = np.zeros((3, 3, 3))
    for i in (1, 2): G[0, i, i] = -r*r1*w*w; G[i, 0, i] = G[i, i, 0] = r1/r
    G[1, 1, 1] = a; G[1, 2, 2] = -a; G[1, 1, 2] = G[1, 2, 1] = b
    G[2, 2, 2] = b; G[2, 1, 1] = -b; G[2, 1, 2] = G[2, 2, 1] = a
    k1, k2 = -r2/r, (1 - r1*r1)/r**2; Rm = np.zeros((3, 3, 3, 3))
    for i, j, k in ((0, 1, k1), (0, 2, k1), (1, 2, k2)):
        z = k*g[i]*g[j]; Rm[i, j, i, j] = Rm[j, i, j, i] = z; Rm[i, j, j, i] = Rm[j, i, i, j] = -z
    return g, G, Rm
pairs = [(0, 1), (0, 2), (1, 2)]
def transport(P, X, V):
    """matrices A of the transport equations dy/ds = A y in the direction V, for y = (N, N_b) and for y = (X_b, A_ab), A_ab = nabla_a X_b"""
    g, G, Rm = geom(P, X)
    S = np.einsum('a,acad->cd', 1/g, Rm) + 3*np.diag(g)                     # Hess N = N (Ric + 3 gamma): KID equation, its trace and R = -6
    GV = np.einsum('cab,a->bc', G, V)                                       # (nabla_V X)_b = dX_b/ds - GV[b,c] X_c
    A = np.zeros((4, 4)); A[0, 1:] = V; A[1:, 0] = S@V; A[1:, 1:] = GV
    B = np.zeros((6, 6)); B[:3, :3] = GV
    for n, (i, j) in enumerate(pairs):
        B[j, 3 + n] += V[i]; B[i, 3 + n] -= V[j]                              # V^a A_ab
        F = np.zeros((3, 3)); F[i, j], F[j, i] = 1, -1; dF = GV@F + F@GV.T
        for n2, (k, l) in enumerate(pairs): B[3 + n2, 3 + n] += dF[k, l]
        B[3 + n, :3] += np.einsum('dc,c->d', Rm[:, :, i, j], V)/g            # nabla_c A_ab = R_dcab X^d for a Killing field
    return A, B
def holonomy(P, corners, n=120):
    """transport around the closed polygon (classical Runge-Kutta method)"""
    Y = [np.eye(4), np.eye(6)]
    for a, b in zip(corners, corners[1:] + corners[:1]):
        V = b - a; h = 1/n; T = [transport(P, a + V*k/(2*n), V) for k in range(2*n + 1)]
        for k in range(n):
            for w in (0, 1):
                Z = Y[w]; M0, M1, M2 = T[2*k][w], T[2*k + 1][w], T[2*k + 2][w]
                k1 = M0@Z; k2 = M1@(Z + h/2*k1); k3 = M1@(Z + h/2*k2); k4 = M2@(Z + h*k3); Y[w] = Z + h/6*(k1 + 2*k2 + 2*k3 + k4)
    return Y[0] - np.eye(4), Y[1] - np.eye(6)
rng = np.random.default_rng(5); TOL = 1e-6
print(f'(2) dimension of the space of KIDs near a point, functions N + Killing fields X; in brackets the smallest singular value above and the largest below {TOL:g}')
for m, t0 in [(1.0, 0.0), (1.0, 0.7), (1.0, -0.4), (0.05, 0.0), (0.05, -0.05), (10.0, 0.0), (0.0, 0.9)]:
    P = Profile(m); base = np.array([t0, 0.3, -0.2]); box = np.array([0.4*min(1, P.rp), 0.3, 0.3])
    HN, HX = zip(*[holonomy(P, [base] + [base + box*rng.uniform(-1, 1, 3) for _ in range(2)]) for _ in range(6)])
    sN, sX = (np.linalg.svd(np.vstack(H), compute_uv=False) for H in (HN, HX))
    dN, dX = (int(np.sum(sv < TOL)) for sv in (sN, sX)); want = (4, 6) if m == 0 else (1, 3)
    txt = lambda sv, d: ('-' if d == len(sv) else f'{sv[len(sv)-d-1]:.0e}') + ' / ' + (f'{sv[len(sv)-d]:.0e}' if d else '-')
    report(f'M={m:g}, rho={t0:g}', (dN, dX) == want, f'{dN} + {dX}, expected {want[0]} + {want[1]}  ({txt(sN, dN)}; {txt(sX, dX)})')

print('(3) minimum of D*H on geodesics from p which start at an angle psi to the radial direction, sin(psi) = c r_+/r(p), and enter the second exterior')
for m, rp, cs in [(1.0, 2.0, 0), (1.0, 1.02, 0), (1.0, 40.0, 0), (0.05, 1.0, 0), (10.0, 3.5, 0), (0.05, 1.0, 1)]:
    P = Profile(m); lo, hi = 0., 5.
    for _ in range(60): mid = (lo + hi)/2; lo, hi = (mid, hi) if P(mid)[0] < rp else (lo, mid)
    r0 = lo; res = []; far = []
    for c in ((np.sin(0.1)*rp/P.rp,) if cs else (1e-4, 0.05, 0.2, 0.4)):
        J = c*P.rp                                                          # Clairaut's constant r^2 theta'
        def rhs(D, y):                                                       # rho, rho', theta, j, j' (j: Jacobi field in the plane of the geodesic)
            r, r1 = P(y[0]); return [y[1], J*J*r1/r**3, J/r**2, y[4], (m/r**3 + 1)*y[3]]
        end = lambda D, y: y[0] + 0.5; end.terminal = True
        so = solve_ivp(rhs, [0, r0 + 3], [r0, -np.sqrt(1 - (J/rp)**2), 0, 0, 1], events=end, rtol=1e-11, atol=1e-14, method='DOP853', max_step=0.01)
        D, y = so.t[2:], so.y[:, 2:]; rr = np.array([P(t) for t in y[0]]); r, r1 = rr[:, 0], rr[:, 1]
        H = y[4]/y[3] + r1/r*y[1] + J/r**2/np.tan(y[2])                       # H = d/dD log(j) + d/dD log(r sin theta): the second Jacobi field is a rotation
        res.append((D*H).min()); far.append(y[0][-1])
    if cs: report(f'control: M={m:g}, r(p)={rp:g}, angle 0.1', min(res) < 0 and max(y[2]) > np.pi, f'minimum {min(res):.3g} (negative: conjugate points); theta reaches {max(y[2]):.2f} > pi'); continue
    report(f'M={m:g}, r(p)={rp:g}', min(res) > 1 and res[0] > 2 - 1e-6 and max(far) < -0.499, 'c = 1e-4, 0.05, 0.2, 0.4:  ' + ', '.join(f'{v:.4f}' for v in res) + '   (needed: >= 1)')

print('(4) exponents of eps between eps = 1e-10 and 1e-12')
def norms(kap, qq, e, order):
    """norm of exp(-r^2) e^kap (e^2+r^2)^(-qq) in H^order (L2 part + homogeneous part of this order)"""
    tau = np.arange(-40/qq, np.log(60/e**2), 0.1) if qq < 1 else np.arange(-60., np.log(60/e**2), 0.1)
    t = np.exp(tau); a = 1 + t; lw = qq*tau - t*e*e - gammaln(qq) + np.log(0.1); tot = 0.
    A, B = a[:, None], a[None, :]
    for o in {0., order}:
        lG = gammaln(o + 1.5) + np.log(2*np.pi/8) - 1.5*np.log(A*B) - (o + 1.5)*np.log((A + B)/(4*A*B))
        tot += np.exp(lw[:, None] + lw[None, :] + lG).sum()
    return e**kap*np.sqrt(tot)
# test of the formula: the L2 norm and the H^1 norm of a function with known norms (kappa=2, e=1: exp(-r^2)/(1+r^2)) by direct quadrature
rr = np.linspace(0, 8, 400001); h = np.exp(-rr**2)/(1 + rr**2); dh = np.gradient(h, rr)
direct = np.sqrt(4*np.pi*trapezoid((h*h + dh*dh)*rr**2, rr)); report('test of the formula', abs(norms(2, 1., 1., 1.)/direct - 1) < 1e-6, f'{norms(2, 1., 1., 1.):.8f}, direct quadrature {direct:.8f}')
for kap in (0.95, 0.6, 0.3):
    out = []; good = True
    for o in (1., 1.1, 1.25, 1.4, 1.49):
        v = [norms(kap, kap/2, e, o) + norms(kap, (kap + 1)/2, e, o - 1) for e in (1e-10, 1e-12)]
        rate = np.log(v[0]/v[1])/np.log(100); want = min(1.5 - o, kap); good &= abs(rate - want) < 0.01; out.append(f's={o:g}: {rate:.3f} ({want:.2f})')
    report(f'kappa={kap:g}' + ('' if kap > .5 else ' (control)'), good, ', '.join(out))
print('PASS' if ok else 'FAIL')

#!/usr/bin/env python3
"""M1: the reduced near-horizon ODEs (E1)-(E6)+constraint of nh_reduction_check.py are tested against KNOWN solutions.

usage: m1_known_solutions.py PART      PART in  A B C0 C1 D+ D- E   (independent parts; run them in parallel)

 A   vacuum: they reproduce the ODE system of arXiv:1808.02727  (Gameq),(Qeq),(P),(omega1),(omega3)
 B   RN-AdS5 throat AdS2xS3, any lambda, Lambda<0 (k=0)
 C0  Colling-Liu arXiv:2606.26263 "Einstein-Maxwell family 1" (lambda=0, Lambda=0), charged rotating S^3, c1!=c2
 C1  Colling-Liu "minimal supergravity family 1" (|lambda|=1, Lambda=0), c1!=c2
 D+- extremal Chong-Cvetic-Lu-Pope black hole (hep-th/0506029), |lambda|=1, Lambda=-4g^2<0, a!=b, non-supersymmetric
 E   extreme BTZ x S^2 throat (arXiv:1308.6461), any lambda, Lambda<0: S^1xS^2 sections
All checks are exact (polynomial / rational-function arithmetic).
"""
import sys, time
import sympy as sp
R = sp.Rational
t00 = time.time()


def residuals(y, s, G, P, w, Q, a1p, a2p, Ph, kap, C2, L, lam):
    """Residuals of E1..E6 and of the constraint in the k-frame (k = kap d_1).
    y: parameter with dx = s dy, s constant.  a1p,a2p: dy-derivatives of a1,a2.  Ph = e + kap a1."""
    d = lambda f: sp.cancel(sp.diff(f, y) / s)
    A1, A2 = sp.cancel(a1p / s), sp.cancel(a2p / s)
    mu = 2 * lam / sp.sqrt(3)
    b2 = sp.cancel(A2 - w * A1)
    GA = Q * A1**2 / P + G * P * b2**2
    return [d(d(Q)) + 2 * C2 + 6 * L * G,
            d(Q * d(G) / G) + 2 * C2 + 2 * L * G - kap**2 * P / G - R(8, 3) * Ph**2 / G - R(4, 3) * GA,
            d(Q * d(P) / P) - G * P**2 * d(w)**2 + 2 * L * G + kap**2 * P / G + 4 * Q * A1**2 / P + R(4, 3) * Ph**2 / G - R(4, 3) * GA,
            d(G * P**2 * d(w)) + 4 * G * P * b2 * A1,
            d(G * P * b2) - 2 * mu * Ph * A1,
            d(Q * A1 / P - w * G * P * b2) + kap * Ph / G + 2 * mu * Ph * A2,
            4 * C2 * G**2 * P**2 + 6 * L * G**3 * P**2 - G**3 * P**4 * d(w)**2 - 4 * G**3 * P**3 * b2**2 + G**2 * P * d(P) * d(Q)
            - 4 * G**2 * P * Q * A1**2 - G**2 * Q * d(P)**2 + 2 * G * d(G) * P**2 * d(Q) - G * d(G) * P * d(P) * Q
            - kap**2 * G * P**3 - 4 * G * P**2 * Ph**2 - d(G)**2 * P**2 * Q]


def is_zero(z):
    z = sp.numer(sp.together(z))
    return sp.simplify(sp.expand(z)) == 0


def report(name, E):
    flags = [is_zero(z) for z in E]
    print(f'{name}:', 'ALL 7 RESIDUALS ZERO' if all(flags) else f'zero pattern {flags}', flush=True)
    return all(flags)


def kframe(G, f, k):
    """gamma_ij=f, k^i=k (constants).  phi^i = M^i_j psi^j with first column k (so kap=1), det M=1."""
    M = sp.Matrix([[k[0], 0], [k[1], 1 / k[0]]])
    fn = (M.T * f * M).applyfunc(lambda z: sp.factor(sp.simplify(z)))
    P = fn[0, 0]
    return M, P, sp.cancel(fn[0, 1] / P), sp.cancel(G * sp.factor(sp.simplify(f.det())))


def part_A():
    x_ = None
    L, K = sp.symbols('Lambda K')                          # K = C^2
    g = sp.symbols('g0:6'); q = sp.symbols('q0:2')         # jets of Gamma and Q;  Q'' = -2C^2 - 6 L Gamma  (Qeq) = E1
    g0 = g[0]

    def Dx(f):
        return sum(sp.diff(f, g[i]) * g[i + 1] for i in range(5)) + sp.diff(f, q[0]) * q[1] + sp.diff(f, q[1]) * (-2 * K - 6 * L * g0)
    # P = p/g0 with p polynomial:  (P) = E2 at kap=1, a_i=0
    p = sp.expand(sp.cancel(g0 * (g0 * Dx(q[0] * g[1] / g0) + 2 * g0 * (K + L * g0))))
    p1 = sp.expand(Dx(p)); p2 = sp.expand(Dx(p1))
    # W := p^2 g0^3 (P^2 w'^2) from (omega1) = E3
    X = q[1] * (p1 * p * g0**2 - g[1] * g0 * p**2) + q[0] * ((p2 * p - p1**2) * g0**2 - (g[2] * g0 - g[1]**2) * p**2)
    W = sp.expand(X + 2 * L * g0**3 * p**2 + p**3)
    h = sp.expand(p1 * g0 - g[1] * p)                      # P'/P = h/(p g0)
    # constraint * p^2/P^2
    con = sp.expand(p**2 * (4 * K * g0**2 + 6 * L * g0**3 + 2 * g0 * g[1] * q[1] - g[1]**2 * q[0]) - W + g0 * q[1] * h * p - q[0] * h**2
                    - g[1] * q[0] * h * p - p**3)
    gam = sp.expand(sp.cancel(g0**2 * Dx(q[0]**3 * g[3] / g0))) - sp.expand(10 * L * q[0]**2 * g[2] * g0**2)   # (Gameq)*g0^2
    gam = sp.expand(gam)
    c4 = sp.diff(gam, g[4]); r4 = sp.expand(gam - c4 * g[4]); assert not r4.has(g[4])
    A4 = sp.diff(con, g[4]); A0 = sp.expand(con - A4 * g[4]); assert not A0.has(g[4]) and not A4.has(g[4])
    t1 = sp.expand(A0 * c4 - A4 * r4)
    print('(A) constraint with (P),(omega1),(Qeq) inserted = multiple of (Gameq): remainder =', t1, '; multiplier ~', sp.factor(A4 / c4), flush=True)
    # (omega3): (G P^2 w')^2 = W/g0^3 is constant modulo (Gameq)
    Wa = sp.diff(W, g[4]); Wb = sp.expand(W - Wa * g[4]); assert not Wb.has(g[4]) and not Wa.has(g[4])
    N = sp.expand(sp.cancel((Wb * c4 - Wa * r4) / c4))     # W on (Gameq): polynomial in g0..g3,q0,q1
    dN = (sum(sp.diff(N, g[i]) * g[i + 1] for i in range(3)) + sp.diff(N, q[0]) * q[1] + sp.diff(N, q[1]) * (-2 * K - 6 * L * g0)) * g0 - 3 * g[1] * N
    t2 = sp.expand(sp.expand(dN) * c4 - sp.expand(sp.diff(N, g[3]) * g0) * r4)
    print('(A) (Gamma P^2 omega\')\' = 0, i.e. (omega3) = E4: remainder =', t2, flush=True)
    return t1 == 0 and t2 == 0


def part_B():
    u = sp.symbols('u'); a, E0, G0 = sp.symbols('a E G', positive=True); lam = sp.symbols('lambda', real=True)
    Lb = 2 / a**2 - R(2, 3) * E0**2; C2 = G0 * (R(4, 3) * E0**2 - Lb)
    # gamma = a^2(dth^2+sin^2 dp1^2+cos^2 dp2^2), u=sin^2 th, dx = a^3 sin cos dth = (a^3/2) du, Q = Gamma det gamma, Phi = E Gamma
    return report('(B) AdS2xS3 = RN-AdS5 throat (k=0), any lambda, Lambda=2/a^2-2E^2/3',
                  residuals(u, a**3 / 2, G0, a**2 * u, sp.Integer(0), G0 * a**4 * u * (1 - u), sp.Integer(0), sp.Integer(0), E0 * G0, 0, C2, Lb, lam))


def CL(name, y, G, f, om, Bi, chi, lam):
    """Colling-Liu form: g = G(2dv dr-4r^2dv^2)+G dy^2/(4y(1-y))+f(dphi+om r dv)^2, F = chi dv^dr + B_i dy^(dphi^i+om^i r dv)."""
    M, P, w, Q = kframe(G, f, om)
    s2 = sp.simplify(Q / (4 * y * (1 - y))); assert sp.diff(s2, y) == 0; s = sp.sqrt(s2)
    Bn = (M.T * sp.Matrix(Bi)).applyfunc(sp.simplify)
    Ph = -chi                                              # F_{rv} = Phi
    assert sp.simplify(sp.diff(Ph, y) - Bn[0]) == 0        # Phi' = kap a1'
    return report(name, residuals(y, s, G, P, w, Q, Bn[0], Bn[1], Ph, 1, sp.Integer(4), sp.Integer(0), lam))


def part_C0():
    y = sp.symbols('y'); c1, c2, q = R(3), R(2), R(1); S = sp.sqrt
    G = (c1 * y + c2 * (1 - y))**2; m = c1 * c2 - q**2
    f12 = -c1 * c2 * m * y * (1 - y) / G
    f = sp.Matrix([[c1**2 * (q**2 * (1 - y) + c1**2 * y) * (1 - y) / G, f12], [f12, c2**2 * (c2**2 * (1 - y) + q**2 * y) * y / G]])
    om = [2 * c2 * S(m) / (c1 * q), 2 * c1 * S(m) / (c2 * q)]
    return CL('(C0) Colling-Liu EM family 1, lambda=0, Lambda=0, c1=3,c2=2,q=1', y, G, f, om,
              [-c1**2 * S(3 * m) / (2 * G), c2**2 * S(3 * m) / (2 * G)], -S(3) * q, 0)


def part_C1():
    y = sp.symbols('y'); c1, c2, q = R(3), R(2), R(1); S = sp.sqrt
    G = (c1 * y + c2 * (1 - y))**2; m = 3 * c1 * c2 - q**2
    f12 = c1 * c2 * m * y * (1 - y) / (3 * G)
    f = sp.Matrix([[c1**2 * (3 * c1**2 * y + q**2 * (1 - y)) * (1 - y) / (3 * G), f12], [f12, c2**2 * (3 * c2**2 * (1 - y) + q**2 * y) * y / (3 * G)]])
    om = [2 * c2 * S(m) / (c1 * q), -2 * c1 * S(m) / (c2 * q)]
    ok = [CL(f'(C1) Colling-Liu sugra family 1, lambda={sg:+d}, Lambda=0, c1=3,c2=2,q=1', y, G, f, om,
             [S(m) * c1**2 / (2 * G), S(m) * c2**2 / (2 * G)], -q, sg) for sg in (1, -1)]
    return any(ok)


def part_D(branch):
    c, U = sp.symbols('c U')                               # c = cos^2(theta), U = r^2
    g, a, b = R(1), R(1, 3), R(1, 2); U0 = (3 - a**2 - b**2) / 2     # chosen so that sqrt(1+g^2(2U0+a^2+b^2)) = 2
    q = -a * b + branch * U0 * 2
    X = (U + a**2) * (U + b**2) * (1 + g**2 * U); m2 = sp.diff(X, U).subs(U, U0)      # 2m
    N_ = sp.expand(X + q**2 + 2 * a * b * q - m2 * U)      # U*Delta_r
    assert N_.subs(U, U0) == 0 and sp.diff(N_, U).subs(U, U0) == 0
    st, ct = 1 - c, c
    Xa, Xb = 1 - a**2 * g**2, 1 - b**2 * g**2
    Dth = 1 - a**2 * g**2 * ct - b**2 * g**2 * st; rho2 = U + a**2 * ct + b**2 * st
    fC = m2 * rho2 - q**2 + 2 * a * b * q * g**2 * rho2
    dt = sp.Matrix([1, 0, 0]); nu = sp.Matrix([0, b * st, a * ct]); om = sp.Matrix([0, a * st / Xa, b * ct / Xb])
    sym = lambda p, r: (p * r.T + r * p.T) / 2
    one = Dth / (Xa * Xb) * dt - om
    g3 = -Dth / (Xa * Xb * rho2) * sym((1 + g**2 * U) * rho2 * dt + 2 * q * nu, dt) + 2 * q / rho2 * sym(nu, om) + fC / rho2**2 * one * one.T
    g3 = (g3 + sp.diag(0, (U + a**2) * st / Xa, (U + b**2) * ct / Xb)).applyfunc(sp.cancel)
    A3 = (q / rho2 * one).applyfunc(sp.cancel)             # A_here = sqrt(3)/2 * A3  (F_CCLP = 2 F_here)
    pref = sp.sqrt(3) / 2
    gij = g3[1:, 1:]
    N = gij.LUsolve(g3[1:, 0]).applyfunc(sp.cancel)
    N2 = sp.cancel(-(g3[0, 0] - (N.T * gij * N)[0, 0]))
    at = lambda z: sp.cancel(sp.cancel(z).subs(U, U0))
    Om = [-at(n) for n in N]; assert all(sp.diff(o, c) == 0 for o in Om)
    k = [at(sp.diff(n, U)) for n in N]; assert all(sp.diff(z, c) == 0 for z in k)
    n2 = at(sp.cancel(N2 / (U - U0)**2)); gUU = at(sp.cancel(rho2 / (4 * sp.cancel(N_ / (U - U0)**2))))
    C4 = sp.cancel(n2 / gUU); assert sp.diff(C4, c) == 0; C2 = sp.sqrt(C4); G = sp.cancel(gUU) * C2
    fh = gij.applyfunc(at); ai = [at(A3[1]), at(A3[2])]
    e = at(sp.diff(A3[0], U)) + sum(Om[i] * at(sp.diff(A3[1 + i], U)) for i in range(2)) - sum(ai[i] * k[i] for i in range(2))
    e = sp.cancel(e); assert sp.diff(e, c) == 0
    M, P, w, Q = kframe(G, fh, k)
    an = [sp.cancel(z) for z in M.T * sp.Matrix(ai)]
    s2 = sp.cancel(at(rho2 / Dth) * fh.det() / (4 * c * (1 - c))); assert sp.diff(s2, c) == 0; s = sp.sqrt(s2)
    ok = [report(f'(D) extremal CCLP throat g=1 a=1/3 b=1/2 q={q}, k=({k[0]},{k[1]}), lambda={lam:+d}',
                 residuals(c, s, G, P, w, Q, pref * sp.diff(an[0], c), pref * sp.diff(an[1], c), pref * (e + an[0]), 1, C2, -4 * g**2, lam)) for lam in (1, -1)]
    return any(ok)


def part_E():
    B, l, Gm = sp.symbols('B l Gamma', positive=True); z = sp.symbols('z'); lam = sp.symbols('lambda', real=True)
    aS2 = 1 / (R(4, 3) * B**2 - l); il2 = (R(2, 3) * B**2 + l) / 2                    # S^2 radius^2, 1/l3^2 (Lambda=-l)
    C2 = 4 * Gm * il2; P = C2 * Gm
    return report('(E) extreme BTZ x S^2 throat, any lambda, Lambda=-l<0',
                  residuals(z, aS2 * sp.sqrt(P), Gm, P, sp.Integer(0), Gm * P * aS2 * (1 - z**2), sp.Integer(0), B * aS2, sp.Integer(0), 1, C2, -l, lam))


if __name__ == '__main__':
    part = sys.argv[1]
    ok = {'A': part_A, 'B': part_B, 'C0': part_C0, 'C1': part_C1, 'D+': lambda: part_D(1), 'D-': lambda: part_D(-1), 'E': part_E}[part]()
    print('PART', part, 'PASS' if ok else 'FAIL', f'{time.time()-t00:.1f} s'); sys.exit(0 if ok else 1)

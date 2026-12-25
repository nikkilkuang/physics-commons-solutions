# Independent check (reviewer): covariant Gauntlett-Gutowski operator on a toric Kahler metric,
#   E_cov = Lap(1/2 Lap R + 2/3 Ric^2 - 1/3 R^2) + div(Ric(grad R)),
# computed from the 4D metric h = G^{ij} dX_i dX_j + G_ij dphi^i dphi^j by Christoffel symbols, with Taylor jets.
# Compares (i) E_cov[g_s] = 0 and (ii) d/de E_cov[g_NH + e rho^N q(eta)] against rho^(N-4) L_N q from formula (1.1).
import sys, itertools, sympy as sp
from mpmath import mp, mpf
mp.dps = 60
K = 6
IDX = [(i, j) for i in range(K+1) for j in range(K+1-i)]
class J:
    def __init__(s, c=None): s.c = c or {}
    @staticmethod
    def const(v): return J({(0,0): mpf(v)})
    def __add__(s, o):
        o = o if isinstance(o, J) else J.const(o); c = dict(s.c)
        for k, v in o.c.items(): c[k] = c.get(k, 0) + v
        return J(c)
    __radd__ = __add__
    def __neg__(s): return J({k: -v for k, v in s.c.items()})
    def __sub__(s, o): return s + (-(o if isinstance(o, J) else J.const(o)))
    def __rsub__(s, o): return J.const(o) - s
    def __mul__(s, o):
        if not isinstance(o, J): return J({k: v*o for k, v in s.c.items()})
        c = {}
        for (i1, j1), v1 in s.c.items():
            for (i2, j2), v2 in o.c.items():
                if i1+i2+j1+j2 <= K: c[(i1+i2, j1+j2)] = c.get((i1+i2, j1+j2), 0) + v1*v2
        return J(c)
    __rmul__ = __mul__
    def inv(s):
        c0 = s.c.get((0,0), 0); h = (s - c0) * (-1/c0); out = J.const(1); p = J.const(1)
        for _ in range(K): p = p*h; out = out + p
        return out * (1/c0)
    def __truediv__(s, o): return s * (o.inv() if isinstance(o, J) else 1/mpf(o))
    def d(s, var):
        c = {}
        for (i, j), v in s.c.items():
            if var == 0 and i > 0: c[(i-1, j)] = c.get((i-1, j), 0) + i*v
            if var == 1 and j > 0: c[(i, j-1)] = c.get((i, j-1), 0) + j*v
        return J(c)
    def val(s): return s.c.get((0,0), mpf(0))
def polyJ(coeffs, x):  # coeffs: list of numbers, lowest first
    out = J.const(0); p = J.const(1)
    for c in coeffs: out = out + p*mpf(c); p = p*x
    return out
def hessian(a, b, s, X10, X20, N=None, qpoly=None, eps=0):
    X1 = J({(0,0): mpf(X10), (1,0): mpf(1)}); X2 = J({(0,0): mpf(X20), (0,1): mpf(1)})
    rho = X1; eta = X2 / X1
    e = sp.Symbol('e'); Gs = sp.expand((1-e**2)*((1+e)*a+(1-e)*b)/2)
    Gc = [sp.Poly(Gs, e).coeff_monomial(e**k) for k in range(4)]
    G = polyJ([mpf(sp.Rational(c)) if isinstance(c, sp.Rational) else mpf(str(c)) for c in Gc], eta)
    ghpp = G.inv()
    H11 = (rho*(1 + s*rho)).inv() + ghpp*eta*eta/rho
    H12 = -ghpp*eta/rho
    H22 = ghpp/rho
    if eps:
        q = sp.Poly(qpoly, e); q1 = q.diff(e); q2 = q1.diff(e)
        cf = lambda P: [mpf(str(P.coeff_monomial(e**k))) for k in range(P.degree()+1)] if not P.is_zero else [0]
        Q0, Q1, Q2 = polyJ(cf(q), eta), polyJ(cf(q1), eta), polyJ(cf(q2), eta)
        pw = J.const(1)
        for _ in range(N-2): pw = pw*rho
        H11 = H11 + eps*pw*(N*(N-1)*Q0 - 2*(N-1)*eta*Q1 + eta*eta*Q2)
        H12 = H12 + eps*pw*((N-1)*Q1 - eta*Q2)
        H22 = H22 + eps*pw*Q2
    return [[H11, H12], [H12, H22]]
def E_cov(Hup):
    det = Hup[0][0]*Hup[1][1] - Hup[0][1]*Hup[1][0]; idet = det.inv()
    Gdn = [[Hup[1][1]*idet, -Hup[0][1]*idet], [-Hup[1][0]*idet, Hup[0][0]*idet]]
    Z = J.const(0)
    h = [[Z]*4 for _ in range(4)]; hi = [[Z]*4 for _ in range(4)]
    for i in range(2):
        for j in range(2):
            h[i][j] = Hup[i][j]; h[2+i][2+j] = Gdn[i][j]
            hi[i][j] = Gdn[i][j]; hi[2+i][2+j] = Hup[i][j]
    dd = lambda f, a: f.d(a) if a < 2 else J.const(0)
    dh = [[[dd(h[b][c], a) for c in range(4)] for b in range(4)] for a in range(4)]  # dh[a][b][c] = d_a h_bc
    Gam = [[[sum((hi[a][d_]*(dh[b][d_][c] + dh[c][d_][b] - dh[d_][b][c]) for d_ in range(4)), J.const(0))*mpf('0.5')
             for c in range(4)] for b in range(4)] for a in range(4)]
    Ric = [[None]*4 for _ in range(4)]
    for b in range(4):
        for d_ in range(4):
            t = J.const(0)
            for a in range(4):
                t = t + dd(Gam[a][b][d_], a) - dd(Gam[a][b][a], d_)
                for e_ in range(4):
                    t = t + Gam[a][a][e_]*Gam[e_][b][d_] - Gam[a][d_][e_]*Gam[e_][b][a]
            Ric[b][d_] = t
    R = sum((hi[b][d_]*Ric[b][d_] for b in range(4) for d_ in range(4)), J.const(0))
    Rup = [[sum((hi[a][c]*Ric[c][e_]*hi[e_][b] for c in range(4) for e_ in range(4)), J.const(0)) for b in range(4)] for a in range(4)]
    Ric2 = sum((Ric[a][b]*Rup[a][b] for a in range(4) for b in range(4)), J.const(0))
    # sqrt(det h) = 1 here (det G^{ij} det G_ij = 1), so div V = d_a V^a
    lap = lambda f: sum(((sum((hi[a][b]*dd(f, b) for b in range(4)), J.const(0))).d(a) for a in range(2)), J.const(0))
    lam1 = lap(R)*mpf('0.5') + Ric2*(mpf(2)/3) - R*R/3
    V = [sum((Rup[a][b]*dd(R, b) for b in range(4)), J.const(0)) for a in range(4)]
    divV = sum((V[a].d(a) for a in range(2)), J.const(0))
    return (lap(lam1) + divV).val(), R.val()
def LN_q(a, b, N, qpoly, eta0):
    e = sp.Symbol('e'); n = N-1
    G = (1-e**2)*((1+e)*a+(1-e)*b)/2; Gpp = sp.diff(G, e, 2); T = 1 - Gpp
    A = lambda f: sp.diff(G*sp.diff(f, e), e)
    Y = lambda f: n**2*f + A(f)
    C = lambda f: sp.diff(G*Gpp*sp.diff(f, e), e)
    S = lambda f: Y(Y(f)) - C(f) - n**2*f
    Z = lambda f: Y(f) - f
    L = sp.Rational(1, 2)*S(S(qpoly)) - sp.Rational(2, 3)*n**2*Z(T*Z(qpoly))
    return mpf(str(sp.N(sp.expand(L).subs(e, eta0), 70)))
if __name__ == '__main__':
    e = sp.Symbol('e')
    for (a, b) in [(sp.Rational(23, 100), sp.Rational(41, 100)), (sp.Rational(1, 6), sp.Rational(1, 6)), (sp.Rational(3, 10), sp.Rational(17, 100))]:
        kap2 = -9*a**2*b**2 + 6*a*b*(a+b+1)**2 - (a+b+1)**3*(a+b-sp.Rational(1, 3))
        print('a,b =', a, b, ' kappa^2 =', float(kap2))
        for (X10, eta0) in [(mpf('0.7'), mpf('0.3')), (mpf('1.9'), mpf('-0.55'))]:
            X20 = X10*eta0
            for s in [0, mpf('1.3')]:
                Ev, Rv = E_cov(hessian(a, b, s, X10, X20))
                Rpred = -(6*s*X10 + 3 - (1 + a + b + 3*(a-b)*eta0))/X10
                print('  E_cov[g_s] at rho=%s eta=%s s=%s: %.3e   R=%s  R(4)=%s' % (X10, eta0, s, float(Ev), mp.nstr(Rv, 12), mp.nstr(mpf(str(sp.N(Rpred, 30))) if False else Rpred, 12)))
            for (N, q) in [(2, e**2), (3, 1 + e - 2*e**3), (4, sp.Rational(1, 3) - e**2 + e**4), (2, e - e**3)]:
                epsv = mpf('1e-25')
                E1, _ = E_cov(hessian(a, b, 0, X10, X20, N, q, epsv))
                E0, _ = E_cov(hessian(a, b, 0, X10, X20))
                lin = (E1 - E0)/epsv
                pred = X10**(N-4) * LN_q(a, b, N, q, eta0)
                print('   N=%d q=%s : dE/de = %s  rho^(N-4) L_N q = %s  ratio = %s' % (N, q, mp.nstr(lin, 15), mp.nstr(pred, 15), (mp.nstr(lin/pred, 15) if pred != 0 else 'pred=0')))

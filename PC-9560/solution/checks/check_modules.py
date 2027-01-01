#!/usr/bin/env python3
"""Checks for Appendix A of solution.md (proofs of the modules (I1)-(I7)).
(1) (A.1): constraint quantities in normal coordinates, exact rational jets
(2) cushions of A.2: L(w delta) = -2 Lap w, monotone bounds, constant |c| <= 8 pi
(3) A.4 Step 2: formula for the mean curvature of the barrier graph, Q'/Q, the bound 3/(20 rho)
(4) A.3: fluxes of the linearised boosted Schwarzschild data, (E,P) = gamma m (1,v)
(5) A.4 Step 6: completion of squares
(6) A.4 Step 6: Schoen-Yau identity for random jets (metric, K, f arbitrary, trace condition imposed)
(7) A.5: numerical constants
(8) A.4 Step 5: Laplacian of Y - (m/2) Y/|Y| in the metric psi^4 delta
Run: python3 check_modules.py   (about 10 s)"""
import random, sys
from fractions import Fraction as Fr
import sympy as sp
import mpmath as mp

ok_all = True
def report(name, ok, info=""):
    global ok_all
    ok_all &= bool(ok)
    print(("PASS " if ok else "FAIL ") + name + ("   " + info if info else ""))

# ---------------------------------------------------------------- jets
def coeffs(expr, X):
    """value, first and second derivatives at 0 of a polynomial expr in X"""
    n = len(X); z = {x: 0 for x in X}
    v = expr.subs(z)
    d1 = [sp.diff(expr, x).subs(z) for x in X]
    d2 = [[sp.diff(expr, X[i], X[j]).subs(z) for j in range(n)] for i in range(n)]
    return v, d1, d2

def geometry(g, X):
    """inverse metric, Christoffel symbols and scalar curvature at 0 from the polynomial metric g"""
    n = len(X); R_ = range(n)
    J = [[coeffs(g[a, b], X) for b in R_] for a in R_]
    g0 = sp.Matrix(n, n, lambda a, b: J[a][b][0]); gi = g0.inv()
    dg = [[[J[a][b][1][c] for b in R_] for a in R_] for c in R_]          # dg[c][a][b]
    ddg = [[[[J[a][b][2][c][d] for b in R_] for a in R_] for d in R_] for c in R_]
    low = lambda d, a, b: (dg[a][d][b] + dg[b][d][a] - dg[d][a][b]) / 2
    dlow = lambda c, d, a, b: (ddg[c][a][d][b] + ddg[c][b][d][a] - ddg[c][d][a][b]) / 2
    Gam = [[[sum(gi[c, d] * low(d, a, b) for d in R_) for b in R_] for a in R_] for c in R_]
    dgi = [-gi * sp.Matrix(n, n, lambda a, b: dg[c][a][b]) * gi for c in R_]
    dGam = lambda e, c, a, b: sum(dgi[e][c, d] * low(d, a, b) + gi[c, d] * dlow(e, d, a, b) for d in R_)
    Ric = lambda a, b: sum(dGam(c, c, a, b) - dGam(b, c, a, c)
                           + sum(Gam[c][c][d] * Gam[d][a][b] - Gam[c][b][d] * Gam[d][a][c] for d in R_) for c in R_)
    Rs = sum(gi[a, b] * Ric(a, b) for a in R_ for b in R_)
    return g0, gi, Gam, sp.Add(Rs)

def rpoly(X, deg, rnd, const=None):
    mons = [m for m in sp.itermonomials(X, deg)]
    e = sum(sp.Rational(rnd.randint(-5, 5), rnd.randint(2, 6)) * m for m in mons if m != 1)
    return e + (sp.Rational(rnd.randint(-4, 4), 3) if const is None else const)

def divergence_1(gi, Gam, om, X):
    n = len(X); z = {x: 0 for x in X}
    return sum(gi[a, b] * (sp.diff(om[b], X[a]).subs(z) - sum(Gam[c][a][b] * om[c].subs(z) for c in range(n)))
               for a in range(n) for b in range(n))

def divergence_2(gi, Gam, T, X):
    n = len(X); z = {x: 0 for x in X}; R_ = range(n)
    out = []
    for i in R_:
        out.append(sum(gi[a, b] * (sp.diff(T[i, b], X[a]).subs(z)
                    - sum(Gam[c][a][i] * T[c, b].subs(z) + Gam[c][a][b] * T[i, c].subs(z) for c in R_))
                    for a in R_ for b in R_))
    return out

# ---------------------------------------------------------------- (1)
def check1(rnd):
    y1, y2, s = X = sp.symbols('y1 y2 s'); Y = X[:2]; z = {x: 0 for x in X}
    a = rpoly(X, 2, rnd, 2); b = rpoly(X, 2, rnd, sp.Rational(1, 3)); c = rpoly(X, 2, rnd, 1)
    gam = sp.Matrix([[a, b], [b, c]])
    k = rpoly(X, 1, rnd); om = [rpoly(X, 1, rnd) for _ in Y]
    kap = sp.zeros(2, 2)
    for i in range(2):
        for j in range(i, 2):
            kap[i, j] = kap[j, i] = rpoly(X, 1, rnd)
    g = sp.Matrix([[a, b, 0], [b, c, 0], [0, 0, 1]])
    K = sp.Matrix([[kap[0, 0], kap[0, 1], om[0]], [kap[1, 0], kap[1, 1], om[1]], [om[0], om[1], k]])
    g0, gi, Gam, R = geometry(g, X)
    K0 = K.subs(z)
    trK = sum(gi[i, j] * K0[i, j] for i in range(3) for j in range(3))
    K2 = sum(gi[i, p] * gi[j, q] * K0[i, j] * K0[p, q] for i in range(3) for j in range(3) for p in range(3) for q in range(3))
    # J = div K - d tr K (8 pi J)
    div = divergence_2(gi, Gam, K, X)
    ginv = g.inv()
    trKx = sum(ginv[i, j] * K[i, j] for i in range(3) for j in range(3))
    J = [div[i] - sp.diff(trKx, X[i]).subs(z) for i in range(3)]
    # right-hand sides
    gam_s0 = gam.subs(s, 0)
    G0, Gi, Gm, Rg = geometry(gam_s0, Y)
    II = sp.diff(gam, s) / 2; gamI = gam.inv()
    H = sum(gamI[i, j] * II[i, j] for i in range(2) for j in range(2))
    P = sum(gamI[i, j] * kap[i, j] for i in range(2) for j in range(2))
    up = lambda T: Gi * T * Gi
    II0 = II.subs(z); kap0 = kap.subs(z); om0 = [o.subs(z) for o in om]; k0 = k.subs(z)
    H0 = H.subs(z); P0 = P.subs(z)
    nII = sum(up(II0)[i, j] * II0[i, j] for i in range(2) for j in range(2))
    nk = sum(up(kap0)[i, j] * kap0[i, j] for i in range(2) for j in range(2))
    IIk = sum(up(II0)[i, j] * kap0[i, j] for i in range(2) for j in range(2))
    nom = sum(Gi[i, j] * om0[i] * om0[j] for i in range(2) for j in range(2))
    g2 = sp.diff(gam, s, 2).subs(z)
    e1 = R - (Rg - 2 * sp.diff(H, s).subs(z) - H0**2 - nII)
    e2 = R - (Rg - sum(Gi[i, j] * g2[i, j] for i in range(2) for j in range(2)) + 3 * nII - H0**2)
    e3 = (trK**2 - K2) - (2 * k0 * P0 + P0**2 - 2 * nom - nk)
    om_s0 = [o.subs(s, 0) for o in om]; kap_s0 = kap.subs(s, 0)
    e4 = J[2] - (divergence_1(Gi, Gm, om_s0, Y) + k0 * H0 - IIk - sp.diff(P, s).subs(z))
    dk = divergence_2(Gi, Gm, kap_s0, Y)
    e5 = [J[i] - (sp.diff(om[i], s).subs(z) + H0 * om0[i] + dk[i] - sp.diff(k + P, X[i]).subs(z)) for i in range(2)]
    return [sp.simplify(e) for e in (e1, e2, e3, e4, *e5)]

rnd = random.Random(7)
res = [check1(rnd) for _ in range(3)]
report("(1) formulas (A.1) for 3 random exact jets", all(e == 0 for r in res for e in r))

# ---------------------------------------------------------------- (2)
x, y, zz = sp.symbols('x y z'); w = sp.Function('w')(x, y, zz); V = (x, y, zz)
h = sp.eye(3) * w
L = sum(sp.diff(h[i, j], V[i], V[j]) for i in range(3) for j in range(3)) - sum(sp.diff(sp.trace(h), v, 2) for v in V)
lap = sum(sp.diff(w, v, 2) for v in V)
report("(2a) L(w delta) = -2 Lap w", sp.simplify(L + 2 * lap) == 0)
u3 = (mp.mpf('0.9')**3 - mp.mpf('0.7')**3) / (3 * mp.mpf('0.49')); u1 = (mp.mpf('0.7')**3 - mp.mpf('0.45')**3) / (3 * mp.mpf('0.49'))
report("(2b) (w3'-w1')(0.7) <= 1/2 and |c| <= 8 pi", u3 + u1 <= 0.5 and 8 * 4 * mp.pi * 0.49 * 0.5 <= 8 * mp.pi, f"value <= {mp.nstr(u3 + u1, 4)}")
step = lambda t: 0 if t <= 0 else (1 if t >= 1 else mp.exp(-1 / t) / (mp.exp(-1 / t) + mp.exp(-1 / (1 - t))))
psi1 = lambda t: step((t - mp.mpf('0.45')) / mp.mpf('0.07')); psi3 = lambda t: step((mp.mpf('0.9') - t) / mp.mpf('0.1'))
worst = 0
for i in range(1, 60):
    t = mp.mpf('0.4') + mp.mpf('0.01') * i
    if psi1(t) > 0:
        d = -mp.quad(lambda q: q * q * psi1(q), [0.45, min(t, mp.mpf('0.52')), t]) / t**2 if t > 0.45 else 0
        worst = max(worst, (abs(d) + abs(-psi1(t) - 2 * d / t)) / psi1(t))
    if psi3(t) > 0:
        d = mp.quad(lambda q: q * q * psi3(q), [t, max(t, mp.mpf('0.8')), 0.9]) / t**2
        worst = max(worst, (abs(d) + abs(-psi3(t) - 2 * d / t)) / psi3(t))
report("(2c) |w'| + |w''| <= C psi for the cushions (sample cut-offs)", worst < 10, f"C = {mp.nstr(worst, 4)}")

# ---------------------------------------------------------------- (3)
r, Lam, m = sp.symbols('rho Lambda m', positive=True); ps = sp.Function('psi')(r)
bp = -1 / sp.sqrt((r / Lam)**3 - 1)
grad2 = bp**2 / ps**4
Hb = sp.diff(ps**6 * r**2 * bp / ps**4 / sp.sqrt(1 + grad2), r) / (ps**6 * r**2)
D = ps**4 * ((r / Lam)**3 - 1) + 1; Q = ps**4 * r**2 / sp.sqrt(D)
pt = {Lam: sp.Rational(7, 3)}
def num(e, r0):
    e = e.subs({ps: 1 + sp.Rational(1, 5) / r}).doit() if True else e
    return sp.N(e.subs(pt).subs(r, r0), 30)
e1 = max(abs(num(Hb + sp.diff(Q, r) / (ps**6 * r**2), r0)) for r0 in (3, 4, 9))
ratio = (sp.diff(ps, r) / ps) * (2 * ps**4 * ((r / Lam)**3 - 1) + 4) / D + (2 - sp.Rational(3, 2) * ps**4 * (r / Lam)**3 / D) / r
e2 = max(abs(num(sp.diff(Q, r) / Q - ratio, r0)) for r0 in (3, 4, 9))
report("(3a) mean curvature of the barrier graph and Q'/Q", e1 < 1e-25 and e2 < 1e-25)
low = mp.inf
for m3 in (0.01, 0.1, 1, 5, 50, 1000):
    R3 = 20 * m3 + 10
    for lf in (1, 1.5, 3, 20):
        L0 = R3 * lf
        for tt in (1.0001, 1.01, 1.1, 1.5, 2, 4, 10, 100):
            rr = mp.mpf(L0 * tt); p = 1 + m3 / (2 * mp.sqrt(rr**2 + 1)); pp = -m3 * rr / (2 * (rr**2 + 1)**1.5)
            t3 = mp.mpf(tt)**3; DD = p**4 * (t3 - 1) + 1
            low = min(low, rr * ((pp / p) * (2 * p**4 * (t3 - 1) + 4) / DD + (2 - 1.5 * p**4 * t3 / DD) / rr))
report("(3b) rho Q'/Q >= 3/20 on a grid; (41/40)^4 < 7/6", low >= 0.15 and Fr(41, 40)**4 < Fr(7, 6), f"min = {mp.nstr(low, 4)}")

# ---------------------------------------------------------------- (4)
t, v = sp.symbols('t v', real=True); gm = 1 / sp.sqrt(1 - v**2); m0 = sp.symbols('m0', positive=True)
XX = [gm * (x + v * t), y, zz]; RR = sp.sqrt(sum(c**2 for c in XX)); TT = gm * (t + v * x)
c4 = (t, x, y, zz)
dT = [sp.diff(TT, c) for c in c4]; dX = [[sp.diff(Xi, c) for c in c4] for Xi in XX]
hh = lambda a, b: 2 * m0 / RR * (dT[a] * dT[b] + sum(dX[i][a] * dX[i][b] for i in range(3)))
h3 = sp.Matrix(3, 3, lambda i, j: hh(i + 1, j + 1).subs(t, 0))
k3 = sp.Matrix(3, 3, lambda i, j: ((sp.diff(hh(i + 1, j + 1), t) - sp.diff(hh(0, j + 1), c4[i + 1]) - sp.diff(hh(0, i + 1), c4[j + 1])) / 2).subs(t, 0))
nrm = (x, y, zz)
fE = sum((sum(sp.diff(h3[i, j], V[j]) for j in range(3)) - sum(sp.diff(h3[j, j], V[i]) for j in range(3))) * nrm[i] for i in range(3))
fP = [sum((k3[i, j] - (sp.trace(k3) if i == j else 0)) * nrm[j] for j in range(3)) for i in range(3)]
val = {v: sp.Rational(3, 5), m0: 1}
FE = sp.lambdify((x, y, zz), fE.subs(val), 'mpmath'); FP = [sp.lambdify((x, y, zz), f.subs(val), 'mpmath') for f in fP]
def sphere(F, n=40):
    """product rule: Gauss-Legendre in cos(theta), trapezoid in phi"""
    import numpy as np
    xs, ws = np.polynomial.legendre.leggauss(n); tot = mp.mpf(0)
    for a_, wa in zip(xs, ws):
        st = mp.sqrt(1 - mp.mpf(a_)**2)
        for q in range(8):
            ph = 2 * mp.pi * (q + 0.5) / 8
            tot += wa * 2 * mp.pi / 8 * F(mp.mpf(a_), st * mp.cos(ph), st * mp.sin(ph))
    return tot
E = sphere(FE) / (16 * mp.pi); Pv = [sphere(F) / (8 * mp.pi) for F in FP]
gv = 1 / mp.sqrt(1 - mp.mpf('0.36'))
report("(4) boosted Schwarzschild, v = 0.6: (E,P) = gamma m (1,v)", abs(E - gv) < 1e-10 and abs(Pv[0] - gv * 0.6) < 1e-10 and abs(Pv[1]) + abs(Pv[2]) < 1e-10, f"E = {mp.nstr(E, 8)}, P = {mp.nstr(Pv[0], 8)}")

# ---------------------------------------------------------------- (5)
q, ch, f_, gg, cc = sp.symbols('q chi phi G c', positive=True)
lhs = 2 * ch**2 * q**2 * f_ + sp.Rational(3, 4) * ch**2 * gg**2 / f_ + 6 * cc**2 * f_ - 2 * ch**2 * q * gg - 4 * ch * cc * q * f_
rhs = ((2 * q * ch * f_ - (ch * gg + 2 * f_ * cc))**2 + (ch * gg - 4 * f_ * cc)**2 / 2) / (2 * f_)
report("(5) completion of squares", sp.simplify(lhs - rhs) == 0)

# ---------------------------------------------------------------- (6)
def check6(rnd):
    X = sp.symbols('x1 x2 x3'); z = {c: 0 for c in X}; R_ = range(3)
    g = sp.zeros(3, 3)
    for i in R_:
        for j in range(i, 3):
            g[i, j] = g[j, i] = rpoly(X, 2, rnd, sp.Integer(2) if i == j else sp.Rational(rnd.randint(-2, 2), 5))
    f = rpoly(X, 3, rnd); Kp = sp.zeros(3, 3)
    for i in R_:
        for j in range(i, 3):
            Kp[i, j] = Kp[j, i] = rpoly(X, 1, rnd)
    g0, gi, Gam, R = geometry(g, X)
    gb = g + sp.Matrix(3, 3, lambda i, j: sp.diff(f, X[i]) * sp.diff(f, X[j]))
    b0, bi, Gb, Rb = geometry(gb, X)
    # first-order jets (value, gradient) of the needed quantities, computed with exact numbers
    class J1:                                    # value and gradient
        def __init__(s, v, d): s.v, s.d = v, d
        def __add__(s, o): o = o if isinstance(o, J1) else J1(o, [0] * 3); return J1(s.v + o.v, [a + b for a, b in zip(s.d, o.d)])
        __radd__ = __add__
        def __neg__(s): return J1(-s.v, [-a for a in s.d])
        def __sub__(s, o): return s + (-o if isinstance(o, J1) else -o)
        def __rsub__(s, o): return (-s) + o
        def __mul__(s, o):
            o = o if isinstance(o, J1) else J1(o, [0] * 3)
            return J1(s.v * o.v, [a * o.v + s.v * b for a, b in zip(s.d, o.d)])
        __rmul__ = __mul__
        def inv(s): return J1(1 / s.v, [-a / s.v**2 for a in s.d])
        def sqrt(s): r = mp.sqrt(s.v); return J1(r, [a / (2 * r) for a in s.d])
    N = lambda e: mp.mpf(sp.Rational(e).p) / sp.Rational(e).q
    def jet(e): return J1(N(e.subs(z)), [N(sp.diff(e, c).subs(z)) for c in X])
    gJ = [[jet(g[i, j]) for j in R_] for i in R_]; bJ = [[jet(gb[i, j]) for j in R_] for i in R_]
    def invJ(M):
        cof = [[None] * 3 for _ in R_]
        for i in R_:
            for j in R_:
                a_ = [p for p in R_ if p != i]; b_ = [p for p in R_ if p != j]
                mn = M[a_[0]][b_[0]] * M[a_[1]][b_[1]] - M[a_[0]][b_[1]] * M[a_[1]][b_[0]]
                cof[j][i] = mn if (i + j) % 2 == 0 else -mn
        det = sum((M[0][j] * cof[j][0] for j in R_), J1(mp.mpf(0), [mp.mpf(0)] * 3)); di = det.inv()
        return [[cof[i][j] * di for j in R_] for i in R_]
    giJ = invJ(gJ); biJ = invJ(bJ)
    zero = J1(mp.mpf(0), [mp.mpf(0)] * 3)
    S = lambda it: sum(it, zero)
    dgJ = [[[jet(sp.diff(g[i, j], X[k])) for j in R_] for i in R_] for k in R_]
    GJ = [[[S(giJ[c][d] * (dgJ[a][d][b] + dgJ[b][d][a] - dgJ[d][a][b]) for d in R_) * mp.mpf('0.5') for b in R_] for a in R_] for c in R_]
    fJ = [jet(sp.diff(f, c)) for c in X]
    hess = [[jet(sp.diff(f, X[i], X[j])) - S(GJ[c][i][j] * fJ[c] for c in R_) for j in R_] for i in R_]
    W = (S(giJ[i][j] * fJ[i] * fJ[j] for i in R_ for j in R_) + 1).sqrt(); Wi = W.inv()
    hJ = [[hess[i][j] * Wi for j in R_] for i in R_]
    KJ = [[jet(Kp[i, j]) for j in R_] for i in R_]
    tr = lambda T: S(biJ[i][j] * T[i][j] for i in R_ for j in R_)
    lam = (tr(hJ) - tr(KJ)) * tr(gJ).inv()                 # impose tr_gbar(h-K) = 0 to first order
    KJ = [[KJ[i][j] + lam * gJ[i][j] for j in R_] for i in R_]
    wu = [S(giJ[i][j] * fJ[j] for j in R_) * Wi for i in R_]
    A = [[hJ[i][j] - KJ[i][j] for j in R_] for i in R_]
    qJ = [S(A[i][j] * wu[j] for j in R_) for i in R_]
    Gbn = [[[N(Gb[c][a][b]) if not isinstance(Gb[c][a][b], sp.Float) else mp.mpf(Gb[c][a][b]) for b in R_] for a in R_] for c in R_]
    bin_ = [[biJ[i][j].v for j in R_] for i in R_]
    divq = sum(bin_[i][j] * (qJ[j].d[i] - sum(Gbn[c][i][j] * qJ[c].v for c in R_)) for i in R_ for j in R_)
    A2 = sum(bin_[i][p] * bin_[j][q_] * A[i][j].v * A[p][q_].v for i in R_ for j in R_ for p in R_ for q_ in R_)
    q2 = sum(bin_[i][j] * qJ[i].v * qJ[j].v for i in R_ for j in R_)
    gin = [[giJ[i][j].v for j in R_] for i in R_]
    trKJ = S(giJ[i][j] * KJ[i][j] for i in R_ for j in R_)
    K2 = sum(gin[i][p] * gin[j][q_] * KJ[i][j].v * KJ[p][q_].v for i in R_ for j in R_ for p in R_ for q_ in R_)
    mu16 = N(R) + trKJ.v**2 - K2
    G_ = [[[N(Gam[c][a][b]) for b in R_] for a in R_] for c in R_]
    J8 = [sum(gin[a][b] * (KJ[i][b].d[a] - sum(G_[c][a][i] * KJ[c][b].v + G_[c][a][b] * KJ[i][c].v for c in R_)) for a in R_ for b in R_) - trKJ.d[i] for i in R_]
    rhs = mu16 - 2 * sum(J8[i] * wu[i].v for i in R_) + A2 + 2 * q2 - 2 * divq
    return N(Rb), rhs
mp.mp.dps = 40
errs = []
for _ in range(3):
    a_, b_ = check6(rnd); errs.append(abs(a_ - b_) / (1 + abs(a_)))
report("(6) Schoen-Yau identity, 3 random jets, 40 digits", max(errs) < 1e-30, f"max rel. error {mp.nstr(max(errs), 3)}")

# ---------------------------------------------------------------- (7)
D_ = 20 * 5 * mp.mpf(5) / 4 * 3 * 64
c7 = 2 * mp.mpf(27)**1.5 * (24000 * mp.pi)**2
report("(7) constants of A.5", D_ == 24000 and c7 <= 2e12 and 4 * Fr(5, 8)**3 < 1 and Fr(27, 64) > Fr(1, 4) and mp.sqrt(5) / 2 < 1.25, f"2*27^1.5*(24000 pi)^2 = {mp.nstr(c7, 6)}")

# ---------------------------------------------------------------- (8)
psi = 1 + m / (2 * sp.sqrt(r**2 + 1)); co = sp.symbols('co')     # functions  a(rho) * (Y/rho), Y/rho = first spherical harmonic
lapf = lambda a: sp.diff(a, r, 2) + 2 * sp.diff(a, r) / r - 2 * a / r**2
a = r - m / 2
ex = (lapf(a) + 2 * sp.diff(psi, r) / psi * sp.diff(a, r)) / psi**4
e8 = sp.limit(ex * r**2, r, sp.oo); e9 = sp.limit(ex * r**3, r, sp.oo)
ex2 = sp.limit(((sp.diff(r**sp.Rational(-1, 2), r, 2) + 2 * sp.diff(r**sp.Rational(-1, 2), r) / r)) * r**sp.Rational(5, 2), r, sp.oo)
report("(8) Lap(Y - m Y/(2|Y|)) = O(|Y|^-3); Lap |Y|^(-1/2) ~ -1/4 |Y|^(-5/2)", e8 == 0 and e9.is_finite and ex2 == -sp.Rational(1, 4), f"coefficient of |Y|^-3: {e9}")

print("ALL PASS" if ok_all else "SOME CHECK FAILED")
sys.exit(0 if ok_all else 1)

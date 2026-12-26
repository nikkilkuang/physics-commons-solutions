"""Reviewer script: odd resonances / k_o, lens charges from (14)-(15), energy-bound algebra (20),(21),(91a),
and a scale-free comparison of the equal-parameter reference charges (14) with the Gutowski-Reall black hole."""
from sympy import (symbols, Rational, Matrix, sqrt, pi, simplify, expand, factor, Poly, real_roots, nroots,
                   solve, together, cancel, S, Interval, nsimplify, diff)
from mpmath import mp, mpf, findroot
mp.dps = 40
k, b, q, t, l_, c = symbols('k b q t ell c', positive=True)
nn, lam = symbols('n lam')

# ---------- (6) and odd resonances
def E6(m, l):
    n = m - 1; L = l * (l + 1); X = n**2 - k * L; V = 1 + 2 * k
    return expand((3 * X**4 + 12 * k * X**3 + (12 * k**2 - 10 * V * n**2) * X**2 + 4 * V * (2 - 3 * k) * n**2 * X + V * n**2 * (3 * V * n**2 - 4)) / 6)
odd = []
for m in range(2, 61):
    for l in range(1, m, 2):
        for rt in real_roots(Poly(E6(m, l), k)):
            if 0 < rt < 1:
                odd.append((float(rt.evalf(30)), m, l))
odd.sort()
print("smallest odd resonances (k, m, l) with m<=60, odd l<=m-1:", odd[:6])
# positivity for n>=4, k<=3/10 (run's argument), checked symbolically: substitute X = n*(5/2 + y), y>=0
y, kk = symbols('y kk', nonnegative=True)
n = symbols('n', positive=True)
# exact root bracket of the (4,3) cubic
cub = 23 - 135 * k + 213 * k**2 - 75 * k**3
lo, hi = Rational(287854226376, 10**12), Rational(287854226377, 10**12)
print("(4,3) cubic sign change on [lo,hi]:", cub.subs(k, lo) > 0, cub.subs(k, hi) < 0,
      " value at 2/7:", cub.subs(k, Rational(2, 7)))
print("(3,1) factor 4k^2-30k+9 > 0 on (0, 0.31]:", [ (4*k**2-30*k+9).subs(k, v) > 0 for v in (Rational(0), Rational(31,100))])
kO = lo
bmax = 1 / kO - 1
print("b_max = 1/k_o - 1 <", float(bmax), "< 5/2:", bmax < Rational(5, 2))

# ---------- charges from (14)-(15) at equal parameters
ell = 1
cc = sqrt(3) / 6           # c = ell/(2 sqrt3)
Sn = pi**2 / (3 * sqrt(3))  # S
QR = Sn * ((1 + 2 * k)**2 / k**2 - 9)
LR = -2 * pi**2 * (1 - k)**2 * (7 * k + 2) / (27 * k**3)
# check (14) general formula at alpha=beta=k gives this LR
al, be = symbols('alpha beta', positive=True)
u = (al + be) / 2; d = (al - be) / 2
LR1 = 2 * pi**2 / (27 * al**2 * be) * (27 * d**3 + 27 * d**2 * u + 9 * d * u**2 + 36 * d * u + 9 * d - 7 * u**3 + 12 * u**2 - 3 * u - 2)
print("(14) at alpha=beta=k reproduces L_R:", simplify(LR1.subs({al: k, be: k}) - LR) == 0)
QT = -2 * q * pi**2 / (3 * sqrt(3))
Bv = Matrix([0, cc]); Cv = Matrix([q * cc, 0]); Dv = (Bv + Cv) / 3
M1 = Matrix([[1, 0], [1, q]])
Q = QT + QR / q
Lvec = 4 * Dv * QT + (M1.inv() * Matrix([LR, LR]) + 4 * Bv * QR) / q
Qp = simplify(Q / Sn); L1p = simplify(Lvec[0] / (sqrt(3) * Sn)); L2p = simplify(Lvec[1] / (sqrt(3) * Sn))
G = b * (b + 6); D0 = 2 * b**2 + 4 * b**3 / 9
sub = {k: 1 / (1 + b)}
print("Q' == G/q - 2q:", simplify(Qp.subs(sub) - (G / q - 2 * q)) == 0)
print("L2' == 2G/(3q) - 4q/9:", simplify(L2p.subs(sub) - (2 * G / (3 * q) - 4 * q / 9)) == 0)
print("L1' == -4q^2/9 - D0/q:", simplify(L1p.subs(sub) - (-4 * q**2 / 9 - D0 / q)) == 0)
# BPS (18) in primed units: M' = 2Q' - L1' - L2'; check against reference energy formula
E16 = 2 * pi**2 * (1 - k) * (31 * k**2 + 19 * k + 4) / (27 * k**3)
print("reference: 16piG E + 2 L_R == 2 sqrt3 Q_R:", simplify(E16 + 2 * LR - 2 * sqrt(3) * QR) == 0)
# (20): ell E >= -J1  <=>  2Q' >= L2'
ineq20 = simplify(2 * (G / q - 2 * q) - (2 * G / (3 * q) - 4 * q / 9))
print("2Q'-L2' =", factor(ineq20), " => G >= 8q^2/3")
Gmax = G.subs(b, Rational(5, 2))
print("G(5/2) =", Gmax, "< 8*9/3 = 24:", Gmax < 24)
# (21) spin: ell E >= -J1 + J2  <=> Q' >= L2' (M' + L1' - L2' >= 0)
ineq21 = simplify((G / q - 2 * q) - (2 * G / (3 * q) - 4 * q / 9))
print("Q'-L2' =", factor(ineq21), " => G >= 14 q^2/3; at q=2, G(b_max) =", float(G.subs(b, bmax)), "vs 56/3 =", 56/3)
# (91) at c=1/2, q=2: M' >= |Q'| + (sqrt3/2)(|L1'|+|L2'|), with M' = 2Q' - L1' - L2'
Q2 = G / 2 - 4; L12 = -D0 / 2 - Rational(16, 9); L22 = G / 3 - Rational(8, 9)
Ft = expand(Q2 - L12 - L22 - t * (L22 - L12))
print("F_t =", factor(Ft))
print("90 F_{4/5} =", factor(90 * Ft.subs(t, Rational(4, 5))))
print("dF_t/dt = -(L2'-L1') =", factor(diff(Ft, t)), " (negative for b>0)")
print("L2'-L1' at q=2:", factor(L22 - L12))
# sign facts used: L1'<0, L2'>0, Q'>0 on b in (0,5/2)?
for bv in (Rational(1, 10), Rational(1), Rational(5, 2)):
    print("  b=", bv, " Q'=", float(Q2.subs(b, bv)), " L1'=", float(L12.subs(b, bv)), " L2'=", float(L22.subs(b, bv)))
# full (91) at c=1/2 directly at b in (0,5/2]: margin
import numpy as np
from sympy import lambdify
fQ=lambdify(b,Q2,'numpy'); f1=lambdify(b,L12,'numpy'); f2=lambdify(b,L22,'numpy')
marg = []
for bv in np.linspace(1e-3, 2.5, 2001):
    Qv = float(fQ(bv)); L1v = float(f1(bv)); L2v = float(f2(bv))
    Mv = 2 * Qv - L1v - L2v
    marg.append(Mv - abs(Qv) - (3**0.5 / 2) * (abs(L1v) + abs(L2v)))
print("max over b in (0,5/2] of [M' - |Q'| - (sqrt3/2)(|L1'|+|L2'|)] =", max(marg), "(must be <0 for exclusion)")
# which c in [0,1/2] is best? minimal b allowed by (91) for c in grid
best = None
for cv in np.linspace(0, 0.5, 51):
    # find sup b where (91) holds
    bb = np.linspace(1e-3, 10, 4001); Qa=fQ(bb); A1=f1(bb); A2=f2(bb)
    okm = (2*Qa - A1 - A2) - 2*cv*abs(Qa) - (1-cv**2)**0.5*(abs(A1)+abs(A2)) >= 0
    ok = list(bb[okm])
    if ok: best = (cv, min(ok)) if best is None or min(ok) > best[1] else best
print("strongest (91) exclusion threshold over c grid: c, smallest allowed b =", best)

# ---------- scale-free comparison with Gutowski-Reall (x = R0^2/ell^2): E, J, Q, area
x = (1 - k) / (3 * k)
JE_GR = (x / 2) * (1 + 2 * x / 3) / (1 + Rational(3, 2) * x + Rational(2, 3) * x**2)
JE_run = (-LR) / E16
print("J/E (run, eq.14+energy) == J/E (Gutowski-Reall with R0^2=(1-k)/(3k)):", simplify(JE_GR - JE_run) == 0)
QE_GR_shape = x * (1 + x / 2) / (x * (1 + Rational(3, 2) * x + Rational(2, 3) * x**2))
print("Q/E shape ratio constant (normalisation only):", simplify((QR / E16) / QE_GR_shape))
area_run = pi**2 * (1 - k) * sqrt((1 - k) * (1 + 3 * k)) / (3 * sqrt(3) * k**2)
area_GR = 2 * pi**2 * x**Rational(3, 2) * sqrt(1 + 3 * x / 4)
print("sphere area (run) == GR area 2 pi^2 R0^3 sqrt(1+3R0^2/4):", simplify(area_run - area_GR) == 0)
print("b = 1/k - 1 == 3 R0^2/ell^2:", simplify((1 / k - 1) - 3 * x) == 0)

"""p1: all numerical constants of Prop. 4.4 (Steps 3, 4) and Section 4.4, in exact rational arithmetic.
Independent of solution/checks/check_contact.py: only python Fractions, rational brackets for pi and for square roots.
Every line is a statement  lhs REL rhs  that must hold for the worst case of the brackets.
A0 is treated as a parameter: 0 < A0 <= 1e-9; the scale-invariant inequalities are written for A0 = 1.
eps_ = reserve for the o(1) terms (sigma -> 0), stated in each line."""
from fractions import Fraction as Fr
from math import isqrt
import sys
PI = (Fr(314159265358979323846, 10**20), Fr(314159265358979323847, 10**20))
def sqrt(x, n=10**30):                       # rational bracket of sqrt(x), x Fraction or bracket
    lo, hi = (x if isinstance(x, tuple) else (x, x))
    a = isqrt(lo.numerator*n*n//lo.denominator); b = isqrt(-(-hi.numerator*n*n//hi.denominator))+1
    return (Fr(a, n), Fr(b, n))
def I(x): return x if isinstance(x, tuple) else (Fr(x), Fr(x))
def add(*xs):
    lo = hi = Fr(0)
    for x in xs: x = I(x); lo += x[0]; hi += x[1]
    return (lo, hi)
def mul(*xs):
    r = (Fr(1), Fr(1))
    for x in xs:
        x = I(x); c = [r[i]*x[j] for i in (0, 1) for j in (0, 1)]; r = (min(c), max(c))
    return r
def inv(x): x = I(x); assert x[0] > 0; return (1/x[1], 1/x[0])
def neg(x): x = I(x); return (-x[1], -x[0])
ok = True
def chk(name, a, rel, b):
    global ok
    a, b = I(a), I(b)
    good = {'<=': a[1] <= b[0], '<': a[1] < b[0], '>=': a[0] >= b[1], '>': a[0] > b[1]}[rel]
    ok &= good
    print(f'{"ok  " if good else "FAIL"} {name:86s} {float(a[1]):.7g} {rel} {float(b[0]):.7g}')
A0max = Fr(1, 10**9)
s2 = sqrt(Fr(2)); rA = sqrt(A0max)
eta1 = mul(24, rA)                           # = 24 sqrt(A0), at its largest value
print('--- Step 3 (constants as derived by the referee)')
chk('eta_1 = 24 sqrt(A_0) <= 1/800', eta1, '<=', Fr(1, 800))
chk("s <= |T'|/(1-2 eta_1) <= 2 A_0 if |T'| <= 1.99 A_0", mul(Fr(199, 100), inv(add(1, neg(mul(2, eta1))))), '<=', 2)
chk('(3e) l_J^2/(3 pi) < s/(12 pi) < s/37', inv(mul(12, PI)), '<', Fr(1, 37))
den = add(1, Fr(1, 37), Fr(4, 800))
chk('(3e) s >= A_0 (1 - 0.018)/(1+1/37+4 eta_1) >= 0.95 A_0', mul(Fr(982, 1000), inv(den)), '>=', Fr(95, 100))
chk('(3e) l_J < sqrt(2 A_0)/2 < 1/2', mul(s2, rA, Fr(1, 2)), '<', Fr(1, 2))
second = mul(24, s2, 2, Fr(1, 80))           # kappa_*^2 eta s <= kappa_*^2 24 sqrt(A0) sqrt(2 A0) sqrt(s), sqrt(s) <= 2x
chk('(3f) kappa_*^2 eta s / x <= 48 sqrt2/80', second, '<=', Fr(85, 100))
chk('(3f) Q/x <= 3 + 0.85 + 0.15', add(3, second, Fr(15, 100)), '<=', 4)
chk('(3f) coefficient of x h^2: 1/4 - (4/2)/16', Fr(1, 4)-Fr(4, 2)/16, '>=', Fr(1, 8))
chk('(3g) (24-1)/16 > sqrt(0.95)', Fr(23, 16), '>', sqrt(Fr(95, 100)))
chk('(h5) with kappa = 0: rho_0 = 36 sqrt(A_0) is allowed: 16/36^2', Fr(16, 36**2), '<=', Fr(1, 80))
print('--- Step 4 (A_0 = 1 in the scale invariant lines)')
g07 = 1-(Fr(3, 10)-Fr(4, 800))*Fr(95, 100)
chk('(4a) g(0.7) <= 1-(0.3-4 eta_1) 0.95 (+0.005)', g07+Fr(5, 1000), '<=', Fr(725, 1000))
chk('(4a) s(lambda) <= 0.725/0.7', Fr(725, 700), '<=', Fr(1036, 1000))
chk('(4.10) 1 - 0.001 - 0.725', 1-Fr(1, 1000)-Fr(725, 1000), '>=', Fr(274, 1000))
sg = sqrt(1-Fr(999, 1000)**2)
chk('(4b) sin gamma >= sqrt(1-0.999^2) >= 0.044', sg, '>=', Fr(44, 1000))
chk('(4b) 3 pi s <= 3 pi 1.036e-9 < 1/4', mul(3, PI, Fr(1036, 1000), A0max), '<', Fr(1, 4))
qmax = add(mul(2, PI), mul(15, rA, inv(Fr(44, 1000))), Fr(1, 160), Fr(9, 100))
chk('(4c) q_i <= 2 pi + 15 sqrt(A0)/0.044 + 1/160 + 0.09 <= 2 pi + 0.11', qmax, '<=', add(mul(2, PI), Fr(11, 100)))
chk('(4c) l_* : 25 >= 3 pi 1.036', 25, '>=', mul(3, PI, Fr(1036, 1000)))
chk('(4.12) 3 pi/(2 pi + 0.11) >= 1.47', mul(3, PI, inv(add(mul(2, PI), Fr(11, 100)))), '>=', Fr(147, 100))
up = Fr(1036, 1000)*(Fr(3, 10)/Fr(1735, 1000)+Fr(1, 1000))
chk('(4d) int s <= 1.036 (0.3/1.735 + 0.001) A_0', up, '<=', Fr(181, 1000))
chk('(4d) < lower bound of (4.10)', Fr(181, 1000), '<', Fr(274, 1000))
print('--- Section 4.4')
c2C = Fr(1, 1360)                            # c_eps^2 C_eps
chk('kappa^2 A_0 + 16 A_0/rho_0^2 <= (1+16) c_eps^2 C_eps', 17*c2C, '<=', Fr(1, 80))
chk('rho_0/sqrt(A_0) >= 1/(c_eps sqrt(C_eps)) = sqrt(1360) > 36', sqrt(Fr(1360)), '>', 36)
root = add(mul(2, PI), neg(sqrt(add(mul(4, PI, PI), -1))))
chk('round sphere: l <= 1 => smaller area <= 2 pi - sqrt(4 pi^2-1) < 0.2', root, '<', Fr(2, 10))
chk('4 pi - 0.2 > 3.5 pi (5 percent room for gamma_r = sigma + O(r^2))', add(mul(4, PI), -Fr(2, 10)), '>', mul(Fr(35, 10), PI, Fr(105, 100)))
chk('|S| = 4 pi + O(r^2) >= 12', mul(4, PI), '>', Fr(125, 10))
print('--- size of c_eps for eps = 0.1, J = 0 (line 22 of the text)')
t0 = (Fr(1, 80))**2/5; A03 = 2*10**12/t0**2; Ceps = 12*(2*12+12)*A03+49
print('    C_eps/m_*^2 =', float(Ceps), '  c_eps m_* =', float(1/sqrt(1360*Ceps)[1]))
print('ALL EXACT CHECKS PASS' if ok else 'A CHECK FAILED'); sys.exit(0 if ok else 1)

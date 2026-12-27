"""Check 6: exact arithmetic. Ring values e(r, s) = N/X + s beta at z = 0, the two-wave balance, and the numbers of the
corollary. Fractions only."""
from fractions import Fraction as F
from math import isqrt
a = F(3, 5)


def fsqrt(q):
    n, d = isqrt(q.numerator), isqrt(q.denominator)
    assert n*n == q.numerator and d*d == q.denominator, "not a rational square"
    return F(n, d)


def ring(r, s):
    Del = r*r-2*r+a*a; D = (r*r+a*a)**2-a*a*Del
    NX = r*r*fsqrt(Del)/D; beta = -2*a*r/D                    # z = 0: N/X = Sigma sqrt(Delta)/D
    return Del, NX, beta, NX+s*beta


rp = 1+fsqrt(1-a*a)
print("r_+ =", rp, "; Omega_H = a/(r_+^2+a^2) =", a/(rp*rp+a*a))
R1, R2 = F(496, 275), F(485, 24)
d1, nx1, b1, e1 = ring(R1, +1); d2, nx2, b2, e2 = ring(R2, -1)
print(f"ring 1: r = {R1} = {float(R1):.6f} > r_+: {R1 > rp}; Delta = {d1}; N/X = {nx1}; beta = {b1}; e_1 = N/X + beta = {e1} = {float(e1):.6f}")
print(f"ring 2: r = {R2} = {float(R2):.6f}; Delta = {d2}; N/X = {nx2}; beta = {b2}; e_2 = N/X - beta = {e2} = {float(e2):.6f}")
print("e_1 + e_2 =", e1+e2, "=", float(e1+e2), "< -1/11:", e1+e2 < -F(1, 11), "; c = -1/(e_1+e_2) =", float(-1/(e1+e2)))
A4 = rp*rp+a*a                                                 # A/(4 pi)
print("A = 4 pi *", A4, "= 72 pi/5:", 4*A4 == F(72, 5), "; |J| =", a, "; slack A/(4 pi) - 2|J| =", A4-2*a)
print("right side: A/(16 pi) + 4 pi J^2/A =", A4/4, "+", a*a/A4, "=", A4/4+a*a/A4)
print("values as in the document:", e1 == F(-2475, 16861) and e2 == F(2280, 48413) and e1+e2 == F(-81379095, 816291593)
      and A4-2*a == F(12, 5) and A4/4 == F(9, 10) and a*a/A4 == F(1, 10))

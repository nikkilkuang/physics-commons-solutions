"""Exact arithmetic for the Kerr bifurcation sphere used in Theorem A of proof.md (PC-1668): M = 1, a = 3/5, q = 0.

Written during preparation of this submission. It evaluates standard Kerr formulas and the candidate inequality of
the problem; it adds no mathematics. Formulas: r_+ = M + sqrt(M^2 - a^2), A = 4 pi (r_+^2 + a^2), |J| = M|a|;
with q = 0 the branch condition is A >= 4 pi * 2|J| and the right side is A/(16 pi) + 4 pi J^2 / A.
"""
from fractions import Fraction as F
from math import isqrt

import sympy as sp


def exact_sqrt(x):
    n, d = isqrt(x.numerator), isqrt(x.denominator)
    assert F(n, d)**2 == x, x
    return F(n, d)


M, a = F(1), F(3, 5)
r_plus = M + exact_sqrt(M*M - a*a)
A_over_pi = 4*(r_plus**2 + a*a)
R2 = A_over_pi/4                       # A/(4 pi)
J = M*a
slack = R2 - 2*J                       # A/(4 pi) - 2|J|
area_term = R2/4                       # A/(16 pi)
spin_term = J*J/R2                     # 4 pi J^2 / A = J^2/R^2
rhs = area_term + spin_term

assert (r_plus, A_over_pi, R2, J, slack, area_term, spin_term, rhs) == (
    F(9, 5), F(72, 5), F(18, 5), F(3, 5), F(12, 5), F(9, 10), F(1, 10), F(1))
print(f"r_+ = {r_plus}")
print(f"A = {A_over_pi.numerator}*pi/{A_over_pi.denominator}  (A/(4 pi) = {R2})")
print(f"|J| = M a = {J}")
print(f"branch: A/(4 pi) - 2|J| = {R2} - {2*J} = {slack} > 0")
print(f"right side: A/(16 pi) + 4 pi J^2/A = {area_term} + {spin_term} = {rhs}")

eps = sp.symbols('epsilon', positive=True)
deficit = sp.expand((1 - eps)**2 - rhs)
assert deficit == eps**2 - 2*eps
assert sp.solve_univariate_inequality(deficit < 0, eps, relational=False) == sp.Interval.open(0, 2)
print(f"end mass m = 1 - epsilon: m^2 - right side = {deficit} < 0 for 0 < epsilon < 2")

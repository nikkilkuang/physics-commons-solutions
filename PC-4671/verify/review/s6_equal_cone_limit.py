"""Reviewer check of the equal-cone band limit used in (26): with n = sqrt(k)(l+1/2)+b,
6 E_{n+1,l}(k)/l^4 -> k^2 (4b^2-3V)(12b^2-V), V=1+2k (solution.md line 417/419)."""
from sympy import symbols, sqrt, expand, limit, oo, factor, simplify, Poly
k, b, l = symbols('k b l', positive=True)
n = sqrt(k) * (l + Rational(1, 2)) if False else None
from sympy import Rational
n = sqrt(k) * (l + Rational(1, 2)) + b
lam = l * (l + 1); X = n**2 - k * lam; V = 1 + 2 * k
E6 = 3 * X**4 + 12 * k * X**3 + (12 * k**2 - 10 * V * n**2) * X**2 + 4 * V * (2 - 3 * k) * n**2 * X + V * n**2 * (3 * V * n**2 - 4)
P = Poly(expand(E6), l)
print("degree in l:", P.degree())
lead4 = simplify(P.coeff_monomial(l**4)) if P.degree() == 4 else None
print("coefficient of l^4:", factor(lead4), " expected:", factor(k**2 * (4 * b**2 - 3 * V) * (12 * b**2 - V)))
print("match:", simplify(lead4 - k**2 * (4 * b**2 - 3 * V) * (12 * b**2 - V)) == 0)

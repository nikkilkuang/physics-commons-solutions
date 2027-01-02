"""Exact check of the width threshold on the hyperbolic cylinder (one closed geodesic, d = 0).

Metric g = dr^2 + cosh(r)^2 dtheta^2, theta in R/(l Z), m in (2 pi/l) Z.
(1) -Delta_g (cosh^{-1/2} v e^{i m theta}) = cosh^{-1/2} e^{i m theta} (-v'' + (1/4 + (m^2+1/4) sech^2) v).
(2) v = cosh(r)^{i lam} solves -v'' + (m^2+1/4) sech^2 v = lam^2 v if and only if lam^2 + i lam = m^2 + 1/4,
    that is lam = +-m - i/2; v behaves like a constant times e^{i lam |r|} at both ends, so it is outgoing.
So Im lam = -1/2 is attained. With z = h^2 (lam^2 + 1/4) and h Re lam = 1, Im z / h -> 2 Im lam = -1, which is
-|P_1(1)|/2 for P_1(s) = 2 (delta - s), delta = 0.
"""
import sympy as sp

r, th = sp.symbols('r theta', real=True)
m, h = sp.symbols('m h', positive=True)
lam = sp.symbols('lambda')
v = sp.Function('v')(r)

u = sp.cosh(r) ** sp.Rational(-1, 2) * v * sp.exp(sp.I * m * th)
lap = sp.diff(sp.cosh(r) * sp.diff(u, r), r) / sp.cosh(r) + sp.diff(u, th, 2) / sp.cosh(r) ** 2
rhs = (-sp.diff(v, r, 2) + (sp.Rational(1, 4) + (m ** 2 + sp.Rational(1, 4)) / sp.cosh(r) ** 2) * v)
d1 = sp.simplify((-lap * sp.sqrt(sp.cosh(r)) * sp.exp(-sp.I * m * th) - rhs).rewrite(sp.exp))
print('(1) conjugated Laplacian, difference:', d1)
assert d1 == 0

w = sp.cosh(r) ** (sp.I * lam)
res = sp.simplify(((-sp.diff(w, r, 2) + (m ** 2 + sp.Rational(1, 4)) / sp.cosh(r) ** 2 * w - lam ** 2 * w) / w
                   * sp.cosh(r) ** 2).rewrite(sp.exp))
print('(2) residual times cosh^2:', sp.factor(res))
assert sp.simplify(res - (m ** 2 + sp.Rational(1, 4) - lam ** 2 - sp.I * lam)) == 0
sol = sp.solve(m ** 2 + sp.Rational(1, 4) - lam ** 2 - sp.I * lam, lam)
print('    lambda =', sol)
assert {sp.simplify(s) for s in sol} == {m - sp.I / 2, -m - sp.I / 2}

z = h ** 2 * ((m - sp.I / 2) ** 2 + sp.Rational(1, 4))
print('(3) z at h = 1/m:', sp.expand(z.subs(h, 1 / m)), '; Im z / h =', sp.simplify(sp.im(sp.expand(z.subs(h, 1 / m))) * m))
assert sp.simplify(sp.im(sp.expand(z.subs(h, 1 / m))) * m + 1) == 0
print('OK')

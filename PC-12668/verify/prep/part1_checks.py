"""Exact checks of the algebra stated in Part I of proof.md (Theorem B and the sign discussion).

Added during preparation of this submission (not a program of the run, not one of the review's). It re-derives
nothing new: it checks, with exact rational arithmetic in SymPy, identities that follow from the definitions in
derivations.md (Part II): c0 of §1 (which is (6.2) of Chen-de Rham-Tolley, arXiv:2408.05549), J of the summary,
the lifting potential (1)-(2), the single-quartic ray (487), the Gauss-Bonnet variant of §28, and the warp of (4).
"""
import sympy as sp

c = sp.symbols('c1:9')
c1, c2, c3, c4, c5, c6, c7, c8 = c
R = sp.Rational
c0 = (c1 + 11*c2 + 31*c3)/2 + 3*c4 + 6*(c5 + c6) + 9*(2*c7 + c8)       # derivations §1 = CdRT (6.2)
J = c0 + 7*c3 - 3*c6                                                       # derivations, summary

print('Coefficient sign identities')
bracket = (c1 + 11*c2 + 59*c3)/2 + 3*c4 + 6*c5 + 9*(2*c7 + c8)
assert sp.expand(c0 - 2*J + bracket) == 0
print('  c0 - 2J = -[(c1+11c2+59c3)/2 + 3c4 + 6c5 + 9(2c7+c8)]: exact')
basis = {c1: 0, c2: 0, c4: 0, c5: 0}
assert sp.expand(J.subs(basis) - (c0.subs(basis) + R(59, 2)*c3 + 9*(2*c7 + c8))/2) == 0
print('  with c1=c2=c4=c5=0: J = (c0 + 59c3/2 + 9(2c7+c8))/2: exact')
coeffs = sp.Poly(sp.expand(J), *c).coeffs()
assert all(x > 0 for x in coeffs)
print('  J =', sp.expand(J), '; all coefficients positive:', all(x > 0 for x in coeffs),
      '-> J < 0 needs at least one negative c_i')

print('Lifting potential (1) against the coefficients printed by solution/lifting.py')
z, s = sp.symbols('z s')
lin = 8*(2*c1*z + 22*c2*z + 62*c3*z + 12*c4*z + 24*c5*z + 24*c6*z + 72*c7*z + 36*c8*z + s)
quad = 32*z*(c1 + 11*c2 + 45*c3 + 6*c4 + 12*c5 + 6*c6 + 36*c7 + 18*c8)/5
delta = s + 4*z*c0
assert sp.expand(lin - 8*delta) == 0 and sp.expand(quad - R(64, 5)*z*J) == 0
print('  X coefficient = 8 delta, X^2 coefficient = (64/5) z J, delta = s + 4 z c0: exact')
X, eps = sp.symbols('X epsilon', positive=True)
W = 8*delta*X + R(64, 5)*z*J*X**2
Xs = sp.solve(sp.diff(W, X), X)
assert len(Xs) == 1 and sp.simplify(Xs[0] + 5*delta/(16*z*J)) == 0
print('  dW/dX = 0 at X* = -5 delta/(16 z J); X* > 0 with delta > 0 iff z J < 0')

print('Single-(F^2)^2 ray (487): only c7 nonzero, a = alpha/r0^2 = 8 z c7 = -10 eps/171, s = eps')
ray = {c1: 0, c2: 0, c3: 0, c4: 0, c5: 0, c6: 0, c8: 0}
a = -R(10, 171)*eps
c7v = a/(8*z)
d_ray = sp.simplify(delta.subs(ray).subs({c7: c7v, s: eps}))
zJ = sp.simplify((z*J).subs(ray).subs(c7, c7v))
assert d_ray == R(9, 19)*eps and zJ == -R(5, 38)*eps
Xstar = sp.simplify(-5*d_ray/(16*zJ))
assert Xstar == R(9, 8)
t = sp.symbols('t', positive=True)
ksol = [v for v in sp.solve(sp.Eq((sp.Symbol('k')**2 + sp.Symbol('k')**-2)/2 - 1, Xstar), sp.Symbol('k')) if v.is_positive and v > 1]
assert ksol == [2]
print('  delta = 9 eps/19, z J = -5 eps/38 (< 0: CdRT c < 0), X* = 9/8, k = e^t = 2 (t = log 2): exact')
print('  round upper exponent -(2/3) delta =', -R(2, 3)*d_ray)

print('Metric (4) at k = 2: time warp B = r^2 p^2/4 with p = k x + (1-x)/k, 0 <= x <= 1')
k = sp.Integer(2)
pmax, pmin = k, 1/k
print('  B_max/B_min = (p_max/p_min)^2 =', (pmax/pmin)**2, '= k^4; at k = 2 the ratio is 16:', (pmax/pmin)**2 == 16)

print('Gauss-Bonnet variant (derivations §28): c1 = c3 = beta, c2 = -4 beta, plus the quartic c7')
beta = sp.symbols('beta')
gb = {c1: beta, c2: -4*beta, c3: beta, c4: 0, c5: 0, c6: 0, c8: 0}
assert sp.expand(c0.subs(gb) - (-6*beta + 18*c7)) == 0 and sp.expand(J.subs(gb) - (beta + 18*c7)) == 0
b_, a_ = sp.symbols('b a', real=True)     # b = 2 alpha_G/r^2 = 4 z beta, a = 8 z c7
print('  c0 = -6 beta + 18 c7, J = beta + 18 c7, i.e. 4zc0 = -6b + 9a, 4zJ = b + 9a: exact')
# c0 > 0 and J < 0  =>  9a > 6b and b + 9a < 0  =>  7b < b + 9a < 0  =>  b < 0
assert sp.simplify((b_ + 9*a_) - (7*b_) - (9*a_ - 6*b_)) == 0
print('  c0 > 0 and J < 0 imply 7b < b + 9a < 0, so b < 0: a negative Gauss-Bonnet coefficient')
zc0_gb = sp.simplify((-6*(-s) + 9*(-R(61, 171)*s))/4)
zJ4_gb = sp.simplify(-s + 9*(-R(61, 171)*s))
Xs_gb = sp.simplify(-5*(s + 4*zc0_gb)/(4*zJ4_gb))          # X* = -5 delta/(16 zJ), delta = s + 4 z c0
assert zc0_gb == R(53, 76)*s and zJ4_gb == -R(80, 19)*s and Xs_gb == R(9, 8)
print('  example of §28: b = -s, a = -61 s/171 gives z c0 =', zc0_gb, 'and 4zJ =', str(zJ4_gb) + '; X* =', Xs_gb)

print('BF bound on unit AdS2: lambda = gamma(gamma+1) < -1/4 gives complex gamma with real part -1/2')
g = sp.symbols('gamma')
lam = R(-12195995, 10**7)
roots = sp.solve(sp.Eq(g*(g + 1), lam), g)
assert all(sp.re(r) == -R(1, 2) and sp.im(r) != 0 for r in roots)
print('  at lambda = -1.2195995: gamma = -1/2 +- i*%.6f' % float(abs(sp.im(roots[0]))))
print('All Part I algebra checks passed.')

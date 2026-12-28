"""Numbers quoted in proof.md Part I, README.md and issue.md that the run's programs do not print.
Written during the preparation of this submission (not a program of the run). Exact arithmetic (sympy).
Units: AdS radius 1; eps = GE, j = GJ, q = eps - j, s = GS/pi = A/4pi, f(q) = (sqrt(1+16q^2)-1)/2 (core value)."""
import sympy as sp

ok = True


def check(name, cond, info=''):
    global ok
    ok &= bool(cond)
    print(('PASS  ' if cond else 'FAIL  ') + name + ('   [' + info + ']' if info else ''))


q, j, s, A, t = sp.symbols('q j s A t', positive=True)
f = (sp.sqrt(1 + 16*q**2) - 1)/2
eps = q + j
U = (eps**2 - j**2)/eps                                       # Theorem A (ii): s <= (eps^2 - j^2)/eps, i.e. S <= pi (E^2 - J^2)/E

print('--- Theorem A (ii) at large spin and the size of the gap')
check('(eps^2 - j^2)/eps = q(q+2j)/(q+j), increasing in j, with limit 2q for j -> oo at fixed q',
      sp.simplify(U - q*(q + 2*j)/(q + j)) == 0 and sp.simplify(sp.diff(U, j) - q**2/(q + j)**2) == 0 and sp.limit(U, j, sp.oo) == 2*q)
gap = 2*q - f
check('gap 2q - f(q) increases (d/dq = 2 - 8q/sqrt(1+16q^2) > 0) from 0 to 1/2; times pi/G this is the additive gap pi/(2G)',
      sp.simplify(sp.diff(gap, q) - (2 - 8*q/sp.sqrt(1 + 16*q**2))) == 0 and gap.subs(q, 0) == 0 and sp.limit(gap, q, sp.oo) == sp.Rational(1, 2))
sol = sp.solve(sp.Eq(gap, f), q)
check('the gap exceeds the core value f(q) exactly for q < 1/3 (2q - f = f only at q = 1/3)', sol == [sp.Rational(1, 3)] and gap.subs(q, sp.Rational(1, 10)) > f.subs(q, sp.Rational(1, 10)))
check('the additive gap pi/(2G) equals the core value pi f/G at q = sqrt(3)/4 = %.3f' % float(sp.sqrt(3)/4), sp.simplify(f.subs(q, sp.sqrt(3)/4) - sp.Rational(1, 2)) == 0)
rat = {qq: 2*qq/f.subs(q, qq) for qq in (sp.Rational(1, 10), sp.Rational(1, 5), sp.Integer(1))}
txt = ', '.join('q = %s: %.4f' % (qq, float(v)) for qq, v in rat.items())
check('upper bound / core value at large spin, 2q/f(q), rounds to 5.2, 2.9, 1.3 at q = 0.1, 0.2, 1', [round(float(v), 1) for v in rat.values()] == [5.2, 2.9, 1.3], txt)

print('--- Theorem B')
lam = sp.symbols('lambda', positive=True)
bound = A*sp.sqrt((1 + lam)*(1 + lam/3))                     # 8 pi G |J| <= bound, lambda = -Lambda A/4pi
g = s/2*sp.sqrt((1 + s)*(1 + 3*s))
check('Lambda = -3 (AdS radius 1): lambda = 3s and the bound reads j <= g(s) = (s/2) sqrt((1+s)(1+3s))',
      sp.simplify(bound.subs({A: 4*sp.pi*s, lam: 3*s})/(8*sp.pi) - g) == 0)
check('lambda = 0 (Lambda = 0): the bound is 8 pi G |J| <= A', bound.subs(lam, 0) == A)
check('form of the trial-function bound: min over t > 0 of (P + tR)^2/t is 4PR at t = P/R (P = 1+lambda, R = 1+lambda/3)',
      sp.simplify(((1 + lam + t*(1 + lam/3))**2/t).subs(t, (1 + lam)/(1 + lam/3)) - 4*(1 + lam)*(1 + lam/3)) == 0)

print('--- Theorem E (i)')
check('s >= 9/7 is A >= 36 pi/7 (A = 4 pi s)', sp.Rational(9, 7)*4*sp.pi == 36*sp.pi/7)
print('ALL PASS' if ok else 'SOME CHECK FAILED')

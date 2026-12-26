"""Reduce the Einstein equations from derive_hartle.py to the l=2 radial system and compare with
(i) the run's Eq. (25) in dimensionless variables, and (ii) the run's Eq. (24) and comparison sources (26)."""
import pickle, sys
import sympy as sp

eps = sp.Symbol('eps')
r, th = sp.symbols('r theta', positive=True)
Om = sp.Symbol('Omega')
F = lambda n: sp.Function(n)(r)
nu, m, w, h0, h2, m0, m2, k2, p0s, p2s, rho, p, drhodp = [F(n) for n in
    'nu m w h0 h2 m0 m2 k2 p0s p2s rho p drhodp'.split()]
EQ = pickle.load(open(sys.argv[1], 'rb'))['EQ']
x = sp.Symbol('x')

def order(e, k):
    return sp.expand(e).coeff(eps, k)

# background substitutions
nup = 2*(m + 4*sp.pi*r**3*p)/(r*(r - 2*m))
pp = -(rho + p)*nup/2
sub0 = {}
def bg(e):
    e = e.subs(sp.Derivative(nu, (r, 2)), sp.diff(nup, r))
    e = e.subs(sp.Derivative(m, (r, 2)), sp.diff(4*sp.pi*r**2*rho, r))
    e = e.subs(sp.Derivative(nu, r), nup).subs(sp.Derivative(m, r), 4*sp.pi*r**2*rho)
    e = e.subs(sp.Derivative(p, r), pp)
    e = e.subs(sp.Derivative(nu, r), nup).subs(sp.Derivative(m, r), 4*sp.pi*r**2*rho)
    return e

def angular(e):
    e = e.subs(sp.cos(th), x).subs(sp.sin(th), sp.sqrt(1 - x**2))
    return sp.simplify(e)

# zeroth order
for (i, j) in [(0, 0), (1, 1), (2, 2)]:
    z0 = sp.simplify(bg(order(EQ[i, j], 0)))
    print('order0', i, j, z0)

# first order frame dragging
e1 = sp.simplify(bg(order(EQ[0, 3], 1)))
print('order1 t-phi:', sp.factor(e1))
wpp = sp.solve(e1, sp.Derivative(w, (r, 2)))
print('number of solutions', len(wpp))
wpp = wpp[0]
e1b = sp.simplify(bg(order(EQ[3, 0], 1)))
print('order1 phi-t:', sp.factor(e1b))

def full(e):
    e = bg(e)
    e = e.subs(sp.Derivative(w, (r, 2)), wpp)
    e = bg(e)
    return e

# second order components
comp = {}
for (i, j) in [(0, 0), (1, 1), (2, 2), (3, 3), (1, 2), (2, 1)]:
    e2 = full(order(EQ[i, j], 2))
    e2 = angular(e2)
    comp[(i, j)] = e2
    print('order2', (i, j), 'computed', flush=True)

# theta-theta minus phi-phi: should be proportional to (1-x^2)
dthph = sp.factor(sp.simplify(comp[(2, 2)] - comp[(3, 3)]))
print('G^th_th - G^ph_ph =', dthph)
eq_alg = sp.simplify(dthph/(1 - x**2))
print('x-dependence check:', sp.simplify(sp.diff(eq_alg, x)))
eq_alg = sp.simplify(eq_alg)
# r-theta: proportional to x*sqrt(1-x^2)
rth = sp.simplify(comp[(1, 2)])
print('G^r_th =', sp.factor(rth))
eq_rth = sp.simplify(rth/(x*sp.sqrt(1 - x**2)))
print('x-dependence check rth:', sp.simplify(sp.diff(eq_rth, x)))

# P2 parts of the scalar equations: write as a0 + a2 x^2
def p2part(e):
    e = sp.expand(sp.simplify(e))
    poly = sp.Poly(e, x)
    assert poly.degree() <= 2, poly.degree()
    a2 = poly.coeff_monomial(x**2)
    assert sp.simplify(poly.coeff_monomial(x)) == 0
    # a0 + a2 x^2 = (a0 + a2/3) + (2 a2/3) P2
    return sp.simplify(2*a2/3)
eq_rr = p2part(comp[(1, 1)])
eq_tt = p2part(comp[(0, 0)])
pickle.dump({'alg': eq_alg, 'rth': eq_rth, 'rr': eq_rr, 'tt': eq_tt, 'wpp': wpp},
            open(sys.argv[2], 'wb'))
print('saved')

"""Eliminate m2, p2* and compare the derived l=2 system with the run's Eq. (25)."""
import pickle, sys
import sympy as sp

r = sp.Symbol('r', positive=True)
Om = sp.Symbol('Omega')
F = lambda n: sp.Function(n)(r)
nu, m, w, h2, m2, k2, p2s, rho, p, drhodp = [F(n) for n in 'nu m w h2 m2 k2 p2s rho p drhodp'.split()]
D = pickle.load(open(sys.argv[1], 'rb'))
alg, rth, rr, tt = D['alg'], D['rth'], D['rr'], D['tt']

H1, K1 = sp.symbols('H1 K1')  # placeholders for h2', k2'
def ph(e):
    return e.subs({sp.Derivative(h2, r): H1, sp.Derivative(k2, r): K1})

m2sol = sp.solve(alg, m2)[0]
print('m2 =', sp.simplify(m2sol))
# Euler first integral for rigid rotation: p* = -h + (1/2) e^{-nu} r^2 sin^2(th) wbar^2 + const
# sin^2 = 2/3 (1 - P2)  ->  p2* = -h2 - (1/3) e^{-nu} r^2 wbar^2
p2sol = -h2 - sp.Rational(1, 3)*sp.exp(-nu)*r**2*(Om - w)**2
eqs = [ph(rth).subs(m2, m2sol), ph(rr).subs({m2: m2sol, p2s: p2sol})]
print('rr contains second derivs?', ph(rr).has(sp.Derivative(h2, (r, 2))), ph(rr).has(sp.Derivative(k2, (r, 2))))
sol = sp.solve(eqs, [H1, K1], dict=True)
assert len(sol) == 1
dh2 = sp.simplify(sol[0][H1]); dk2 = sp.simplify(sol[0][K1])

# dimensionless variables of the run
c, z, t = m/r, 4*sp.pi*r**2*p, 4*sp.pi*r**2*rho
b = 1 - 2*c; d = c + z; Y = t + z
j = sp.exp(-nu/2)*sp.sqrt(b)
wb = Om - w
nup = 2*(m + 4*sp.pi*r**3*p)/(r*(r - 2*m))
def bg(e):
    e = e.subs(sp.Derivative(nu, r), nup).subs(sp.Derivative(m, r), 4*sp.pi*r**2*rho)
    return e
jp = bg(sp.diff(j, r))
K = r**4*j**2*sp.diff(wb, r)**2/36
S2 = -sp.Rational(2, 3)*r**3*j*jp*wb**2
S = 6*K + S2
h = h2; v = -(h2 + k2)
gamma = -2*d/b + (Y - 2*c)/d
rhs_h = gamma*h + 2*v/d + (d/b)*S + (S - 12*K)/(2*d)
rhs_v = 2*(d/b)*h - (1 + d/b)*S
res_h = sp.simplify(r*dh2 - rhs_h)
res_v = sp.simplify(-r*(dh2 + dk2) - rhs_v)
print('residual h-equation (25):', res_h)
print('residual v-equation (25):', res_v)
# Also report Hartle-style forms
v2p = sp.simplify(dh2 + dk2)
print('dv2/dr (v2=h2+k2) =', sp.collect(sp.expand(v2p), [h2, k2]))
# check against the common textbook form with factor -2 nu' h2
alt = -2*nup*h2 + (1/r + nup/2)*(-sp.Rational(1, 3)*r**3*sp.diff(j**2, r)*wb**2 + sp.Rational(1, 6)*j**2*r**4*sp.diff(wb, r)**2)
print('v2p minus (-2 nu_prime h2 + ...):', sp.simplify(v2p - bg(alt)))
alt2 = -nup*h2 + (1/r + nup/2)*(-sp.Rational(1, 3)*r**3*sp.diff(j**2, r)*wb**2 + sp.Rational(1, 6)*j**2*r**4*sp.diff(wb, r)**2)
print('v2p minus (-nu_prime h2 + ...):', sp.simplify(v2p - bg(alt2)))
pickle.dump({'dh2': dh2, 'dk2': dk2, 'm2': m2sol}, open(sys.argv[2], 'wb'))

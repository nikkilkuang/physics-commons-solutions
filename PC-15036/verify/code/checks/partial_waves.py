"""Relation between the worldline coefficients lambda_E, lambda_B and graviton scattering (solution.md, Sec. 9), checked symbolically.
Action S = (1/4) int dt (lE E^2 + lB B^2);  E_ij = R_0i0j = -h_ij''/2 (TT gauge),  Q_ij = -lE E_ij;  radiation field h_ij^TT = (2G/r) Q''_ij^TT(t-r)."""
import sympy as sp
th, w, G, lE, lB, r = sp.symbols('theta omega G lambda_E lambda_B r', positive=True); I = sp.I; c, s = sp.cos(th), sp.sin(th)
def pol(n1, n2, h): v = (n1+h*I*n2)/sp.sqrt(2); return v*v.T                    # helicity tensor e_i e_j, e=(e1 + i h e2)/sqrt2
inc = {h: pol(sp.Matrix([1, 0, 0]), sp.Matrix([0, 1, 0]), h) for h in (1, -1)}   # incoming along z
out = {h: pol(sp.Matrix([c, 0, -s]), sp.Matrix([0, 1, 0]), h) for h in (1, -1)}   # outgoing in the xz plane
n0, n1 = sp.Matrix([0, 0, 1]), sp.Matrix([s, 0, c]); dot = lambda A, B: sp.simplify(sum(sp.conjugate(A[i])*B[i] for i in range(9)))
def curl(n, e):                                                                  # B_ij = eps_ikl n_k E_lj for a plane wave along n (duality rotation)
    return sp.Matrix(3, 3, lambda i, j: sum(sp.LeviCivita(i, k, l)*n[k]*e[l, j] for k in range(3) for l in range(3)))
# electric: h_out = (2G/r)(-w^2)(-lE)(w^2/2) e_in ; magnetic: the same with the dual tensors of both waves
f = lambda a, b: sp.simplify(sp.expand_trig(G*w**4*(lE*dot(out[b], inc[a])+lB*dot(curl(n1, out[b]), curl(n0, inc[a])))))
fpp, fpm = f(1, 1), f(1, -1); print('f_++ =', sp.factor(fpp), '   f_+- =', sp.factor(fpm))
assert sp.simplify(fpp-G*w**4*(lE+lB)*((1+c)/2)**2) == 0 and sp.simplify(fpm-G*w**4*(lE-lB)*((1-c)/2)**2) == 0
from sympy.physics.quantum.spin import Rotation
d22, d2m = [sp.simplify(Rotation.d(2, 2, m, th).doit()) for m in (2, -2)]; assert sp.simplify(d22-((1+c)/2)**2) == 0 and sp.simplify(d2m-((1-c)/2)**2) == 0
# partial waves: f_++ = sum (2l+1)/(4 i w) [e^{2i dE}+e^{2i dB}-2] d^l_22 , f_+- = sum (2l+1)/(4 i w)[e^{2i dE}-e^{2i dB}] d^l_2-2
dE, dB = sp.Rational(2, 5)*G*w**5*lE, sp.Rational(2, 5)*G*w**5*lB
assert sp.simplify(sp.Rational(5, 2)/w*(dE+dB)*d22-fpp) == 0 and sp.simplify(sp.Rational(5, 2)/w*(dE-dB)*d2m-fpm) == 0; print('delta_2^X = (2/5) G w^5 lambda_X : reproduces both helicity amplitudes')
# normalisation from unitarity: Burke-Thorne radiation reaction Phi = (G/5) x_i x_j Q_ij^(5) -> E_ij^RR = (2G/5) Q_ij^(5), Q ~ e^{-i w t}
Q, E0 = sp.symbols('Q E0'); ERR = sp.Rational(2, 5)*G*(-I*w)**5*Q; sol = sp.solve(Q+lE*(E0+ERR), Q)[0]; t = sp.simplify(sol/(-lE*E0)); print('response with radiation reaction  Q/(-lambda E0) =', t)
assert sp.simplify(t-1/(1-I*dE)) == 0; print('  = 1/(1 - i tan delta) with tan delta = (2/5) G w^5 lambda_E : elastic unitarity holds with the same normalisation')
sig = sp.integrate(sp.expand((fpp**2+fpm**2)*2*sp.pi*s), (th, 0, sp.pi)); assert sp.simplify(sig-sp.Rational(1, 2)*4*sp.pi*5/w**2*(dE**2+dB**2)) == 0; print('cross-section from |f|^2 equals the partial-wave sum:', sp.factor(sig))
# numbers
hb, rh, M = sp.symbols('hbar r_h M', positive=True); CE, CB = sp.Rational(2056, 225), sp.Rational(8, 15)
for nm, C in (('E', CE), ('B', CB)): b = C/(4*sp.pi); print('C_%s = %s: beta/(hbar r_h^3) = %s = %.5f ; delta_2 coefficient C/(10 pi) = %.5f' % (nm, C, b, b, C/(10*sp.pi)))
print('d k2/d ln mu = (3/2) beta/(r_h^2/G...) =', sp.nsimplify(sp.Rational(3, 2)*CE/(4*sp.pi)), '= %.5f (l_pl/r_h)^2' % (sp.Rational(3, 2)*CE/(4*sp.pi)), '; C_E+C_B =', CE+CB, ' C_E-C_B =', CE-CB)
x, y, z, d = sp.symbols('x y z d', positive=True); Phi = -G*M/sp.sqrt(x**2+y**2+(z-d)**2); X = (x, y, z)
E2 = sum(sp.diff(Phi, a, b)**2 for a in X for b in X).subs({x: 0, y: 0, z: 0}); print('tide of a static mass at distance d: E_ijE_ij =', sp.simplify(E2))

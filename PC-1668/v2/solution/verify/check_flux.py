"""Check 7 (Lemma 6.1: the charges of the lighter end are (-1, 0) per unit of epsilon). The flux of the Kerr family derivative d/d eps at mass 1 - eps, spin parameter
a = (3/5)/(1 - eps) (fixed a m), through the sphere S_r, for the two KIDs. Exact in r, z with sympy where possible, and
a 30-digit quadrature in z at several radii."""
import sympy as sp
import mpmath as mp
r, z, m, a, ep = sp.symbols('r z m a epsilon', positive=True)
Sig = r**2+a**2*z**2; Del = r**2-2*m*r+a**2; S2 = 1-z**2; D = (r**2+a**2)**2-a**2*Del*S2
beta = -2*m*a*r/D
# P^r_phi = sqrt(g) K^r_phi = -D^2 (1-z^2) d_r beta/(2 Sigma^2)
Prphi = sp.simplify(-D**2*S2*sp.diff(beta, r)/(2*Sig**2))
spin = sp.simplify(sp.integrate(sp.series(sp.expand(sp.cancel(Prphi.subs(r, 1/ep))), ep, 0, 1).removeO(), (z, -1, 1))/4)
print("spin p = (1/8 pi) int P^r_phi dz dphi, from r -> infinity:", spin, "; equals -a m:", sp.simplify(spin+a*m) == 0)
f = sp.lambdify((r, z, m, a), Prphi, 'mpmath'); mp.mp.dps = 30
spins = [mp.quad(lambda t: f(mp.mpf(R), t, 1, mp.mpf(3)/5), [-1, 0, 1])/4 for R in ('1.81', '3', '20')]
print("   the same at r = 1.81, 3, 20 (m = 1, a = 3/5):", [mp.nstr(q, 15) for q in spins], all(abs(q+mp.mpf(3)/5) < mp.mpf(10)**(-18) for q in spins))
# mass component: flux B^r/(16 pi) with (N, beta d_phi), variation h = d g/d eps, p = d P/d eps
A1, A2, G3 = Sig/Del, Sig/S2, D*S2/Sig
N = sp.sqrt(Sig*Del/D)
sub = lambda f: sp.diff(f.subs({m: 1-ep, a: sp.Rational(3, 5)/(1-ep)}), ep).subs(ep, 0)
at0 = lambda f: f.subs({m: 1, a: sp.Rational(3, 5)})
h1, h2, h3, dPr = sub(A1), sub(A2), sub(G3), sub(Prphi)
g1, g2, g3, n0, be0 = at0(A1), at0(A2), at0(G3), at0(N), at0(beta)
trh = h1/g1+h2/g2+h3/g3
# for diagonal h: (div h)_r = d_r(h1/g1) + (h1/g1) d_r ln sqrt(g) - (1/2) sum_i h_ii d_r g_ii/g_ii^2
sg = sp.sqrt(g1*g2*g3)
divh = sp.diff(h1/g1, r)+h1/g1*sp.diff(sp.log(sg), r)-(h1*sp.diff(g1, r)/g1**2+h2*sp.diff(g2, r)/g2**2+h3*sp.diff(g3, r)/g3**2)/2
Br = sg/g1*(n0*(divh-sp.diff(trh, r))-h1/g1*sp.diff(n0, r)+trh*sp.diff(n0, r))+2*be0*dPr
fB = sp.lambdify((r, z), Br, 'mpmath'); fd = sp.lambdify((r, z), dPr, 'mpmath')
for R in ('1.81', '3', '20', '1000'):
    R = mp.mpf(R)
    F1, F2 = mp.quad(lambda t: fB(R, t), [-1, -0.5, 0, 0.5, 1])/8, mp.quad(lambda t: fd(R, t), [-1, -0.5, 0, 0.5, 1])/4
    print(f"r = {mp.nstr(R, 5):>6}: flux/(16 pi) of (N, beta d_phi) =", mp.nstr(F1, 18), "; flux/(8 pi) of (0, d_phi) =", mp.nstr(F2, 5),
          "; equal to -1 and 0 within 1e-18:", bool(abs(F1+1) < mp.mpf(10)**(-18) and abs(F2) < mp.mpf(10)**(-18)))

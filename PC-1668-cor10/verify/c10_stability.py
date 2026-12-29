"""The first effect in the proof of Corollary 10.1, recomputed from the 3-metric alone (written during the preparation of
this submission; not by the run). Exact computer algebra.

The Kerr slice t_BL = 0 (M = 1, a = 3/5) near its bifurcation sphere S, in the coordinates (s, z, phi) with r = r_+ + s^2
(Section 2.2 of solution.md):  g = 4 Sigma/(r - r_-) ds^2 + Sigma/(1 - z^2) dz^2 + D (1 - z^2)/Sigma dphi^2.
 - S = {s = 0} is totally geodesic; |d_s| = 2 v/sqrt(r_+ - r_-) at s = 0, v = sqrt(Sigma(r_+, z));
   d_s H(S_{r_+ + s^2}) at s = 0 is sqrt((r_+ - r_-)/Sigma) d_r D/(2D), as used in Section 10 with (7.1).
 - Ric(nu, nu) at S directly from the Christoffel symbols of g (no Gauss equation, no constraint equation), the Laplacian
   of v on S, and the Jacobi operator L v = -Lap_S v - (Ric(nu,nu) + |A|^2) v with |A| = 0.
 - L v equals h = (r_+ - r_-)/(2 sqrt(Sigma)) d_r D/(2D) at r_+ identically in z, and h > 0."""
import sympy as sp
import mpmath as mp

s, z, phi, R = sp.symbols('s z phi R', real=True)
m = sp.Integer(1); a = sp.Rational(3, 5); rp = sp.Rational(9, 5); rm = sp.Rational(1, 5)
r = rp + s**2
Sig = r**2 + a**2*z**2
Dl = r**2 - 2*m*r + a**2
D = (r**2 + a**2)**2 - a**2*Dl*(1 - z**2)
X = [s, z, phi]
g = sp.diag(4*Sig/(r - rm), Sig/(1 - z**2), D*(1 - z**2)/Sig)
gi = sp.diag(*[1/g[i, i] for i in range(3)])
print("Delta = s^2 (r - r_-):", sp.expand(Dl - s**2*(r - rm)) == 0, "; A_1 dr^2 = 4 Sigma ds^2/(r - r_-):",
      sp.cancel(Sig/Dl*(2*s)**2 - g[0, 0]) == 0)

Gam = [[[sum(gi[k, l]*(sp.diff(g[l, i], X[j]) + sp.diff(g[l, j], X[i]) - sp.diff(g[i, j], X[l])) for l in range(3))/2
         for j in range(3)] for i in range(3)] for k in range(3)]
Rss = (sum(sp.diff(Gam[k][0][0], X[k]) for k in range(3)) - sum(sp.diff(Gam[k][0][k], X[0]) for k in range(3))
       + sum(Gam[k][k][l]*Gam[l][0][0] for k in range(3) for l in range(3))
       - sum(Gam[k][0][l]*Gam[l][0][k] for k in range(3) for l in range(3)))
ric_nn = sp.cancel(sp.together((Rss/g[0, 0]).subs(s, 0)))
tot_geod = all(sp.cancel(sp.diff(g[k, k], s).subs(s, 0)) == 0 for k in (1, 2))
print("S = {s = 0} is totally geodesic (d_s g_zz = d_s g_phiphi = 0 at s = 0, g diagonal):", tot_geod)

v = sp.sqrt(rp**2 + a**2*z**2)
q_zz = g[1, 1].subs(s, 0); q_pp = g[2, 2].subs(s, 0)
lap = sp.diff(sp.sqrt(q_zz*q_pp)/q_zz*sp.diff(v, z), z)/sp.sqrt(q_zz*q_pp)
Lv = -lap - ric_nn*v
DR = (R**2 + a**2)**2 - a**2*(R**2 - 2*m*R + a**2)*(1 - z**2)
D0 = DR.subs(R, rp); dD0 = sp.diff(DR, R).subs(R, rp)
h = (rp - rm)/(2*v)*dD0/(2*D0)
print("h(z) =", sp.factor(h))
print("L v - h =", sp.simplify(Lv - h), "->", sp.simplify(Lv - h) == 0)

sq = sp.sqrt(g[0, 0]); detg = g[0, 0]*g[1, 1]*g[2, 2]
H = sp.diff(sp.sqrt(detg)/sq, s)/sp.sqrt(detg)          # mean curvature of the spheres {s = const}, nu = d_s/|d_s|
print("|d_s| = 2 v/sqrt(r_+ - r_-) at s = 0:", sp.simplify(sq.subs(s, 0) - 2*v/sp.sqrt(rp - rm)) == 0)
print("d_s H at s = 0 equals sqrt((r_+ - r_-)/Sigma) d_r D/(2D):",
      sp.simplify(sp.diff(H, s).subs(s, 0) - sp.sqrt(rp - rm)/v*dD0/(2*D0)) == 0)
for zz in (0, sp.Rational(1, 2), sp.Rational(9, 10), 1):
    print(f"z = {zz}: L v = {sp.N(Lv.subs(z, zz), 15)}, h = {sp.N(h.subs(z, zz), 15)}, -Ric(nu,nu) = {sp.N(-ric_nn.subs(z, zz), 10)}")
hz = sp.lambdify(z, h, 'mpmath')
vals = [hz(mp.mpf(k)/100) for k in range(-100, 101)]
print("min and max of h on z = -1, -0.99, ..., 1:", mp.nstr(min(vals), 12), mp.nstr(max(vals), 12), "; all > 0:", all(x > 0 for x in vals))

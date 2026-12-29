"""The second effect B f in the proof of Corollary 10.1, recomputed (written during the preparation of this submission;
not by the run). Computer algebra.

Moving Sigma_0 with normal speed f changes the induced metric by g' = 2 f K (K = (1/2) L_n g). B f is the first variation
of the mean curvature of the fixed surface S = {s = 0} under g -> g + t 2 f K. Checks, for M = 1, a = 3/5:
 (i)  K of the slice t_BL = 0, computed as K_ij = N Gamma^t_ij from the Boyer-Lindquist metric, has only the components
      K_{r phi}, K_{z phi} and equals (2.6) (at sample points, 40 digits);
 (ii) for f = f(s, z, phi) arbitrary, B f = -2 K(nu, grad_S f) at s = 0 (symbolically, as an identity in f);
 (iii) hence B f = 0 for axisymmetric f."""
import sympy as sp

s, z, ph, t, tt = sp.symbols('s z phi t tt', real=True)
m = sp.Integer(1); a = sp.Rational(3, 5); rp = sp.Rational(9, 5); rm = sp.Rational(1, 5)

# (i) K from the 4-metric in BL coordinates (t, r, z, phi)
r = sp.Symbol('r', positive=True)
Sig = r**2 + a**2*z**2; Dl = r**2 - 2*m*r + a**2; D = (r**2 + a**2)**2 - a**2*Dl*(1 - z**2)
g4 = sp.zeros(4, 4)
g4[0, 0] = -1 + 2*m*r/Sig; g4[0, 3] = g4[3, 0] = -2*m*a*r*(1 - z**2)/Sig
g4[1, 1] = Sig/Dl; g4[2, 2] = Sig/(1 - z**2); g4[3, 3] = D*(1 - z**2)/Sig
X4 = [tt, r, z, ph]; g4i = g4.inv()
def Gam_t(i, j):
    return sum(g4i[0, l]*(sp.diff(g4[l, i], X4[j]) + sp.diff(g4[l, j], X4[i]) - sp.diff(g4[i, j], X4[l])) for l in range(4))/2
N = sp.sqrt(Sig*Dl/D); beta = -2*m*a*r/D; X2 = D*(1 - z**2)/Sig
K26 = {(1, 3): -X2*sp.diff(beta, r)/(2*N), (2, 3): -X2*sp.diff(beta, z)/(2*N)}
ok_i = True
for (rv, zv) in ((sp.Rational(2), sp.Rational(1, 3)), (sp.Rational(5, 2), sp.Rational(-7, 10)), (sp.Rational(19, 10), sp.Rational(0))):
    for i in (1, 2, 3):
        for j in (1, 2, 3):
            val = sp.N((N*Gam_t(i, j)).subs({r: rv, z: zv}), 40)
            ref = sp.N(sp.sympify(K26.get((min(i, j), max(i, j)), 0)).subs({r: rv, z: zv}), 40)
            ok_i = ok_i and abs(val - ref) < 1e-35
print("(i) N Gamma^t_ij = (2.6) at three points, all nine components:", ok_i)

# (ii) slice metric and K in (s, z, phi), r = r_+ + s^2
rs = rp + s**2
sub = {r: rs}
g = sp.diag(4*Sig.subs(sub)/(rs - rm), Sig.subs(sub)/(1 - z**2), (D*(1 - z**2)/Sig).subs(sub))
# N = sqrt(Sigma Delta/D) with Delta = s^2 (r - r_-) on M_+: write N = s sqrt(Sigma (r - r_-)/D), which is smooth across s = 0
Ns = s*sp.sqrt((Sig*(r - rm)/D).subs(sub))
print("    N = s sqrt(Sigma (r - r_-)/D) on M_+:", sp.simplify((N**2).subs(sub) - Ns**2) == 0)
Ksphi = sp.simplify(2*s*(-X2*sp.diff(beta, r)/(2*Ns)).subs(sub))
Kzphi = sp.simplify((-X2*sp.diff(beta, z)/(2*Ns)).subs(sub))
K = sp.zeros(3, 3); K[0, 2] = K[2, 0] = Ksphi; K[1, 2] = K[2, 1] = Kzphi
Kzphi = sp.factor(sp.simplify(Kzphi))
print("    K_{s phi} at s = 0:", sp.simplify(Ksphi.subs(s, 0)), "; K_{z phi} vanishes at s = 0:", Kzphi.subs(s, 0) == 0)
def sqfac(e):   # sqrt of a perfect square of a positive polynomial
    return e.replace(lambda u: u.is_Pow and u.exp == sp.Rational(1, 2), lambda u: sp.sqrt(sp.factor(u.base)))
f = sp.Function('f')(s, z, ph)
Y = [s, z, ph]
gt = g + t*2*f*K
gi0 = g.inv()
gti = gi0 - t*gi0*(2*f*K)*gi0          # inverse to first order in t
detg = g.det(); dett = detg*(1 + t*(gi0*(2*f*K)).trace())
nu = [gti[i, 0]/sp.sqrt(gti[0, 0]) for i in range(3)]
H = sum(sp.diff(sp.sqrt(dett)*nu[i], Y[i]) for i in range(3))/sp.sqrt(dett)
Bf = sp.diff(H, t).subs(t, 0).subs(s, 0)
Bf = sp.simplify(Bf.doit())
nu0 = [gi0[i, 0]/sp.sqrt(gi0[0, 0]) for i in range(3)]
# -2 K(nu, grad_S f): grad_S f = q^zz f_z d_z + q^phiphi f_phi d_phi, and K(nu, d_z) = nu^s K_sz = 0
target = sp.simplify((-2*nu0[0]*Ksphi*sp.diff(f, ph)/g[2, 2]).subs(s, 0).doit())
dif = sp.simplify(sqfac(sp.simplify(Bf - target)))
print("(ii) B f - (-2 K(nu, grad_S f)) at s = 0, f arbitrary:", dif, "->", dif == 0)
print("     B f =", sp.factor(sqfac(Bf)))
S_, Z_, P_ = sp.symbols('S_ Z_ P_')
Bfa = sp.simplify(Bf.subs(f.func, sp.Lambda((S_, Z_, P_), sp.Function('fa')(S_, Z_))).doit())
print("(iii) B f for axisymmetric f = fa(s, z):", Bfa, "->", Bfa == 0)

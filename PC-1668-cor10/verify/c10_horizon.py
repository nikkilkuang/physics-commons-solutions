"""Section 10 checked in ingoing Kerr coordinates (written during the preparation of this submission; not by the run).
Exact computer algebra (sympy) and 50-digit arithmetic (mpmath).

M = 1, a = 3/5. Coordinates (v, r, x, p): v advanced time, x = cos(theta), p the ingoing angle.
 1. The metric below is the Boyer-Lindquist Kerr metric under dv = dt + (r^2+a^2)/Delta dr, dp = dphi + a/Delta dr.
 2. {r = r_+} is null; grad r there is proportional to xi = d_v + Omega_H d_p; xi is a Killing field (the metric does not
    depend on v, p) and is orthogonal to the tangent space of {r = r_+}. For a general cut {r = r_+, v = W(x, q)}, with
    q = p - Omega_H v constant along the generators: the null second fundamental form g(nabla_A xi, e_B) vanishes (so theta
    along xi is 0 and the shear is 0), the area density in (x, q) does not depend on W, and the area is 4 pi (r_+^2 + a^2) = 72 pi/5.
    nabla_xi xi = kappa xi on the horizon. The numbers of the Corollary of Section 1 for A = 72 pi/5, J = 3/5, q = 0.
 3. theta_k of a cut v = const, k the other future null normal with g(xi, k) = -1, in closed form; -kappa sqrt(Sigma_+) theta_k
    equals h of Section 10 exactly.
 4. Finite eta, directly from a 3-metric: T = (U+V)/2 with V = e^{kappa v}, U = -e^{-kappa v} F(r), F = e^{2 kappa r_*}
    (Kruskal-type functions, regular at S). The slice {T = c} is v = v_c(r) = (1/kappa) log(c + sqrt(c^2 + F(r))); it meets the
    horizon in the cut v = v_c(r_+) = const. Its normal displacement from {T = 0} at S is eta sqrt(Sigma_+) + O(eta^2) for
    c = eta c_0, c_0 = sqrt(G(r_+) (r_+ - r_-))/2, G = F/(r - r_+), as in Section 10 (f = sqrt(Sigma_+) near S). The mean
    curvature H of the cut inside the slice is computed from the induced 3-metric alone; H/(eta h) -> 1."""
import sympy as sp
import mpmath as mp

v, r, x, p, t = sp.symbols('v r x p t', real=True)
M = sp.Integer(1); a = sp.Rational(3, 5)
rp = M + sp.sqrt(M**2 - a**2); rm = M - sp.sqrt(M**2 - a**2)
Sig = r**2 + a**2*x**2; Dl = r**2 - 2*M*r + a**2; s2 = 1 - x**2
Om = a/(rp**2 + a**2); kap = (rp - rm)/(2*(rp**2 + a**2))
print("r_+ =", rp, "; r_- =", rm, "; Omega_H =", Om, "; kappa =", kap)

G4 = sp.zeros(4, 4)   # order (v, r, x, p)
G4[0, 0] = -(1 - 2*M*r/Sig); G4[0, 1] = G4[1, 0] = 1
G4[0, 3] = G4[3, 0] = -2*M*a*r*s2/Sig; G4[1, 3] = G4[3, 1] = -a*s2
G4[2, 2] = Sig/s2; G4[3, 3] = s2*((r**2 + a**2)**2 - a**2*Dl*s2)/Sig
X = [v, r, x, p]
z0 = lambda e: sp.cancel(sp.together(e)) == 0

# 1. pullback to Boyer-Lindquist (t, r, x, phi)
Jac = sp.Matrix([[1, (r**2 + a**2)/Dl, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, a/Dl, 0, 1]])
gBL = Jac.T*G4*Jac
BL = sp.zeros(4, 4)
BL[0, 0] = -(1 - 2*M*r/Sig); BL[0, 3] = BL[3, 0] = -2*M*a*r*s2/Sig; BL[1, 1] = Sig/Dl; BL[2, 2] = Sig/s2
BL[3, 3] = s2*((r**2 + a**2)**2 - a**2*Dl*s2)/Sig
print("1. the ingoing metric pulls back to the Boyer-Lindquist metric:", all(z0(gBL[i, j] - BL[i, j]) for i in range(4) for j in range(4)))

# 2. the horizon
Gi = G4.inv(method='LU')
print("2. g^rr = Delta/Sigma:", z0(Gi[1, 1] - Dl/Sig))
Gih = Gi.subs(r, rp).applyfunc(sp.cancel); Gh = G4.subs(r, rp).applyfunc(sp.cancel)
ell = Gih[:, 1]
print("   grad r at r_+ is proportional to xi = d_v + Omega_H d_p:", z0(ell[1]) and z0(ell[2]) and z0(ell[3] - Om*ell[0]))
xi = sp.Matrix([1, 0, 0, Om])
print("   xi orthogonal to d_v, d_x, d_p at r_+:", all(z0((xi.T*Gh[:, j])[0]) for j in (0, 2, 3)))
# lowered Christoffel symbols Gamma_{l,ij} at r_+ (derivatives taken before r -> r_+)
dG = [G4.diff(X[k]) for k in range(4)]
def Gam_low(l, i, j):
    return sp.cancel(((dG[j][l, i] + dG[i][l, j] - dG[l][i, j])/2).subs(r, rp))
GL = [[[Gam_low(l, i, j) for j in range(4)] for i in range(4)] for l in range(4)]
# a general cut, written over the generators: v = W(x, q), p = q + Omega_H W(x, q), with (x, q) constant along each generator
# (q = p - Omega_H v is the corotating angle); tangent vectors e1 = d_x + W_x xi, e2 = d_p + W_q xi
Wx, Wq = sp.symbols('W_x W_q', real=True)   # first derivatives of W at the point
e1 = sp.Matrix([0, 0, 1, 0]) + Wx*xi; e2 = sp.Matrix([0, 0, 0, 1]) + Wq*xi; E = [e1, e2]
chi = sp.Matrix(2, 2, lambda A, B: sp.cancel(sum(GL[l][i][j]*E[A][i]*xi[j]*E[B][l] for l in range(4) for i in range(4) for j in range(4))))
print("   null second fundamental form along xi of a general cut v = W(x, q):", list(chi), "-> zero:", all(z0(c) for c in chi))
q = sp.Matrix(2, 2, lambda A, B: (E[A].T*Gh*E[B])[0])
detq = sp.factor(sp.cancel(q.det()))
print("   area density^2 of the cut in the generator coordinates (x, q):", detq, "; independent of W:", not (detq.has(Wx) or detq.has(Wq)))
area = 2*sp.pi*sp.integrate(sp.sqrt(detq), (x, -1, 1))
print("   area =", sp.simplify(area), "; equals 72 pi/5:", sp.simplify(area - 72*sp.pi/5) == 0)
# surface gravity: nabla_xi xi = kappa xi on r = r_+ (xi has constant components, so nabla_xi xi = Gamma(xi, xi)); with
# xi = kappa V d_V on the horizon (V = e^{kappa v}) this says that V is an affine parameter along the generators
acc = [sp.cancel(sum(Gih[k, l]*GL[l][i][j]*xi[i]*xi[j] for l in range(4) for i in range(4) for j in range(4))) for k in range(4)]
print("   nabla_xi xi = kappa xi on r = r_+, kappa = (r_+ - r_-)/(2 (r_+^2 + a^2)):", all(z0(acc[k] - kap*xi[k]) for k in range(4)))
A_area = 72*sp.pi/5; J_ = sp.Rational(3, 5)
print("   the numbers of the Corollary with A = 72 pi/5, J = 3/5, q = 0: A/(16 pi) =", A_area/(16*sp.pi), "; pi 4 J^2/A =",
      sp.pi*4*J_**2/A_area, "; sum =", A_area/(16*sp.pi) + sp.pi*4*J_**2/A_area, "; A/(4 pi) - 2 J =", A_area/(4*sp.pi) - 2*J_,
      "; as stated:", (A_area/(16*sp.pi), sp.pi*4*J_**2/A_area, A_area/(4*sp.pi) - 2*J_) == (sp.Rational(9, 10), sp.Rational(1, 10), sp.Rational(12, 5)))

# 3. theta_k of the cut v = const
beta = sp.cancel(Gih[0, 0]/(2*Gih[0, 1]))
kdn = sp.Matrix([-1, beta, 0, 0]); kup = (Gih*kdn).applyfunc(sp.cancel)
print("3. k null:", z0((kdn.T*Gih*kdn)[0]), "; g(xi, k) = -1:", z0((xi.T*kdn)[0] + 1), "; k^r =", sp.factor(kup[1]), "(< 0: ingoing)")
qc = sp.Matrix([[Gh[2, 2], Gh[2, 3]], [Gh[3, 2], Gh[3, 3]]]); qci = qc.inv()
# theta_k = q^{AB} (d_A k_B - Gamma^mu_AB k_mu) = -q^{AB} Gamma_{nu,AB} k^nu, since k_A = 0 along the cut
thk = sp.factor(sp.cancel(-sum(qci[A, B]*sum(GL[n][2 + A][2 + B]*kup[n] for n in range(4)) for A in range(2) for B in range(2))))
print("   theta_k(x) =", thk)
R = sp.Symbol('R'); DR = (R**2 + a**2)**2 - a**2*(R**2 - 2*M*R + a**2)*(1 - x**2)
h = (rp - rm)/(2*sp.sqrt(rp**2 + a**2*x**2))*sp.diff(DR, R).subs(R, rp)/(2*DR.subs(R, rp))
print("   h(x) =", sp.factor(h))
dif = sp.simplify(-kap*sp.sqrt(rp**2 + a**2*x**2)*thk - h)
print("   -kappa sqrt(Sigma_+) theta_k - h =", dif, "->", dif == 0,
      "; theta_k < 0 at x = -1, -0.95, ..., 1:", all(thk.subs(x, sp.Rational(k, 20)) < 0 for k in range(-20, 21)))

# 4. finite eta: mean curvature of the cut {r = r_+} inside the slice {T = c}, from the induced 3-metric
mp.mp.dps = 50
A_ = mp.mpf(3)/5; RP = mp.mpf(9)/5; RM = mp.mpf(1)/5
KAP = (RP - RM)/(2*(RP**2 + A_**2)); BP = (RM**2 + A_**2)/(RP**2 + A_**2)
Gf = lambda rr: mp.exp(2*KAP*rr)*(rr - RM)**(-BP)
Ff = lambda rr: (rr - RP)*Gf(rr)
# check dlog F/dr = 2 kappa (r^2+a^2)/Delta at a few radii, i.e. F = e^{2 kappa r_*}
okF = all(abs(mp.diff(lambda q: mp.log(Ff(q)), rr) - 2*KAP*(rr**2 + A_**2)/(rr**2 - 2*rr + A_**2)) < mp.mpf(10)**-40 for rr in (mp.mpf(2), mp.mpf(3), mp.mpf(7)))
print("4. F = exp(2 kappa r_*), i.e. dlog F/dr = 2 kappa (r^2+a^2)/Delta at r = 2, 3, 7:", okF)
gl = sp.lambdify((r, x), G4, 'mpmath')
def gam(rr, xx, c):
    """induced metric of {v = v_c(r)} in (r, x, p)"""
    vp = mp.diff(lambda q: mp.log(c + mp.sqrt(c**2 + Ff(q)))/KAP, rr)
    g = gl(rr, xx)
    m = mp.matrix(3, 3)
    m[0, 0] = g[1, 1] + 2*vp*g[0, 1] + vp**2*g[0, 0]
    m[0, 1] = m[1, 0] = g[1, 2] + vp*g[0, 2]
    m[0, 2] = m[2, 0] = g[1, 3] + vp*g[0, 3]
    m[1, 1] = g[2, 2]; m[1, 2] = m[2, 1] = g[2, 3]; m[2, 2] = g[3, 3]
    return m
def flux(rr, xx, c, comp):
    m = gam(rr, xx, c); mi = m**-1; dt = mp.det(m)
    return mp.sqrt(dt)*mi[comp, 0]/mp.sqrt(mi[0, 0])
def Hcut(xx, c):
    dt = mp.det(gam(RP, xx, c))
    return (mp.diff(lambda q: flux(q, xx, c, 0), RP) + mp.diff(lambda q: flux(RP, q, c, 1), xx))/mp.sqrt(dt)
hf = sp.lambdify(x, h, 'mpmath')
c0 = mp.sqrt(Gf(RP)*(RP - RM))/2
# normal displacement of {T = c} from {T = 0} at S: c/|dT|_S with |dT|_S^2 = kappa (r_+^2 + a^2) G(r_+)/(2 Sigma_+)
disp_ok = all(abs(c0/mp.sqrt(KAP*(RP**2 + A_**2)*Gf(RP)/(2*(RP**2 + A_**2*X0**2))) - mp.sqrt(RP**2 + A_**2*X0**2)) < mp.mpf(10)**-40
              for X0 in (mp.mpf(0), mp.mpf('0.5'), mp.mpf(1)))
print("   normal displacement at S of {T = eta c_0} is eta sqrt(Sigma_+) to first order:", disp_ok)
ok = True
for xs in ('0', '0.5', '0.9', '0.999'):
    X0 = mp.mpf(xs); out = []
    for es in ('1e-2', '1e-3', '1e-4', '1e-6'):
        eta = mp.mpf(es); c = eta*c0
        m = gam(RP, X0, c)
        spacelike = m[0, 0] > 0 and mp.det(m) > 0 and m[1, 1]*m[2, 2] - m[1, 2]**2 > 0
        Hv = Hcut(X0, c)
        out.append((es, Hv/(eta*hf(X0)) - 1, spacelike, Hv > 0))
    ok = ok and all(sl and hp for _, _, sl, hp in out) and abs(out[-1][1]) < mp.mpf(10)**-8
    print(f"   x = {xs}: h = {mp.nstr(hf(X0), 12)}; " + "; ".join(f"eta = {e}: H/(eta h) - 1 = {mp.nstr(d, 3)}" for e, d, _, _ in out))
print("   slice spacelike at the cut, H > 0 for all eta, and H/(eta h) - 1 < 1e-8 at eta = 1e-6:", ok)

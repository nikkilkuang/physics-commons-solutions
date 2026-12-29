#!/usr/bin/env python3
"""
Independent derivation check of the reduced system (R) of solution.md from the four-dimensional
Einstein-Maxwell equations, for a GENERAL metric of Weyl-Papapetrou form

   g = -e^{2U} dt^2 + rho^2 e^{-2U} (dphi + w dt)^2 + e^{-2U+2al} (drho^2 + dz^2),
   A = At dt + Ap dphi,                 U, w, al, At, Ap arbitrary functions of (rho, z),

with the normalisation  Ric - (1/2) R g = 2 T_F,  T_F(u,v) = g(i_u F, i_v F) - (1/2)|F|^2 g(u,v),
|F|^2 = (1/2) F_{ab}F^{ab}   (Costa, arXiv:0912.0834, (2.1)-(2.4)),  d*F = 0.

Reduced quantities (eta = d_phi):
   u = U - ln rho,   X = rho^2 e^{-2U},
   chi:   d chi = i_eta F        =>  chi = -Ap,
   Psi := i_eta *F  (a closed 1-form by Maxwell's equations; Psi = d psi),
   Theta: w_rho = 2 rho e^{4u} Theta_z,  w_z = -2 rho e^{4u} Theta_rho.
We show that every equation of (R),

  (R1)  Lap3 U = 2 e^{4u}|Theta|^2 + e^{2u}(|grad chi|^2 + |Psi|^2)
  (R2)  d_rho Theta_z - d_z Theta_rho = 2 (chi_rho Psi_z - chi_z Psi_rho),   div3(e^{4u} Theta) = 0
  (R3)  div3(e^{2u} grad chi) = 2 e^{4u} Theta.Psi,   div3(e^{2u} Psi) = -2 e^{4u} Theta.grad chi,
        d_rho Psi_z - d_z Psi_rho = 0
  (R4)  al_rho + i al_z = rho S,  S = (U_rho+iU_z)^2 + e^{4u}(Theta_rho+iTheta_z)^2
                                     + e^{2u}[(chi_rho+i chi_z)^2 + (Psi_rho+i Psi_z)^2],

vanishes identically once the highest derivatives (U_rhorho, w_rhorho, At_rhorho, Ap_rhorho, al_rho,
al_z) are eliminated with six of the 4D field equations (E_tt, E_tphi, Maxwell^t, Maxwell^phi,
E_rhorho - E_zz, E_rhoz; E := Ric - 2 T_F).  As a consistency check we also verify that the
remaining 4D equations (E_phiphi, E_rhorho + E_zz; the components E_{t rho}, E_{t z}, E_{rho phi},
E_{z phi} vanish identically) and the integrability condition of the al-equations hold modulo the
same six.  A negative control (opposite orientation) is included.  The orientation is fixed by
eps_{t z rho phi} = +sqrt(-g) (this corresponds to eps_{t r theta phi} > 0 in Boyer-Lindquist
coordinates, the convention of verify_kn.py); with the opposite orientation Psi -> -Psi and the
signs of the right-hand sides of (R2), (R3) flip (equivalently Theta -> -Theta).
"""
import sympy as sp
import itertools, time

t0 = time.time()
rho = sp.symbols('rho', positive=True)
z, t, phi = sp.symbols('z t phi', real=True)
U, w, al, At, Ap = [sp.Function(n)(rho, z) for n in ('U', 'w', 'al', 'At', 'Ap')]
x = [t, rho, z, phi]

X = rho**2 * sp.exp(-2 * U)
conf = sp.exp(-2 * U + 2 * al)
g = sp.zeros(4, 4)
g[0, 0] = -sp.exp(2 * U) + X * w**2
g[0, 3] = g[3, 0] = X * w
g[3, 3] = X
g[1, 1] = g[2, 2] = conf
ginv = sp.simplify(g.inv())
detg = sp.simplify(g.det())
sqrtg = rho * conf            # sqrt(-det g) = rho e^{-2U+2al}
assert sp.simplify(detg + sqrtg**2) == 0

# Christoffel symbols and Ricci tensor
def christoffel():
    G = [[[0] * 4 for _ in range(4)] for _ in range(4)]
    for a in range(4):
        for b in range(4):
            for c in range(b, 4):
                s = 0
                for d in range(4):
                    s += ginv[a, d] * (sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d]))
                G[a][b][c] = G[a][c][b] = sp.simplify(s / 2)
    return G
Gam = christoffel()
def ricci():
    R = sp.zeros(4, 4)
    for b in range(4):
        for c in range(b, 4):
            s = 0
            for a in range(4):
                s += sp.diff(Gam[a][b][c], x[a]) - sp.diff(Gam[a][b][a], x[c])
                for d in range(4):
                    s += Gam[a][a][d] * Gam[d][b][c] - Gam[a][c][d] * Gam[d][b][a]
            R[b, c] = R[c, b] = sp.simplify(s)
    return R
Ric = ricci()
print("Ricci tensor computed (%.0f s)" % (time.time() - t0))

# Maxwell field
A = [At, 0, 0, Ap]
F = sp.zeros(4, 4)
for a in range(4):
    for b in range(4):
        F[a, b] = sp.diff(A[b], x[a]) - sp.diff(A[a], x[b])
Fup = sp.simplify(ginv * F * ginv.T)            # F^{ab}
F2 = sp.simplify(sum(F[a, b] * Fup[a, b] for a in range(4) for b in range(4)) / 2)   # |F|^2
Tmn = sp.zeros(4, 4)
Fmix = F * ginv                                  # F_a^c
for a in range(4):
    for b in range(4):
        Tmn[a, b] = sp.simplify(sum(F[a, c] * Fmix[b, c] for c in range(4)) - F2 * g[a, b] / 2)
assert sp.simplify(sum(ginv[a, b] * Tmn[a, b] for a in range(4) for b in range(4))) == 0   # trace-free
E = (Ric - 2 * Tmn).applyfunc(sp.simplify)       # Einstein equations: E_{ab} = 0  (R = 0)
Max = [sp.simplify(sum(sp.diff(sqrtg * Fup[a, b], x[a]) for a in range(4)) / sqrtg) for b in range(4)]
assert Max[1] == 0 and Max[2] == 0
print("Einstein and Maxwell tensors computed (%.0f s)" % (time.time() - t0))

# Hodge dual with eps_{t z rho phi} = +sqrt(-g), i.e. eps_{t rho z phi} = -sqrt(-g) in the order x = (t,rho,z,phi)
def star(F2form):
    S = sp.zeros(4, 4)
    for m in range(4):
        for n in range(4):
            s = 0
            for a in range(4):
                for b in range(4):
                    e = sp.LeviCivita(m, n, a, b)
                    if e != 0:
                        s += -sqrtg * e * Fup[a, b] / 2
            S[m, n] = sp.simplify(s)
    return S
sF = star(F)
chi = -Ap                                       # d chi = i_eta F
assert sp.simplify(F[3, 1] - sp.diff(chi, rho)) == 0 and sp.simplify(F[3, 2] - sp.diff(chi, z)) == 0
Psi_r, Psi_z = sF[3, 1], sF[3, 2]                # Psi = i_eta *F
u = U - sp.log(rho)
e2u, e4u = sp.exp(2 * u), sp.exp(4 * u)
Th_z = sp.diff(w, rho) / (2 * rho * e4u)
Th_r = -sp.diff(w, z) / (2 * rho * e4u)
d = sp.diff
lap3 = lambda f: d(f, rho, 2) + d(f, z, 2) + d(f, rho) / rho
div3 = lambda vr, vz: d(rho * vr, rho) / rho + d(vz, z)
chi_r, chi_z = d(chi, rho), d(chi, z)
Sre = (d(U, rho)**2 - d(U, z)**2 + e4u * (Th_r**2 - Th_z**2)
       + e2u * (chi_r**2 - chi_z**2 + Psi_r**2 - Psi_z**2))
Sim = 2 * (d(U, rho) * d(U, z) + e4u * Th_r * Th_z + e2u * (chi_r * chi_z + Psi_r * Psi_z))
RED = {
    'R1': lap3(U) - 2 * e4u * (Th_r**2 + Th_z**2) - e2u * (chi_r**2 + chi_z**2 + Psi_r**2 + Psi_z**2),
    'R2 curl': d(Th_z, rho) - d(Th_r, z) - 2 * (chi_r * Psi_z - chi_z * Psi_r),
    'R2 div': div3(e4u * Th_r, e4u * Th_z),
    'R3 chi': div3(e2u * chi_r, e2u * chi_z) - 2 * e4u * (Th_r * Psi_r + Th_z * Psi_z),
    'R3 psi': div3(e2u * Psi_r, e2u * Psi_z) + 2 * e4u * (Th_r * chi_r + Th_z * chi_z),
    'R3 closed': d(Psi_z, rho) - d(Psi_r, z),
    'R4 rho': d(al, rho) - rho * Sre,
    'R4 z': d(al, z) - rho * Sim,
}

# ---- eliminate highest derivatives with the 4D equations
U_rr, w_rr, At_rr, Ap_rr, al_r, al_z = sp.symbols('U_rr w_rr At_rr Ap_rr al_r al_z')
hi = {d(U, rho, 2): U_rr, d(w, rho, 2): w_rr, d(At, rho, 2): At_rr, d(Ap, rho, 2): Ap_rr,
      d(al, rho): al_r, d(al, z): al_z}
def lin(expr):
    """replace the 'highest' derivatives by symbols (after expanding derivatives)"""
    e = sp.expand(expr.doit())
    e = e.subs({d(al, rho, 2): sp.Symbol('al_rr'), d(al, z, 2): sp.Symbol('al_zz'), d(al, rho, z): sp.Symbol('al_rz')})
    return e.subs(hi)
eqs4 = {
    'E_tt': E[0, 0], 'E_tphi': E[0, 3], 'E_phiphi': E[3, 3],
    'E_rr': E[1, 1], 'E_zz': E[2, 2], 'E_rz': E[1, 2],
    'E_tr': E[0, 1], 'E_tz': E[0, 2], 'E_rphi': E[1, 3], 'E_zphi': E[2, 3],
    'Max_t': Max[0], 'Max_phi': Max[3],
}
for k in ('E_tr', 'E_tz', 'E_rphi', 'E_zphi'):
    assert sp.simplify(eqs4[k]) == 0, k           # identically satisfied by the ansatz (circularity)
sol = sp.solve([lin(eqs4['E_tt']), lin(eqs4['E_tphi']), lin(eqs4['Max_t']), lin(eqs4['Max_phi']),
                lin(eqs4['E_rr'] - eqs4['E_zz']), lin(eqs4['E_rz'])],
               [U_rr, w_rr, At_rr, Ap_rr, al_r, al_z], dict=True)
assert len(sol) == 1
sol = sol[0]
print("4D equations solved for the highest derivatives (%.0f s)" % (time.time() - t0))

ok = True
print("\n(R) modulo the 4D Einstein-Maxwell equations (must all be 0):")
for name, expr in RED.items():
    r = sp.simplify(lin(expr).subs(sol))
    print("   %-10s -> %s" % (name, r))
    ok &= (r == 0)

# ---- negative control: with the opposite orientation (Psi -> -Psi) the sign-sensitive equations must fail
neg = {
    'R2 curl': d(Th_z, rho) - d(Th_r, z) - 2 * (chi_r * (-Psi_z) - chi_z * (-Psi_r)),
    'R3 chi': div3(e2u * chi_r, e2u * chi_z) - 2 * e4u * (Th_r * (-Psi_r) + Th_z * (-Psi_z)),
}
print("\nnegative control (opposite orientation; must be non-zero):")
for name, expr in neg.items():
    r = sp.simplify(lin(expr).subs(sol))
    print("   %-10s -> %s" % (name, "non-zero" if r != 0 else "ZERO (unexpected)"))
    ok &= (r != 0)

# ---- consistency: the remaining 4D equations modulo the solved ones
print("\nremaining 4D equations modulo the six used for the elimination (must be 0):")
r = sp.simplify(lin(eqs4['E_phiphi']).subs(sol))
print("   E_phiphi   ->", r)
ok &= (r == 0)
# E_rr + E_zz contains second derivatives of al: use al_r, al_z from the solution and differentiate them
alr_expr, alz_expr = sol[al_r], sol[al_z]
back = {v: k for k, v in hi.items() if v in (U_rr, w_rr, At_rr, Ap_rr)}
def unlin(e):
    return e.subs(back)
sol2 = {k: unlin(v) for k, v in sol.items()}
alr_f, alz_f = sol2[al_r], sol2[al_z]             # functions of first derivatives only
assert not alr_f.has(U_rr, w_rr, At_rr, Ap_rr) and not alz_f.has(U_rr, w_rr, At_rr, Ap_rr)
trace_eq = (eqs4['E_rr'] + eqs4['E_zz']).doit()
trace_eq = trace_eq.subs({d(al, rho, 2): d(alr_f, rho), d(al, z, 2): d(alz_f, z)}).doit()
trace_eq = trace_eq.subs({d(al, rho): alr_f, d(al, z): alz_f}).doit()
r = sp.simplify(lin(trace_eq).subs(sol))
print("   E_rr+E_zz  ->", r)
ok &= (r == 0)
# integrability of the al-equations
integ = (d(alr_f, z) - d(alz_f, rho)).doit()
r = sp.simplify(lin(integ).subs(sol))
print("   d_z(al_rho) - d_rho(al_z) ->", r)
ok &= (r == 0)

# ---- the area function: W = rho^2 for this ansatz
Wdet = sp.simplify(g[0, 3]**2 - g[0, 0] * g[3, 3])
print("\nW = g(K,eta)^2 - g(K,K)g(eta,eta) - rho^2 =", sp.simplify(Wdet - rho**2))
ok &= (sp.simplify(Wdet - rho**2) == 0)
# Lemma 1: e^{-2 al} = X g^{-1}(d rho, d rho)/rho^2
print("Lemma 1 residual:", sp.simplify(sp.exp(-2 * al) - X * ginv[1, 1] / rho**2))
ok &= (sp.simplify(sp.exp(-2 * al) - X * ginv[1, 1] / rho**2) == 0)
print("\ntotal time %.0f s" % (time.time() - t0))
print("ALL REDUCTION CHECKS PASSED" if ok else "SOME REDUCTION CHECK FAILED")

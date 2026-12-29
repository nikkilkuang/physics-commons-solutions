#!/usr/bin/env python3
"""
Check of Appendix C, Step 6 (and of the conventions) on the Majumdar-Papapetrou family.

For an ARBITRARY axisymmetric harmonic function H(rho,z) > 0 (Lap3 H = 0) and a constant angle gam,

   g = -H^{-2} dt^2 + H^2 (drho^2 + dz^2 + rho^2 dphi^2),
   A = sig * sin(gam) H^{-1} dt - cos(gam) C dphi,        dC = rho (H_z drho - H_rho dz),

(sig = +1 or -1; C exists because Lap3 H = 0) we verify, with the normalisation
Ric = 2 T_F of solution.md and the orientation eps_{t z rho phi} = +sqrt(-g):

 (1) the four-dimensional Einstein-Maxwell equations hold identically;
 (2) chi = -A_phi and Psi = i_eta *F satisfy
        (chi_rho, chi_z) = cos(gam) rho (H_z, -H_rho),   (Psi_rho, Psi_z) = sig' sin(gam) rho (H_z, -H_rho)
     and the script reports the sign sig' obtained for sig = +1;
 (3) with U = -ln H, w = 0, alpha = 0:  S = 0, calU = calE, Theta = 0 (the relations of Theorem B);
 (4) for H = 1 + m1/r1 + m2/r2 (two collinear centres): Lap3 H = 0, H_rho < 0, and the potential
     C = m1 (z-z1)/r1 + m2 (z-z2)/r2 satisfies dC = rho (H_z drho - H_rho dz).
"""
import sympy as sp

rho = sp.symbols('rho', positive=True)
z, t, phi, gam = sp.symbols('z t phi gamma', real=True)
H = sp.Function('H')(rho, z)
C = sp.Function('C')(rho, z)
x = [t, rho, z, phi]
d = sp.diff

def run(sig):
    g = sp.diag(-H**-2, H**2, H**2, H**2 * rho**2)
    ginv = g.inv()
    sqrtg = rho * H**2                      # sqrt(-det g)
    assert sp.simplify(g.det() + sqrtg**2) == 0
    Gam = [[[sp.simplify(sum(ginv[a, e] * (d(g[e, b], x[c]) + d(g[e, c], x[b]) - d(g[b, c], x[e]))
                             for e in range(4)) / 2) for c in range(4)] for b in range(4)] for a in range(4)]
    Ric = sp.zeros(4, 4)
    for b in range(4):
        for c in range(4):
            s = 0
            for a in range(4):
                s += d(Gam[a][b][c], x[a]) - d(Gam[a][b][a], x[c])
                for e in range(4):
                    s += Gam[a][a][e] * Gam[e][b][c] - Gam[a][c][e] * Gam[e][b][a]
            Ric[b, c] = sp.simplify(s)
    A = [sig * sp.sin(gam) / H, 0, 0, -sp.cos(gam) * C]
    F = sp.Matrix(4, 4, lambda a, b: d(A[b], x[a]) - d(A[a], x[b]))
    Fup = ginv * F * ginv.T
    F2 = sum(F[a, b] * Fup[a, b] for a in range(4) for b in range(4)) / 2
    Fmix = F * ginv
    T = sp.Matrix(4, 4, lambda a, b: sum(F[a, c] * Fmix[b, c] for c in range(4)) - F2 * g[a, b] / 2)
    E = Ric - 2 * T
    Max = [sum(d(sqrtg * Fup[a, b], x[a]) for a in range(4)) / sqrtg for b in range(4)]

    # substitutions: dC = rho (H_z drho - H_rho dz),  Lap3 H = 0
    subsC = {d(C, rho, 2): d(rho * d(H, z), rho), d(C, rho, z): d(rho * d(H, z), z),
             d(C, z, 2): d(-rho * d(H, rho), z), d(C, rho): rho * d(H, z), d(C, z): -rho * d(H, rho)}
    harm = {d(H, rho, 2): -d(H, z, 2) - d(H, rho) / rho}
    def red(e):
        e = e.subs(subsC).doit()
        e = e.subs(harm).doit()
        return sp.simplify(e)
    Eres = E.applyfunc(red)
    Mres = [red(m) for m in Max]
    ok1 = all(Eres[a, b] == 0 for a in range(4) for b in range(4)) and all(m == 0 for m in Mres)

    # Hodge dual with eps_{t z rho phi} = +sqrt(-g)
    sF = sp.zeros(4, 4)
    for m in range(4):
        for n in range(4):
            s = 0
            for a in range(4):
                for b in range(4):
                    e = sp.LeviCivita(m, n, a, b)
                    if e != 0:
                        s += -sqrtg * e * Fup[a, b] / 2
            sF[m, n] = s
    chi = -A[3]
    chi_r, chi_z = red(d(chi, rho)), red(d(chi, z))
    Psi_r, Psi_z = red(sF[3, 1]), red(sF[3, 2])
    return ok1, Eres, Mres, chi_r, chi_z, Psi_r, Psi_z

for sig in (+1, -1):
    ok1, Eres, Mres, chi_r, chi_z, Psi_r, Psi_z = run(sig)
    print("sig = %+d:  4D Einstein-Maxwell equations hold identically: %s" % (sig, ok1))
    assert ok1
    assert sp.simplify(chi_r - sp.cos(gam) * rho * d(H, z)) == 0
    assert sp.simplify(chi_z + sp.cos(gam) * rho * d(H, rho)) == 0
    sgs = [s for s in (+1, -1) if sp.simplify(Psi_r - s * sp.sin(gam) * rho * d(H, z)) == 0
           and sp.simplify(Psi_z + s * sp.sin(gam) * rho * d(H, rho)) == 0]
    assert len(sgs) == 1
    sigp = sgs[0]
    print("   (chi_rho, chi_z) = cos(gam) rho (H_z, -H_rho);  (Psi_rho, Psi_z) = (%+d) sin(gam) rho (H_z, -H_rho)" % sigp)
    # relations of Theorem B with U = -ln H, Theta = 0
    U = -sp.log(H)
    e2u = sp.exp(2 * U) / rho**2
    Sre = d(U, rho)**2 - d(U, z)**2 + e2u * (chi_r**2 - chi_z**2 + Psi_r**2 - Psi_z**2)
    Sim = 2 * (d(U, rho) * d(U, z) + e2u * (chi_r * chi_z + Psi_r * Psi_z))
    calU = d(U, rho)**2 + d(U, z)**2
    calE = e2u * (chi_r**2 + chi_z**2 + Psi_r**2 + Psi_z**2)
    J = chi_r * Psi_z - chi_z * Psi_r
    assert sp.simplify(Sre) == 0 and sp.simplify(Sim) == 0
    assert sp.simplify(calU - calE) == 0 and sp.simplify(J) == 0
    print("   S = 0, calU = calE, chi_rho psi_z - chi_z psi_rho = 0:  True")

# (4) explicit two-centre potential
m1, m2 = sp.symbols('m1 m2', positive=True)
z1, z2 = sp.symbols('z1 z2', real=True)
r1 = sp.sqrt(rho**2 + (z - z1)**2)
r2 = sp.sqrt(rho**2 + (z - z2)**2)
He = 1 + m1 / r1 + m2 / r2
Ce = m1 * (z - z1) / r1 + m2 * (z - z2) / r2
assert sp.simplify(d(He, rho, 2) + d(He, z, 2) + d(He, rho) / rho) == 0
assert sp.simplify(d(Ce, rho) - rho * d(He, z)) == 0
assert sp.simplify(d(Ce, z) + rho * d(He, rho)) == 0
assert sp.simplify(d(He, rho) + rho * (m1 / r1**3 + m2 / r2**3)) == 0
print("two-centre H = 1 + m1/r1 + m2/r2: Lap3 H = 0, H_rho = -rho (m1/r1^3 + m2/r2^3) < 0,")
print("   C = m1 (z-z1)/r1 + m2 (z-z2)/r2 satisfies dC = rho (H_z drho - H_rho dz):  True")
print("ALL MP CHECKS PASSED")

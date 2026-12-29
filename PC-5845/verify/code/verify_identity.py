"""
Symbolic verification (sympy) of the reduced Einstein-Maxwell identities used in solution.md:

 (a) integrability of the Weyl quadratures (2.3)-(2.4) of arXiv:2609.11140 modulo the harmonic-map equations (2.1);
 (b) Lemma 3.1 there:  Laplace_{rho,z} alpha = -|grad U|^2 + 3 T + E ,
     T = e^{4u}|Theta|^2,  E = e^{2u}(|grad chi|^2+|grad psi|^2),  u = U - ln(rho);
 (c) the pointwise algebraic inequality |grad alpha|/rho >= |grad U|^2 - T - E  (one-sided; checked numerically on
     random data), hence  Laplace_{rho,z} alpha + |grad alpha|/rho >= 2T >= 0.

Method: treat first and second derivatives of (U,v,chi,psi) at a point as independent symbols, impose the four
field equations by solving them for U_zz, v_zz, chi_zz, psi_zz, and simplify.
"""
import sympy as sp, random

rho = sp.symbols('rho', positive=True)
names = ['U', 'v', 'chi', 'psi']
# jets: value, first and second derivatives
J = {}
for n in names:
    J[n] = sp.Symbol(n, real=True)
    for d in ['r', 'z', 'rr', 'rz', 'zz', 'rrr', 'rrz', 'rzz', 'zzz']:
        J[n + '_' + d] = sp.Symbol(n + '_' + d, real=True)

def D(expr, var):
    """total derivative of a jet expression w.r.t. var in {'r','z'} (rho-derivative also acts on explicit rho)."""
    res = sp.diff(expr, rho) if var == 'r' else 0
    for n in names:
        res += sp.diff(expr, J[n]) * J[n + '_' + var]
        for d in ['r', 'z']:
            key = ''.join(sorted(d + var))  # 'rr','rz','zz'
            res += sp.diff(expr, J[n + '_' + d]) * J[n + '_' + key]
        for d in ['rr', 'rz', 'zz']:
            key = ''.join(sorted(d + var))
            res += sp.diff(expr, J[n + '_' + d]) * J[n + '_' + key]
    return res

U, v, chi, psi = [J[n] for n in names]
e2u = sp.exp(2 * U) / rho**2
e4u = sp.exp(4 * U) / rho**4
Th_r = J['v_r'] - psi * J['chi_r'] + chi * J['psi_r']
Th_z = J['v_z'] - psi * J['chi_z'] + chi * J['psi_z']

def div(Xr, Xz):
    return D(rho * Xr, 'r') / rho + D(Xz, 'z')

T = e4u * (Th_r**2 + Th_z**2)
E = e2u * (J['chi_r']**2 + J['chi_z']**2 + J['psi_r']**2 + J['psi_z']**2)
A = J['U_r']**2 + J['U_z']**2

eq1 = J['U_rr'] + J['U_r'] / rho + J['U_zz'] - (2 * T + E)                      # Delta U = 2T + E
eq2 = div(e4u * Th_r, e4u * Th_z)                                               # div(e^{4u} Theta) = 0
eq3 = div(e2u * J['chi_r'], e2u * J['chi_z']) - 2 * e4u * (Th_r * J['psi_r'] + Th_z * J['psi_z'])
eq4 = div(e2u * J['psi_r'], e2u * J['psi_z']) + 2 * e4u * (Th_r * J['chi_r'] + Th_z * J['chi_z'])

sol = sp.solve([eq1, eq2, eq3, eq4], [J['U_zz'], J['v_zz'], J['chi_zz'], J['psi_zz']], dict=True)[0]

al_r = rho * (J['U_r']**2 - J['U_z']**2 + e4u * (Th_r**2 - Th_z**2)
              + e2u * (J['chi_r']**2 - J['chi_z']**2 + J['psi_r']**2 - J['psi_z']**2))
al_z = 2 * rho * (J['U_r'] * J['U_z'] + e4u * Th_r * Th_z + e2u * (J['chi_r'] * J['chi_z'] + J['psi_r'] * J['psi_z']))

integr = sp.simplify((D(al_r, 'z') - D(al_z, 'r')).subs(sol))
lap = sp.simplify((D(al_r, 'r') + D(al_z, 'z')).subs(sol) - (-A + 3 * T + E))
print("(a) integrability d_z(alpha_rho) - d_rho(alpha_z) modulo field eqs =", integr)
print("(b) Laplace_{rho,z} alpha - (-A + 3T + E) modulo field eqs       =", lap)
assert integr == 0 and lap == 0

# (c) numerical check of |grad alpha|/rho >= A - T - E (one-sided)
f_alr = sp.lambdify([rho] + list(J.values()), al_r, 'mpmath')
f_alz = sp.lambdify([rho] + list(J.values()), al_z, 'mpmath')
f_A = sp.lambdify([rho] + list(J.values()), A, 'mpmath')
f_T = sp.lambdify([rho] + list(J.values()), T, 'mpmath')
f_E = sp.lambdify([rho] + list(J.values()), E, 'mpmath')
random.seed(1)
worst = 1e9
for _ in range(20000):
    vals = [random.uniform(0.05, 3.0)] + [random.uniform(-2, 2) for _ in J]
    g = (f_alr(*vals)**2 + f_alz(*vals)**2)**0.5 / vals[0]
    a, t, e = f_A(*vals), f_T(*vals), f_E(*vals)
    worst = min(worst, float((g - (a - t - e)) / (1 + abs(g) + abs(a) + abs(t) + abs(e))))
print("(c) min over 20000 random jets of normalised (|grad alpha|/rho - (A - T - E)) =", worst, "(must be >= 0 up to rounding)")
assert worst > -1e-12
print("ALL IDENTITY CHECKS PASSED")

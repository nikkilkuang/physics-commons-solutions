#!/usr/bin/env python3
"""
Independent check of all conventions on the Kerr-Newman family (rotating AND charged, so every
term of the reduced system is switched on).

Conventions (as in arXiv:2609.11140, Costa arXiv:0912.0834):
  g = -e^{2U} dt^2 + rho^2 e^{-2U} (dphi + w dt)^2 + e^{-2U+2alpha} (drho^2 + dz^2),
  X = g(eta,eta) = rho^2 e^{-2U},  u = U - ln rho,  rho^2 = W = g_tphi^2 - g_tt g_phiphi,
  dchi = i_eta F,  dpsi = i_eta *F,  2 Theta = twist form of eta,
  w_rho = 2 rho e^{4u} Theta_z,  w_z = -2 rho e^{4u} Theta_rho,
  T = e^{4u}|Theta|^2 = X^2 |grad w|^2/(4 rho^2),  E = e^{2u}(|grad chi|^2+|grad psi|^2),  A = |grad U|^2
  (all gradients / Laplacians w.r.t. the flat (rho,z) metric unless stated).

Checks (exact symbolic derivatives, evaluated with 40-digit arithmetic at random exterior points):
 (K1) geometric formula  e^{-2 alpha} = X |d rho|_g^2 / rho^2   vs closed form
        e^{2 alpha} = Sigma^2 Delta / (Akn * Xi),  Xi = (r-m)^2 sin^2 + Delta cos^2
 (K2) both quadratures for alpha
 (K3) Lap alpha = -A + 3T + E
 (K4) Lap alpha + |grad alpha|/rho - 2T >= 0
 (K5) reduced field equations: 3D-Laplace U = 2T + E; d Theta = 2 dchi ^ dpsi; chi- and psi-equations
 (K6) alpha <= 0 in the exterior; alpha -> 0 on the axis; pole asymptotics e^{-2 alpha} ~ 1 + y^2/x^2;
      extreme case: e^{alpha}|_horizon = (m^2+a^2 cos^2)/(m^2+a^2)
"""
import sympy as sp
import mpmath as mp
import random

mp.mp.dps = 40
r, th = sp.symbols('r theta', positive=True)


def build(m, a, q):
    m, a, q = sp.nsimplify(m), sp.nsimplify(a), sp.nsimplify(q)
    Sig = r**2 + a**2 * sp.cos(th)**2
    Del = r**2 - 2 * m * r + a**2 + q**2
    Akn = (r**2 + a**2)**2 - Del * a**2 * sp.sin(th)**2
    gtt = -(Del - a**2 * sp.sin(th)**2) / Sig
    gtp = -a * sp.sin(th)**2 * (r**2 + a**2 - Del) / Sig
    gpp = Akn * sp.sin(th)**2 / Sig
    grr, gthth = Sig / Del, Sig
    At = -q * r / Sig
    Ap = q * r * a * sp.sin(th)**2 / Sig
    # full metric in coordinates (t, r, theta, phi)
    G = sp.Matrix([[gtt, 0, 0, gtp], [0, grr, 0, 0], [0, 0, gthth, 0], [gtp, 0, 0, gpp]])
    Ginv = G.inv()
    sqrtg = Sig * sp.sin(th)  # sqrt(-det g) for Kerr-Newman
    coords = [None, r, th, None]
    Avec = [At, 0, 0, Ap]
    F = sp.zeros(4, 4)
    for i in range(4):
        for j in range(4):
            di = sp.diff(Avec[j], coords[i]) if coords[i] is not None else 0
            dj = sp.diff(Avec[i], coords[j]) if coords[j] is not None else 0
            F[i, j] = di - dj
    Fup = Ginv * F * Ginv.T
    # (*F)_{mu nu} = (1/2) sqrt(-g) eps_{mu nu a b} F^{ab}
    def star(mu, nu):
        s = 0
        for al in range(4):
            for be in range(4):
                e = sp.LeviCivita(mu, nu, al, be)
                if e != 0:
                    s += sp.Rational(1, 2) * sqrtg * e * Fup[al, be]
        return s
    X = gpp
    W = gtp**2 - gtt * gpp
    w = gtp / gpp
    rho = sp.sqrt(Del) * sp.sin(th)
    zc = (r - m) * sp.cos(th)
    Xi = (r - m)**2 * sp.sin(th)**2 + Del * sp.cos(th)**2

    def Drho(f):
        return (Del * sp.diff(f, r) * sp.diff(rho, r) + sp.diff(f, th) * sp.diff(rho, th)) / Xi

    def Dz(f):
        return (Del * sp.diff(f, r) * sp.diff(zc, r) + sp.diff(f, th) * sp.diff(zc, th)) / Xi

    # geometric alpha:  e^{-2 alpha} = X * q^{AB} d_A rho d_B rho / rho^2, q = Sigma (dr^2/Delta + dtheta^2)
    e_m2a_geo = X * (Del * sp.diff(sp.sqrt(W), r)**2 + sp.diff(sp.sqrt(W), th)**2) / (Sig * W)
    e_2a_closed = Sig**2 * Del / (Akn * Xi)
    alpha = sp.log(e_2a_closed) / 2
    U = sp.log(rho) - sp.log(X) / 2
    # i_eta F = F_{phi nu} dx^nu ; chi_r = F_{phi r}, chi_theta = F_{phi theta}
    chi_r, chi_th = F[3, 1], F[3, 2]
    psi_r, psi_th = star(3, 1), star(3, 2)

    def D1(fr, fth, which):  # derivative of a potential given its (r,theta) components
        c = rho if which == 'rho' else zc
        return (Del * fr * sp.diff(c, r) + fth * sp.diff(c, th)) / Xi

    chi_rho, chi_z = D1(chi_r, chi_th, 'rho'), D1(chi_r, chi_th, 'z')
    psi_rho, psi_z = D1(psi_r, psi_th, 'rho'), D1(psi_r, psi_th, 'z')
    w_rho, w_z = Drho(w), Dz(w)
    Th_z = w_rho * X**2 / (2 * rho)        # e^{-4u} = X^2
    Th_rho = -w_z * X**2 / (2 * rho)
    e2u, e4u = 1 / X, 1 / X**2
    U_rho, U_z = Drho(U), Dz(U)
    a_rho, a_z = Drho(alpha), Dz(alpha)
    Tt = e4u * (Th_rho**2 + Th_z**2)
    Ee = e2u * (chi_rho**2 + chi_z**2 + psi_rho**2 + psi_z**2)
    Aa = U_rho**2 + U_z**2
    lap_alpha = Drho(a_rho) + Dz(a_z)
    quad_rho = rho * (U_rho**2 - U_z**2 + e4u * (Th_rho**2 - Th_z**2) + e2u * (chi_rho**2 - chi_z**2 + psi_rho**2 - psi_z**2))
    quad_z = 2 * rho * (U_rho * U_z + e4u * Th_rho * Th_z + e2u * (chi_rho * chi_z + psi_rho * psi_z))
    lap3U = Drho(U_rho) + Dz(U_z) + U_rho / rho
    curlTh = Drho(Th_z) - Dz(Th_rho)
    wedge = 2 * (chi_rho * psi_z - chi_z * psi_rho)
    divchi = Drho(rho * e2u * chi_rho) / rho + Dz(e2u * chi_z)
    divpsi = Drho(rho * e2u * psi_rho) / rho + Dz(e2u * psi_z)
    Thdpsi = 2 * e4u * (Th_rho * psi_rho + Th_z * psi_z)
    Thdchi = 2 * e4u * (Th_rho * chi_rho + Th_z * chi_z)
    closed_psi = sp.diff(psi_th, r) - sp.diff(psi_r, th)
    ex = dict(e_m2a_geo=e_m2a_geo, e_2a_closed=e_2a_closed, a_rho=a_rho, a_z=a_z, quad_rho=quad_rho, quad_z=quad_z,
              lap_alpha=lap_alpha, Tt=Tt, Ee=Ee, Aa=Aa, rho=rho, lap3U=lap3U, curlTh=curlTh, wedge=wedge,
              divchi=divchi, divpsi=divpsi, Thdpsi=Thdpsi, Thdchi=Thdchi, closed_psi=closed_psi, alpha=alpha,
              W=W, Del=Del)
    fn = {k: sp.lambdify((r, th), v, 'mpmath') for k, v in ex.items()}
    return fn, (m, a, q)


def rel(x, y):
    return abs(x - y) / (abs(x) + abs(y) + mp.mpf(10)**(-30))


random.seed(7)
param_sets = [(1, sp.Rational(3, 5), sp.Rational(1, 2)), (1, sp.Rational(1, 5), sp.Rational(9, 10)),
              (2, sp.Rational(3, 2), sp.Rational(1, 3)), (1, sp.Rational(4, 5), sp.Rational(3, 5)),   # last one extreme: a^2+q^2=m^2
              (1, sp.Rational(9, 10), 0), (1, 0, sp.Rational(4, 5))]
worst = {}
min_ineq = mp.inf
max_alpha = -mp.inf
for (m_, a_, q_) in param_sets:
    fn, (m, a, q) = build(m_, a_, q_)
    disc = m**2 - a**2 - q**2
    rp = m + sp.sqrt(disc)
    rpf = mp.mpf(sp.N(rp, 40))
    res = {}
    for _ in range(60):
        rr = rpf + mp.mpf(10)**random.uniform(-3, 1.5)
        tt = mp.mpf(random.uniform(0.02, 3.12))
        v = {k: f(rr, tt) for k, f in fn.items()}
        res.setdefault('K1 geometric alpha', []).append(rel(1 / v['e_m2a_geo'], v['e_2a_closed']))
        res.setdefault('K1 W = Delta sin^2', []).append(rel(v['W'], v['Del'] * mp.sin(tt)**2))
        res.setdefault('K2 alpha_rho quadrature', []).append(abs(v['a_rho'] - v['quad_rho']) / (abs(v['a_rho']) + abs(v['a_z']) + mp.mpf(10)**-30))
        res.setdefault('K2 alpha_z quadrature', []).append(abs(v['a_z'] - v['quad_z']) / (abs(v['a_rho']) + abs(v['a_z']) + mp.mpf(10)**-30))
        scale = abs(v['Aa']) + abs(v['Tt']) + abs(v['Ee'])
        res.setdefault('K3 Lap alpha = -A+3T+E', []).append(abs(v['lap_alpha'] - (-v['Aa'] + 3 * v['Tt'] + v['Ee'])) / scale)
        ineq = (v['lap_alpha'] + mp.sqrt(v['a_rho']**2 + v['a_z']**2) / v['rho'] - 2 * v['Tt']) / scale
        min_ineq = min(min_ineq, ineq)
        res.setdefault('K5 Lap3 U = 2T+E', []).append(abs(v['lap3U'] - 2 * v['Tt'] - v['Ee']) / scale)
        fl = mp.mpf(10)**-10   # absolute floor: several of these quantities vanish identically when a=0 or q=0
        # signs exactly as in eq. (2.1) of arXiv:2609.11140:  dTheta = 2 dchi ^ dpsi,
        #   div(e^{2u} grad chi) - 2 e^{4u} Theta.grad psi = 0,   div(e^{2u} grad psi) + 2 e^{4u} Theta.grad chi = 0
        res.setdefault('K5 dTheta = 2 dchi^dpsi', []).append(abs(v['curlTh'] - v['wedge']) / (abs(v['curlTh']) + abs(v['wedge']) + fl))
        res.setdefault('K5 chi equation', []).append(abs(v['divchi'] - v['Thdpsi']) / (abs(v['divchi']) + abs(v['Thdpsi']) + fl))
        res.setdefault('K5 psi equation', []).append(abs(v['divpsi'] + v['Thdchi']) / (abs(v['divpsi']) + abs(v['Thdchi']) + fl))
        res.setdefault('K5 d(i_eta *F) = 0', []).append(abs(v['closed_psi']))
        max_alpha = max(max_alpha, v['alpha'])
    print("parameters m=%s a=%s q=%s  (m^2-a^2-q^2=%s)" % (m, a, q, disc))
    for k, lst in res.items():
        if 'sign' in k:
            print("   %-34s values: %s" % (k, sorted(set(lst))))
        else:
            mx = max(lst)
            print("   %-34s max rel. residual = %s" % (k, mp.nstr(mx, 5)))
            worst[k] = max(worst.get(k, 0), mx)
print()
print("(K4) min over all samples of [Lap alpha + |grad alpha|/rho - 2T]/(A+T+E) = %s  (must be >= 0)" % mp.nstr(min_ineq, 8))
print("(K6) max over all samples of alpha = %s  (must be <= 0)" % mp.nstr(max_alpha, 8))
tol = mp.mpf(10)**-20
ok = all(v < tol for v in worst.values()) and min_ineq > -tol and max_alpha <= 0

# (K6) pole asymptotics for a non-extreme case and horizon limit in the extreme case
fn, (m, a, q) = build(1, sp.Rational(3, 5), sp.Rational(1, 2))
disc = m**2 - a**2 - q**2
rpf = mp.mpf(sp.N(m + sp.sqrt(disc), 40))
sig = mp.sqrt(mp.mpf(sp.N(disc, 40)))
print("(K6) pole asymptotics (non-extreme): e^{-2alpha} * x^2/(x^2+y^2), with rho=kappa*x*y, z-z_pole=kappa*(x^2-y^2)/2 (must -> 1):")
# near the north pole Weyl polar coords: rho = R sin(Th), z - sigma = R cos(Th);  horizon rod is Th=pi, axis Th=0
# corner coordinates: x ~ sqrt(R) cos(Th/2) (distance from horizon), y ~ sqrt(R) sin(Th/2) (distance from axis)
# so e^{-2 alpha} -> 1/cos^2(Th/2)
vals = []
for R in [mp.mpf('1e-3'), mp.mpf('1e-5'), mp.mpf('1e-7')]:
    row = []
    for Th in [0.3, 1.2, 2.2, 3.0]:
        rho_t, z_t = R * mp.sin(Th), sig + R * mp.cos(Th)
        # invert Weyl -> BL:  r - m = (R+ + R-)/2,  cos(theta) = (R+ - R-)/(2 sigma), R+- = sqrt(rho^2+(z+-sigma)^2)
        Rp, Rm = mp.sqrt(rho_t**2 + (z_t + sig)**2), mp.sqrt(rho_t**2 + (z_t - sig)**2)
        rr, ct = 1 + (Rp + Rm) / 2, (Rp - Rm) / (2 * sig)
        tt = mp.acos(ct)
        val = fn['e_m2a_geo'](rr, tt) * mp.cos(mp.mpf(Th) / 2)**2
        row.append(val)
    vals.append(row)
    print("    R=%s : %s" % (mp.nstr(R, 3), [mp.nstr(x, 10) for x in row]))
ok = ok and all(abs(x - 1) < mp.mpf('1e-4') for x in vals[-1])
# axis limit
ax = [fn['alpha'](rpf + mp.mpf('0.7'), mp.mpf(10)**(-k)) for k in (2, 4, 6)]
print("(K6) alpha at theta=1e-2,1e-4,1e-6 (r=r_+ + 0.7):", [mp.nstr(x, 5) for x in ax], " (must -> 0)")
ok = ok and abs(ax[-1]) < mp.mpf('1e-10')
fn, (m, a, q) = build(1, sp.Rational(4, 5), sp.Rational(3, 5))
print("(K6) extreme KN (m=1,a=4/5,q=3/5): e^{alpha} at r=m+1e-12 vs (m^2+a^2cos^2)/(m^2+a^2):")
for Th in [0.05, 0.6, 1.3, 2.0, 3.0]:
    v1 = mp.sqrt(fn['e_2a_closed'](mp.mpf(1) + mp.mpf('1e-12'), mp.mpf(Th)))
    v2 = (1 + mp.mpf(16) / 25 * mp.cos(Th)**2) / (1 + mp.mpf(16) / 25)
    print("    theta=%.2f : %s  vs  %s" % (Th, mp.nstr(v1, 12), mp.nstr(v2, 12)))
    ok = ok and abs(v1 - v2) < mp.mpf('1e-9')
print("ALL KERR-NEWMAN CHECKS PASSED" if ok else "SOME KERR-NEWMAN CHECK FAILED")

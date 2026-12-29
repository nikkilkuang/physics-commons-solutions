#!/usr/bin/env python3
"""
Illustration / consistency test of Lemma 4, Theorem A and Corollary A' of solution.md on explicit
two-black-hole solutions WITH a strut (so the conclusion must be: angle defect b < 0 on the middle rod).

(1) Bach-Weyl (two Schwarzschild rods [a1,a2], [a3,a4] on the axis):
      U = (1/2) ln[(R1+R2-2 s1)/(R1+R2+2 s1)] + (1/2) ln[(R3+R4-2 s2)/(R3+R4+2 s2)],  R_i = sqrt(rho^2+(z-a_i)^2)
    alpha = gamma is given by a closed form which is NOT assumed: the script first checks that it
    satisfies both quadratures  gamma_rho = rho (U_rho^2 - U_z^2),  gamma_z = 2 rho U_rho U_z.
(2) Charged version (static electrovacuum Weyl class, two Reissner-Nordstrom holes with the same
    charge-to-mass ratio c, |c|<1):  Phi = (1 - e^{2 tau})/(P+ - P- e^{2 tau}), P+- = (1 +- sqrt(1-c^2))/c,
    e^{2U} = 1 - 2 Phi/c + Phi^2, tau = the vacuum potential above; alpha is the SAME function gamma.
    Checked: alpha_rho = rho[(U_rho^2-U_z^2) - (Phi_rho^2-Phi_z^2)/f], alpha_z = 2 rho[U_rho U_z - Phi_rho Phi_z/f]
    (this is (R4) of solution.md with chi = 0 and psi the dual potential of Phi).
Tests:
 (T1) alpha <= 0 on a large sample, alpha = 0 on the outer axis, alpha = b on the middle rod with
      b = ln[ l (l+2s1+2s2) / ((l+2s1)(l+2s2)) ] < 0   (l = a3 - a2),  both for (1) and (2);
 (T2) Lemma 4 on the outer axis: with V = -alpha, the explicit lower bound
      V >= eps*rho^2*(rho/lam + 1/16 - (z-z0)^2/lam^2) holds on the scaled set D, eps = min_{K0} V / (delta^2 (delta+c0));
 (T3) at the interior maximum z0 of f = U(0,.) on the middle rod: (alpha(rho,z0) - b)/rho^2 -> 0 as rho -> 0
      (this is the lower bound used in Theorem A), whereas on the outer axis alpha/rho^2 -> -f'(z)^2/2 < 0;
 (T4) Delta alpha + |grad alpha|/rho = 0 (equality case of the HKWX inequality: Theta = 0, static Weyl class).
"""
import sympy as sp
import mpmath as mp
import random

mp.mp.dps = 60
rho, z = sp.symbols('rho z', positive=True)
zr = sp.symbols('zr', real=True)

a1, a2, a3, a4 = sp.Rational(-3), sp.Rational(-1), sp.Rational(1, 2), sp.Rational(2)   # rods [-3,-1] and [1/2,2]
s1, s2 = (a2 - a1) / 2, (a4 - a3) / 2
R = [sp.sqrt(rho**2 + (zr - a)**2) for a in (a1, a2, a3, a4)]
tau = sp.log((R[0] + R[1] - 2 * s1) / (R[0] + R[1] + 2 * s1)) / 2 + sp.log((R[2] + R[3] - 2 * s2) / (R[2] + R[3] + 2 * s2)) / 2


def Efun(i, j):
    ai, aj = (a1, a2, a3, a4)[i], (a1, a2, a3, a4)[j]
    return R[i] * R[j] + (zr - ai) * (zr - aj) + rho**2


gam = (sp.log(((R[0] + R[1])**2 - 4 * s1**2) / (4 * R[0] * R[1])) / 2
       + sp.log(((R[2] + R[3])**2 - 4 * s2**2) / (4 * R[2] * R[3])) / 2
       + sp.log(Efun(0, 3) * Efun(1, 2) / (Efun(0, 2) * Efun(1, 3))) / 2)

cc = sp.Rational(3, 5)                      # charge-to-mass ratio of both holes in the charged version
Pp, Pm = (1 + sp.sqrt(1 - cc**2)) / cc, (1 - sp.sqrt(1 - cc**2)) / cc
Phi = (1 - sp.exp(2 * tau)) / (Pp - Pm * sp.exp(2 * tau))
fch = 1 - 2 * Phi / cc + Phi**2
Uch = sp.log(fch) / 2

d = lambda e, *v: sp.diff(e, *v)
exprs = dict(
    tau=tau, gam=gam,
    q1=d(gam, rho) - rho * (d(tau, rho)**2 - d(tau, zr)**2),
    q2=d(gam, zr) - 2 * rho * d(tau, rho) * d(tau, zr),
    c1=d(gam, rho) - rho * ((d(Uch, rho)**2 - d(Uch, zr)**2) - (d(Phi, rho)**2 - d(Phi, zr)**2) / fch),
    c2=d(gam, zr) - 2 * rho * (d(Uch, rho) * d(Uch, zr) - d(Phi, rho) * d(Phi, zr) / fch),
    grad=sp.sqrt(d(gam, rho)**2 + d(gam, zr)**2),
    lap=d(gam, rho, 2) + d(gam, zr, 2),
    scale=d(tau, rho)**2 + d(tau, zr)**2,
    Ech=(d(Phi, rho)**2 + d(Phi, zr)**2) / fch,
    lap3Uch=d(Uch, rho, 2) + d(Uch, rho) / rho + d(Uch, zr, 2),
)
fn = {k: sp.lambdify((rho, zr), v, 'mpmath') for k, v in exprs.items()}
ok = True
random.seed(11)
mx = {k: mp.mpf(0) for k in ('q1', 'q2', 'c1', 'c2', 'eq', 'R1')}
amax = -mp.inf
for _ in range(400):
    rr = mp.mpf(10)**random.uniform(-4, 1.3)
    zz_ = mp.mpf(random.uniform(-8, 8))
    sc = fn['scale'](rr, zz_) * rr
    for k in ('q1', 'q2', 'c1', 'c2'):
        mx[k] = max(mx[k], abs(fn[k](rr, zz_)) / sc)
    mx['eq'] = max(mx['eq'], abs(fn['lap'](rr, zz_) + fn['grad'](rr, zz_) / rr) / fn['scale'](rr, zz_))
    # (R1) for the charged solution: Lap3 U = E  (Theta = 0); E = e^{2u}|grad psi|^2 = |grad Phi|^2/f
    mx['R1'] = max(mx['R1'], abs(fn['lap3Uch'](rr, zz_) - fn['Ech'](rr, zz_)) / fn['Ech'](rr, zz_))
    amax = max(amax, fn['gam'](rr, zz_))
print("closed form gamma satisfies the vacuum quadratures:      max rel residuals %s, %s" % (mp.nstr(mx['q1'], 5), mp.nstr(mx['q2'], 5)))
print("same gamma satisfies the charged quadratures (c=3/5):     max rel residuals %s, %s" % (mp.nstr(mx['c1'], 5), mp.nstr(mx['c2'], 5)))
print("charged solution: 3D-Laplace U = |grad Phi|^2/f (R1):     max rel residual  %s" % mp.nstr(mx['R1'], 5))
print("(T4) Lap alpha + |grad alpha|/rho = 0 (equality case):    max rel residual  %s" % mp.nstr(mx['eq'], 5))
print("(T1) max alpha over 400 random points = %s (must be <= 0)" % mp.nstr(amax, 8))
ok = ok and all(v < mp.mpf('1e-20') for v in mx.values()) and amax <= 0

ell = a3 - a2
b_formula = mp.log(mp.mpf(ell * (ell + 2 * s1 + 2 * s2)) / mp.mpf((ell + 2 * s1) * (ell + 2 * s2)))
tiny = mp.mpf('1e-12')   # (60-digit arithmetic: the closed form has cancellations ~rho^2 on the axis)
vals_mid = [fn['gam'](tiny, mp.mpf(x)) for x in (-0.9, -0.5, 0, 0.3, 0.45)]
vals_out = [fn['gam'](tiny, mp.mpf(x)) for x in (-7, -3.5, 2.5, 6)]
print("(T1) alpha on the middle rod: %s ; formula b = %s" % ([mp.nstr(v, 12) for v in vals_mid], mp.nstr(b_formula, 12)))
print("     alpha on the outer axis: %s" % [mp.nstr(v, 5) for v in vals_out])
ok = ok and all(abs(v - b_formula) < mp.mpf('1e-20') for v in vals_mid) and all(abs(v) < mp.mpf('1e-20') for v in vals_out) and b_formula < 0

# (T3) interior maximum of f on the middle rod
fax = sp.lambdify(zr, sp.limit(tau, rho, 0, '+'), 'mpmath')        # f(z) = U(0,z) on the axis (valid for z between the rods)
fprime = lambda x: mp.diff(fax, x)
z0 = mp.findroot(fprime, mp.mpf('-0.2'))
print("(T3) critical point of f on the middle rod: z0 = %s, f'(z0) = %s" % (mp.nstr(z0, 12), mp.nstr(fprime(z0), 3)))
for rr in ('1e-2', '1e-3', '1e-4'):
    rr = mp.mpf(rr)
    print("     rho=%s : (alpha(rho,z0)-b)/rho^2 = %s" % (mp.nstr(rr, 3), mp.nstr((fn['gam'](rr, z0) - b_formula) / rr**2, 8)))
ok = ok and abs((fn['gam'](mp.mpf('1e-4'), z0) - b_formula) / mp.mpf('1e-4')**2) < mp.mpf('1e-6')
for zo in (mp.mpf(3), mp.mpf(-5)):
    a2num = fn['gam'](mp.mpf('1e-8'), zo) / mp.mpf('1e-8')**2
    # outer axis: f(z) = tau(0,z)
    fo = lambda x: fn['tau'](mp.mpf('1e-30'), x)
    pred = -mp.diff(fo, zo)**2 / 2
    print("     outer axis z=%s : alpha/rho^2 = %s  vs  -f'(z)^2/2 = %s" % (mp.nstr(zo, 3), mp.nstr(a2num, 10), mp.nstr(pred, 10)))
    ok = ok and abs(a2num - pred) / abs(pred) < mp.mpf('1e-8') and a2num < 0

# (T2) Lemma 4 on the outer axis around z0 = 4 with R = 1 (lam = 1/2)
zc, lam = mp.mpf(4), mp.mpf(1) / 2
c0 = delta = mp.mpf(1) / 16
V = lambda r_, z_: -fn['gam'](r_, z_)
# K0 = {rho = lam*delta, (z-zc)^2 <= lam^2 (delta + c0)}
zs = [zc + lam * mp.sqrt(delta + c0) * (mp.mpf(i) / 200) for i in range(-200, 201)]
mK0 = min(V(lam * delta, z_) for z_ in zs)
eps_s = mK0 / (delta**2 * (delta + c0))            # eps for the rescaled function V(lam x)
worst = mp.inf
for _ in range(4000):
    rs = mp.mpf(10)**random.uniform(-6, mp.log10(delta))          # scaled rho in (0, delta)
    zmax = mp.sqrt(rs + c0)
    zsc = mp.mpf(random.uniform(-1, 1)) * zmax
    h = eps_s * rs**2 * (rs + c0 - zsc**2)
    val = V(lam * rs, zc + lam * zsc)
    worst = min(worst, (val - h) / (eps_s * rs**2))
print("(T2) Lemma 4 around (0,4): min_K0 V = %s ; min over D of (V - h)/(eps rho^2) = %s (must be >= 0)" % (mp.nstr(mK0, 6), mp.nstr(worst, 6)))
ok = ok and worst >= 0
print("ALL WEYL CHECKS PASSED" if ok else "SOME WEYL CHECK FAILED")

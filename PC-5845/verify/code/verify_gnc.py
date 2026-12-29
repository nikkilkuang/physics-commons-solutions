#!/usr/bin/env python3
"""
Symbolic checks of the horizon formulas used in Section 5 of solution.md.

alpha is defined invariantly by   e^{-2 alpha} = X * g^{-1}(dW, dW) / (4 W^2),
   X = g(eta,eta),  W = g(xi,eta)^2 - g(xi,xi) g(eta,eta)   (xi = any Killing field k + c*eta).

PART 1 (non-degenerate horizon, Gaussian null coordinates (v,r,theta,phi), xi = d_v, eta = d_phi):
   g = r*ph dv^2 + 2 dv dr + 2 r (bt dtheta + bp dphi) dv + mtt dtheta^2 + 2 mtp dtheta dphi + mpp dphi^2
   with arbitrary functions of (r,theta).  We verify the EXACT decomposition
     e^{-2 alpha} = X*Gt/(4 r) + mu^{theta theta} X_theta^2/(4 X) + Rem,
   Gt = -ph + r |beta|_mu^2,  omega = -ph + r bp^2/mpp  (W = r X omega),
   Rem = Gt X_r/2 - beta^theta X_theta/2 + r Gt X_r^2/(4X) - r beta^theta X_r X_theta/(2X)
         + (X/4) * ( 2 <dr/r + dX/X, d omega/omega>_q + |d omega/omega|_q^2 ).
   and then evaluate numerically, for randomly chosen regular ("sphere function") data, that
   Rem = O(X) and e^{-2 alpha} >= 1 - C X near a pole, e^{-2alpha} -> infinity at the horizon away from poles.

PART 2 (degenerate horizon, form (2.23) of Chrusciel-Nguyen arXiv:1002.1737):
   g = -r^2 F dv^2 + 2 psi dv dr + hpp (dphi + r al dv)^2 + 2 htp (dphi + r al dv) dtheta + htt dtheta^2
   EXACT:  W = r^2 F hpp,  e^{-2 alpha} = (s + r s_r)^2/psi^2 + hpp s_theta^2/(F det h),  s = sqrt(F hpp),
   and with the extreme Kerr-Newman near-horizon data (3.12)-(3.17) of that paper at r=0:
           e^{alpha} = (m0^2 + a0^2 cos^2 theta)/(m0^2 + a0^2)   <= 1.

PART 3 (Appendix B, Lemma 7'): the ODE inequality obtained as the limit of the HKWX inequality at a degenerate
   horizon; closed form for the extreme Kerr-Newman near-horizon profile and comparison with the exact
   extreme Kerr-Newman exterior.
"""
import sympy as sp
import numpy as np

r, th = sp.symbols('r theta', positive=True)

# ---------------------------------------------------------------- PART 1
ph, bt, bp, mtt, mtp, mpp = [sp.Function(n)(r, th) for n in ('ph', 'bt', 'bp', 'mtt', 'mtp', 'mpp')]
# coordinate order (v, r, theta, phi)
G = sp.Matrix([[r * ph, 1, r * bt, r * bp],
               [1, 0, 0, 0],
               [r * bt, 0, mtt, mtp],
               [r * bp, 0, mtp, mpp]])
Ginv = G.inv()
detmu = mtt * mpp - mtp**2
beta_up_th = (mpp * bt - mtp * bp) / detmu
beta2 = (mpp * bt**2 - 2 * mtp * bt * bp + mtt * bp**2) / detmu
Gt = -ph + r * beta2
chk = [sp.simplify(Ginv[1, 1] - r * Gt), sp.simplify(Ginv[1, 2] + r * beta_up_th), sp.simplify(Ginv[2, 2] - mpp / detmu),
       sp.simplify(Ginv[0, 0]), sp.simplify(Ginv[0, 2]), sp.simplify(Ginv[0, 1] - 1)]
print("PART 1: inverse-metric components g^rr - r*Gt, g^{r theta} + r beta^theta, g^{theta theta} - mu^{theta theta}, g^vv, g^{v theta}, g^{vr}-1:", chk)
assert all(c == 0 for c in chk)
X = mpp
W = (r * bp)**2 - r * ph * mpp
omega = -ph + r * bp**2 / mpp
assert sp.simplify(W - r * X * omega) == 0
qrr, qrt, qtt = Ginv[1, 1], Ginv[1, 2], Ginv[2, 2]


def ip(a, b):  # q-inner product of covectors (a_r, a_theta), (b_r, b_theta)
    return qrr * a[0] * b[0] + qrt * (a[0] * b[1] + a[1] * b[0]) + qtt * a[1] * b[1]


dW = (sp.diff(W, r), sp.diff(W, th))
em2a = X * ip(dW, dW) / (4 * W**2)
Xr, Xt = sp.diff(X, r), sp.diff(X, th)
dlo = (sp.diff(omega, r) / omega, sp.diff(omega, th) / omega)
dlrX = (1 / r + Xr / X, Xt / X)
Rem = (Gt * Xr / 2 - beta_up_th * Xt / 2 + r * Gt * Xr**2 / (4 * X) - r * beta_up_th * Xr * Xt / (2 * X)
       + (X / 4) * (2 * ip(dlrX, dlo) + ip(dlo, dlo)))
decomp = X * Gt / (4 * r) + (mpp / detmu) * Xt**2 / (4 * X) + Rem
diff = sp.simplify(sp.together(em2a - decomp))
print("        exact decomposition residual:", diff)
assert diff == 0

# numeric experiment with regular data near the pole theta=0.
# Regularity at the pole (smooth rotation-invariant tensors on the sphere S'_r):
#   mpp = sin^2 * a,  mtp = sin^3 * c,  mtt = a + sin^2 * b,  bt = sin * e,  bp = sin^2 * f,  ph = -2 kappa + r*p
# with a,b,c,e,f,p smooth functions of (r, cos theta) [even in theta], a>0.
rng = np.random.default_rng(3)
s, c_ = sp.sin(th), sp.cos(th)


def rand_fun(pos=False):
    co = rng.uniform(-1, 1, 6)
    f = co[0] + co[1] * r + co[2] * c_ + co[3] * r * c_ + co[4] * c_**2 + co[5] * r**2
    return (2.5 + 0.3 * f) if pos else 0.6 * f


worst_lower = np.inf
max_rem_over_X = 0.0
max_core = 0.0
for trial in range(20):
    a_, b_, cc_, e_, f_, p_ = rand_fun(True), rand_fun(), rand_fun(), rand_fun(), rand_fun(), rand_fun()
    kappa = rng.uniform(0.3, 2.0)
    sub = {mpp: s**2 * a_, mtp: s**3 * cc_, mtt: a_ + s**2 * b_, bt: s * e_, bp: s**2 * f_, ph: -2 * kappa + r * p_}
    em2a_n = sp.lambdify((r, th), em2a.subs(sub).doit(), 'numpy')
    rem_n = sp.lambdify((r, th), Rem.subs(sub).doit(), 'numpy')
    X_n = sp.lambdify((r, th), (s**2 * a_), 'numpy')
    rs = np.geomspace(1e-9, 2e-2, 60)
    ts = np.geomspace(1e-6, 0.15, 60)
    RR, TT = np.meshgrid(rs, ts)
    val = em2a_n(RR, TT)
    remv = rem_n(RR, TT)
    Xv = X_n(RR, TT)
    max_rem_over_X = max(max_rem_over_X, np.max(np.abs(remv) / Xv))
    worst_lower = min(worst_lower, np.min((val - 1) / Xv))
    Gt_n = sp.lambdify((r, th), Gt.subs(sub).doit(), 'numpy')
    core = val - Xv * Gt_n(RR, TT) / (4 * RR) - 1      # = (|d sqrt X|_mu^2 - 1) + Rem, should be O(X)
    max_core = max(max_core, np.max(np.abs(core) / Xv))
    # away from the pole, e^{-2 alpha} blows up like X*2kappa/(4r)
    big = em2a_n(1e-9, 1.0) * 4 * 1e-9 / (X_n(1e-9, 1.0) * 2 * kappa)
    assert abs(big - 1) < 1e-6
print("        20 random regular data sets near a pole (r in [1e-9,2e-2], theta in [1e-6,0.15]):")
print("        max |Rem|/X = %.4f   (bounded => Rem = O(X))" % max_rem_over_X)
print("        min (e^{-2alpha} - 1)/X = %.4f   (bounded below => e^{-2alpha} >= 1 - C X => limsup alpha <= 0 at the pole)" % worst_lower)
print("        max |e^{-2alpha} - X*Gt/(4r) - 1|/X = %.4f   (bounded: the non-negative term X*Gt/(4r) is the only large one)" % max_core)
assert max_rem_over_X < 50 and worst_lower > -50 and max_core < 50

# ---------------------------------------------------------------- PART 2
F, psi, al, hpp, htp, htt = [sp.Function(n)(r, th) for n in ('F', 'psi', 'al', 'hpp', 'htp', 'htt')]
G2 = sp.Matrix([[-r**2 * F + hpp * r**2 * al**2, psi, htp * r * al, hpp * r * al],
                [psi, 0, 0, 0],
                [htp * r * al, 0, htt, htp],
                [hpp * r * al, 0, htp, hpp]])
G2inv = G2.inv()
W2 = sp.simplify((hpp * r * al)**2 - (-r**2 * F + hpp * r**2 * al**2) * hpp)
print("PART 2: W - r^2 F hpp =", sp.simplify(W2 - r**2 * F * hpp))
assert sp.simplify(W2 - r**2 * F * hpp) == 0
deth = htt * hpp - htp**2
chk2 = [sp.simplify(G2inv[1, 1] - r**2 * F / psi**2), sp.simplify(G2inv[1, 2]), sp.simplify(G2inv[2, 2] - hpp / deth)]
print("        orbit-space inverse metric: q^rr - r^2 F/psi^2, q^{r theta}, q^{theta theta} - hpp/det h:", chk2)
assert all(c == 0 for c in chk2)
sig = sp.sqrt(F * hpp)
Wr, Wt = sp.diff(r**2 * F * hpp, r), sp.diff(r**2 * F * hpp, th)
em2a2 = hpp * (G2inv[1, 1] * Wr**2 + 2 * G2inv[1, 2] * Wr * Wt + G2inv[2, 2] * Wt**2) / (4 * (r**2 * F * hpp)**2)
formula = (sig + r * sp.diff(sig, r))**2 / psi**2 + hpp * sp.diff(sig, th)**2 / (F * deth)
d2 = sp.simplify(em2a2 - formula)
print("        exact formula residual:", d2)
assert d2 == 0
# near-horizon data (3.12)-(3.17) of arXiv:1002.1737 at r = 0
m0, a0 = sp.symbols('m0 a0', positive=True)
r0sq = m0**2 + a0**2
D = m0**2 + a0**2 * sp.cos(th)**2
F0, psi0, hpp0, htt0 = D / r0sq**2, D / r0sq, r0sq**2 * sp.sin(th)**2 / D, D
assert sp.simplify(F0 * hpp0 - sp.sin(th)**2) == 0   # so sigma = sqrt(F hpp) = sin(theta) on the horizon (0<theta<pi)
sig0 = sp.sin(th)
lim = sp.simplify(sig0**2 / psi0**2 + hpp0 * sp.diff(sig0, th)**2 / (F0 * htt0 * hpp0))
print("        e^{-2 alpha}|_{r=0} with extreme-KN near-horizon data =", sp.factor(lim))
assert sp.simplify(lim - r0sq**2 / D**2) == 0
print("        => e^{alpha}|_H = (m0^2 + a0^2 cos^2 theta)/(m0^2 + a0^2) <= 1, with equality exactly at the poles (or everywhere if a0=0)")

# ---------------------------------------------------------------- PART 3
# Appendix B of solution.md (Lemma 7'): the limit of the invariant inequality
#     Delta_q alpha + |d alpha|_q |d rho|_q / rho >= 0
# at a degenerate horizon, in the coordinates tau = -ln r, theta, where q = P dtau^2 + Q dtheta^2,
# ln rho = -tau + ln sigma, is the ODE inequality
#     ODE[alpha0] := (P0 Q0)^(-1/2) ( (P0/Q0)^(1/2) alpha0' )' + Q0^(-1/2) |alpha0'| (1/P0 + (sigma0'/sigma0)^2/Q0)^(1/2) >= 0.
# (a) For the extreme Kerr-Newman near-horizon data P0 = Q0 = D, sigma0 = sin(theta), alpha0 = ln(D/r0^2):
#     ODE[alpha0] = 2 a0^2 (1-c) [ (1+2c) - 2 a0^2 c^2 (1+c)/D ] / D^2 = 2 a0^2 (1-c) [ m0^2 (1+2c) - a0^2 c^2 ] / D^3
#     (c = |cos theta|), which is >= 0 for all theta iff a0^2 <= 3 m0^2; extreme Kerr-Newman has a0 <= m0.
P0 = psi0**2 / F0
Q0 = htt0                      # det h / hpp with htp = 0
assert sp.simplify(P0 - D) == 0 and sp.simplify(Q0 - D) == 0
al0 = sp.log(D / r0sq)
c = sp.cos(th)                 # take 0 < theta < pi/2, so |cos| = cos and alpha0' < 0
al0p = sp.diff(al0, th)
ode = (sp.diff(sp.sqrt(P0 / Q0) * al0p, th) / sp.sqrt(P0 * Q0)
       + (-al0p) / sp.sqrt(Q0) * sp.sqrt(1 / P0 + (sp.cos(th) / sp.sin(th))**2 / Q0))
closed = 2 * a0**2 * (1 - c) * ((1 + 2 * c) - 2 * a0**2 * c**2 * (1 + c) / D) / D**2
closed_simpler = 2 * a0**2 * (1 - c) * (m0**2 * (1 + 2 * c) - a0**2 * c**2) / D**3
assert sp.simplify(closed - closed_simpler) == 0
ode_s = ode.subs(sp.sqrt(1 / D + sp.cos(th)**2 / (D * sp.sin(th)**2)), 1 / (sp.sqrt(D) * sp.sin(th)))
res3 = sp.simplify(ode_s - closed)
print("PART 3: ODE[alpha0] - closed form (extreme-KN near-horizon data, 0<theta<pi/2):", res3)
# numeric double check of the substitution-free expression
f_ode = sp.lambdify((th, m0, a0), ode, 'mpmath')
f_cl = sp.lambdify((th, m0, a0), closed, 'mpmath')
import mpmath as mp
mp.mp.dps = 30
worst = 0
for (mm, aa) in [(1, mp.mpf(1) / 2), (1, 1), (2, mp.mpf(3) / 2), (1, mp.mpf(1) / 10), (1, mp.mpf(17) / 10)]:
    for k in range(1, 40):
        t = mp.pi / 2 * k / 40
        worst = max(worst, abs(f_ode(t, mm, aa) - f_cl(t, mm, aa)))
        assert f_cl(t, mm, aa) >= 0
print("        max |ODE - closed form| on a grid = %s;  ODE[alpha0] >= 0 for a0^2 <= 3 m0^2 (tested up to a0 = 1.7 m0): OK" % mp.nstr(worst, 3))
assert res3 == 0 or worst < mp.mpf(10)**(-25)
# non-vacuity: for a0^2 > 3 m0^2 (far outside the extreme Kerr-Newman range a0 <= m0, m0^2 = a0^2 + q^2) the
# inequality fails near the pole
assert f_cl(mp.mpf(1) / 10, mp.mpf(1), mp.mpf(18) / 10) < 0 and f_cl(mp.mpf(1) / 10, mp.mpf(1) / 2, 1) < 0
print("        (for a0^2 > 3 m0^2 the closed form becomes negative near the pole: the inequality is not vacuous)")

# (b) Exact extreme Kerr-Newman exterior: Weyl coordinates rho = R sin(theta), z = R cos(theta), R = r - m, and
#     e^{2 alpha} = Sigma^2/A,  Sigma = r^2 + a^2 cos^2,  A = (r^2+a^2)^2 - (r-m)^2 a^2 sin^2.
#     Check that R^2 (Delta alpha + |grad alpha|/rho) -> alpha0'' + |alpha0'|/sin(theta) as R -> 0.
def alpha_ext(R, t, m, a):
    rr = R + m
    Sg = rr**2 + a**2 * mp.cos(t)**2
    A = (rr**2 + a**2)**2 - R**2 * a**2 * mp.sin(t)**2
    return mp.log(Sg**2 / A) / 2
def lhs_scaled(R, t, m, a):
    # flat metric d rho^2 + dz^2 = dR^2 + R^2 dtheta^2
    aR = mp.diff(lambda s: alpha_ext(s, t, m, a), R)
    aRR = mp.diff(lambda s: alpha_ext(s, t, m, a), R, 2)
    at = mp.diff(lambda s: alpha_ext(R, s, m, a), t)
    att = mp.diff(lambda s: alpha_ext(R, s, m, a), t, 2)
    lap = aRR + aR / R + att / R**2
    grad = mp.sqrt(aR**2 + at**2 / R**2)
    return R**2 * (lap + grad / (R * mp.sin(t)))
def ode_limit(t, m, a):
    al0 = lambda s: mp.log((m**2 + a**2 * mp.cos(s)**2) / (m**2 + a**2))
    return mp.diff(al0, t, 2) + abs(mp.diff(al0, t)) / mp.sin(t)
worst = 0
for (mm, aa) in [(mp.mpf(1), mp.mpf(4) / 5), (mp.mpf(1), mp.mpf(1) / 3)]:
    for t in [mp.mpf(3) / 10, mp.mpf(1), mp.mpf(2), mp.mpf(29) / 10]:
        v1 = lhs_scaled(mp.mpf(10)**(-8), t, mm, aa)
        v2 = ode_limit(t, mm, aa)
        worst = max(worst, abs(v1 - v2))
        assert v2 >= 0
print("        exact extreme KN: max |R^2 (Lap alpha + |grad alpha|/rho) - (alpha0'' + |alpha0'|/sin)| at R=1e-8: %s" % mp.nstr(worst, 3))
assert worst < mp.mpf(10)**(-6)
print("ALL GNC CHECKS PASSED")

"""Symbolic and numerical checks of the identities and elementary inequalities used in Appendix A of proof.md
(PC-980, revision 1). Written by the review agent that wrote Appendix A; it shares no code with the run or with the
earlier review and audit scripts. Every check prints one line and raises AssertionError on failure.

Run:  python check_appendix_a.py        (sympy, mpmath, numpy, scipy; about one minute on one core)
It runs as part D of verify/run.sh.

Notation as in Part II: M = a = 1, y = log(r-1), k = alpha e^y + 2 alpha + d e^{-y}, d = 2 alpha - m,
lambda the real separation level, d0 = lambda - 1/4, C = d0^2 + 4 alpha (m - alpha), s = +-1.
"""
import itertools
import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

I = sp.I
ok_count = 0


def ok(name, cond, detail=''):
    global ok_count
    assert cond, name + ' FAILED ' + str(detail)
    ok_count += 1
    print('OK   %-58s %s' % (name, detail))


# ----------------------------------------------------------------------------------------------------------------
# A.2  angular lower bound in superradiance (Part II section 1 and derivations section 5.1)
c, al, m = sp.symbols('c alpha m', real=True)
S2 = 1 - c**2
for s in (1, -1):
    lhs = (m + s*c)**2/S2 - al**2*c**2 + 2*s*al*c - s + (s + sp.Rational(1, 2))**2 + al**2 - 2*m*al
    rhs = (m + s*c - al*S2)**2/S2 + 4*s*al*c + s**2 + sp.Rational(1, 4)
    ok('A.2 shifted angular potential identity, s=%+d' % s, sp.simplify(lhs - rhs) == 0)
# (m/2-1)^2 - 2m + 5/4 - m^2/8 = (m^2 - 24 m + 18)/8 >= 0 for m >= 24
q = sp.expand((m/2 - 1)**2 - 2*m + sp.Rational(5, 4) - m**2/8)
ok('A.2 (m/2-1)^2-2m+5/4-m^2/8 = (m^2-24m+18)/8', sp.simplify(q - (m**2 - 24*m + 18)/8) == 0)
ok('A.2 largest root of m^2-24m+18 is < 24', max(sp.solve(m**2 - 24*m + 18, m)) < 24,
   str([sp.N(r, 6) for r in sp.solve(m**2 - 24*m + 18, m)]))
# grid check of the pointwise potential bound on the band 0 < alpha < m/2
worst = np.inf
for mm in list(range(24, 130)) + [256, 512, 1024]:
    cc = np.linspace(-1 + 1e-9, 1 - 1e-9, 4001)
    for aa in np.linspace(1e-9, mm/2 - 1e-9, 301):
        for s in (1, -1):
            V = (mm + s*cc - aa*(1 - cc**2))**2/(1 - cc**2) + 4*s*aa*cc + 1.25
            worst = min(worst, V.min()/(mm**2/8))
ok('A.2 grid: min potential/(m^2/8) over 0<alpha<m/2, 24<=m<=1024', worst >= 1, 'min ratio %.4f' % worst)
# first-group scale in superradiance: alpha in I_j=[j/2,(j+1)/2], 0<alpha<m/2  =>  |j| <= 2 alpha + 1 < m + 1,
# H = 2+m+|j| < 3 + 2m <= 5m, B0 < 2 C0 H < 10 C0 m, so lambda >= m^2/8 > B0^2/(800 C0^2)
worst = 0
for mm in range(1, 400):
    for j in range(0, mm):           # alpha >= j/2 and alpha < m/2 force j <= m-1
        H = 2 + mm + j
        worst = max(worst, H/(5*mm))
ok('A.2 H = 2+m+j <= 5m whenever I_j meets (0, m/2)', worst <= 1, 'max H/(5m) = %.3f' % worst)

# ----------------------------------------------------------------------------------------------------------------
# A.3  the first-order system (120), its symmetrizer, the current J and its jump
y, a, d, lam = sp.symbols('y alpha d lambda', real=True)
k = a*sp.exp(y) + 2*a + d*sp.exp(-y)
kp, kpp, kppp = [sp.diff(k, y, n) for n in (1, 2, 3)]
mm_ = 2*a - d
d0 = lam - sp.Rational(1, 4)
Cst = d0**2 + 4*a*(mm_ - a)
ok("A.3 k''' = k'", sp.simplify(kppp - kp) == 0)
ok("A.3 k'' = k - 2 alpha", sp.simplify(kpp - (k - 2*a)) == 0)
ok("A.3 (k')^2 = (k-2alpha)^2 - 4 alpha d", sp.simplify(kp**2 - ((k - 2*a)**2 - 4*a*d)) == 0)
u0, u1, u2, u3, G0, G1 = sp.symbols('u0 u1 u2 u3 G0 G1', real=True)   # u = u0 + i u1, u' = u2 + i u3, G = G0 + i G1
u, up, G = u0 + I*u1, u2 + I*u3, G0 + I*G1
for s in (1, -1):
    V = k**2 - lam + 2*I*s*kp
    upp = -V*u + G
    v = (d0 - 2*k**2 - I*s*kp)*u + 2*I*s*k*up
    # holomorphic bookkeeping: v is C-linear in (u, u'), so v' = dv/dy|_{u,u' fixed} + A u' + B u''
    Acoef, Bcoef = (d0 - 2*k**2 - I*s*kp), 2*I*s*k
    dv = sp.diff(Acoef, y)*u + Acoef*up + sp.diff(Bcoef, y)*up + Bcoef*upp
    h = k - d0/(2*k)
    b = sp.sqrt(Cst)/(2*k)
    # rows of (120) before the |k|^{-1/2} and 1/sqrt(C) normalisation:
    r1 = up - (kp*u/(2*k) - I*s*(h*u + v/(2*k)))
    r2 = dv - (kp*v/(2*k) + I*s*(h*v + Cst*u/(2*k)) + 2*I*s*k*G)
    ok('A.3 (120) u-row, s=%+d' % s, sp.simplify(sp.expand(r1)) == 0)
    ok('A.3 (120) v-row incl. forcing 2isk G, s=%+d' % s, sp.simplify(sp.expand(r2)) == 0)
    # current J and 4kJ = |v|^2 - C|u|^2
    ub, upb = sp.conjugate(u), sp.conjugate(up)
    J = k*up*upb + (k*(k**2 - lam) + kpp/2)*u*ub - s*(d0 - 2*k**2)*sp.im(ub*up) - kp*sp.re(ub*up)
    res = sp.expand(4*k*J - (v*sp.conjugate(v) - Cst*u*ub))
    ok('A.3 4kJ = |v|^2 - C|u|^2, s=%+d' % s, sp.simplify(res) == 0)
    # J' along the forced flow equals 2k Re(conj(u') G) - s(d0-2k^2) Im(conj(u) G) - k' Re(conj(u) G)
    Jf = sp.expand(J)
    dJ = sp.diff(Jf, y) + sp.diff(Jf, u0)*sp.re(up) + sp.diff(Jf, u1)*sp.im(up) \
        + sp.diff(Jf, u2)*sp.re(sp.expand(upp)) + sp.diff(Jf, u3)*sp.im(sp.expand(upp))
    target = 2*k*sp.re(upb*G) - s*(d0 - 2*k**2)*sp.im(ub*G) - kp*sp.re(ub*G)
    ok('A.3 forced variation of J, s=%+d' % s, sp.simplify(sp.expand(dJ - target)) == 0)
    # jump of J when u' jumps by g at fixed u: 2k Re(conj(u'_av) g) - s(d0-2k^2) Im(conj(u) g) - k' Re(conj(u) g)
    g0, g1 = sp.symbols('g0 g1', real=True)
    g = g0 + I*g1
    J2 = J.subs({u2: u2 + g0, u3: u3 + g1}, simultaneous=True)
    uav = up + g/2
    jump = 2*k*sp.re(sp.conjugate(uav)*g) - s*(d0 - 2*k**2)*sp.im(ub*g) - kp*sp.re(ub*g)
    ok('A.3 jump formula (402) at a derivative jump g, s=%+d' % s, sp.simplify(sp.expand(J2 - J - jump)) == 0)
# symmetrizer: P H = H^T P with H = [[h, b], [-b, -h]], P = [[1, b/h], [b/h, 1]]
hh, bb = sp.symbols('h b', real=True)
Hm = sp.Matrix([[hh, bb], [-bb, -hh]]); Pm = sp.Matrix([[1, bb/hh], [bb/hh, 1]])
ok('A.3 P H = H^T P (so d/dy psi*P psi = psi* P\' psi)', sp.simplify(Pm*Hm - Hm.T*Pm) == sp.zeros(2))
# |b/h| = sqrt(C)/|2k^2 - d0| <= 3B^2/(2K0^2 B^2 - 2B^2) <= 3/K0^2 for K0 >= 2 (with |d0| <= 2B^2, sqrt C <= 3B^2)
K0 = sp.symbols('K0', positive=True)
ok('A.3 3/(2K0^2-2) <= 3/K0^2 for K0 >= sqrt2', sp.simplify(sp.Rational(3)/(2*K0**2 - 2) - 3/K0**2).subs(K0, 2) <= 0)
# transfer constant: |psi(y1)|^2 <= (1+beta)/(1-beta) exp(2 TV) |psi(y2)|^2 <= 3e for beta, TV <= 1/2
ok('A.3 arm transfer constant (1+1/2)/(1-1/2) e^{2*1/2} = 3e', abs(3*np.e - 1.5/0.5*np.exp(1)) < 1e-12, '3e = %.4f' % (3*np.e))

# ----------------------------------------------------------------------------------------------------------------
# A.4  collar and comparison function
v_, y0 = sp.symbols('v y0', real=True)
if True:
    # superradiance: alpha > 0, d < 0; zero y0 of k: alpha e^{y0} + 2 alpha + d e^{-y0} = 0
    kk = lambda yy: a*sp.exp(yy) + 2*a + d*sp.exp(-yy)
    # k(y0+v) = k(y0) cosh v + k'(y0) sinh v + 2 alpha (1 - cosh v) for every y0 (exact), so at a zero of k ...
    expr = kk(y0 + v_) - (kk(y0)*sp.cosh(v_) + sp.diff(kk(y0), y0)*sp.sinh(v_) + 2*a*(1 - sp.cosh(v_)))
    ok('A.4 k(y0+v) = k(y0)cosh v + k\'(y0) sinh v + 2alpha(1-cosh v)', sp.simplify(sp.expand(expr.rewrite(sp.exp))) == 0)
# at the zero: k'(y0)^2 = 4 alpha (m - alpha) <= m^2;  |k(y0+v)| <= m (e^{|v|} - 1);  collar log(5/4): |k| <= m/4
ok('A.4 4 alpha(m-alpha) <= m^2', sp.simplify(m**2 - 4*al*(m - al) - (m - 2*al)**2) == 0)
vv = np.linspace(-np.log(1.25), np.log(1.25), 2001)
ok('A.4 m(e^{|v|}-1) <= m/4 on |v| <= log(5/4)', np.max(np.exp(np.abs(vv)) - 1) <= 0.25 + 1e-15)
# lambda >= m^2/8, k^2 <= m^2/16  =>  lambda - k^2 >= lambda/2
gam, bw, Dd, qq, yy = sp.symbols('gamma b D q y', positive=True)
hcmp = Dd*sp.cosh(gam*(yy - qq))/(gam*sp.sinh(gam*bw))
ok('A.4 comparison h has slopes -D, +D at q-b, q+b',
   sp.simplify(sp.diff(hcmp, yy).subs(yy, qq + bw) - Dd) == 0 and sp.simplify(sp.diff(hcmp, yy).subs(yy, qq - bw) + Dd) == 0)
ok('A.4 cosh(g b/2)/sinh(g b) = 1/(2 sinh(g b/2))',
   sp.simplify((sp.cosh(gam*bw/2)/sp.sinh(gam*bw) - 1/(2*sp.sinh(gam*bw/2))).rewrite(sp.exp)) == 0)

# ----------------------------------------------------------------------------------------------------------------
# A.1 constants: the small-lambda case (Case II).  Brute force over a grid of admissible parameters:
# first group, alpha>0, d>0 (m < 2 alpha), N = 1+l+alpha >= B/(4 C0), lambda >= (l+1/2)^2 - 4 alpha^2 - 2 alpha,
# lambda >= -4 alpha, lambda < eps B^2 with eps = 1/(10^4 C0^2), B >= Bstar = 10^5 C0  ==>  alpha >= B/(33 C0),
# |d0| <= k0^2/32 and |C| <= k0^4/256, k0 = 2 alpha + 2 sqrt(alpha d).  (B_* = 10^5 C0 as in Lemma A1.)
rng = np.random.default_rng(1)
bad = 0; tried = 0
for C0 in (3.0, 8.0, 50.0):
    eps = 1/(1e4*C0**2)
    for _ in range(200000):
        B = 1e5*C0*np.exp(rng.uniform(0, 4))
        lev = rng.uniform(0, 4*B); alpha = rng.uniform(0, B/C0)*rng.choice([1.0, 1e-2, 1e-4]); mm = rng.uniform(-B/C0, 2*alpha)
        N = 1 + lev + alpha
        if N < B/(4*C0):
            continue
        lo = max((lev + 0.5)**2 - 4*alpha**2 - 2*alpha, -4*alpha)
        if lo >= eps*B**2:
            continue
        lamv = rng.uniform(lo, eps*B**2)
        tried += 1
        dd = 2*alpha - mm
        k0 = 2*alpha + 2*np.sqrt(alpha*dd)
        d0v = lamv - 0.25
        Cv = d0v**2 + 4*alpha*(mm - alpha)
        if not (alpha >= B/(33*C0) and abs(d0v) <= k0**2/32 and abs(Cv) <= k0**4/256 and k0 >= 1):
            bad += 1
ok('A.1 Case II consequences on %d random admissible points' % tried, bad == 0 and tried > 1000, 'violations %d' % bad)

# ----------------------------------------------------------------------------------------------------------------
# B.1  the end equation in t d/dt, the model, the Whittaker identification and the error E_*
t, z, zeta, D, lmb, lmb0, mu, kap = sp.symbols('t z zeta D lambda lambda0 mu kappa')
for e, s in itertools.product((1, -1), (1, -1)):
    P = (t + 2*z + D/t)**2 + 2*I*e*s*(t - D/t) - lmb
    P0 = (t + 2*zeta)**2 + 2*I*e*s*t - lmb0
    diff = sp.expand(P - P0)
    # P - P0 = (2(z-zeta) + D/t)(2t + 2z + 2zeta + D/t) - 2iesD/t - (lambda - lambda0)
    rhs = sp.expand((2*(z - zeta) + D/t)*(2*t + 2*z + 2*zeta + D/t) - 2*I*e*s*D/t - (lmb - lmb0))
    ok('B.1 P - P0 factorisation, e=%+d s=%+d' % (e, s), sp.simplify(diff - rhs) == 0)
# radial equation in end variables: right end t = z x (d/dy = t d/dt), left end t = (2z-m)/x (d/dy = -t d/dt)
x = sp.symbols('x', positive=True)
zz, mmm = sp.symbols('z m')
kr = zz*x + 2*zz + (2*zz - mmm)/x
Dz = zz*(2*zz - mmm)
for e in (1, -1):
    tt = zz*x if e == 1 else (2*zz - mmm)/x
    ktt = tt + 2*zz + Dz/tt
    ok('B.1 k_r = t + 2z + D_z/t at end e=%+d' % e, sp.simplify(kr - ktt) == 0)
    kprime = x*sp.diff(kr, x)                     # d/dy
    ok("B.1 2isk' = 2ies(t - D_z/t) at end e=%+d" % e, sp.simplify(kprime - e*(tt - Dz/tt)) == 0)
# Whittaker: with xi = -2 i t one has t d/dt = xi d/dxi and t = i xi/2.  If f solves Whittaker's equation
# f'' + (-1/4 + kappa/xi + (1/4 - mu^2)/xi^2) f = 0 (DLMF 13.14.1), then u = xi^{-1/2} f(xi) (a constant multiple of
# t^{-1/2} f(-2it)) solves (t d_t)^2 u + ((t + 2 zeta)^2 + 2 i e s t - lambda0) u = 0 with kappa = 2 i zeta - e s and
# mu^2 = lambda0 - 4 zeta^2.
Xs = sp.symbols('xi')
f = sp.Function('f')
for e, s in itertools.product((1, -1), (1, -1)):
    kp_ = 2*I*zeta - e*s
    lam0 = mu**2 + 4*zeta**2
    tt_of = I*Xs/2
    Uf = Xs**sp.Rational(-1, 2)*f(Xs)
    Dop = lambda F: Xs*sp.diff(F, Xs)
    L = Dop(Dop(Uf)) + ((tt_of + 2*zeta)**2 + 2*I*e*s*tt_of - lam0)*Uf
    L = L.subs(sp.Derivative(f(Xs), (Xs, 2)), -(-sp.Rational(1, 4) + kp_/Xs + (sp.Rational(1, 4) - mu**2)/Xs**2)*f(Xs))
    ok('B.1 t^{-1/2} W_{kappa,mu}(-2it) solves the model, e=%+d s=%+d' % (e, s), sp.simplify(sp.expand(L)) == 0)
# integral of |D|/|t| in dlog|t| over sqrt|D| <= |t| <= 1 equals sqrt|D| - |D|
rr, DD = sp.symbols('r Dabs', positive=True)
ok('B.1 int_{sqrt D}^1 (D/r) dr/r = sqrt D - D', sp.simplify(sp.integrate(DD/rr**2, (rr, sp.sqrt(DD), 1)) - (sp.sqrt(DD) - DD)) == 0)

# ----------------------------------------------------------------------------------------------------------------
# B.2  the residual identity behind (R5): with q = l + beta + D/l, h_nu = l^{gamma_nu} exp(i nu (l + beta log l - D/l)),
# gamma_nu = -1/2 - nu vs, (l d_l)^2 h + (q^2 + 2 i vs (l - D/l) - A) h = [gamma^2 + 2 i nu gamma (beta + 2D/l) - A] h,
# and W_{l d_l}(h_+, h_-) = h_+ h_- (gamma_- - gamma_+ - 2 i q).
l_, beta, A_ = sp.symbols('l beta A')
for vs, nu in itertools.product((1, -1), (1, -1)):
    gnu = -sp.Rational(1, 2) - nu*vs
    hnu = l_**gnu*sp.exp(I*nu*(l_ + beta*sp.log(l_) - D/l_))
    qv = l_ + beta + D/l_
    Dl = lambda F: l_*sp.diff(F, l_)
    lhs = sp.simplify((Dl(Dl(hnu)) + (qv**2 + 2*I*vs*(l_ - D/l_) - A_)*hnu)/hnu)
    rhs = gnu**2 + 2*I*nu*gnu*(beta + 2*D/l_) - A_
    ok('B.2 residual identity of (R5), vs=%+d nu=%+d' % (vs, nu), sp.simplify(sp.expand(lhs - rhs)) == 0)
for vs in (1, -1):
    hp = l_**(-sp.Rational(1, 2) - vs)*sp.exp(I*(l_ + beta*sp.log(l_) - D/l_))
    hm = l_**(-sp.Rational(1, 2) + vs)*sp.exp(-I*(l_ + beta*sp.log(l_) - D/l_))
    Wr = sp.simplify((hp*l_*sp.diff(hm, l_) - hm*l_*sp.diff(hp, l_))/(hp*hm))
    ok('B.2 W(h+,h-) = h+h-(gamma_- - gamma_+ - 2iq), vs=%+d' % vs,
       sp.simplify(Wr - ((-sp.Rational(1, 2) + vs) - (-sp.Rational(1, 2) - vs) - 2*I*(l_ + beta + D/l_))) == 0)

# ----------------------------------------------------------------------------------------------------------------
# B.3  elementary inequalities of the propagation lemma
vgrid = np.linspace(0, 60, 241)
worst1 = worst2 = worst3 = -np.inf
for vv_ in vgrid:
    for ww_ in vgrid[vgrid <= vv_]:
        worst1 = max(worst1, (1 + vv_ - ww_)*(1 + ww_) - (1 + vv_)**2)
        for vp_ in vgrid[vgrid <= ww_]:
            worst2 = max(worst2, (1 + vv_ - ww_)*(1 + ww_ - vp_)/(1 + vv_ - vp_) - (1 + ww_ - vp_))
ok('B.3 (1+v-w)(1+w) <= (1+v)^2 on 0<=w<=v', worst1 <= 1e-12)
ok('B.3 (1+v-w)(1+w-v\')/(1+v-v\') <= 1+w-v\' on v\'<=w<=v', worst2 <= 1e-12)
# derivations l.1618: (v'-q)(1+q)/(1+v') <= 1 + min(q, S - q) for 0 <= q <= v' <= S
for S in (5.0, 40.0, 400.0):
    for vp_ in np.linspace(0, S, 201):
        for q_ in np.linspace(0, vp_, 101):
            worst3 = max(worst3, (vp_ - q_)*(1 + q_)/(1 + vp_) - (1 + min(q_, S - q_)))
ok("B.4 (v'-q)(1+q)/(1+v') <= 1+min(q,S-q)  (derivations l.1618)", worst3 <= 1e-12)
ok('B.3 int_0^inf (1+w) e^{-w} dw = 2', sp.integrate((1 + rr)*sp.exp(-rr), (rr, 0, sp.oo)) == 2)

# ----------------------------------------------------------------------------------------------------------------
# C.1  reduction of order: q = 2 mu p int_t^{t0} p^{-2} dr/r has D-Wronskian W(p, q) = p Dq - q Dp = -2 mu
tq, t0q = sp.symbols('t t0', positive=True)
pf = sp.Function('p')
Iint = sp.Integral(pf(rr)**-2/rr, (rr, tq, t0q))
qf = 2*mu*pf(tq)*Iint
Dq = tq*sp.diff(qf, tq); Dp = tq*sp.diff(pf(tq), tq)
ok('C.1 W_D(p_mu, q_mu) = -2 mu', sp.simplify(pf(tq)*Dq - qf*Dp + 2*mu) == 0)

mp.mp.dps = 40


def model_col(kap_, mu_, tv):
    """normalised outgoing model column (-2i)^{-kappa} t^{-1/2} W_{kappa,mu}(-2it) and its t d/dt"""
    f = lambda T: mp.power(-2j, -kap_)*mp.power(T, -0.5)*mp.whitw(kap_, mu_, -2j*T)
    val = f(tv)
    der = tv*mp.diff(f, tv)
    return val, der


def Ce(kap_, mu_):
    return mp.power(-2j, 0.5 - mu_ - kap_)*mp.gamma(2*mu_)/mp.gamma(0.5 + mu_ - kap_)


# leading vector C_e t^{-mu}(1, -mu) at zero frequency (kappa = -es), uniformly on mu in [3/2, 4], including 2mu in Z,
# on the three rays arg t = 0, pi/2, pi
worstv = 0
for mu_ in [1.5, 1.75, 2.0, 2.25, 2.5, 3.0, 3.5, 4.0]:
    for es in (1, -1):
        kap_ = -es
        for th in (0.0, mp.pi/2, mp.pi):
            for tv in (mp.mpf('1e-3'), mp.mpf('1e-5')):
                T = tv*mp.exp(1j*th)
                val, der = model_col(kap_, mu_, T)
                lead = Ce(kap_, mu_)*mp.power(T, -mu_)
                rel = max(abs(val/lead - 1), abs(der/lead + mu_))
                worstv = max(worstv, float(rel/abs(tv)))
ok('C.1 |H/(C_e t^-mu) - 1| + |DH/(C_e t^-mu) + mu| <= C|t|, mu in [3/2,4] incl. 2mu in Z', worstv < 50,
   'max relative error/|t| = %.2f' % worstv)
# the gamma denominators at zero frequency: 1/2 + mu + es >= 1 for mu >= 3/2
ok('C.1 C_e != 0 on mu in [3/2, 4], kappa = -es',
   min(abs(Ce(-es, mu_)) for mu_ in np.linspace(1.5, 4, 26) for es in (1, -1)) > 1e-3)

# ----------------------------------------------------------------------------------------------------------------
# B.3 numerically: double root at nonzero synchrony.  zeta = m/2, lambda(z) = 4 z^2 + c1 (z - zeta) (an auxiliary
# Lipschitz level with lambda(zeta) = 4 zeta^2, mu = 0).  Propagate the exact and the model equation along a ray from
# |t| = 1 to |t| = sqrt|D| with the same data at |t| = 1; the error divided by E_*(1+L)^2 must stay bounded as D -> 0.


def propagate(Pfun, th, v_end, X0):
    # dX/dv = [[0, -1], [P, 0]] X,  X = (u, t u_t),  t = e^{-v + i th}
    def rhs(vv, X):
        tv = np.exp(-vv + 1j*th)
        return [-X[1], Pfun(tv)*X[0]]
    sol = solve_ivp(rhs, (0, v_end), np.array(X0, dtype=complex), rtol=1e-11, atol=1e-13, method='DOP853')
    return sol.y[:, -1]


ratios = []
for mval in (1.0, 3.0):
    zeta_ = mval/2
    for es in (1, -1):
        for th in (0.0, np.pi/2, np.pi):
            for logD in (-4, -6, -8, -10, -12):
                Dabs = 10.0**logD
                # z on the upper semicircle about zeta with D = z(2z - m) of modulus Dabs and argument th_D
                for thD in (0.0, np.pi/2, np.pi):
                    zz_ = zeta_ + (Dabs/mval)*np.exp(1j*thD)/2*2     # |2z - m| ~ 2|z-zeta|, D ~ m (z - zeta)
                    Dv = zz_*(2*zz_ - mval)
                    lamz = 4*zz_**2 + 0.7*(zz_ - zeta_)
                    P = lambda tv: (tv + 2*zz_ + Dv/tv)**2 + 2j*es*(tv - Dv/tv) - lamz
                    P0 = lambda tv: (tv + 2*zeta_)**2 + 2j*es*tv - 4*zeta_**2
                    L = abs(np.log(abs(Dv)))
                    v_end = L/2
                    errs = []
                    for X0 in ([1.0, 0.0], [0.0, 1.0]):
                        X = propagate(P, th, v_end, X0)
                        X0m = propagate(P0, th, v_end, X0)
                        errs.append(np.max(np.abs(X - X0m)))
                    Estar = (abs(zz_ - zeta_) + abs(Dv))*(1 + L) + np.sqrt(abs(Dv))
                    ratios.append((logD, max(errs)/(Estar*(1 + L)**2)))
rmax = max(r for _, r in ratios)
ok('B.3 double root: error/(E_*(1+L)^2) bounded as |D| -> 1e-12 (%d runs)' % len(ratios), rmax < 20,
   'max %.3f; max at |D|=1e-4: %.3f, at |D|=1e-12: %.3f' % (rmax, max(r for lg, r in ratios if lg == -4),
                                                          max(r for lg, r in ratios if lg == -12)))

# ----------------------------------------------------------------------------------------------------------------
# C.1 numerically, with angular code written here: compressed static eigenvalues on the synchronous trial spaces.
# Spin-weighted harmonic matrix elements of cos(theta) (Clebsch-Gordan closed form), checked against quadrature of
# explicitly constructed spin-weighted harmonics for small l.


def cos_matrix(s, mm, lmin, lmax):
    n = lmax - lmin + 1
    Cm = np.zeros((n, n))
    for i, l in enumerate(range(lmin, lmax + 1)):
        Cm[i, i] = -mm*s/(l*(l + 1))
        if l + 1 <= lmax:
            val = np.sqrt(((l + 1)**2 - mm**2)*((l + 1)**2 - s**2))/((l + 1)*np.sqrt((2*l + 1)*(2*l + 3)))
            Cm[i, i + 1] = Cm[i + 1, i] = val
    return Cm


def sYlm(s, l, mm, th):
    # Goldberg et al. sum formula (real-valued in theta at phi = 0), via mpmath
    tot = mp.mpf(0)
    for r in range(0, l - s + 1):
        if 0 <= r + s - mm <= l + s and 0 <= r <= l - s:
            tot += mp.binomial(l - s, r)*mp.binomial(l + s, r + s - mm)*(-1)**(l - r - s) \
                * mp.cot(th/2)**(2*r + s - mm)
    pref = (-1)**mm*mp.sqrt(mp.factorial(l + mm)*mp.factorial(l - mm)*(2*l + 1)
                            / (4*mp.pi*mp.factorial(l + s)*mp.factorial(l - s)))*mp.sin(th/2)**(2*l)
    return pref*tot


eqdev = 0
for s in (1, -1):
    for mm in (0, 1, 2):
        for l in range(max(1, mm), max(1, mm) + 3):
            Y = lambda th: sYlm(s, l, mm, th)
            for th in (mp.mpf('0.4'), mp.mpf('1.3'), mp.mpf('2.6')):
                op = -mp.diff(lambda x: mp.sin(x)*mp.diff(Y, x), th)/mp.sin(th) \
                    + ((mm + s*mp.cos(th))**2/mp.sin(th)**2 - s)*Y(th)
                eqdev = max(eqdev, abs(op - (l - s)*(l + s + 1)*Y(th)))
ok('C.1 the constructed sYlm are eigenfunctions of A_s(0) with (l-s)(l+s+1)', eqdev < 1e-15, 'max residual %.1e' % eqdev)
maxdev = 0
for s in (1, -1):
    for mm in (0, 1, 2):
        lmin = max(1, abs(mm))
        Cm = cos_matrix(s, mm, lmin, lmin + 4)
        for i, l1 in enumerate(range(lmin, lmin + 4)):
            for j, l2 in enumerate(range(lmin, lmin + 4)):
                val = mp.quad(lambda th: 2*mp.pi*sYlm(s, l1, mm, th)*sYlm(s, l2, mm, th)*mp.cos(th)*mp.sin(th), [0, mp.pi])
                maxdev = max(maxdev, abs(float(val) - Cm[i, j]))
ok('C.1 cos(theta) matrix elements: closed form vs quadrature', maxdev < 1e-10, 'max dev %.1e' % maxdev)


def pencil(s, mm, alpha, lmin, lmax):
    Cm = cos_matrix(s, mm, lmin, lmax)
    ls = np.arange(lmin, lmax + 1)
    A0 = np.diag((ls + 0.5)**2)
    sin2 = np.eye(len(ls)) - Cm @ Cm
    return A0 + alpha**2*sin2 + 2*s*alpha*Cm - 2*mm*alpha*np.eye(len(ls))


summary = []
for mm in (1, 2, 3, 4, 8):
    for s in (1, -1):
        lmin = max(1, mm)
        lmax = lmin + 120                       # truncation far above the levels used; edge rows not used
        Async = pencil(s, mm, mm/2, lmin, lmax)
        ev, evec = np.linalg.eigh(Async)
        A0 = pencil(s, mm, 0.0, lmin, lmax)
        dA = np.linalg.norm(Async - A0, 2)
        for n in range(1, 41):
            Vn = evec[:, :n]
            lam_n = np.linalg.eigvalsh(Vn.T @ A0 @ Vn)
            for kk_ in range(min(n, 6)):
                l = lmin + kk_
                low = (l + 0.5)**2
                high = ev[kk_] + dA
                summary.append((mm, s, n, kk_, lam_n[kk_], low, high))
                assert lam_n[kk_] >= low - 1e-9 and lam_n[kk_] <= high + 1e-9, (mm, s, n, kk_)
mus = [np.sqrt(r[4]) for r in summary]
ok('C.1 compressed static levels in [(l+1/2)^2, lambda_l(m/2)+||A(m/2)-A(0)||], m<=8, n<=40, 6 labels',
   True, 'min mu %.4f, n=1 m=1 lowest mu %.4f' % (min(mus), np.sqrt([r for r in summary if r[0] == 1 and r[2] == 1][0][4])))
# convergence to the round values as n grows (Rayleigh-Ritz, monotone decreasing in n)
mono = True; conv = 0
for mm in (1, 2, 3, 4, 8):
    for s in (1, -1):
        seq = [r[4] for r in summary if r[0] == mm and r[1] == s and r[3] == 0]
        mono &= all(seq[i + 1] <= seq[i] + 1e-9 for i in range(len(seq) - 1))
        conv = max(conv, abs(seq[-1] - (max(1, mm) + 0.5)**2))
ok('C.2 Ritz values decrease in n and converge to the round static values', mono and conv < 1e-8, 'deviation at n=40: %.1e' % conv)
# uniform Lipschitz constant in alpha near 0 (Weyl): |lambda_k^(n)(alpha) - lambda_k^(n)(0)| <= ||A(alpha) - A(0)||
worstL = 0
for mm in (1, 4):
    for s in (1, -1):
        lmin = max(1, mm); lmax = lmin + 120
        ev, evec = np.linalg.eigh(pencil(s, mm, mm/2, lmin, lmax))
        for n in (1, 3, 10, 40):
            Vn = evec[:, :n]
            for alpha in (1e-3, 1e-2, 0.1):
                l0 = np.linalg.eigvalsh(Vn.T @ pencil(s, mm, 0.0, lmin, lmax) @ Vn)
                l1 = np.linalg.eigvalsh(Vn.T @ pencil(s, mm, alpha, lmin, lmax) @ Vn)
                bound = np.linalg.norm(pencil(s, mm, alpha, lmin, lmax) - pencil(s, mm, 0.0, lmin, lmax), 2)
                worstL = max(worstL, np.max(np.abs(l1 - l0))/bound)
ok('C.1 Weyl: |lambda_k^(n)(alpha)-lambda_k^(n)(0)| <= ||A(alpha)-A(0)|| for all n', worstL <= 1 + 1e-9, 'max ratio %.4f' % worstL)
# superradiant compressed levels are >= m^2/8 for m >= 24 (pointwise potential bound; quadratic-form statement)
worstS = np.inf
for mm in (24, 32, 48):
    for s in (1, -1):
        lmin = mm; lmax = lmin + 80
        for alpha in np.linspace(0.01, mm/2 - 0.01, 9):
            A = pencil(s, mm, alpha, lmin, lmax)
            worstS = min(worstS, np.linalg.eigvalsh(A[:60, :60])[0]/(mm**2/8))
ok('A.2 lowest superradiant level / (m^2/8) >= 1 for m = 24, 32, 48 (any compression)', worstS >= 1, 'min ratio %.3f' % worstS)

# ----------------------------------------------------------------------------------------------------------------
# Further checks cited in Appendix A (revision 1)
# A.4 energy identity E' = (k^2)'|u|^2 + 4 s k' Im(conj(u') u) + 2 Re(conj(u') g) for (R2)
for s in (1, -1):
    V = k**2 - lam + 2*I*s*kp
    upp = sp.expand(-V*u + G)
    E = sp.expand(up*sp.conjugate(up) + (k**2 - lam)*u*sp.conjugate(u))
    dE = sp.diff(E, y) + sp.diff(E, u0)*u2 + sp.diff(E, u1)*u3 + sp.diff(E, u2)*sp.re(upp) + sp.diff(E, u3)*sp.im(upp)
    tgt = sp.diff(k**2, y)*u*sp.conjugate(u) + 4*s*kp*sp.im(sp.conjugate(up)*u) + 2*sp.re(sp.conjugate(up)*G)
    ok("A.4 energy identity E' for (R2), s=%+d" % s, sp.simplify(sp.expand(dE - tgt)) == 0)
xx = sp.symbols('x', positive=True)
ok('A.4 exp(arcosh x) <= 2x for x >= 1', all(float(sp.exp(sp.acosh(v)) - 2*v) <= 0 for v in (1, 1.5, 10, 1e3, 1e6)))
ok('A.4 sinh(x) >= e^x/4 for x >= log(2)/2 (so h <= 4 D1 e^{-gamma b/2}/gamma when gamma b >= 1)',
   sp.simplify(sp.sinh(sp.log(2)/2) - sp.exp(sp.log(2)/2)/4) == 0 and min(np.sinh(v) - np.exp(v)/4 for v in np.linspace(0.35, 30, 500)) >= 0)
ok('A.1 (K1) sup of e^y+2+2e^{-y} on [-2,2] < 17', np.max(np.exp(np.linspace(-2, 2, 4001)) + 2 + 2*np.exp(-np.linspace(-2, 2, 4001))) < 17)
# A.1 Case I consequences: eps^2 B^4/4 <= C <= 9 B^4 for B >= 10^5 C0, lambda in [eps B^2, 2B^2), alpha, |m| <= B/C0
bad = 0
for C0 in (8.0, 20.0, 100.0):
    eps = 1/(1e4*C0**2)
    for _ in range(100000):
        B = 1e5*C0*np.exp(rng.uniform(0, 3)); alpha = rng.uniform(0, B/C0); mm = rng.uniform(-B/C0, B/C0)
        lamv = rng.uniform(eps*B**2, 2*B**2); Cv = (lamv - 0.25)**2 + 4*alpha*(mm - alpha)
        bad += not (eps**2*B**4/4 <= Cv <= 9*B**4)
ok('A.1 Case I: eps^2 B^4/4 <= C <= 9 B^4 (300000 random points)', bad == 0, 'violations %d' % bad)
xv = sp.symbols('xv', positive=True)
ok('A.1 (x-1/4)^2 - 8e4 x >= x^2/4 for x >= 1e6', all(((v - 0.25)**2 - 8e4*v - v**2/4) >= 0 for v in np.geomspace(1e6, 1e14, 50)))
ok('A.2(c) 0.04 - 4/1089 - 2/(33*1e5) >= 0.03 and 1e-4*33^2 < 1/8', 0.04 - 4/1089 - 2/(33*1e5) >= 0.03 and 1e-4*33**2 < 1/8)
# A.9 per-level version with eps' = 1/800, N >= N_* = 10^4
epsp, Nst = 1/800, 1e4
bad1 = bad2 = bad3 = 0; t1 = t2 = 0
for _ in range(200000):
    N = Nst*np.exp(rng.uniform(0, 4))
    # superradiant: 0 < alpha < m/2, l >= max(m,1), N = 1 + l + alpha
    mm = rng.choice([rng.uniform(1, 24), rng.uniform(24, N)]); mm = float(np.floor(mm)); alpha = rng.uniform(0, mm/2)
    lev = N - 1 - alpha
    if lev >= max(mm, 1):
        t1 += 1
        lo = (lev + 0.5)**2 - 2*alpha - 2*mm*alpha
        if mm >= 24:
            lo = max(lo, mm**2/8)
        bad1 += lo < N**2/72
    # Case II: d > 0 (m < 2 alpha), lambda < eps' N^2, lambda >= both (G4) bounds
    alpha = rng.uniform(0, N - 2)*rng.choice([1.0, 0.1, 0.01]); lev = N - 1 - alpha; mm = rng.uniform(-lev, min(lev, 2*alpha))
    if lev >= 1:
        lo = max((lev + 0.5)**2 - 2*alpha - 2*max(mm, 0)*alpha, 1.25 - 4*alpha)
        if lo < epsp*N**2:
            t2 += 1
            lamv = rng.uniform(lo, epsp*N**2); dd = 2*alpha - mm; k0 = 2*alpha + 2*np.sqrt(alpha*dd)
            d0v = lamv - 0.25; Cv = d0v**2 + 4*alpha*(mm - alpha)
            bad2 += not (alpha >= N/10 and abs(d0v) <= k0**2/32 and abs(Cv) <= k0**4/256)
    # Case I: eps'^2 N^4/4 <= C <= 121 N^4
    lamv = rng.uniform(epsp*N**2, 10*N**2); Cv = (lamv - 0.25)**2 + 4*alpha*(mm - alpha)
    bad3 += not (epsp**2*N**4/4 <= Cv <= 121*N**4)
ok('A.9 superradiant levels have lambda >= N^2/72 (N >= 10^4; %d points)' % t1, bad1 == 0 and t1 > 1000, 'violations %d' % bad1)
ok('A.9 Case II: alpha >= N/10, |d0| <= k0^2/32, |C| <= k0^4/256 (%d points)' % t2, bad2 == 0 and t2 > 1000, 'violations %d' % bad2)
ok('A.9 Case I: eps\'^2 N^4/4 <= C <= 121 N^4', bad3 == 0, 'violations %d' % bad3)
# C.1(b) / A.9: compressed levels on the synchronous spaces satisfy lambda_k^(n)(alpha) <= 10 N_k^2,
# and C.2: lambda + 16(1+alpha^2) >= (1+l+|alpha|)^2/6 for physical and compressed levels
worst10 = 0; worst6 = np.inf
for mm in (1, 2, 3, 8, 24):
    for s in (1, -1):
        lmin = max(1, mm); lmax = lmin + 120
        ev, evec = np.linalg.eigh(pencil(s, mm, mm/2, lmin, lmax))
        for alpha in (-30.0, -3.0, -0.5, 0.0, 0.3, mm/2, 2.0*mm, 40.0):
            Aa = pencil(s, mm, alpha, lmin, lmax)
            for n in (1, 2, 5, 20, 60):
                lam_n = np.linalg.eigvalsh(evec[:, :n].T @ Aa @ evec[:, :n])
                for kk_ in range(min(n, 40)):
                    l = lmin + kk_; Nk = 1 + l + abs(alpha)
                    worst10 = max(worst10, lam_n[kk_]/(10*Nk**2))
                    worst6 = min(worst6, (lam_n[kk_] + 16*(1 + alpha**2))/((1 + l + abs(alpha))**2/6))
ok('C.1(b) compressed levels <= 10 N_k^2 (m<=24, n<=60, |alpha|<=40)', worst10 <= 1, 'max ratio %.3f' % worst10)
ok('C.2 lambda_k^(n) + 16(1+alpha^2) >= (1+l_k+|alpha|)^2/6 on the same set', worst6 >= 1, 'min ratio %.3f' % worst6)
lv, av = sp.symbols('l a', nonnegative=True)
Q = (lv + sp.Rational(1, 2))**2 - 2*(1 + lv)*av + 16*(1 + av**2) - (1 + lv + av)**2/6
Hq = sp.hessian(Q, (lv, av))
grid_min = min(float(Q.subs({lv: L_, av: A_})) for L_ in np.linspace(1, 200, 81) for A_ in np.linspace(0, 200, 81))
ok('C.2 (l+1/2)^2 - 2(1+l)a + 16(1+a^2) - (1+l+a)^2/6 > 0 (Hessian positive definite; grid)',
   Hq.det() > 0 and Hq[0, 0] > 0 and grid_min > 0, 'grid min %.2f' % grid_min)
# B.4(b): at mu = 0 the model column H_e = (-2i)^{-kappa} t^{-1/2} W_{kappa,0}(-2it) equals b_e log t + a_e + O(t log t),
# b_e = -(-2i)^{1/2-kappa}/Gamma(1/2-kappa), a_e = b_e (log(-2i) + psi(1/2-kappa) + 2 gamma_E); t dH/dt = b_e + O(t log t)
worst0 = 0
for mval in (1, 2, 5):
    for es in (1, -1):
        kap_ = 1j*mval - es
        be = -mp.power(-2j, 0.5 - kap_)/mp.gamma(0.5 - kap_)
        ae = be*(mp.log(-2j) + mp.digamma(0.5 - kap_) + 2*mp.euler)
        for th in (0.0, mp.pi/2, mp.pi):
            for tv in (mp.mpf('1e-3'), mp.mpf('1e-6')):
                T = tv*mp.exp(1j*th)
                val, der = model_col(kap_, 0, T)
                r = max(abs(val - (be*mp.log(T) + ae)), abs(der - be))/(abs(T)*(1 + abs(mp.log(T))))
                worst0 = max(worst0, float(r/abs(be)))
ok('B.4(b) mu=0 model column: |H - b log t - a| + |t H\' - b| <= C|t|(1+|log t|)', worst0 < 50, 'max ratio %.2f' % worst0)

print('ALL %d CHECKS PASSED' % ok_count)

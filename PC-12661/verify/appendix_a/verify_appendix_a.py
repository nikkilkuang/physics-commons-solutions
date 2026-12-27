"""Checks of the explicit formulas used in Appendix A (revision 1) of PC-012661 proof.md.

Written by the review agent that wrote Appendix A (not by the solver). These are checks of identities, constants and
exponents; they are not part of the proof. Needs sympy and mpmath (the versions of verify/requirements.txt suffice).
Usage: python3 -I verify_appendix_a.py      (exit code 0 iff all checks pass)
"""
import random
import sympy as sp
from mpmath import mp, mpf, atan, atan2, sin, cos, pi, diff, quad

mp.dps = 40
rng = random.Random(12661)
results = []


def check(name, ok, info=''):
    results.append((name, bool(ok)))
    print('%-4s %s %s' % ('PASS' if ok else 'FAIL', name, info))


# ---------------------------------------------------------------- A1 (Lemma 2.2(ii))
r, th, R, m, t = sp.symbols('r theta R m t', positive=True)
Zs = sp.symbols('Z')
# polar angle from the z-axis: rho = r sin(theta), z = r cos(theta), Z = rho + i z = i r e^{-i theta}
x, y = sp.symbols('x y', real=True)           # x = rho, y = z
Z = x + sp.I * y
w = sp.I * R / Z                              # = (R/r) e^{i theta}
F = (1 + w) / (1 - w)
w2 = 2 * m / sp.pi * sp.atan2(sp.im(sp.expand_complex(F)), sp.re(sp.expand_complex(F)))
lap = sp.simplify(sp.diff(w2, x, 2) + sp.diff(w2, y, 2))
check('A1 w_2 = (2m/pi) arg((1+w)/(1-w)), w = iR/Z, is harmonic', lap == 0)
# closed form (2m/pi) arctan(2 t sin(theta)/(1-t^2)) and boundary values, numerically
worst = mpf(0)
for _ in range(40):
    RR = mpf(rng.uniform(0.5, 3)); rr = RR * mpf(rng.uniform(1.01, 6)); tt = mpf(rng.uniform(0.02, 3.12))
    xx, yy = rr * sin(tt), rr * cos(tt)
    val = sp.re(sp.N(w2.subs({x: sp.Float(str(xx), 45), y: sp.Float(str(yy), 45), R: sp.Float(str(RR), 45), m: 1}), 40))
    closed = 2 / pi * atan(2 * (RR / rr) * sin(tt) / (1 - (RR / rr) ** 2))
    worst = max(worst, abs(mpf(str(val)) - closed))
check('A1 closed form arctan(2t sin/(1-t^2)) agrees', worst < mpf(10) ** -25, '(max diff %s)' % mp.nstr(worst, 3))
w2c = lambda rr, tt, RR=mpf(1), mm=mpf(1): 2 * mm / pi * atan2(2 * (RR / rr) * sin(tt), 1 - (RR / rr) ** 2)   # = the arctan form for r > R; smooth across r = R
bv = max(abs(w2c(1 + mpf(10) ** -30, tt) - 1) for tt in (mpf('0.3'), mpf('1.0'), mpf('2.0'), mpf('3.0')))
check('A1 w_2 -> m on r = R, -> 0 on the axis', bv < mpf(10) ** -20 and abs(w2c(mpf(2), mpf(10) ** -30)) < mpf(10) ** -25)
# radial derivative at r = R: -2m/(pi R sin theta); here R = 1, m = 1 (scaling)
worst = mpf(0)
for _ in range(20):
    tt = mpf(rng.uniform(0.05, 3.09))
    d = diff(lambda rr: w2c(rr, tt), mpf(1), direction=1, h=mpf(10) ** -12)
    worst = max(worst, abs(d + 2 / (pi * sin(tt))) * sin(tt))
check('A1 d/dr w_2 = -2m/(pi R sin theta) at r = R', worst < mpf(10) ** -8, '(max rel. err %s)' % mp.nstr(worst, 3))
rho_part = (r - R ** 2 / r) * sp.sin(th)
check('A1 d/dr [rho(1-R^2/r^2)] = 2 sin(theta) at r = R', sp.simplify(sp.diff(rho_part, r).subs(r, R) - 2 * sp.sin(th)) == 0)
check('A1 rho(1-R^2/r^2) = Re(Z - R^2/Z) (harmonic)', sp.simplify(sp.re(sp.expand_complex(Z - R ** 2 / Z)) - x * (1 - R ** 2 / (x ** 2 + y ** 2))) == 0)
# the bound: dPhi/dr >= 0 at the maximum point  <=>  m <= pi R sin^2
mm_ = sp.symbols('mm', positive=True)
sol = sp.solve(sp.Eq(2 * sp.sin(th) - 2 * mm_ / (sp.pi * R * sp.sin(th)), 0), mm_)
check('A1 dPhi/dr = 0 at m = pi R sin^2(theta)', len(sol) == 1 and sp.simplify(sol[0] - sp.pi * R * sp.sin(th) ** 2) == 0)
# z-bar half: z(1-R^2/r^2) = Im(Z + R^2/Z); exterior Poisson kernel bound; dPsi/dr at r = R
check('A1 z(1-R^2/r^2) = Im(Z + R^2/Z)', sp.simplify(sp.im(sp.expand_complex(Z + R ** 2 / Z)) - y * (1 - R ** 2 / (x ** 2 + y ** 2))) == 0)
psi = sp.symbols('psi', real=True)
P = (1 - t ** 2) / (1 - 2 * t * sp.cos(psi) + t ** 2)
diffP = sp.factor(sp.together(P - (1 - t) / (1 + t)))
# P - (1-t)/(1+t) = 2 t (1-t)(1+cos psi) / ((1+t)(1 - 2t cos psi + t^2)) >= 0 for 0 < t < 1
target = 2 * t * (1 - t) * (1 + sp.cos(psi)) / ((1 + t) * (1 - 2 * t * sp.cos(psi) + t ** 2))
check('A1 exterior Poisson kernel P_t >= (1-t)/(1+t)', sp.simplify(diffP - target) == 0, '(difference = %s)' % target)
mean_ok = abs(quad(lambda s: (1 - mpf('0.3') ** 2) / (1 - 2 * mpf('0.3') * cos(s) + mpf('0.3') ** 2), [0, 2 * pi]) / (2 * pi) - 1) < mpf(10) ** -30
check('A1 the kernel has mean 1', mean_ok)
mp_, a0 = sp.symbols('m_p a_0', real=True)
Psi = mp_ + (r - R ** 2 / r) * sp.cos(th) - (mp_ - a0) * (r - R) / (r + R)
check('A1 Psi = m_+ on r = R and dPsi/dr = 2 cos(theta) - (m_+ - a_0)/(2R)',
      sp.simplify(Psi.subs(r, R) - mp_) == 0 and sp.simplify(sp.diff(Psi, r).subs(r, R) - (2 * sp.cos(th) - (mp_ - a0) / (2 * R))) == 0)
# arithmetic of the conclusion: m_+ - a_0 <= 4R, a_0 - m_- <= 4R, m_- < 0 < m_+  =>  |a_0| < 4R, |z| < 8R (random test)
bad = 0
for _ in range(20000):
    RR = rng.uniform(0.1, 5); a = rng.uniform(-10, 10); mp1 = rng.uniform(0, a + 4 * RR); mm1 = rng.uniform(a - 4 * RR, 0)
    if mp1 <= 0 or mm1 >= 0:
        continue
    if not (abs(a) < 4 * RR and mp1 < 8 * RR and mm1 > -8 * RR):
        bad += 1
check('A1 the inequalities give |a_0| < 4R and |z| < 8R', bad == 0)

# ---------------------------------------------------------------- A2: identity (A2.2)
X = sp.symbols('x0:3')
idx = range(3)
a = [[sp.Rational(rng.randint(-9, 9), 50) for _ in idx] for _ in idx]
a = [[(a[i][j] + a[j][i]) / 2 for j in idx] for i in idx]
b = [[[sp.Rational(rng.randint(-9, 9), 20) for _ in idx] for _ in idx] for _ in idx]
b = [[[(b[i][j][k] + b[j][i][k]) / 2 for k in idx] for j in idx] for i in idx]
csym = {}
for i in idx:
    for j in range(i, 3):
        for k in idx:
            for l in range(k, 3):
                csym[(i, j, k, l)] = sp.Symbol('c_%d%d%d%d' % (i, j, k, l))


def c(i, j, k, l):
    i, j = min(i, j), max(i, j); k, l = min(k, l), max(k, l)
    return csym[(i, j, k, l)]


def jets(lam):
    g0 = sp.Matrix(3, 3, lambda i, j: (1 if i == j else 0) + a[i][j])
    g1 = [sp.Matrix(3, 3, lambda i, j: lam * b[i][j][k]) for k in idx]          # d_k g_ij
    g2 = [[sp.Matrix(3, 3, lambda i, j: c(i, j, k, l)) for l in idx] for k in idx]  # d_k d_l g_ij
    return g0, g1, g2


def difference(lam):
    g0, g1, g2 = jets(lam)
    gi = g0.inv()
    gi1 = [-gi * g1[k] * gi for k in idx]                                        # d_k g^{ij}
    dg = lambda k, i, j: g1[k][i, j]
    ddg = lambda k, l, i, j: g2[k][l][i, j]
    Gam = [[[sum(gi[kk, ll] * (dg(i, j, ll) + dg(j, i, ll) - dg(ll, i, j)) for ll in idx) / 2 for j in idx] for i in idx] for kk in idx]
    dGam = [[[[sum(gi1[mm][kk, ll] * (dg(i, j, ll) + dg(j, i, ll) - dg(ll, i, j)) + gi[kk, ll] * (ddg(mm, i, j, ll) + ddg(mm, j, i, ll) - ddg(mm, ll, i, j))
                   for ll in idx) / 2 for j in idx] for i in idx] for kk in idx] for mm in idx]
    Rs = 0
    for i in idx:
        for j in idx:
            s = 0
            for kk in idx:
                s += dGam[kk][kk][i][j] - dGam[j][kk][i][kk]
                for ll in idx:
                    s += Gam[kk][kk][ll] * Gam[ll][i][j] - Gam[kk][j][ll] * Gam[ll][i][kk]
            Rs += gi[i, j] * s
    detg = g0.det()
    sq = sp.sqrt(detg)
    dsq = [sq * sum(gi[i, j] * g1[k][i, j] for i in idx for j in idx) / 2 for k in idx]
    V = [sum(gi[i, j] * gi[k, l] * (dg(i, j, l) - dg(l, i, j)) for i in idx for j in idx for l in idx) for k in idx]
    dV = 0
    for k in idx:
        for i in idx:
            for j in idx:
                for l in idx:
                    dV += (gi1[k][i, j] * gi[k, l] + gi[i, j] * gi1[k][k, l]) * (dg(i, j, l) - dg(l, i, j)) + gi[i, j] * gi[k, l] * (ddg(k, i, j, l) - ddg(k, l, i, j))
    div = sum(dsq[k] * V[k] for k in idx) + sq * dV
    return sp.expand(sq * Rs - div)


D1 = difference(1)
check('A2 sqrt(g) R - d_k(sqrt(g) V^k) contains no second derivatives of g', all(sp.simplify(D1.coeff(s)) == 0 for s in csym.values()))
D2 = difference(3)
check('A2 ... and is quadratic in the first derivatives', sp.simplify(D2 - 9 * D1) == 0)
# at g = delta, V^k = d_i g_ik - d_k g_ii (the ADM integrand); the difference is O(|g - delta| |dg|)
V0 = [sum((1 if i == j else 0) * (1 if k == l else 0) * (b[j][l][i] - b[i][j][l]) for i in idx for j in idx for l in idx) for k in idx]
adm = [sum(b[i][k][i] - b[i][i][k] for i in idx) for k in idx]
check('A2 V^k = d_i g_ik - d_k g_ii at g = delta', all(sp.simplify(V0[k] - adm[k]) == 0 for k in idx))

# ---------------------------------------------------------------- A4(i): the reduction at grad f = 0
kap, ff = sp.symbols('kappa f', real=True)
Kp = sp.Matrix(3, 3, lambda i, j: sp.Symbol('k%d%d' % (min(i, j), max(i, j))))
Kp = Kp.subs(Kp[2, 2], kap * ff - Kp[0, 0] - Kp[1, 1])                        # tr K' = kappa f (gauge at df = 0)
trK = sp.simplify(Kp.trace())
Q = sum(Kp[i, j] ** 2 for i in idx for j in idx) - trK ** 2
dens = sp.expand(Q + 2 * kap * ff * trK)                                     # Q(K') + 2 kappa f tr h,  tr h = tr K'
check('A4 Q(K\') + 2 kappa f tr h = |K\'|^2 + (kappa f)^2 at grad f = 0',
      sp.simplify(dens - (sum(Kp[i, j] ** 2 for i in idx for j in idx) + (kap * ff) ** 2)) == 0)
worst = 0.0
for _ in range(20000):
    S = 10 ** rng.uniform(-6, 6); C = (1 + S * S) ** 0.5; u1 = rng.gauss(0, 1); u2 = rng.gauss(0, 1)
    worst = max(worst, (u1 * u1 + u2 * u2) ** 0.5 - C * (u1 * u1 / C ** 2 + u2 * u2) ** 0.5)
check('A4 |dU|_q <= C_S |dU|_qbar (random)', worst <= 1e-12)

# ---------------------------------------------------------------- A5: the matrix A
mu, Nn, fs, ft, s0, ss = sp.symbols('mu N f_s f_theta s_0 s', real=True)
qbar = sp.exp(2 * mu) * sp.eye(2) + Nn ** 2 * sp.Matrix([[fs * fs, fs * ft], [ft * fs, ft * ft]])
CS = sp.sqrt(1 + Nn ** 2 * sp.exp(-2 * mu) * (fs ** 2 + ft ** 2))
A = sp.simplify(sp.sqrt(qbar.det()) * qbar.inv())
Aform = CS * (sp.eye(2) - Nn ** 2 * sp.exp(-2 * mu) / CS ** 2 * sp.Matrix([[fs * fs, fs * ft], [ft * fs, ft * ft]]))
check('A5 A = sqrt(det qbar) qbar^{-1} = C_S(I - N^2 e^{-2mu} Df x Df / C_S^2)', sp.simplify(A - Aform) == sp.zeros(2, 2))
check('A5 det A = 1', sp.simplify(Aform.det() - 1) == 0)
ev = list(Aform.subs({mu: 0, Nn: 1, fs: sp.Rational(3, 4), ft: sp.Rational(-2, 3)}).eigenvals().keys())
cs0 = CS.subs({mu: 0, Nn: 1, fs: sp.Rational(3, 4), ft: sp.Rational(-2, 3)})
check('A5 eigenvalues C_S and 1/C_S', sorted([sp.N(e, 30) for e in ev]) == sorted([sp.N(cs0, 30), sp.N(1 / cs0, 30)]))
check('A5 A^{s theta} = -N^2 e^{-2mu} f_s f_theta / C_S', sp.simplify(Aform[0, 1] + Nn ** 2 * sp.exp(-2 * mu) * fs * ft / CS) == 0)
# reflection: the pull-back of qbar by iota(s,theta) = (2s_0 - s, theta) has coefficient matrix P A(iota) P
Pm = sp.diag(-1, 1)
qpull = Pm * qbar * Pm
Apull = sp.simplify(sp.sqrt(qpull.det()) * qpull.inv())
check('A5 coefficient of iota^* qbar is P A P', sp.simplify(Apull - Pm * A * Pm) == sp.zeros(2, 2))
va, vb = sp.Matrix(sp.symbols('v1 v2')), sp.Matrix(sp.symbols('u1 u2'))
check('A5 (P A P)(P a).(P b) = (A a).b', sp.simplify(((Pm * A * Pm) * (Pm * va)).dot(Pm * vb) - (A * va).dot(vb)) == 0)

# ---------------------------------------------------------------- A7: exponents
al, d = sp.symbols('alpha d', positive=True)
beta = (1 + 2 * al) / (1 + al)
al1 = al ** 2 / (1 + al)
gam = al ** 2 / (1 + 2 * al)
check('A7 eps^alpha d^-alpha = d^alpha_1 for eps = d^beta', sp.simplify(al * beta - al - al1) == 0)
check('A7 eps^-1 d^(1+alpha) = d^alpha_1', sp.simplify(1 + al - beta - al1) == 0)
check('A7 eps <= d/8 iff d <= 8^{-(1+alpha)/alpha}', sp.simplify((beta - 1) - al / (1 + al)) == 0)
check('A7 alpha_1/beta = alpha(1-1/beta) = gamma', sp.simplify(al1 / beta - gam) == 0 and sp.simplify(al * (1 - 1 / beta) - gam) == 0)
ok = all(0 < float(gam.subs(al, v)) < float(al1.subs(al, v)) < v for v in (0.01, 0.1, 0.3, 0.5, 0.9, 0.99))
check('A7 0 < gamma < alpha_1 < alpha', ok)

npass = sum(1 for _, o in results if o)
print('summary: %d of %d checks passed' % (npass, len(results)))
raise SystemExit(0 if npass == len(results) else 1)

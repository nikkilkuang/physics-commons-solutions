"""Independent check of ALL numerical inequalities of Steps 3, 4 and 4.4 (new form of (h4)), written from the text only.
No reduction "th = 1 is the worst case" is used: every inequality is evaluated for the actual (theta, A_0), theta from 1 to 1e8,
A_0 = 1e-7 exp(-80 theta^2) * exp(-extra), extra from 0 to 1e18 (so A_0 is handled through its logarithm).
All quantities that contain A_0 are written as mpf with a huge exponent range (mpmath has unbounded exponents), 60 digits.
o(1) terms (sigma -> 0) are modelled by explicit small numbers dl = delta_sigma/s etc. and it is recorded how small they have to be.
"""
import random
from mpmath import mp, mpf, exp, log, sqrt, pi, cos
mp.dps = 60
random.seed(20261231)
worst = {}
def chk(name, lhs, rhs):
    """records min over samples of the relative slack (rhs-lhs)/|rhs| ; must be >= 0"""
    sl = (rhs - lhs) / (abs(rhs) if rhs != 0 else 1)
    if name not in worst or sl < worst[name][0]:
        worst[name] = (sl, th_cur, lA_cur)

samples = []
for th in [1, 1.0000001, 1.001, 1.01, 1.1, 1.5, 2, 3, 5, 10, 100, 1e4, 1e6, 1e8]:
    for extra in [0, 1e-6, 1, 10, 1e3, 1e9, 1e18]:
        samples.append((mpf(th), mpf(extra)))
for _ in range(3000):
    th = 1 + mpf(random.random()) ** 3 * 10 ** mpf(random.uniform(-6, 8))
    extra = mpf(random.choice([0, 0, 1])) * 10 ** mpf(random.uniform(-6, 18))
    samples.append((th, extra))

for th, extra in samples:
    lA = -7 * log(mpf(10)) - 80 * th ** 2 - extra
    A = exp(lA)
    th_cur, lA_cur = th, lA
    dl = mpf('5e-5') / th            # delta_sigma/s  <= 2.5e-5/theta (used once with factor 1, once with factor 2)
    e1 = 1 / (4 * sqrt(th)); eta1 = 1 / (800 * th); eta0 = mpf('0.7') * th ** mpf('-1.5') * sqrt(A)
    chk('eta_0 < eta_1', eta0, eta1)
    # (3a)
    chk('(4.8) 1/(1-2 eta_1) with |T| <= 1.0004 A_0', mpf('1.0004') / (1 - 2 * eta1), mpf('1.003'))
    chk('(3f) conormal: 1/2 <= sqrt3/2 - 1/5', mpf(1) / 2, sqrt(mpf(3)) / 2 - mpf(1) / 5)
    # (3g): exact integral of the lower bound for y'
    ys = sqrt(mpf('1.003') * A)
    c = th * ys / A
    chk('3 eps_1 = .75 th^-1/2', 3 * e1, mpf('0.75') / sqrt(th) * (1 + mpf(10) ** -50))
    chk('th eta_0 y*/A_0 <= .702 th^-1/2', c * eta0, mpf('0.702') / sqrt(th))
    chk('th eta_1 y*/A_0 >= 1/(800 sqrt A_0)', 1 / (800 * sqrt(A)), c * eta1)
    quot = (3 * e1 + c * eta1) / (3 * e1 + c * eta0)
    chk('quotient >= sqrt(th)/(1200 sqrt A_0)', sqrt(th) / (1200 * sqrt(A)), quot)
    chk('... >= exp(40 th^2)', exp(40 * th ** 2), sqrt(th) / (1200 * sqrt(A)))
    I = e1 ** 2 / (mpf('2.02') * c) * log(quot)
    chk('(3g) integral > 1.2 y_*', mpf('1.2') * ys, I)
    # (4a)
    smax = mpf('1.003') * A
    chk('(4a) eps_1 sqrt(s) < 1/2', e1 * sqrt(smax), mpf(1) / 2)
    b1 = e1 ** 2 / (3 * pi)
    chk('(4a) beta_1 < .00664/th', b1, mpf('0.00664') / th)
    # (4.11): coefficients of s
    chk('(4.11) upper', 2 * eta1 + b1 + dl, mpf('0.0092') / th)
    chk('(4.11) lower', 4 * eta1 + b1 + dl, mpf('0.0117') / th)
    # (4d)
    chk('(4d) 3 pi 1.5 A_0 < 1/4', 3 * pi * mpf('1.5') * A, mpf(1) / 4)
    # (4f)
    l1 = 1 - mpf('0.01') / th; m1 = 1 - mpf('0.02') / th
    chk('mu_1 >= .98', mpf('0.98'), m1 * (1 + mpf(10) ** -50))
    sm = (1 + mpf('0.0092') / th) / m1
    chk('(4f) s^- <= 1.03 s', sm, mpf('1.03'))
    chk('(4f) double integral < 31 th s * length', (l1 - mpf('0.7')) * mpf('1.03'), 31 * th * (l1 - m1))
    M = mpf('3.1e5') * th ** 3
    chk('(4f) |I_0|', 31 * th / M, mpf('1e-4') / th ** 2 * (1 + mpf(10) ** -50))
    ycoef = 9 * M * smax            # y_i^2 <= ycoef * q_i
    chk('(4f) y_i^2 <= .3 th^3 e^{-80 th^2} q_i', ycoef, mpf('0.3') * th ** 3 * exp(-80 * th ** 2))
    chk('(4f) ... <= 1e-30 q_i', mpf('0.3') * th ** 3 * exp(-80 * th ** 2), mpf(10) ** -30)
    ks = mpf('1.0092') * smax * (th / A) / 2 + mpf('5e-4') * th
    chk('(4f) curvature term <= .507 th', ks, mpf('0.507') * th)
    # q <= 2 pi + .507 th + 3u + sqrt(ycoef q): solve the quadratic inequality exactly instead of using sqrt(q) <= 1+q
    for u in [mpf(0), mpf('1e-6'), mpf('0.002'), mpf(1), mpf(100), mpf('1e6')]:
        B = 2 * pi + mpf('0.507') * th + 3 * u
        z = (sqrt(ycoef) + sqrt(ycoef + 4 * B)) / 2      # sqrt(q) <= z
        chk('(4f) q_i <= 6.791 th + 3.01 u', z ** 2, mpf('6.791') * th + mpf('3.01') * u)
    sg2 = 1 - l1 ** 2                                       # smallest value of 1-lambda^2 on (.7, lambda_1)
    chk('(4f) 1-lambda^2 >= .0199/th', mpf('0.0199') / th, sg2 * (1 + mpf(10) ** -50))
    u0 = 5 * sqrt(A) / sqrt(sg2)
    chk('(4f) u_i <= 36 sqrt(th A_0)', u0, 36 * sqrt(th * A))
    chk('(4f) 36 sqrt(th A_0) <= .002', 36 * sqrt(th * A), mpf('0.002'))
    q0 = mpf('6.791') * th + mpf('3.01') * u0
    chk('(4f) q_i <= 6.8 th', q0, mpf('6.8') * th)
    splus = (1 + mpf('0.0092') / (th * mpf('0.7'))) * smax   # largest s^+ on (.7,1)
    chk('(4f) s^+ <= 1.5 A_0', splus, mpf('1.5') * A)
    # (*) in the two cases, at lambda = .7 , .85, lambda_1 (after multiplication by 1-lambda^2)
    chk('(*) case 1', mpf('1.385') / th, 3 * pi / q0)
    for lam in [mpf('0.7'), mpf('0.85'), l1]:
        s2 = 1 - lam ** 2; uu = 5 * sqrt(A) / sqrt(s2)
        chk('(*) case 2', mpf('1.385') / th * splus / s2, uu ** 2 / (mpf('6.791') * th + mpf('3.01') * uu))
    # (4g)
    chk('(4g) s^+ <= (1+.0132/th)s', 1 + mpf('0.0092') / (mpf('0.7') * th), 1 + mpf('0.0132') / th)
    chk('(4g) cost of I_0', mpf('1.385') / th * mpf('1e-4') / th ** 2 / sg2, mpf('0.007') / th)
    p = mpf('0.6925') / th
    up = (1 + mpf('0.0132') / th) * exp(mpf('0.007') / th) * (mpf('0.3') / (1 + p) + mpf('0.01') / th)
    chk('(4g) upper bound <= .3-.106/th', up, mpf('0.3') - mpf('0.106') / th)
    lo = (1 - mpf('0.0117') / th) - mpf('0.02') / th * mpf('1.03') - (mpf('0.7') + mpf('0.0092') / th)
    chk('(4g) lower bound >= .3-.0415/th', mpf('0.3') - mpf('0.0415') / th, lo * (1 + mpf(10) ** -50))
    # the contradiction itself: th*(lower - upper) must be > 0 and bounded below
    chk('(4g) th*(lower-upper) >= .06', mpf('0.06'), th * (lo - up))
bad = 0
for k, (sl, t, l) in worst.items():
    flag = 'ok' if sl >= 0 else 'FAIL'
    bad += sl < 0
    print(f'{k:48s} min rel. slack {mp.nstr(sl, 5):>12s}  at theta={mp.nstr(t, 6):>10s} log A_0={mp.nstr(l, 6):>12s}  {flag}')
print('samples', len(samples), ' failures', bad)

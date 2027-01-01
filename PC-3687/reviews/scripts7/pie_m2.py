"""(M2) and the formula for Re s<=0 that follows it (used in Step 3 and in 6.6), N from the definition.  usage: pie_m2.py"""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import math, cmath, random
import pie_scan as S
from flint import acb, ctx
PI = acb.pi; R = random.Random(8); sn = lambda x: (PI()*x).sin(); two = lambda x: (x*acb(2).log()).exp()
def acc(f):
    p = 200
    while p < 40000:
        ctx.prec = p; x = f()
        if x.is_finite() and x.rel_accuracy_bits() > 40: return x
        p *= 2
    raise RuntimeError('no accuracy')
for lo, hi in ((20, 60), (60, 200), (200, 600)):
    w = wl = 0; n = 0
    for _ in range(25):
        r = R.uniform(lo, hi); a = R.uniform(-math.pi/2, math.pi/2); s0 = r*cmath.exp(1j*a); t0 = complex(R.uniform(.6, 5), R.uniform(-.25, .25)); c = min(1, t0.real/2)
        def Zminus():           # Z - (p sin pi(s+t) + q sin pi t), normalized
            s, t = S.C(s0), S.C(t0); pp = two(t)*S.P(t)+two(-t)*S.Q(t); qq = two(-t)*S.Q(t)
            return (S.N(s, t)*PI()*s.rgamma()*(-(t+4)*s.log()).exp()-pp*sn(s+t)-qq*sn(t))*(-PI()*abs(s0.imag)).exp()/pp
        def left():             # M/(Gamma(1-t)(-s)^t s^4)/p(t)-1 at -s0
            m, t = S.C(s0), S.C(t0); s = -m; pp = two(t)*S.P(t)+two(-t)*S.Q(t); return S.N(s, t)*(1+m).gamma()*(-t*m.log()).exp()/m**4/pp-1
        w = max(w, float(abs(acc(Zminus)))*r**c); wl = max(wl, float(abs(acc(left)))*r**c); n += 1
    print('|s| in [%d,%d], %d points, .6<=Re t<=5, |Im t|<=1/4: max |s|^c * relative error: (M2) %.2f, Re s<=0: %.2f' % (lo, hi, n, w, wl))

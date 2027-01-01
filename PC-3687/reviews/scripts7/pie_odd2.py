"""The statistic of Section 8 (max |f'| min(1,d), d=distance to the next zero over the same t) at odd integers t=n, zero s=2, and at the worst point near n.
N from the definition; exact speed R_2(n)/R_n(2) for comparison.   usage: pie_odd2.py n"""
import sys
n = int(sys.argv[1]); sys.argv = ['x', 'none']
import pie_scan as S
from flint import ctx
from fractions import Fraction as Fr
import importlib.util, types
src = open('reviews/scripts7/pie_integer.py').read().split("if sys.argv[1] == 'a':")[0]; M = types.ModuleType('m'); exec(src, M.__dict__)
ctx.prec = S.BITS = 200+6*n; ex = float(M.Rn(2, n)/M.Rn(n, 2))
best = (0,)
for dt in (0., .002, -.002, .004, -.004, .007, -.007, .012, -.012, .02, -.02, .03, -.03, .05, -.05):
    t = complex(n+dt); Z = S.zeros(t, .62, 3.43, -.52, .53, .09)
    for z in Z:
        v = abs(S.ders(z, t)[1]); d = min([abs(z-o) for o in Z if o is not z]+[9]); q = (v*min(1, d), v, d, z, dt)
        if dt == 0 and abs(z-2) < 1e-6: at = q
        if q[0] > best[0]: best = q
r = S.radius(at[3], complex(n)); rb = S.radius(best[3], complex(n+best[4]))
print('n=%d: s=2: |f\'|=%.3f (exact %.3f), d=%.3f, |f\'|min(1,d)=%.3f, r=%.4f, |f\'|r^(1/2)=%.3f;  worst near n: |f\'|min(1,d)=%.3f at t=n%+.3f, s=%.3f%+.3fi, |f\'|=%.2f, r=%.4f, |f\'|r^(1/2)=%.3f' % (n, at[1], ex, at[2], at[0], r, at[1]*r**.5, best[0], best[4], best[3].real, best[3].imag, best[1], rb, best[1]*rb**.5))

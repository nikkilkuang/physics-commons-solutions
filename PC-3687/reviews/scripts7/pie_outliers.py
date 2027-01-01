"""The two largest |f'| reported by the author (t=1.375, s=-1.851; t=3.1, s=-0.839+4.977i): r of (PIE) and neighbourhood of t in [1,3.4].
usage: pie_outliers.py a | b t0 t1 n"""
import sys, cmath
import pie_scan as S
from flint import ctx
ctx.prec = 170
if sys.argv[1] == 'a':
    for s, t in ((-1.851+0j, 1.375), (-.839+4.977j, 3.1)):
        z = S.newton(s, t); v = S.ders(z, t)[1]; r = S.radius(z, t); print('t=%g: zero s=%.5f%+.5fi, f\'=%.4f%+.4fi, r=%.4f, |f\'|r^(1/2)=%.3f, |f\'|r^(2/3)=%.3f' % (t, z.real, z.imag, v.real, v.imag, r, abs(v)*r**.5, abs(v)*r**(2/3)))
        # follow the zero along real t to both sides
        for sg in (1, -1):
            a, tt, L = z, t, []
            for k in range(1, 9):
                t1 = t+sg*.01*k
                for j in range(4): a = S.newton(a+S.ders(a, tt)[1]*(t1-tt)/4, tt+(t1-tt)/4) or a; tt = tt+(t1-tt)/4
                a = S.newton(a, t1) or a; tt = t1; L.append('%.2f: %.3f%+.3fi |f\'|=%.2f' % (t1, a.real, a.imag, abs(S.ders(a, t1)[1])))
            print('    '+'; '.join(L[::2]))

import pie_limit as PL, pie_scan as S
from flint import ctx
ctx.prec = 200; S.N = PL.L
for s, t in ((1, 1), (2, 1), (3, 1), (4, 1), (2, 0), (1, 0)):
    v = S.ders(complex(s), complex(t))[1]; r = S.radius(complex(s), complex(t)); print('limit function L, t odd/even=%d, s=%d: f\'=%.4f, r=%.5f, |f\'|r^(1/2)=%.3f' % (t, s, v.real, r, abs(v)*r**.5))

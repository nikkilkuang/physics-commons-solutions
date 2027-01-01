"""(M3): zeros of p(t)=2^t P(t)+2^-t Q(t) in Re t>=1/2, |Im t|<=1/4 (argument principle) and the zeros nearest to the real axis.
Also: non-real branch points (s*,t*) of N(.,t) near the real t-axis, 5<=Re t<=40 (from N, definition): smallest |Im t*| found."""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import cmath, math, random, sys, time, numpy as np
P = lambda x: ((x-1.5)*(x-2.5))**2; Q = lambda x: (x+.5)**4; p = lambda t: 2**t*P(t)+2**(-t)*Q(t)
def cnt(a, b, c, d, n=4000):
    V = [complex(a, c), complex(b, c), complex(b, d), complex(a, d)]; z = np.concatenate([V[i]+(V[(i+1) % 4]-V[i])*np.arange(n)/n for i in range(4)]); g = p(z); q = np.angle(np.roll(g, -1)/g); return q.sum()/2/np.pi, abs(q).max()
print('zeros of p in [1/2,60]x[-1/4,1/4]: %.3f (max phase step %.2f)' % cnt(.5, 60, -.25, .25))
Z = []
for x in np.arange(.5, 8, .25):
    for y in np.arange(.1, 4, .25):
        t = complex(x, y)
        for _ in range(60):
            h = 1e-6; d = p(t)*2*h/(p(t+h)-p(t-h)); t -= d
            if abs(d) < 1e-12: break
        if abs(d) < 1e-10 and t.real > .5 and abs(t.imag) < 8 and all(abs(t-o) > 1e-6 for o in Z): Z.append(t)
Z.sort(key=lambda z: abs(z.imag)); print('zeros of p with Re t>1/2 closest to the real axis:', ', '.join('%.3f%+.3fi' % (z.real, z.imag) for z in Z[:4]))
import pie_scan as S
from pie_limit import dbl
from flint import ctx
ctx.prec = 200; R = random.Random(5); got = []; t00 = time.time()
while time.time()-t00 < 40:
    t = complex(R.uniform(5, 40), R.uniform(-.15, .15)); s = complex(R.uniform(-.3, 3.5), R.uniform(0, 3*t.real**.55))
    try: z = dbl(S.N, s, t, .12)
    except Exception: continue
    if z and abs(z[1].imag) < .15 and z[1].real > 1 and abs(z[0]) < 3*z[1].real**.55 and all(abs(z[1]-g[1])+abs(z[0]-g[0]) > 1e-5 for g in got): got.append(z)
nr = [g for g in got if abs(g[1].imag) > 1e-8]; re = [g for g in got if abs(g[1].imag) <= 1e-8]
print('branch points found: %d real t*, %d non-real t* with |Im t*|<.15; largest lim |f\'| r^(1/2): %.3f' % (len(re), len(nr), max(g[2] for g in got)))
for g in sorted(nr, key=lambda g: abs(g[1].imag))[:5]: print('    t*=%.4f%+.5fi s*=%.4f%+.4fi, lim|f\'|r^.5=%.3f' % (g[1].real, g[1].imag, g[0].real, g[0].imag, g[2]))

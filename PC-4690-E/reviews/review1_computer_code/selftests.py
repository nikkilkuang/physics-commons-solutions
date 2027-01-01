import numpy as np, json, sys, random
from fractions import Fraction as F
import ind_midrad as m
rng = np.random.default_rng(1)
# (a) midpoint-radius arithmetic against exact rational arithmetic
def fr(z): return F(float(z.real)), F(float(z.imag))
def cm(a, b): return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]
def ca(a, b): return a[0]+b[0], a[1]+b[1]
def inside(ex, mid, rad): d = (ex[0]-F(float(mid.real)), ex[1]-F(float(mid.imag))); return d[0]**2+d[1]**2 <= F(float(rad))**2
def rnd(shape, scale=1.0): return (rng.normal(size=shape)+1j*rng.normal(size=shape))*10.0**rng.integers(-6, 6, size=shape)*scale
bad = 0; worst = 0
for _ in range(300):
    a, b = rnd(8), rnd(8); ra, rb = abs(rng.normal(size=8))*abs(a)*10.0**rng.integers(-18, -2), abs(rng.normal(size=8))*abs(b)*10.0**rng.integers(-18, -2)
    A, B = m.MR(a, ra), m.MR(b, rb); ph = np.exp(2j*np.pi*rng.random((2, 8))); xa, xb = a+ra*ph[0]*.9999999, b+rb*ph[1]*.9999999   # points of the discs (as doubles)
    for op, C in (('*', A*B), ('+', A+B), ('-', A-B)):
        for i in range(8):
            p, q = fr(xa[i]), fr(xb[i]); q2 = (-q[0], -q[1]); ex = cm(p, q) if op == '*' else ca(p, q if op == '+' else q2); bad += not inside(ex, C.m[i], C.r[i])
    I = m.inv(A)
    for i in range(8):
        p = fr(xa[i]); n = p[0]**2+p[1]**2; bad += not inside((p[0]/n, -p[1]/n), I.m[i], I.r[i])
    M1, M2 = rnd((4, 8)), rnd((8, 3)); D = m.dot(m.MR(M1), m.MR(M2))
    for i in range(4):
        for j in range(3):
            s = (F(0), F(0))
            for k in range(8): s = ca(s, cm(fr(M1[i, k]), fr(M2[k, j])))
            bad += not inside(s, D.m[i, j], D.r[i, j])
print('(a) arithmetic: violations of inclusion', bad)
# (b) damaged data: my verifier must reject what is wrong
import glob
W = 'scratch/review_v1/B/work/mut/'
import mutants
for q, (name, (d, cells)) in enumerate(mutants.data_mutants().items()):
    path = W+'d_%02d.json' % q; nodes_ok = True; out = []
    for i in cells:
        try: r = m.job((path, i, 24, 8)); out.append((i, bool(r['okC'] and r['okD'] and r['okS'])))
        except Exception as e: out.append((i, 'error '+type(e).__name__))
    print('(b) %-58s' % name, out)

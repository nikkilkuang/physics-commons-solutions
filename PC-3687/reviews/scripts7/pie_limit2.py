"""(a) (PIE) ratio |f'| r^(1/2) for the limit function of Case (1a), L(s,t)=p(s) sin pi(s+t)+q(s) sin pi s, t in [0,2] (+ complex), zeros with 0<=Re s<=6.6, |Im s|<=5.
(b) type (N) at large t: zeros of mu(.,t) by the recurrence, speed y S_2/S_1 against the WKB value arccos(y/t)/arccosh(t/y) (own derivation), bound 18/5.
usage: pie_limit2.py a seed | b t"""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, math, random, time
import pie_scan as S
from flint import acb, arb, ctx
if sys.argv[1] == 'a':
    import pie_limit as PL
    S.N = PL.L; ctx.prec = 170; R = random.Random(int(sys.argv[2])); t00 = time.time(); W = []; n = 0; bad = 0
    while time.time()-t00 < 30:
        t = complex(R.choice([R.uniform(0, 2), 1+R.choice([-1, 1])*10**R.uniform(-4, -.7), R.choice([0., 1.])]), R.choice([0, 0, R.uniform(-.12, .12)]))
        c, m = S.boundary(t, .011, 6.63, -4.03, 4.05, .1)
        if m > 2.2: bad += 1; continue
        Z = S.zeros(t, .011, 6.63, -4.03, 4.05, .15); bad += len(Z) != round(c); n += len(Z)
        for z in Z:
            v = abs(S.ders(z, t)[1]); W.append((v, z, t))
    W.sort(key=lambda q: -q[0]); pick = W[:8]+R.sample([w for w in W[8:] if w[0] > 1.5] or W[8:], 12); out = []
    for v, z, t in pick: r = S.radius(z, t); out.append((v*r**.5, v, r, z, t))
    out.sort(key=lambda q: -q[0]); print('limit function L, seed %s: %d zeros, %d bad windows; max |f\'|=%.2f; largest |f\'|r^(1/2) among %d zeros (the 8 fastest and 12 random ones with |f\'|>1.5): %.3f' % (sys.argv[2], n, bad, W[0][0], len(pick), out[0][0]))
    for q in out[:3]: print('    |f\'|r^.5=%.3f |f\'|=%.3f r=%.5f s=%.4f%+.4fi t=%.5f%+.4fi' % (q[0], q[1], q[2], q[3].real, q[3].imag, q[4].real, q[4].imag))
else:
    sys.argv = ['x', sys.argv[2]]
    import pie_axis as A, numpy as np
    t = A.t; ctx.prec = int(200+4*t**.55*6); tau0 = A.tau0
    def start(y, tau):                         # (M10) is not accurate enough for the start values: closed form
        z = acb(0, arb(y)); T = acb(tau); I = acb(0, 1); pi = acb.pi(); return ((((I*pi*T/2).exp()*A.bcl(z, T)-(-I*pi*T/2).exp()*A.bcl(-z, T))/(2*I))*(pi*acb(y)).exp()).real
    def run(y):
        a, b = start(y, tau0-1), start(y, tau0); s1 = s2 = arb(0); tau = tau0; Y = arb(y)
        while tau < t-.5: s1 += b*b/arb(tau); s2 += b*b/arb(tau)**2; a, b = b, 2*Y/arb(tau)*b-a; tau += 1
        return b, float(Y*s2/s1)               # mu(t) e^{pi y}, y S2/S1 (sum up to t-1)
    Z = []; ys = [t**.55*(1.02*t/t**.55)**(k/40) for k in range(41)]; n = 0
    for y0 in ys:                              # one zero near each sample point
        h = .35/max(1, math.log(2*t/y0)); y = y0; b0, _ = run(y)
        for k in range(60):
            b1, _ = run(y+h)
            if (b0 > 0) != (b1 > 0): break
            y += h; b0 = b1
            if y > t: break
        else: continue
        if y > t: continue
        lo, hi = y, y+h
        for _ in range(45):
            mid = (lo+hi)/2; bm, _ = run(mid)
            if (bm > 0) == (b0 > 0): lo = mid
            else: hi = mid
        v = run(lo)[1]; Z.append((lo, v, math.acos(lo/t)/math.acosh(t/lo)))
    print('t=%g: %d zeros of mu with y in [%.1f,%.1f]: y S2/S1 in [%.4f,%.4f]; largest difference from arccos(y/t)/arccosh(t/y): %.1e; largest y/t=%.4f' % (t, len(Z), Z[0][0], Z[-1][0], min(z[1] for z in Z), max(z[1] for z in Z), max(abs(z[1]-z[2]) for z in Z), max(z[0] for z in Z)/t))

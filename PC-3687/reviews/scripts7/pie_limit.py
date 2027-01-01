"""(i) Case (1a), limit T->infinity with s bounded: L(s,t)=p(s) sin pi(s+t)+q(s) sin pi s, p=2^s P+2^-s Q, q=2^-s Q.  All its branch points with |Im t|<=1/8,
  0<=Re s<=6.6, |Im s|<=4 by Newton from a grid of start values; (1/2)|2L_t/L_ss|^(1/2)=lim |f'|r^(1/2) there; smallest |L_ss| (triple zeros?).
(ii) convergence to it: N(s,t) at finite T.   (iii) (ND): min of |C_0|+|dC_0/ds| on s=iy, own formulas.
usage: pie_limit.py"""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import math, cmath, random, numpy as np
import pie_scan as S
from flint import acb, arb, ctx
ctx.prec = 200; PI = acb.pi; I = acb(0, 1); R = random.Random(4)
sn = lambda x: (PI()*x).sin(); two = lambda x: (x*acb(2).log()).exp()
q = lambda s: two(-s)*S.Q(s); p = lambda s: two(s)*S.P(s)+q(s)
def L(s, t): return p(s)*sn(s+t)+q(s)*sn(s)
def dbl(W, s, t, big=.1):
    H = acb(2.**-40)
    for _ in range(60):
        a, b = S.C(s), S.C(t); f = lambda i, j: W(a+i*H, b+j*H); w0, wp, wm = f(0, 0), f(1, 0), f(-1, 0); ws = (wp-wm)/(2*H); wss = (wp-2*w0+wm)/(H*H); tp, tm = f(0, 1), f(0, -1)
        wt = (tp-tm)/(2*H); wst = (f(1, 1)-f(-1, 1)-f(1, -1)+f(-1, -1))/(4*H*H); w0, ws, wss, wt, wst = [complex(x) for x in (w0, ws, wss, wt, wst)]; D = ws*wst-wt*wss
        if D == 0: return None
        ds = (w0*wst-wt*ws)/D; dt = (ws*ws-wss*w0)/D; m = max(abs(ds), abs(dt)); k = min(1, big/m) if m > 0 else 1; s -= k*ds; t -= k*dt
        if m < 1e-12: return s, t, .5*abs(2*wt/wss)**.5, abs(wss/wt)
    return None
if __name__ == '__main__':
    got = []
    for x in np.arange(.05, 6.6, .18):
        for y in np.arange(0, 4, .25):
            s0 = complex(x, y+.01); # t from L=0: tan-type equation: solve sin pi(s+t) = -g sin pi s
            g = complex(q(S.C(s0))/p(S.C(s0))); v = cmath.asin(-g*cmath.sin(cmath.pi*s0))/cmath.pi
            for t0 in (v-s0, 1-v-s0):
                z = dbl(L, s0, t0)
                if z is None: continue
                s, t = z[0], complex(z[1].real % 2, z[1].imag)
                if abs(t.imag) <= .125 and -.01 < s.real < 6.6 and abs(s.imag) < 4.5 and all(abs(s-o[0])+min(abs(t-o[1]), abs(abs(t-o[1])-2)) > 1e-6 for o in got): got.append((s, t, z[2], z[3]))
    got.sort(key=lambda z: -z[2]); print('(i) L: %d branch points found with |Im t*|<=1/8; lim |f\'| r^(1/2): max %.3f, min %.3f; min |L_ss/L_t| = %.3f' % (len(got), got[0][2], got[-1][2], min(z[3] for z in got)))
    for z in got[:12]: print('     s*=%.4f%+.4fi  t*=%.5f%+.5fi  lim|f\'|r^(1/2)=%.3f' % (z[0].real, z[0].imag, z[1].real, z[1].imag, z[2]))
    # (iii) (ND)
    lg4 = math.log(4); E = lambda x: np.exp(1j*np.pi*x); best = []
    for et in (0, .03, -.03, .06, -.06, .125, -.125):
        y = np.concatenate([np.linspace(0, 10, 2501), np.linspace(10, 60, 2501)])[:, None]; tr = np.linspace(0, 2, 201)[None, :]; s = 1j*y; t = tr+1j*et
        k = (s+.5)**4/((s-1.5)*(s-2.5))**2*np.exp(-s*lg4); k1 = k*(4/(s+.5)-2/(s-1.5)-2/(s-2.5)-lg4); c = (E(2*s+t)-E(-t))*(1+k)+k*(E(2*s)-1)
        d = 2j*np.pi*E(2*s+t)*(1+k)+(E(2*s+t)-E(-t))*k1+k1*(E(2*s)-1)+2j*np.pi*k*E(2*s); best.append('%+.3f: %.3f' % (et, (np.abs(c)+np.abs(d)).min()))
    print('(ND) min |C_0|+|dC_0/ds| over s=iy, 0<=y<=60, 0<=Re t<=2, for Im t = '+', '.join(best))
    # (iv) is in pie_m2.py

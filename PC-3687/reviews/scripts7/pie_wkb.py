"""(b) type (N) at large real t: speed y S_2/S_1 at ALL zeros y in (t^.55,t) of the recurrence solution mu, against arccos(y/t)/arccosh(t/y) (WKB) and the bound 18/5.
Recurrence in double precision with rescaling (forward recurrence: growing for tau<y, neutral for tau>y).  Start: mu(tau)=pi e^{-pi y}(2y)^tau [tau/Gamma(1+tau)+O(1/y)], exact closed form from pie_axis.
(c) the limit function L at odd t: s=2, exact integer t.      usage: pie_wkb.py t"""
import sys, math, numpy as np
t = float(sys.argv[1]); sys.argv = ['x', str(t)]
import pie_axis as A
from flint import acb, arb, ctx
ctx.prec = int(300+8*t); tau0 = A.tau0; K = int(round(t-tau0))
def start(y, tau):
    z = acb(0, arb(float(y))); T = acb(tau); I = acb(0, 1); pi = acb.pi(); return ((((I*pi*T/2).exp()*A.bcl(z, T)-(-I*pi*T/2).exp()*A.bcl(-z, T))/(2*I))*(pi*acb(float(y))).exp()).real
ys = np.linspace(t**.55, t, int(6*t)+50); tau = tau0+np.arange(K)
# ratio mu(tau0-1)/mu(tau0) is smooth in y: interpolate from 60 exact values
yy = np.geomspace(ys[0]*.99, t*1.01, 60); rr = np.array([float(start(y, tau0-1)/start(y, tau0)) for y in yy]); rat = lambda y: np.interp(y, yy, rr*yy)/y
def run(y):
    y = np.asarray(y, float); a, b = rat(y), np.ones_like(y); s1 = np.zeros_like(y); s2 = np.zeros_like(y)
    for x in tau:
        s1 += b*b/x; s2 += b*b/x/x; a, b = b, 2*y/x*b-a; m = np.abs(a)+np.abs(b); a, b = a/m, b/m; s1 /= m*m; s2 /= m*m
    return b, y*s2/s1
f, _ = run(ys); i = np.nonzero(f[:-1]*f[1:] < 0)[0]; lo, hi, fl = ys[i].copy(), ys[i+1].copy(), f[i]
for _ in range(50):
    m = (lo+hi)/2; fm, _ = run(m); g = fm*fl > 0; lo = np.where(g, m, lo); hi = np.where(g, hi, m)
v = run(lo)[1]; w = np.arccos(lo/t)/np.arccosh(t/lo); d = np.abs(v-w)
print('t=%g: %d zeros of mu in (t^.55,t)=(%.1f,%.1f); y S2/S1 in [%.4f,%.4f] (bound 18/5); max |difference from WKB| %.1e (for y<.9t: %.1e); largest y/t=%.5f' % (t, len(lo), t**.55, t, v.min(), v.max(), d.max(), d[lo < .9*t].max(), lo.max()/t))

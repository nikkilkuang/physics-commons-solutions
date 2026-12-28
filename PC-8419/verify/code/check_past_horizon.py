#!/usr/bin/env python3
"""Remark (iii) in Section 10.5: Theorem 6 is false for slices that cross the PAST horizon.

Exact Schwarzschild-AdS, M = 1 (r_+ = 1, kappa = 2), Kruskal coordinates V = X+T, W = X-T:
  g = -Omega^2 dV dWt + r^2 sigma,  Wt = -W,  V W = (r-1) exp(2 kappa * (regular part of r_*)),  past horizon V = 0 < W.
Cap: X = x0, T = -(a^2 + 4 sin^2(theta/2))^{1/2}, x0 = 0.3, a = 0.05 (in the flat limit: part of the intersection of the past light
cones of the two points T = 0, X = x0 -+ a of the exterior).  It begins at r = 1.0858 and crosses the past horizon.
The two future null expansions are computed as the first variation of the area element along the two future null normals.
(The example is due to an independent reader, who computed the expansions in another way; the numbers agree.)  Prints PASS."""
import mpmath as mp
mp.mp.dps = 50
# tortoise coordinate from its defining integral, regularised: r_* = (1/(2 kappa)) ln(r-1) + smooth part (numerical quadrature)
kap = mp.mpf(2)
f = lambda r: 1-2/r+r*r
def smooth(r):   # int_1^r (1/f - 1/(4(r'-1))) dr';  the integrand is smooth at 1: 1/f = r/((r-1)(r^2+r+2))
    return mp.quad(lambda q: (q/(q*q+q+2)-mp.mpf(1)/4)/(q-1) if abs(q-1) > mp.mpf(10)**-25 else mp.mpf(1)/16, [1, r])
def rof(p):      # V W = p = (r-1) exp(2 kappa * smooth(r)), so p = (r-1)(1+...) ; analytic through the horizon
    x = 1+p
    for _ in range(60):
        F = (x-1)*mp.exp(2*kap*smooth(x))-p; dF = mp.exp(2*kap*smooth(x))*(x-1)*2*kap/f(x) if abs(x-1) > mp.mpf(10)**-20 else mp.mpf(1)
        dx = F/dF; x -= dx
        if abs(dx) < mp.mpf(10)**-40: break
    return x
def metric(V, Wt):
    p = -V*Wt; r = rof(p)
    Om2 = f(r)/(kap**2*p) if abs(p) > mp.mpf(10)**-20 else mp.mpf(1)
    return r, Om2
x0, a = mp.mpf('0.3'), mp.mpf('0.05')
def cap(th):
    T = -mp.sqrt(a*a+4*mp.sin(th/2)**2); return x0+T, T-x0
h = mp.mpf(10)**-14
def tangent(fun, th): return [(q-m)/(2*h) for q, m in zip(fun(th+h), fun(th-h))]
def null_normals(th):
    V, Wt = cap(th); Vp, Wp = tangent(cap, th); r, O = metric(V, Wt)
    # l = (lV, lW, lth): g(l,e1) = -O/2 (lV Wp + lW Vp) + r^2 lth = 0 ; g(l,l) = -O lV lW + r^2 lth^2 = 0
    out = []
    c = O/(4*r*r)
    A, B, C = c*Wp**2, 2*c*Wp*Vp-1, c*Vp**2
    for s in (1, -1):
        m = (-B+s*mp.sqrt(B*B-4*A*C))/(2*A); lV, lW = m/(1+m), 1/(1+m)
        out.append((lV, lW, O*(lV*Wp+lW*Vp)/(2*r*r)))
    return out
def area_density(fun, th):     # fun: th -> (V, Wt, theta)
    V, Wt, ang = fun(th); Vp, Wp, ap = tangent(fun, th); r, O = metric(V, Wt)
    return mp.sqrt(-O*Vp*Wp+r*r*ap*ap)*r*mp.sin(ang)
rows = []; worst = -mp.inf
thH = 2*mp.asin(mp.sqrt(x0**2-a**2)/2)
for frac in ('0.05', '0.3', '0.6', '0.9', '0.99', '1.01', '1.05', '1.1'):
    th = thH*mp.mpf(frac); r, O = metric(*cap(th)); e = []
    for k in (0, 1):
        eps = mp.mpf(10)**-9
        shifted = lambda s: (lambda q: (lambda c, l: (c[0]+s*l[0], c[1]+s*l[1], q+s*l[2]))(cap(q), null_normals(q)[k]))
        d = (area_density(shifted(eps), th)-area_density(shifted(-eps), th))/(2*eps)/area_density(shifted(mp.mpf(0)), th)
        e.append(d)
    worst = max(worst, max(e)); print('theta/theta_H=%s  r=%s  V=%s  expansions %s  %s' % (frac, mp.nstr(r, 8), mp.nstr(cap(th)[0], 4), mp.nstr(e[0], 6), mp.nstr(e[1], 6)))
rr = [rof(-cap(thH*mp.mpf(x))[0]*cap(thH*mp.mpf(x))[1]) for x in ('0.05', '1.1')]
okk = worst < -1 and rr[0] > 1 > rr[1]
print('largest expansion %s; the cap goes from r > r_+ to r < r_+' % mp.nstr(worst, 6)); print('PASS' if okk else 'FAIL'); raise SystemExit(0 if okk else 1)

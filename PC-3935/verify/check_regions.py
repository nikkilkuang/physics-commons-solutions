"""Checks for Section 8 (regions of M minus MAX(u)).   usage: python3 check_regions.py        (about 20 s)
Normalisation Lam = 3, max u = 1.  y = y_b(u) solves (y-1)^2(y+2)/y = b(1-u^2), outer branch y >= 1, inner branch 0 < y <= 1; W_b(u) = (y-y^-2)^2/b."""
import numpy as np, sympy as sp
from series3 import *
from check_identities import Geo, shift, val
ok = True
def test(name, cond, extra=''):
    global ok; ok &= bool(cond); print(('PASS ' if cond else 'FAIL ')+name, extra)

# ---- A. symbolic: the comparison functions
y, b, u, X, eps = sp.symbols('y b u X epsilon', positive=True)
F = (y-1)**2*(y+2)/y-b*(1-u**2); yu = -sp.diff(F, u)/sp.diff(F, y); D = lambda f: sp.diff(f, u)+sp.diff(f, y)*yu
red = lambda e: sp.simplify(sp.simplify(e).subs(b, (y-1)**2*(y+2)/(y*(1-u**2))))          # eliminate b with the defining equation
W = (y-y**-2)**2/b; G3 = 2/y**3; Y = 1/y; Phi = sp.sqrt(b)/(y**3-1)                        # Phi: outer branch; the inner one has the opposite sign
test('A1  W = (1-u^2)k(y), k = (y^2+y+1)^2/(y^3(y+2)), (log k)_y = -6(y+1)/(y(y+2)(y^2+y+1))',
     red(W-(1-u**2)*(y*y+y+1)**2/(y**3*(y+2))) == 0 and sp.simplify(sp.diff(sp.log((y*y+y+1)**2/(y**3*(y+2))), y)+6*(y+1)/(y*(y+2)*(y*y+y+1))) == 0)
test('A2  W_u = -2u(1+2/y^3)', red(D(W)+2*u*(1+G3)) == 0)
test('A3  model equation: -3u Y_u + W(Y_uu+Y_u/u) = 2Y-2Y^4 for Y = 1/y', red(-3*u*D(Y)+W*(D(D(Y))+D(Y)/u)-2*Y+2*Y**4) == 0)
test('A4  (uY_u)_u = u b(3 b u^2 y^4+2(y^3-1)^2)/(y^3-1)^3', red(D(u*D(Y))-u*b*(3*b*u**2*y**4+2*(y**3-1)**2)/(y**3-1)**3) == 0)
test('A5  Phi = 1/(y^2 sqrt W) = sqrt(b)/|y^3-1| satisfies Phi_u = 3u Phi/W', red(D(Phi)-3*u*Phi/W) == 0)
z = 2*W-u*D(W)
test('A6  zeta = 2W-uW_u: zeta_u = 2u^2 (2/y^3)_u and (I): (zeta_u/u)_u W-3(1-2/y^3)zeta_u-2(2/y^3)_u zeta = 0',
     red(D(z)-2*u*u*D(G3)) == 0 and red(D(D(z)/u)*W-3*(1-G3)*D(z)-2*D(G3)*z) == 0)
a = 1-y**3; Q = 4*a**4+2*a**2*X*(7*y**3+2)+X**2*(1+7*y**3+10*y**6)                          # X = b u^2 y
lhs = (sp.Rational(3, 4)*D(z)**2/u-z*D(D(z)/u))*y**6*a**3/(12*u)                          # (II) times a positive factor (0<y<1)
test('A7  (II) for 0<y<1: (3/4)zeta_u^2/u - zeta(zeta_u/u)_u = 12u Q/(y^6 (1-y^3)^3), Q = 4a^4+2a^2X(7y^3+2)+X^2(1+7y^3+10y^6)', red(lhs-Q.subs(X, b*u**2*y)) == 0)
test('A9  3u q^2 = 6u q - 2q_u W for q = 2/y^3 (the model has D = 0)', red(3*u*G3**2-6*u*G3+2*D(G3)*W) == 0)
# expansion at an interface: u = 1-(3/2)s^2+(H/2)s^3, |grad u|^2 = 9s^2-9Hs^3, y = 1+e sqrt(b) s + ...   (e = +-1)
s, H, c2, be = sp.symbols('s H c2 beta'); e = sp.Symbol('e')
us = 1-sp.Rational(3, 2)*s**2+H*s**3/2; yy = 1+e*be*s+c2*s**2
Ws = sp.series((1-us**2)*(yy*yy+yy+1)**2/(yy**3*(yy+2)), s, 0, 4).removeO()
test('A8  D_b = 6(H-2 e sqrt(b)) s^3 + O(s^4)', sp.expand(Ws-9*s**2+9*H*s**3-6*(H-2*e*be)*s**3) == 0)

# ---- B. the two identities for D_b on generic static metrics (no symmetry)
def generic(f, p, bs, N=9, n=5):
    Ser.setup(N); q, A = sphere_surface_data(f(Ser.var(1), Ser.var(2)), 3.0); g, uu = evolve(q, A, 3.0)
    gs = [[shift(g[i][j], p, n) for j in range(3)] for i in range(3)]; us = shift(uu, p, n); Ser.setup(n)
    geo = Geo([[Ser(gs[i][j]) for j in range(3)] for i in range(3)], Ser(us), 3.0); uu = geo.u; gr = geo.up(geo.grad(uu)); w2 = geo.ip(gr, gr); r1 = r2 = 0; sz = 0
    T = [[2*geo.g[i][j]-geo.Ric[i][j] for j in range(3)] for i in range(3)]                  # W = -E
    WX = geo.up([sum((T[i][j]*gr[j] for j in range(3)), S0) for i in range(3)])              # W(grad u) as a vector
    Tm = [[val(sum((geo.gi[i][k]*T[k][j] for k in range(3)), S0)) for j in range(3)] for i in range(3)]; Tm = np.array(Tm)
    u0, p2 = val(uu), val(w2); gu = np.array([val(c) for c in gr]); gm = np.array([[val(geo.g[i][j]) for j in range(3)] for i in range(3)]); Wv = np.array([val(c) for c in WX])
    Wnn = gu@gm@Wv/p2; WT = Wv-Wnn*gu; WT2 = WT@gm@WT/p2; E2 = np.trace(Tm@Tm); TT = E2-1.5*Wnn**2-2*WT2
    for (bb, br) in bs:
        yv = sp.nsolve((y-1)**2*(y+2)/y-bb*(1-u0**2), y, br); yv = float(yv); Wv0 = (yv-yv**-2)**2/bb; g3 = 2/yv**3; yu0 = -bb*u0*yv**2/(yv**3-1)
        W1 = -2*u0*(1+g3); g3u = -6/yv**4*yu0; W2 = -2*(1+g3)-2*u0*g3u; D0 = Wv0-p2
        gw = geo.up(geo.grad(w2)); gD = np.array([W1*val(gr[i])-val(gw[i]) for i in range(3)])
        r1 = max(r1, np.max(np.abs(gD-2*u0*(np.array([val(c) for c in WX])-g3*gu))))
        lapD = W2*p2+W1*(-3*u0)-(val(geo.div(gw))); divD = (lapD-gD@gm@gu/u0)/u0             # div(u^{-1} grad D)
        t = gD@gm@gu; DT = gD-t/p2*gu
        lhs = divD+3*g3*t/p2-2*g3u*D0; rhs = -0.75*t*t/(u0*p2*p2)-(DT@gm@DT)/(u0*p2)-2*u0*TT
        r2 = max(r2, abs(lhs-rhs)); sz = max(sz, abs(rhs))
    return r1, r2, sz, u0
S0 = Ser.const(0.) if Ser._mask is not None else None
for k, (f, p) in enumerate([(lambda x, y: 0.7+0.3*x-0.2*y+0.25*x*x+0.1*x*y-0.15*y*y+0.2*x*x*x-0.1*x*y*y, (0.10, 0.03, -0.04)),
                            (lambda x, y: 0.4-0.1*x+0.35*y-0.3*x*x+0.4*x*y+0.2*y*y-0.3*y*y*y+0.1*x*x*y, (-0.12, -0.05, 0.02))]):
    out = []
    for N in (7, 10):
        Ser.setup(5); S0 = Ser.const(0.); out.append(generic(f, p, [(2.0, 1.3), (2.0, .8), (30., 1.6), (30., .6)], N=N))
    test('B%d  grad D = 2u(W-2/y^3)grad u;  div(D/u)-identity (8.9)' % (k+1), out[1][0] < 1e-4 and out[1][1] < 1e-5*out[1][2] and out[1][0] < out[0][0]/5 and out[1][1] < out[0][1]/5,
         'residuals N=7: %.1e %.1e, N=10: %.1e %.1e (size of the right side %.2g, u=%.4f)' % (out[0][0], out[0][1], out[1][0], out[1][1], out[1][2], out[1][3]))

# ---- C. SdS: kappa^2 = k(y), K = (3+b)/y^2 on the horizons, |Sigma| = 4 pi/(3+b), H = 2 sqrt b on r = r0
r = 0
for m in (.01, .05, .1, .15, .19):
    r0 = m**(1/3); bb = 1/r0**2-3; V = lambda t: 1-2*m/t-t*t; V0 = V(r0); rts = np.sort(np.roots([-1, 0, 1, -2*m]).real); rb, rc = rts[1], rts[2]
    for rh in (rb, rc):
        yh = rh/r0; kap2 = (2*m/rh**2-2*rh)**2/4/V0; r = max(r, abs(kap2/((yh*yh+yh+1)**2/(yh**3*(yh+2)))-1), abs((3+bb)/yh**2*rh**2-1))
    r = max(r, abs(r0*r0*(3+bb)-1), abs(2/r0*np.sqrt(V0)/(2*np.sqrt(bb))-1))
test('C   SdS: surface gravities, horizon curvature, area and mean curvature of the interface', r < 1e-9, 'max rel. error %.0e' % r)
# ---- D. the outer side of SdS satisfies the hypothesis of Theorem 3(d) if and only if m <= 0.2878 m_max; its horizon has area >= 32 pi/(3 Lam) iff m <= 0.2722 m_max
def sds(x): m = x/(3*np.sqrt(3)); rb, rc = np.sort(np.roots([-1, 0, 1, -2*m]).real)[1:]; return m/rb**2-rb, rc-m/rc**2, rb, rc
def hyp(x): kb, kc, rb, rc = sds(x); return kb*rb**2+kc*rc**2-8*kc*(1-rc**2)
def root(fun, a, b):
    for _ in range(60): c = (a+b)/2; a, b = (c, b) if fun(c) > 0 else (a, c)
    return a
x1, x2 = root(hyp, .01, .9), root(lambda x: sds(x)[3]**2-8/9, .01, .9)
test('D   thresholds of Theorem 3(d) on SdS', abs(x1-.28781) < 1e-4 and abs(x2-.27217) < 1e-4 and all((hyp(x) > 0) == (x < x1) for x in np.linspace(.01, .99, 99)), 'm/m_max = %.5f, %.5f' % (x1, x2))
print('ALL PASS' if ok else 'SOME FAILED')

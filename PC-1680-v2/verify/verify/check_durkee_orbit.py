"""Comparison with M. Durkee, arXiv:0812.0235, Secs. 2.1, 3.2, 3.3.2 (functions typed in from the arXiv source of that paper).
Durkee's angles: psi_D = ring angle (= our phi), phi_D = angle of the S^2 (= our psi).  Our covector k = 2 dphi - dpsi is, in Durkee's letters,
E = 0, Psi = 2, Phi = -1.  Every line that is printed with True/False is asserted.
 (a) exact: the decompositions of A and L, the determinant identity (eqn:id), equality with the functions F, J of Pomeransky-Sen'kov;
 (b) exact: P = g^{-1}(k,k) = (x-y)^2/(R^2 H(x,y)) * [ U(x)/G(x) + V(y)/(-G(y)) ]  for every separation constant c;
 (c) the closed orbit: U = U' = 0 < U'' at x_*, V = V' = 0 < V'' at y_* for one and the same c; V/|G| has one interior turning point (400-point grid);
 (d) exact: V(y_h) = -(...)^2, and it vanishes exactly for momenta that corotate with the horizon, Psi Omega_ring + Phi Omega_polar = 0;
 (e) control, floating point: for Phi = 0, V_eff = -beta/G is increasing outside the horizon on a parameter grid (Durkee's statement);
 (f) Arb: trapped zero-energy null geodesics with nearly co-rotating momenta on the curve u = u(t) for three values t < t_*;
 (g) floating point: the smallest t for which such geodesics are found by a scan over Phi/Psi, on the curve u = u(t) and for u = 0.03."""
import sympy as sp, mpmath as mp, sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ps_metric as ps
T0 = time.time()
def ok(name, cond):
    print("%s: %s" % (name, bool(cond)), flush=True)
    if not cond: raise SystemExit("FAILED: "+name)
x, y, la, rn, Ph, Ps, c = sp.symbols('x y lambda rn Phi Psi c')          # rn = sqrt(nu)
nu = rn**2
def G_(z, la, nu): return (1-z**2)*(1+la*z+nu*z**2)
def al_(z, la, nu): return nu*(1-z**2)*(-(1+la**2)-nu*(1-nu)+la*z*(2-3*nu)-(1-la**2)*z**2)
def be_(z, la, nu): return (1+la**2)+la*z*(1+(1-nu)**2)-nu*z**2*(2*la**2+nu*(1-nu))-la*nu**2*z**3*(3-2*nu)-nu**2*z**4*(1-la**2+nu*(1-nu))
def ga_(z, la, rn, nu): return la*rn*(1-z**2)*(la-(1-nu**2)*z-la*nu*z**2)
G = lambda z: G_(z, la, nu); al = lambda z: al_(z, la, nu); be = lambda z: be_(z, la, nu); ga = lambda z: ga_(z, la, rn, nu)
H = lambda a, b: 1+la**2-nu**2+2*la*nu*(1-a**2)*b+2*a*la*(1-b**2*nu**2)+a**2*b**2*nu*(1-la**2-nu**2)
L = lambda a, b: la*rn*(a-b)*(1-a**2)*(1-b**2)*(1+la**2-nu**2+2*(a+b)*la*nu-a*b*nu*(1-la**2-nu**2))
A = lambda a, b: (G(a)*(1-b**2)*(((1-nu)**2-la**2)*(1+nu)+b*la*(1-la**2+2*nu-3*nu**2))
                  + G(b)*(2*la**2+a*la*((1-nu)**2+la**2)+a**2*((1-nu)**2-la**2)*(1+nu)+a**3*la*(1-la**2-3*nu**2+2*nu**3)+a**4*nu*(1-nu)*(1-la**2-nu**2)))
zero = lambda e: sp.expand(e) == 0
ok("A(x,y) = G(x) alpha(y) + G(y) beta(x)", zero(A(x, y)-G(x)*al(y)-G(y)*be(x)))
ok("L(x,y) = G(x) gamma(y) - G(y) gamma(x)", zero(L(x, y)-G(x)*ga(y)+G(y)*ga(x)))
ok("A(x,y)A(y,x) + L^2 = G G H H (1-nu)^2", zero(A(x, y)*A(y, x)+L(x, y)**2-G(x)*G(y)*H(x, y)*H(y, x)*(1-nu)**2))
# the same functions as in ps_metric.py (hep-th/0612005)
sub = {la: ps.lam, rn: ps.u*ps.w}; X, Y = ps.x, ps.y
to = lambda e: e.subs({x: X, y: Y}).subs(sub)
ok("H, G, F, J agree with Pomeransky-Sen'kov", all(zero(e) for e in (to(H(x, y))-ps.Hf(X, Y), to(G(x))-ps.Gf(X), to(A(x, y))-ps.Fnum(X, Y), to(L(x, y))-(X-Y)*ps.Jnum(X, Y))))
# potentials (Sec. 3.3)
U = -(-be(x)*Ph**2-2*ga(x)*Ph*Ps+al(x)*Ps**2+c*G(x)); V = -(al(y)*Ph**2-2*ga(y)*Ph*Ps-be(y)*Ps**2+c*G(y))
lhs = A(x, y)*Ph**2-2*L(x, y)*Ph*Ps-A(y, x)*Ps**2         # numerator of the angular part of the inverse metric (E = 0), over G(x)G(y)
ok("angular inverse metric * G(x)G(y) = U(x)G(y) - V(y)G(x)", zero(lhs-(U*G(y)-V*G(x))))
# value at the horizon y_h = -1/u (balanced family lambda = u(1+t), sqrt(nu) = u w, t = w^2)
u, w = ps.u, ps.w; Vh = sp.together(V.subs(y, -1/x).subs({x: u}).subs(sub)); target = -(1-u**2)*(1-u**2*w**4)*(Ph*w*(1+u**2)+Ps*u*(1+w**2))**2/u**2
ok("V(y_h) = -(1-u^2)(1-u^2t^2)[Phi sqrt(t)(1+u^2) + Psi u(1+t)]^2/u^2", sp.simplify(Vh-target) == 0)
# numbers
mp.mp.dps = 50
ts = mp.mpf('0.945850540797048463206139247'); xs = mp.mpf('-0.266270940680475234471623757'); js = mp.mpf('0.634977326662404954176291670')     # arb/contact.py
us = 2*mp.sqrt(ts)/(2*(1+ts)+mp.sqrt(4*(1+ts)**2-4*ts)); ys = -1-(1-us)/us*js
lam_, nu_ = us*(1+ts), us**2*ts
print("lambda_* = %s\nnu_*     = %s\nx_* = %s, y_* = %s, y_h = %s" % (mp.nstr(lam_, 20), mp.nstr(nu_, 20), mp.nstr(xs, 20), mp.nstr(ys, 20), mp.nstr(-1/us, 20)))
ex = lam_/(2*mp.sqrt(nu_))-1; print("lambda_*/(2 sqrt(nu_*)) - 1 = %s   (0 at extremality)" % mp.nstr(ex, 8))
ok("numbers printed in (6.4), (6.5)", abs(lam_-mp.mpf('0.52115594267704')) < 1e-14 and abs(nu_-mp.mpf('0.06784829622854')) < 1e-14 and abs(ys+mp.mpf('2.73585043006064')) < 2e-14 and abs(1/us-mp.mpf('3.7337')) < 1e-4 and abs(ex-mp.mpf('3.874e-4')) < 1e-7)
vals = {la: lam_, rn: mp.sqrt(nu_), Ph: -1, Ps: 2}
f = lambda e, v: sp.lambdify((v, c), e.subs({k: sp.Float(str(q), 50) if not isinstance(q, int) else q for k, q in vals.items()}), 'mpmath')
Uf, Vf = f(U, x), f(V, y); Gx = lambda z: G_(z, lam_, nu_)
cs = Uf(xs, mp.mpf(0))/Gx(xs); cs2 = Vf(ys, mp.mpf(0))/Gx(ys); print("separation constant c_* (Psi = 2, Phi = -1) =", mp.nstr(cs, 20), "; from the y equation:", mp.nstr(cs2, 20))
ok("the same separation constant from both equations", abs(cs-cs2) < 1e-20 and abs(cs-mp.mpf('1.27578260884847')) < 1e-14)
for nm, g, z, d2 in (("U", Uf, xs, '1.8637'), ("V", Vf, ys, '0.24003')):
    d = [mp.diff(lambda s: g(s, cs), z, n) for n in range(3)]; print(nm, "at the orbit: value %s, first derivative %s, second derivative %s" % tuple(mp.nstr(q, 8) for q in d))
    ok(nm+" = "+nm+"' = 0 < "+nm+"''", abs(d[0]) < 1e-20 and abs(d[1]) < 1e-19 and abs(d[2]-mp.mpf(d2)) < 1e-4)
# V(y)/(-G(y)) = W(y) + c with W the c-independent part; Durkee writes V_eff = -beta/G = W/Psi^2 for Phi = 0
W = lambda z: Vf(z, mp.mpf(0))/(-Gx(z))
yh = -1/us; ygrid = [yh+(-1-yh)*mp.mpf(i)/400 for i in range(1, 400)]; v = [W(z) for z in ygrid]; turn = [i for i in range(1, 398) if (v[i]-v[i-1])*(v[i+1]-v[i]) < 0]
print("ratio Phi/Psi = -1/2 at t_*: interior turning points of V/(-G) at y =", [mp.nstr(ygrid[i], 6) for i in turn], "; W(y_*)+c_* =", mp.nstr(W(ys)+cs, 5))
ok("exactly one interior turning point on the grid, a minimum at y_*", len(turn) == 1 and v[turn[0]] < v[turn[0]-1] and abs(ygrid[turn[0]]-ys) < .01)
# Durkee's case Phi = 0 on a grid 0 < nu < 1, 2 sqrt(nu) < lambda < 1 + nu
bad = n = 0
for i in range(1, 20):
    for k in range(1, 20):
        nn = i/20.; ll = 2*nn**.5+(1+nn-2*nn**.5)*k/20.; yy = (-ll+(ll*ll-4*nn)**.5)/(2*nn)
        zz = [yy+(-1-yy)*m/200. for m in range(1, 200)]; vv = [-be_(z, ll, nn)/G_(z, ll, nn) for z in zz]; n += len(zz)-1; bad += sum(1 for m in range(len(vv)-1) if vv[m+1] <= vv[m])
ok("case Phi = 0: V_eff = -beta/G increasing on all %d grid steps (floating point)" % n, bad == 0)
# (f) trapped geodesics for t < t_*, Psi = 1, Phi = r: U_0/G < c at the middle x and > c at both ends; V_0/|G| < -c at the middle y and > -c at both ends
from flint import arb, ctx
ctx.prec = 128
for t_, r_, c_, xx, yy in (("0.86", "-0.4814", "0.2962", ("-0.36", "-0.25", "-0.14"), ("-3.32", "-3.10", "-2.88")), ("0.90", "-0.48775", "0.3075", ("-0.40", "-0.25", "-0.11"), ("-3.50", "-3.00", "-2.55")),
                           ("0.9457155", "-0.4960", "0.3212", ("-0.43", "-0.27", "-0.08"), ("-3.68", "-3.00", "-2.43"))):
    tt, r, cc = arb(t_), arb(r_), arb(c_); q = tt.sqrt(); uu = 2*q/(2*(1+tt)+(4*(1+tt)**2-4*tt).sqrt()); l_, rr = uu*(1+tt), uu*q; n_ = rr*rr
    U0 = lambda z: (be_(z, l_, n_)*r**2+2*ga_(z, l_, rr, n_)*r-al_(z, l_, n_))/G_(z, l_, n_); V0 = lambda z: (-al_(z, l_, n_)*r**2+2*ga_(z, l_, rr, n_)*r+be_(z, l_, n_))/(-G_(z, l_, n_))
    a, b = [U0(arb(z))-cc for z in xx], [V0(arb(z))+cc for z in yy]
    print("t = %s, Phi/Psi = %s, c = %s: U_0/G - c = %s, V_0/|G| + c = %s, excess lambda/(2 sqrt nu) - 1 = %s" % (t_, r_, c_, [z.str(3, radius=False) for z in a], [z.str(3, radius=False) for z in b], (l_/(2*rr)-1).str(3, radius=False)))
    ok("   trapped in %s < x < %s, %s < y < %s, outside the horizon y_h = %s" % (xx[0], xx[2], yy[0], yy[2], (-1/uu).str(6, radius=False)), a[0] > 0 and a[1] < 0 and a[2] > 0 and b[0] > 0 and b[1] < 0 and b[2] > 0 and arb(yy[0]) > -1/uu and tt < arb("0.945850"))
# (g) scan (not a proof): trapped geodesics exist iff min_x U_0/G + (a local minimum of V_0/|G| that is separated from the horizon by a barrier) < 0
import numpy as np
def depth(u_, t_, r_, nx=4001, ny=8001):
    l_, n_ = u_*(1+t_), u_*u_*t_; rr = n_**.5; xg = np.linspace(-1, 1, nx)[1:-1]; yg = -1/u_+(1/u_-1)*np.linspace(0, 1, ny)[1:-1]**2
    Ux = (be_(xg, l_, n_)*r_**2+2*ga_(xg, l_, rr, n_)*r_-al_(xg, l_, n_))/G_(xg, l_, n_); Vy = (-al_(yg, l_, n_)*r_**2+2*ga_(yg, l_, rr, n_)*r_+be_(yg, l_, n_))/(-G_(yg, l_, n_))
    d = np.diff(Vy); loc = np.where((d[:-1] < 0) & (d[1:] >= 0))[0]+1; return min([Ux.min()+Vy[i] for i in loc], default=1.)
def trapped(u_, t_):                                      # minimum over the ratios Phi/Psi = f * (co-rotating ratio), .93 <= f < 1: grid, then three refinements
    r0 = -u_*(1+t_)/(t_**.5*(1+u_*u_)); fs = np.arange(.93, 1., .002)
    for _ in range(4): z = [depth(u_, t_, r0*f_) for f_ in fs]; i = int(np.argmin(z)); best = z[i], fs[i]; fs = np.linspace(fs[max(i-1, 0)], fs[min(i+1, len(fs)-1)], 13)
    return best
curve = lambda t_: 2*t_**.5/(2*(1+t_)+(4*(1+t_)**2-4*t_)**.5)
for nm, uf, onset, exc in (("on the curve u = u(t)", curve, .8431, 3.64e-3), ("for u = 0.03", lambda t_: .03, .8232, 4.74e-3)):
    a, b = .80, .88; ok("scan: no trapped geodesic %s at t = %.2f, some at t = %.2f" % (nm, a, b), trapped(uf(a), a)[0] > 0 > trapped(uf(b), b)[0])
    while b-a > 1e-4: m = (a+b)/2; a, b = (a, m) if trapped(uf(m), m)[0] < 0 else (m, b)
    f_, e_ = trapped(uf(b), b)[1], (1+b)/(2*b**.5)-1
    ok("scan: trapped geodesics %s from t = %.4f on, at Phi/Psi = %.3f times the co-rotating ratio, lambda/(2 sqrt nu)-1 = %.2e (text: %.4f, less than 6%% off, %.2e)" % (nm, b, f_, e_, onset, exc), abs(b-onset) < 3e-4 and .94 < f_ < 1 and abs(e_-exc) < 2e-5)
tt = np.linspace(.001, .999, 999); su = curve(tt)*(1+tt)+curve(tt)**2*tt; ok("lambda + nu increases along the curve and stays below 11 - 6 sqrt 3 = %.4f < 0.61" % (11-6*3**.5), np.all(np.diff(su) > 0) and su.max() < 11-6*3**.5 < .61)
print("all checks of Part 6 passed in %.1f s" % (time.time()-T0))

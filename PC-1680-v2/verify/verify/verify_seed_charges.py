"""Exact algebra: leading asymptotics of g_tt, g_t,phi, g_t,psi for the seeds (scale k=1).
With xi=x+1, zeta=-1-y, r^2 = L^2 (2+zeta-xi)/(xi+zeta), a^2 = L^2 zeta(2+zeta)/(xi+zeta)^2, b^2 = L^2 xi(2-xi)/(xi+zeta)^2:
  1+g_tt = mu0/r^2 + ...,   g_t,phi = c_phi a^2/r^4 + ...,   g_t,psi = c_psi b^2/r^4 + ...
mu0 is proportional to the mass, c_phi, c_psi to the angular momenta.  We need mu0 != 0 and c_phi^2 != c_psi^2.
Run: python3 verify_seed_charges.py"""
import sympy as sp, mpmath as mp
from ps_metric import *
# 1+g_tt = (H(x,y)-H(y,x))/H(x,y) and H(x,y)-H(y,x) = 2 lam (1-nu)(1-nu x y)(x-y)
assert sp.expand(Hf(x, y)-Hf(y, x)-2*lam*(1-nu)*(1-nu*x*y)*(x-y)) == 0
L2 = 2*(1-lam+nu)/(1-nu); H0 = sp.factor(Hf(x, y).subs({x: -1, y: -1}))
mu0 = sp.factor(2*L2*2*lam*(1-nu)**2/H0)                     # x-y = xi+zeta = 2 L^2/r^2 (1+...)
# g_t,phi = 2 lam s o_phi/((1-lam+nu) H(x,y)); o_phi = (1+y) E, 1+y = -zeta, zeta r^4/a^2 -> 2 L^2;  g_t,psi: (1-x^2) y sqrt(nu), xi r^4/b^2 -> 2L^2
E = sp.cancel(o_phi/(1+y)).subs({x: -1, y: -1}); F = sp.cancel(o_psi/(1-x**2)*(1-x)).subs({x: -1, y: -1})
c_phi = -2*lam*s*E/den_phi/H0*2*L2; c_psi = 2*lam*s*F/H0*2*L2
ratio = sp.factor(sp.cancel(c_phi/c_psi)); print("mu0 =", mu0); print("c_phi/c_psi =", ratio)
# closed forms used in Lemma 4.6 (t = w^2, v = u^2 t, sqrt(v) = u w, lambda = u(1+t)), and the bound c_phi/c_psi > 1
T_ = w**2; v_ = u**2*T_; L_ = u*(1+T_)
assert sp.cancel(mu0-8*u*(1+T_)/((1-u)*(1-u*T_))) == 0
num_, den_ = 1-6*v_+v_**2+L_*(1+v_), 2*u*w*(1-L_+v_)
assert sp.cancel(ratio-num_/den_) == 0
assert sp.expand(num_-den_-((L_-2*u*w)*(1+v_)+2*u*w*(L_-2*u*w)+(1-v_)**2)) == 0      # num-den = (lambda-2 sqrt v)(1+v+2 sqrt v)+(1-v)^2
assert sp.expand(L_-2*u*w-u*(1-w)**2) == 0                                             # lambda >= 2 sqrt v
print("closed forms of mu0 and c_phi/c_psi, and num-den = (lambda-2 sqrt v)(1+sqrt v)^2+(1-v)^2 > 0: True")
f = sp.lambdify((u, w), [mu0, c_phi.subs(s, sp.sqrt(S2)), c_psi.subs(s, sp.sqrt(S2)), ratio], 'mpmath')
ts = mp.mpf('0.9458505407970484632061'); us = ((1+ts)-mp.sqrt((1+ts)**2-ts))/mp.sqrt(ts)
print("at t_*:", [mp.nstr(v, 12) for v in f(us, mp.sqrt(ts))])
# numerical cross-check against the metric functions near infinity
g = sp.lambdify((x, y, u, w, s), [-Hf(y, x)/Hf(x, y), 2*lam*s*o_phi/den_phi/Hf(x, y), 2*lam*s*o_psi/Hf(x, y)], 'mpmath')
mp.mp.dps = 30; W = mp.sqrt(ts); S = mp.sqrt((1-us**2)*(1-us**2*W**4)); e = mp.mpf(10)**-8
l2 = 2*(1-us*(1+ts)+us**2*ts)/(1-us**2*ts); xi, ze = 3*e, 2*e
r2 = l2*(2+ze-xi)/(xi+ze); a2 = l2*ze*(2+ze)/(xi+ze)**2; b2 = l2*xi*(2-xi)/(xi+ze)**2; v = g(-1+xi, -1-ze, us, W, S)
print("numerical :", mp.nstr((1+v[0])*r2, 12), mp.nstr(v[1]*r2**2/a2, 12), mp.nstr(v[2]*r2**2/b2, 12))
ex = f(us, W); assert all(abs(p_/q_-1) < mp.mpf(10)**-6 for p_, q_ in ((( 1+v[0])*r2, ex[0]), (v[1]*r2**2/a2, ex[1]), (v[2]*r2**2/b2, ex[2])))
# c_phi/c_psi > 1 on the whole balanced family: numerator - denominator
rr = [f(uu, mp.sqrt(tt))[3] for tt in (mp.mpf('.05'), mp.mpf('.3'), mp.mpf('.6'), mp.mpf('.9'), mp.mpf('.99')) for uu in [((1+tt)-mp.sqrt((1+tt)**2-tt))/mp.sqrt(tt)]]
print("ratio along the seeds, t = .05,.3,.6,.9,.99:", [mp.nstr(q, 6) for q in rr])

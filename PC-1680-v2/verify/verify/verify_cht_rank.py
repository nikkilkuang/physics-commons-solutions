"""Exact algebra: rank of dM, M=(kE, kappa, Om_ring, Om_pol) w.r.t. (mu, nu, lambda, varkappa), at the balanced point
lambda = 2 mu/(1+mu^2), nu = mu t.  Because kappa, Om scale as 1/varkappa and kE is scale free, rank dM = 4 iff
D = det d(log kE, log Om_ring/kappa, log Om_pol/kappa)/d(mu,nu,lambda) != 0.   Run: python3 verify_cht_rank.py  (seconds)"""
import sympy as sp, mpmath as mp, time
from sympy.polys.fields import field
from sympy import QQ
from cht_metric import *
t0 = time.time()
K, U, T = field("u,t", QQ)
u, t = sp.symbols('u t')
def at(e):                                   # value at the balanced point, as an element of Q(u,t)
    p = sp.Poly(sp.expand(e), m, n, l); L = 2*U/(1+U**2)
    return sum((K(QQ(int(sp.numer(c)), int(sp.denom(c))))*U**i*(U*T)**j*L**k for (i, j, k), c in p.terms()), K(0))
half = K(QQ(1, 2))
def dlog(factors, v): return sum((K(QQ(int(2*c), 2))*at(sp.diff(P, v))/at(P) for P, c in factors), K(0))
h = sp.Rational(1, 2)
kE = [(1+m, 1), (1-m, -1), (1-l, h), (1+n, h), (Ps, h), (1+l, -h), (1-n, -h), (Xi, -h)]
kap = [(m-n, 1), (1-l, 1), (1+m, 1), (m+n, -1), (1-m, -1), (Xi, -1), (1-m*n, h), (Ph, h), (Ps, h), (l, -h), (1+l, -h), (1-n, -h)]
o1 = [(l-m, h), (1-l, h), (1-l*m, h), (1-m*n, h), (Ps, h), (l, -h), (1+l, -h), (Ph, -h), (Xi, -h), (1-m, -1)]
o2 = [(1+m, 1), (m+n, -1), (n, h), (1-l, h), (1-m*n, h), (Ps, h), (l, -h), (1+l, -h), (Ph, -h), (Xi, -h)]
for fac, e in ((kE, kE2), (kap, kap2), (o1, Om_ring2), (o2, Om_pol2)):   # factor lists reproduce the closed forms up to constants
    pt = [{m: sp.Rational(1, 3), n: sp.Rational(1, 5), l: sp.Rational(1, 2)}, {m: sp.Rational(2, 7), n: sp.Rational(1, 9), l: sp.Rational(3, 5)}]
    r = [sp.prod([P.subs(q)**(2*c) for P, c in fac])/e.subs(q) for q in pt]; assert r[0] == r[1], r
kb = K(1)
for P, c in kE: kb = kb*at(P)**int(2*c)
print("kE^2 on the balanced family:", kb, flush=True); assert kb == 1
dk = {v: dlog(kap, v) for v in (m, n, l)}
R = [[dlog(kE, v) for v in (m, n, l)], [dlog(o1, v)-dk[v] for v in (m, n, l)], [dlog(o2, v)-dk[v] for v in (m, n, l)]]
print("d log kE =", [sp.factor(c.as_expr()) for c in R[0]], flush=True)
D = (R[0][0]*(R[1][1]*R[2][2]-R[1][2]*R[2][1])-R[0][1]*(R[1][0]*R[2][2]-R[1][2]*R[2][0])+R[0][2]*(R[1][0]*R[2][1]-R[1][1]*R[2][0]))
De = sp.factor(D.numer.as_expr())/sp.factor(D.denom.as_expr()); print("D =", De, flush=True)
closed = (1+t)*(1+u**2)*(1-t*u**2)**2*(1+t+u**2+t**2*u**2+t*u**4+t**2*u**4-6*t*u**2)/(2*t*u**2*(1-t)*(u-1)**3*(u+1)**3*(1-t**2*u**2)**2)
same = sp.cancel(De-closed) == 0; print("D = closed form (2.9):", same); assert same
f = sp.lambdify((u, t), De, 'mpmath'); mp.mp.dps = 30
ts = mp.mpf('0.9458505407970484632061'); us = ((1+ts)-mp.sqrt((1+ts)**2-ts))/mp.sqrt(ts)
print("at t_*: u = %s, D = %s;  %.1f s" % (mp.nstr(us, 15), mp.nstr(f(us, ts), 15), time.time()-t0))

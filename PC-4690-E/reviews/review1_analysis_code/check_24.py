"""Lemma 2.3, Lemma 2.4, Theorem 7.1 (Step 1): orbits at alpha1, alpha2 with alpha1(1+m L1) = alpha2(1+n L2) = mu; disjointness and nesting of the curves Gamma,
zero counts of w(t) = x(t) - y(t+eta), winding number one, two zeros per period, period windows k < 1/T < k+1/2."""
import numpy as np
from dde import *
from functools import lru_cache
@lru_cache(None)
def orb(a):
    x, P, z, err = orbit(a, M=60, iters=400, tol=2e-14); return x, P, z, err
def per(x, P): return lambda s: x(np.mod(np.asarray(s, float), P))
def curve(a, n=20001):
    x, P, z, err = orb(a); X = per(x, P); s = np.linspace(0, P, n); return X(s), X(s-a)
def winding(cx, cy, px, py):
    dx, dy = cx-px, cy-py; th = np.unwrap(np.arctan2(dy, dx)); return (th[-1]-th[0])/(2*np.pi)
def Pof(a): return orb(a)[1]
def solve(target, n, lo=1.62, hi=4.5):          # alpha + n P(alpha) = target
    f = lambda a: a+n*Pof(a)-target
    for _ in range(45):
        m = (lo+hi)/2
        if f(m) > 0: hi = m
        else: lo = m
    return (lo+hi)/2
print('convergence near Hopf:', [(a, '%.1e' % orb(a)[3]) for a in (1.7, 2.0, 2.5)])
for a1, m, n in [(2.0, 3, 2), (1.8, 5, 4), (2.5, 4, 3), (3.0, 7, 5), (2.2, 9, 8), (1.75, 2, 1)]:
    mu = a1*(1+m*Pof(a1)/a1); a2 = solve(mu, n); mu2 = a2+n*Pof(a2)
    c1, c2 = curve(a1), curve(a2)
    # distance between the curves
    d = 1e9
    for i in range(0, len(c1[0]), 20): d = min(d, np.hypot(c1[0][i]-c2[0], c1[1][i]-c2[1]).min())
    inside = [round(winding(*c2, c1[0][i], c1[1][i])) for i in range(0, 20000, 2500)]; outside = [round(winding(*c1, c2[0][i], c2[1][i])) for i in range(0, 20000, 2500)]
    # rescaled solutions at the common mu in delay-one time: x(t) = X1((1+m L1) t)
    X1, X2 = per(*orb(a1)[:2]), per(*orb(a2)[:2]); L1, L2 = Pof(a1)/a1, Pof(a2)/a2
    x = lambda t: X1(a1*(1+m*L1)*np.asarray(t)); y = lambda t: X2(a2*(1+n*L2)*np.asarray(t))
    T1, T2 = L1/(1+m*L1), L2/(1+n*L2)
    t = np.linspace(0, 1, 7)+.123; h = 1e-5; res = max(abs((x(t+h)-x(t-h))/(2*h)+mu*(np.exp(x(t-1))-1))); res2 = max(abs((y(t+h)-y(t-h))/(2*h)+mu*(np.exp(y(t-1))-1)))
    # zero counts of w on many windows
    cnt = set()
    for eta in (0., .013, .031):
        tt = np.linspace(0, 12, 240001); w = x(tt)-y(tt+eta); s = np.sign(w); ch = tt[1:][s[1:]*s[:-1] < 0]
        for q in ch[ch > 1.001][:200]: cnt.add(int(((ch < q-1e-6) & (ch > q-1)).sum()))
    print('a1=%.3f (m=%d)  a2=%.8f (n=%d)  mu=%.8f/%.8f  min dist %.4f  wind(G2,pts of G1)=%s wind(G1,pts of G2)=%s  1/T1=%.4f 1/T2=%.4f  residuals %.1e %.1e  zeros of w in (t-1,t): %s'
          % (a1, m, a2, n, mu, mu2, d, set(inside), set(outside), 1/T1, 1/T2, res, res2, cnt))

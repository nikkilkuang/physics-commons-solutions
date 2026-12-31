# Referee E: independent check of Corollary 8.2(c) (new datum x_k = 2^(-2^(k+3))).
# Works directly with the two circles, no use of the authors' scripts.
from mpmath import mp, mpf, sqrt, log, floor, power, inf
import sys
mp.prec = 40000   # bits; delta_10 ~ 2^-16384, relative corrections x^2 ~ 2^-16384
two = mpf(2)

def f1(x): return -(x*x)/(1+sqrt(1-x*x))        # top of lower circle
def f2(x): return  (x*x)/(1+sqrt(1-x*x))        # bottom of upper circle
def g(x):  return 2*x*x/(1+sqrt(1-x*x))
def d1(x): return -x/sqrt(1-x*x)
def d2(x): return  x/sqrt(1-x*x)
def lg(v): return float(log(v)/log(two))

r0 = mpf(1)/34
print("slope at 2 r0 = 1/17:", float(d2(2*r0)), "<= 1/16 =", 1/16, bool(d2(2*r0) <= mpf(1)/16))
# x^2 <= g <= x^2(1+x^2) <= 2x^2 on a grid of (0,1]
ok = True
mp.prec = 200
for i in range(1, 2001):
    x = mpf(i)/2000
    G = g(x)
    ok = ok and (x*x <= G) and (G <= x*x*(1+x*x)) and (G <= 2*x*x)
print("x^2 <= g <= x^2(1+x^2) <= 2x^2 on grid of (0,1]:", ok)
mp.prec = 40000   # bits; delta_10 ~ 2^-16384, relative corrections x^2 ~ 2^-16384

K = 10
xs = [two**(-(2**(k+3))) for k in range(1, K+1)]
assert xs[0] == two**(-16)
for k in range(K-1): assert xs[k+1] == xs[k]**2
dl = [g(x) for x in xs]
r0p = r0/4
allok = True
for k in range(1, K+1):
    x, d = xs[k-1], dl[k-1]
    w23 = d**(two/3)
    c = {}
    c['x<=r0/8'] = x <= r0/8
    if k < K: c['x_{k+1}<=x_k/4'] = xs[k] <= x/4
    c['(4.2)a'] = w23 <= x/4
    c['(4.2)b'] = g(x-w23) >= 2*d/3         # g even, increasing on [0,1], x-w23>0
    c['text chain'] = (x-w23)**2 >= x*x*(1-2*x**(mpf(1)/3))**2 >= 2*d/3
    c['w34<=w23'] = d**(mpf(3)/4) <= w23
    c['window in (0,2x)'] = (x-w23 > 0) and (x+w23 < 2*x)
    # supports disjoint
    if k < K: c['supp disj'] = xs[k]+dl[k] < x - d
    # (Q0) in the box of half-width r0/4 centred (x_k, f1(x_k))
    edge = x + r0p
    maxf = abs(f1(edge)) + max(dl)**(mpf(3)/2)/8 + abs(f1(x))
    c['|f_i - f1(x_k)|<=r0/8'] = maxf <= r0/8
    # delta^{2/3} <= r0'
    c['d^{2/3}<=r0/4'] = w23 <= r0p
    # (Q1) slope of circles at x_k vs delta^(1/4)
    c['Q1'] = abs(d2(x)) <= d**(mpf(1)/4)
    # (Q2) with b_k<=1/8 and |phi|<=1
    bk = mpf(1)/4/two**k
    c['Q2 centre'] = bk*d**(mpf(3)/2) <= d**(mpf(5)/4)
    c['Q2 window'] = g(x-w23) - bk*d**(mpf(3)/2) >= d/2
    bad = [n for n, v in c.items() if not v]
    allok = allok and not bad
    print(k, "log2 x =", lg(x), " log2 delta =", round(lg(d), 6), " fail:", bad)
print("ALL deterministic conditions hold for k<=%d:" % K, allok)

# omega_k: exact L2(0,2x) norm of f'' = (1-x^2)^(-3/2); int_0^X (1-u^2)^-3 du closed form
def I(X):  # int_0^X (1-u^2)^{-3}du
    from mpmath import atanh
    return X/(4*(1-X*X)**2) + 3*X/(8*(1-X*X)) + mpf(3)/8*atanh(X)
mp.prec = 200
print()
for al in (mpf(1)/6, mpf(1)/10, mpf(1)/20, mpf(1)/100):
    row = []
    first = None
    for k in range(1, 23):
        # use logs to avoid giant numbers: log2 x = -2^(k+3); delta = x^2 (1+O(x^2))
        L = mpf(2)**(k+3)
        # omega = 2 sqrt(2x)(1+O(x^2)) exactly up to O(x^2) relative
        lgLam1 = (2*L)*al**2/10
        lgom = 1 + mpf(1)/2 - L/2      # log2 of 2*sqrt(2x)
        lgLam2 = -lgom/4
        lgb = -mpf(k) - 2              # eps2 = 1/4
        lgLam = min(lgLam1, lgLam2)
        v = lgb + lgLam
        row.append((k, round(float(v), 3), 'd' if lgLam1 <= lgLam2 else 'w'))
        if v >= 0 and first is None: first = k
        if v < 0: first = None
    print("alpha=%s: b_k*Lam_k>=1 from k=%s on; log2(b_k Lam_k):" % (mp.nstr(al, 5), first), row[:14])

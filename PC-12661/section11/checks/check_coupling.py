"""Which of the properties (N1)-(N5) of the coupling [A 4.2] need the bound Y <= 2 Y_max, i.e. the first half of A1?  (Used for the list in B1a; not part of a proof.)

Claim: N >= delta, (N3) with 0 <= w <= 2, "Y > delta where w > 0", and (N5) follow from the definition (4.3) for every Y > 0.
       N <= 3M (upper half of (N1)) and "N = delta where lambda >= lambda_1" (N2) (hence the statements on b, r and e in (N4)) need Y <= 2 Y_max.
The functions of [A 4.1] are chosen as  varpi(t) = t^3 - t^4/2 on [0,1],  c~(y) = y - (y-M)^2/(2M) on [M,2M]  (constant 3M/2 for y >= 2M).
Logarithms of all large quantities are used; the integral in G_gamma is computed by Gauss quadrature on intervals graded towards its upper end.
Run: python3 check_coupling.py   (14 s)
"""
import numpy as np
from math import log, exp
rng = np.random.default_rng(1); XG, WG = np.polynomial.legendre.leggauss(24)
varpi = lambda t: 0. if t <= 0 else (t-.5 if t >= 1 else t**3-t**4/2)
dvarpi = lambda t: 0. if t <= 0 else (1. if t >= 1 else 3*t**2-2*t**3)
def logG(ly, g):
    """log(G_gamma(Y)/M^gamma) and g(Y) = Y G'/(gamma G) for ly = log(Y/M)"""
    if ly <= 0: return g*ly, 1.
    y = exp(ly) if ly < 700 else np.inf; top = min(y, 2.); c = lambda s: s-(s-1)**2/2; lt = log(c(top))
    e = np.r_[1., top-(top-1)*.5**np.arange(1, 40), top]; a, b = e[:-1, None], e[1:, None]; s = (a+b)/2+(b-a)/2*XG
    I = (g*np.exp((g-1)*(np.log(c(s))-lt))*(b-a)/2*WG).sum()+exp(-(g-1)*lt)      # G/M^gamma divided by c(top)^(gamma-1)
    if ly > log(2): J = np.logaddexp(log(I), log(g)+ly+np.log1p(-2*exp(-ly)))   # plus gamma (y-2) c(2)^(gamma-1)
    else: J = log(I)
    return J+(g-1)*lt, exp(ly-J)
def coupling(ly, lam, d, M, g):
    """log(N/delta), w, g(Y) for Y = M exp(ly)"""
    L, gg = logG(ly, g); lG = L+g*(log(M/d)-lam)                   # logarithm of the script G in (4.3)
    if lG > 40: return (lG+np.log1p(-.5*exp(-lG)))/g, 1/(1-.5*exp(-lG)), gg
    G = exp(lG); return log(1+varpi(G-1))/g, dvarpi(G-1)*G/(1+varpi(G-1)), gg
r = dict(low=0, w=0, Yd=0, up=0, n2=0, vu=0, v2=0, e4=0., n5=0., big=0., tr=0); n = 0
for _ in range(20000):
    d = 10**rng.uniform(-2, -.3); M = max(2.5*d, 10**rng.uniform(.05, 1.5)); R = 10**rng.uniform(.5, 3); ja = rng.uniform(1, 6)
    lYm = log(8*R)+2*ja; lam1 = log(2*M/d)+1; g = 10.
    while (log(4*g/M)+lYm)/g > log(1.25): g *= 1.05                # gamma_0 of [A 4.2]
    g *= rng.uniform(1, 2); lam = [0, rng.uniform(0, 1), 1, rng.uniform(1, 3)][rng.integers(4)]*lam1
    lmax = log(2)+lYm-log(M); lth = log(d/M)+lam                   # Y = delta exp(lambda): the transition region if this is <= M
    for case in range(3):
        ly = (lmax-rng.uniform(0, 20), lth+rng.uniform(-3, 3)/g, lmax+g*rng.uniform(.5, 4))[case]
        if case == 1 and ly > min(lmax, 0): continue
        n += 1; ln, w, gg = coupling(ly, lam, d, M, g); h = 1e-4/g; tol = 1e-9
        r['tr'] += case == 1 and 0 < w < 1.3
        r['low'] += ln < -tol; r['w'] += not (0 <= w <= 2 and 0 < gg <= 1+tol and abs(1-w*gg) <= 1+tol); r['Yd'] += (w > 0 and ly+log(M/d) <= 0)
        r['e4'] = max(r['e4'], abs((coupling(ly+h, lam, d, M, g)[0]-coupling(ly-h, lam, d, M, g)[0])/(2*h)-w*gg), abs((coupling(ly, lam+h, d, M, g)[0]-coupling(ly, lam-h, d, M, g)[0])/(2*h)+w))
        up = ln > log(3*M/d); n2 = lam >= lam1 and ln > tol
        if case < 2: r['up'] += up; r['n2'] += n2; r['big'] = max(r['big'], exp(ln)*d/M)
        else: r['vu'] += up; r['v2'] += n2
    ly = rng.uniform(log(2*d/M), 0); ln, w, gg = coupling(ly, 0., d, M, g); r['n5'] = max(r['n5'], (w-1)*2**g)
P = lambda b: 'PASS' if b else 'FAIL'
print(f"{n} random cases (20000 of them with Y > 2 Y_max; {r['tr']} in the transition region of varpi)")
print(f"for every Y:       N >= delta: {P(r['low'] == 0)};   0 <= w <= 2, 0 < g <= 1, |1 - w g| <= 1: {P(r['w'] == 0)};   Y > delta where w > 0: {P(r['Yd'] == 0)}")
print(f"                   (4.4), d log N/d log Y = w g and d log N/d lambda = -w: largest error of the difference quotients {r['e4']:.1e}: {P(r['e4'] < 1e-5)}")
print(f"lambda = 0, 2 delta <= Y <= M:  largest (w - 1) 2^gamma = {r['n5']:.3f}; (N5), <= 1: {P(r['n5'] <= 1+1e-9)}")
print(f"for Y <= 2 Y_max:  largest N/M = {r['big']:.3f}, N <= 3M: {P(r['up'] == 0)};   N = delta where lambda >= lambda_1: {P(r['n2'] == 0)}")
print(f"for Y > 2 Y_max (log Y larger by 0.5 gamma to 4 gamma): N > 3M in {r['vu']} cases, N > delta although lambda >= lambda_1 in {r['v2']} cases; so these two need the bound: {P(r['vu'] > 0 and r['v2'] > 0)}")

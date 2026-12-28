"""Quick tour: four central statements of solution.md, checked in one script (under a minute, uses no other file).

  1  Theorem 1     fixed emission times: the exact integral has the size of the saddle u_0 alone;
                   the saddles with extra windings of the branes would be much larger, so they do not contribute
  2  Theorem 2     emission times integrated, n=3, replicas 1 and 2 connected, 3 not: the integral over real times
                   equals a positive integral over one real energy, and its saddle is at t_3-t_1 = i beta_H/3
  3  Theorem 3     the sum "Hawking + fully connected" is not the trace of powers of any density matrix
  4  Prop. 9(c)    AdS4 black hole at complex period b: weight 1 if |1+3 r_+^2|>2 and 0 if <2,
                   from the crossings of the steepest-ascent curve and from the integral itself

usage: python3 quick_check.py
"""
import itertools, math, cmath
from fractions import Fraction
import numpy as np
import mpmath as mp
from scipy.special import loggamma
from scipy.optimize import brentq

pi = math.pi
ok = []

# ------------------------------------------------------------------ 1. fixed emission times
print('1. Theorem 1: component with n=2 replicas, C = M b = 0.5+1.5i (complex, because the emission times differ)')
n, C = 2, 0.5+1.5j
F = lambda u: 2*pi*u-C*u*u/2+n*((1+1j*u)*cmath.log(1+1j*u)+(1-1j*u)*cmath.log(1-1j*u))         # (3.1)
def newton(Q, u):                                       # solves 2 pi (1+Q) = C u + 2 n arctan u, (3.3)
    for _ in range(200): u -= (C*u+2*n*cmath.atan(u)-2*pi*(1+Q))/(C+2*n/(1+u*u))
    return u
u0 = newton(0, 2-1j)
winding = [(Q, newton(Q, 2*pi*(1+Q)/C)) for Q in (1, 2)]
for Q, u in [(0, u0)]+winding:
    assert abs(C*u+2*n*cmath.atan(u)-2*pi*(1+Q)) < 1e-10 and u.real > 0
    print('   critical point Q=%d: u=%.4f%+.4fi, Re(exponent)/M relative to u_0: %+.3f' % (Q, u.real, u.imag, (F(u)+2*pi*Q*u-F(u0)).real))
mp.mp.dps = 60                                          # terms of size e^{2M} cancel in the integral over the real axis
def Z_exact(M):                                         # (2.1) without e^{S_0}; the integrand is even in s: trapezoidal rule
    b = mp.mpc(C)/M; h = mp.mpf(1)/4; tot = mp.mpf(0)
    for j in range(1, int(14*M/h)):
        s = j*h; tot += s*mp.sinh(2*mp.pi*s)/(2*mp.pi**2)*mp.exp(n*((1-2*M)*mp.log(2)+2*mp.re(mp.loggamma(M-mp.mpf(1)/2+1j*s)))-b*s*s/2)
    return tot*h
def Z_saddle(M):                                        # (3.4)
    f2 = -C-2*n/(1+u0*u0)
    return M**2/(4*mp.pi**2)*(mp.pi*mp.mpf(2)**(2-2*M)*mp.mpf(M)**(2*M-2)*mp.exp(-2*M))**n*mp.sqrt(2*mp.pi/(-M*f2))*u0/(1+u0*u0)**n*mp.exp(M*mp.mpc(F(u0)))
dev = []
for M in (10, 20, 40):
    r = complex(Z_exact(M)/Z_saddle(M)); dev.append(abs(r-1))
    print('   M=%2d: exact integral / saddle u_0 = %.5f%+.5fi' % (M, r.real, r.imag))
ok.append(dev[2] < .02 and .4 < dev[2]/dev[1] < .6 and all((F(u)+2*pi*Q*u-F(u0)).real > .5 for Q, u in winding))
print('   -> weight 1 for u_0 up to O(1/M); a term of a winding saddle would be larger by e^{%.1f M} or more: %s'
      % (min((F(u)+2*pi*Q*u-F(u0)).real for Q, u in winding), 'PASS' if ok[-1] else 'FAIL'))

# ------------------------------------------------------------------ 2. emission times integrated
M = 6.; beta = 1/M; T = 1000*beta; w = 3*beta            # brane mass, preparation, length and switching time of the window
print('2. Theorem 2: n=3, {12}{3}; brane mass M=%g, beta M=1, emission window T=%g beta' % (M, T/beta))
s = np.linspace(0, 9*M, 3001)[1:]; ds = s[1]-s[0]; E = s*s/2
logD = np.log(np.sinh(2*pi*s)/(2*pi**2)); logy = -beta*E+(1-2*M)*math.log(2)+2*loggamma(M-.5+1j*s).real
def logf(m): return logD+m*logy
c1, c2 = logf(1).max(), logf(2).max()
f1, f2 = np.exp(logf(1)-c1)*s*ds, np.exp(logf(2)-c2)*s*ds                  # f_m dE, dE = s ds
def ZZ(tau):                                            # Z_2(2 beta + i tau) Z_1(beta - i tau) for an array of real times
    out = np.empty(len(tau), complex)
    for i in range(0, len(tau), 500):
        e = np.exp(-1j*np.outer(tau[i:i+500], E)); out[i:i+500] = (e@f2)*(e.conj()@f1)
    return out
t = np.arange(-24*beta, 24*beta, .012*beta); a = np.abs(t)                 # the product is negligible at longer times
# V(tau) = int dt chi^2(t) chi^2(t+tau): convolution of two windows of length T that are smoothed with a Gaussian of width w each
g = lambda x: x*.5*(1+np.vectorize(math.erf)(x/(2*w)))+w/math.sqrt(pi)*np.exp(-x*x/(4*w*w))
V = g(T-a)-2*g(-a)+g(-T-a)
z = V*ZZ(t); times = z.sum()*(t[1]-t[0])
positive = 2*pi*T*(np.exp(2*logD+3*logy-c1-c2)*s*ds).sum()
assert abs(z[0]) < 1e-9*positive
j = np.argmax(2*logD+3*logy); betaH = 2*pi/s[j]
def G(sig):                                             # log of the same product at the imaginary time tau = i sig
    a2, a1 = logf(2)-c2+sig*E, logf(1)-c1-sig*E
    return sum(v.max()+math.log((np.exp(v-v.max())*s*ds).sum()) for v in (a2, a1))
h = 1e-4*beta; dG = lambda x: (G(x+h)-G(x-h))/(2*h)
star = brentq(dG, 0, .9*betaH); G2 = (G(star+30*h)-2*G(star)+G(star-30*h))/(30*h)**2
saddle = T*math.sqrt(2*pi/G2)*math.exp(G(star))
print('   integral over real emission times / positive integral over one real energy = %.4f (imaginary part %.0e)' % (times.real/positive, abs(times.imag/positive)))
print('   the integrand at t_3-t_1 = 0 times beta_H exceeds the integral by a factor %.1e: the real times alone do not show the saddle' % (abs(ZZ(np.array([0.]))[0])*betaH*T/positive))
print('   saddle: t_3-t_1 = i * %.4f beta_H (Theorem 2: 1/3 at large M); saddle value / integral = %.4f' % (star/betaH, saddle/positive))
ok.append(abs(times/positive-1) < .03 and abs(star/betaH-1/3) < .02 and abs(saddle/positive-1) < .04)          # M=6: corrections of order 1/M
print('   -> one saddle, weight +1, imaginary relative emission time: %s' % ('PASS' if ok[-1] else 'FAIL'))

# ------------------------------------------------------------------ 3. coefficients of the topologies
print('3. Theorem 3: k=5 radiation states, black hole with D=7 states')
k, D = 5, 7
def cyc(p):
    seen = set(); c = 0
    for i in range(len(p)):
        if i not in seen:
            c += 1
            while i not in seen: seen.add(i); i = p[i]
    return c
def moment(m, full):                                    # Tr rho^m with coefficient 1 for all non-crossing topologies, or only for two of them
    tot = Fraction(0)
    for p in itertools.permutations(range(m)):
        loops = cyc([(p[a]+1) % m for a in range(m)])
        if loops+cyc(p) == m+1 and (full or cyc(p) in (1, m)): tot += Fraction(k)**(loops-m)*Fraction(D)**(cyc(p)-m)
    return tot
for full, name in ((True, 'all non-crossing topologies'), (False, 'only Hawking + fully connected')):
    m = [moment(j, full) for j in (1, 2, 3)]; d = m[0]*m[2]-m[1]**2
    print('   %-32s Tr rho Tr rho^3 - (Tr rho^2)^2 = %s' % (name, d)); ok.append((d > 0) == full)
print('   (this difference cannot be negative for a density matrix) -> partially connected topologies are needed: %s' % ('PASS' if all(ok[-2:]) else 'FAIL'))

# ------------------------------------------------------------------ 4. AdS4 black hole at complex period
print('4. Proposition 9(c): int_0^inf dE e^{S(E)-bE} in AdS4, E=(r+r^3)/2G, S=pi r^2/G')
f = lambda r, b: pi*r*r-b/2*(r+r**3)
df = lambda r, b: 2*pi*r-b/2*(1+3*r*r)
def rpm(b):
    q = cmath.sqrt(4*pi**2-3*b*b); r = sorted(((2*pi+q)/(3*b), (2*pi-q)/(3*b)), key=abs); return r[1], r[0]
def follow(r, b, sign, stop):                           # curve of steepest ascent (sign=1) or descent (-1) of Re f
    path = [r]
    v = lambda z: sign*(lambda d: d.conjugate()/abs(d))(df(z, b))
    while not stop(path[-1]):
        z = path[-1]; h = .01*min(1, .1+abs(df(z, b)))*max(1, abs(z)); k1 = v(z); k2 = v(z+h*k1/2); k3 = v(z+h*k2/2); k4 = v(z+h*k3)
        path.append(z+h*(k1+2*k2+2*k3+k4)/6)
    return path
def weight(r, b):                                       # crossings of the ascending curves of r with [0,inf)
    d2 = 2*pi-3*b*r; e = cmath.exp(-1j*cmath.phase(d2)/2); cross = 0
    for s0 in (1, -1):
        p = follow(r+s0*1e-3*e, b, 1, lambda z: abs(z) > 12+4*abs(r) or f(z, b).real > 60)
        for x, y in zip(p, p[1:]):
            if x.imag*y.imag < 0 and x.real-x.imag*(y.real-x.real)/(y.imag-x.imag) > 0: cross += s0*(1 if y.imag > x.imag else -1)
    return abs(cross)
x8, w8 = np.polynomial.legendre.leggauss(8)
def line(q, p):                                         # integral of q along the polygon p (8-point Gauss rule on every piece)
    d = np.diff(p); return ((q(p[:-1, None]+d[:, None]*(1+x8)/2)*w8).sum(1)*d/2).sum()
rng = np.random.default_rng(1); wrong = 0; N = 150; ones = 0
for _ in range(N):
    b = complex(rng.uniform(.3, 6), rng.uniform(.3, 6)); rp, rm = rpm(b); expect = int(abs(1+3*rp*rp) > 2); ones += expect
    wrong += (weight(rp, b), weight(rm, b)) != (expect, 0)
print('   steepest-ascent curves at %d random complex b (%d with weight 1): %d disagree with |1+3 r_+^2|>2' % (N, ones, wrong)); ok.append(wrong == 0)
for b, expect in ((4.2+.3j, 0), (4.2+1.5j, 1)):
    rp = rpm(b)[0]; assert int(abs(1+3*rp*rp) > 2) == expect
    p = np.array(follow(0j, b, -1, lambda z: f(z, b).real < -4)); res = []
    for Gn in (1/10, 1/20, 1/30):
        q = lambda z: (1+3*z*z)/(2*Gn)*np.exp(f(z, b)/Gn)
        sad = q(rp)*cmath.sqrt(2*pi*Gn/(3*b*rp-2*pi)); x = (line(q, np.linspace(0, 8, 2001))-line(q, p))/sad
        res.append(x if x.real >= 0 else -x)
    print('   b=%.1f%+.1fi, |1+3 r_+^2|=%.2f: (integral - path from r=0)/(term of r_+) = %s for G=1/10, 1/20, 1/30; expected %d'
          % (b.real, b.imag, abs(1+3*rp*rp), ', '.join('%.3f%+.3fi' % (x.real, x.imag) for x in res), expect))
    ok.append(abs(res[-1]-expect) < .04)
print('   -> %s' % ('PASS' if all(ok[-3:]) else 'FAIL'))
print('ALL PASS' if all(ok) else 'SOME CHECK FAILED')
raise SystemExit(0 if all(ok) else 1)

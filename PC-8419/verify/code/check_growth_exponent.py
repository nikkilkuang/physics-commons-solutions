"""Checks for (1.6) and (10.16): the growth of higher norms on a hypersurface that contains a trapped surface.

(1) The interpolation inequalities (10.16),
        ||u||_{B^{3/2}_{2,1}} <= C ||u||_{H^1}^{1-t} ||u||_{H^s}^t ,   ||u||_{B^{1/2}_{2,1}} <= C ||u||_{L^2}^{1-t} ||u||_{H^{s-1}}^t ,
    t = 1/(2(s-1)), for random functions on the 3-torus: power-law spectra, wave packets at one or at several
    frequencies, bumps of different width.  The largest quotient is printed for several s.
(2) The exponent: K-K_0 = -C psi(x/rho) delta with a trapped sphere of radius rho (tr_S K = -2C, H = 2/rho, C = 1.2/rho).
    The product ||.||_{C^1}^{2s-3} ||.||_{C^s} of (1.6) does not depend on rho; with any smaller power of the first
    factor it would tend to infinity, with any larger power to zero.  So the exponent in (1.6) is optimal.
Numerics only; nothing here is used in a proof.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss

ok_all = True


def report(cond, text):
    global ok_all
    ok_all &= bool(cond)
    print('  ok  ' if cond else '  FAIL', text)


print('(1) interpolation inequalities (10.16)')
rng = np.random.default_rng(3)
n = 48
k = np.fft.fftfreq(n, 1/n)
KX, KY, KZ = np.meshgrid(k, k, k, indexing='ij')
K = np.sqrt(KX**2+KY**2+KZ**2)
J = np.where(K > 0, np.floor(np.log2(np.maximum(K, 1))), -1).astype(int)+1


def norms(uh, s, shift):
    """norms of order 1-shift, s-shift (Sobolev) and 3/2-shift (Besov, l^1 sum over dyadic shells)"""
    e = np.abs(uh)**2
    w = 1+K**2
    low = np.sqrt(np.sum(w**(1-shift)*e))
    high = np.sqrt(np.sum(w**(s-shift)*e))
    mid = sum(np.sqrt(np.sum((w**(1.5-shift)*e)[J == j])) for j in range(J.max()+1))
    return low, high, mid


for s in (1.75, 2, 2.5, 3, 4, 6):
    t = 1/(2*(s-1))
    worst = 0
    for trial in range(200):
        kind = trial % 4
        if kind == 0:
            amp = (1+K)**(-rng.uniform(1, 7))
        elif kind == 1:
            k0 = 2**rng.uniform(0, 4.4)
            amp = np.exp(-(K-k0)**2/(2*rng.uniform(0.5, 4)**2))
        elif kind == 2:
            amp = np.zeros_like(K)
            for _ in range(3):
                amp += 10**rng.uniform(-4, 0)*np.exp(-(K-2**rng.uniform(0, 4.4))**2/2)
        else:
            amp = np.exp(-(rng.uniform(0.1, 1.5)*K)**2/2)
        uh = amp*(rng.normal(size=K.shape)+1j*rng.normal(size=K.shape))
        for shift in (0.0, 1.0):
            a, b, m = norms(uh, s, shift)
            worst = max(worst, m/(a**(1-t)*b**t))
    # Proof of (10.16) with a constant for these norms: split the sum over the shells 2^{j-1} <= |xi| < 2^j at the
    # integer J with 2^J <= X < 2^{J+1}, X = (high/low)^{1/(s-1)} >= 1, and sum two geometric series.
    sig = s-1.5
    bound = 2**0.25/(1-2**-0.5)+2**sig/(1-2**-sig)
    report(worst < bound, f's={s}: largest quotient {worst:.3f} (constant from the proof {bound:.2f})')

print('(2) the exponent 2s-3 in (1.6): trapped sphere of radius rho')
x, wq = leggauss(400)
r = x+1


def cut(t):
    """1 for t<=1, 0 for t>=2, smooth"""
    out = np.zeros_like(t)
    out[t <= 1] = 1
    m = (t > 1) & (t < 2)
    a, b = np.exp(-1/(2-t[m])), np.exp(-1/(t[m]-1))
    out[m] = a/(a+b)
    return out


q = np.linspace(1e-6, 60, 12001)
dq = q[1]-q[0]
FT = np.array([4*np.pi*np.sum(wq*cut(r)*r**2*np.sinc(qq*r/np.pi)) for qq in q])
rhos = (1e-1, 1e-2, 1e-3, 1e-4)
for s in (2, 3, 4):
    prod, A, B = [], [], []
    for rho in rhos:
        C = 1.2/rho                          # expansions -2C +- 2/rho < 0

        def nrm(m):
            return np.sqrt(3*C**2*rho**3/(2*np.pi)**3*np.sum(4*np.pi*q**2*(1+(q/rho)**2)**m*FT**2)*dq)

        A.append(nrm(0))
        B.append(nrm(s-1))
        prod.append(A[-1]**(2*s-3)*B[-1])
    oa = np.log10(A[0]/A[-1])/3
    ob = np.log10(B[0]/B[-1])/3
    report(max(prod)/min(prod) < 1.01 and abs(oa-0.5) < 0.01 and abs(ob-(1.5-s)) < 0.01,
           f's={s}: order of ||.||_C1 in rho {oa:.3f}, of ||.||_Cs {ob:.3f}; product {prod[0]:.4g} ... {prod[-1]:.4g}')

print('PASS' if ok_all else 'FAIL')

"""(1) periods of dzbar along the handle loops w -> g(w) of one-holed tori (one boundary circle, no closed curve in Gamma): B1b says zbar is multivalued.
(2) flux of X = 4 dU - 2 d alpha + 2 alpha dlog(rhobar) through large spheres in the chart (rhobar, zbar) for g = psi^4 delta and Zbar = Z + sum gamma_n Z^-n with the
    parity of (B2.1); limit must be 16 pi m, whatever the gamma_n are."""
import numpy as np, mpmath as mp
from surf import Surf
for name, p, q, d in [('one-holed torus + sigma', [(-2.6, .6, .3, .6), (-1.15, .65, 1.75, .6)], [(3.2, .6)], 6),
                      ('one-holed torus, sigma in the middle', [(-2.4, .5, 1.3, .5), (-1.2, .5, 2.5, .5)], [(0., .5)], 6)]:
    s = Surf(p, q, d); out = []
    for k in range(len(p)):
        g = s.gens[2*k][0]; v = []
        for w in (0.3+2.2j, -.7+1.7j, 1.1+2.9j):
            gw = (g[0, 0]*w+g[0, 1])/(g[1, 0]*w+g[1, 1]); D = complex(s.Zb(gw)-s.Zb(w)); v.append(D)
        out.append((round(np.mean([x.imag for x in v]), 4), max(abs(x.real) for x in v), np.ptp([x.imag for x in v])))
    print(f"{name}: (period of zbar, |change of rhobar|, spread over base points) per handle loop:", [(a, f'{b:.1e}', f'{c:.1e}') for a, b, c in out])
mp.mp.dps = 30
def flux(L, m, a, gam):
    # g = psi^4 delta, psi = 1 + m/(2 |x - a e_z|);  Weyl data: U_g = -2 log psi, alpha_g = 0
    def ZZ(Z): return Z+sum(c*Z**(-n) for n, c in gam.items())
    def dZ(Z): return 1-sum(n*c*Z**(-n-1) for n, c in gam.items())
    def inv(Zb):
        Z = Zb
        for _ in range(60): Z = Z-(ZZ(Z)-Zb)/dZ(Z)
        return Z
    def Ug(Z): return -2*mp.log(1+m/(2*abs(Z-1j*a)))
    def UA(rb, zb):
        Z = inv(mp.mpc(rb, zb)); U = Ug(Z)+mp.log(rb/Z.real); return U, U-Ug(Z)-mp.log(abs(dZ(Z)))
    def integrand(th):
        f = lambda r: UA(r*mp.sin(th), r*mp.cos(th)); h = L*mp.mpf(10)**-8
        (Up, Ap), (Um, Am), (U0, A0) = f(L+h), f(L-h), f(mp.mpf(L))
        return 2*mp.pi*L**2*mp.sin(th)*((4*(Up-Um)-2*(Ap-Am))/(2*h)+2*A0/L)
    return mp.quad(integrand, [mp.mpf('1e-9'), mp.pi/2, mp.pi-mp.mpf('1e-9')], maxdegree=5)
m = mp.mpf('0.7')
for gam in ({}, {1: mp.mpf(3), 2: mp.mpc(0, -2), 3: mp.mpf(5)}, {1: mp.mpf(-4), 2: mp.mpc(0, 6), 4: mp.mpc(0, 9)}):
    print("gamma =", {k: mp.nstr(v, 3) for k, v in gam.items()}, " flux/(16 pi m) at L = 10^2, 10^3, 10^4, 10^5:", [mp.nstr(flux(mp.mpf(10)**k, m, mp.mpf('0.4'), gam)/(16*mp.pi*m), 9) for k in (2, 3, 4, 5)])

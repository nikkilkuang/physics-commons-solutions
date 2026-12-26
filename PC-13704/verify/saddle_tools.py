"""Shared functions for check_small_saddles.py and check_all_sizes.py: the exponent kappa F=(kappa/|u|)(|u|F) of (1) in the n plane at Lambda>0, its five saddles,
steepest ascent and descent curves.  U=|u|=(R2/L)^2, b=R1/R2, zeta=r_+/L.  kappa F/K=(U/8) F."""
import math
import numpy as np
pi = math.pi
def polys(U, b): u = -U; return np.array([(3*u+4)*u*b, -8j*pi*(u+1), -6*u*b, 8j*pi, -b], complex), np.array([u*b, -2j*pi, 0, 0], complex)
def F(n, U, b): N, D = polys(U, b); return 1j*b*np.polyval(N, n)/np.polyval(D, n)
def dF(n, U, b): N, D = polys(U, b); d = np.polyval(D, n); return 1j*b*(np.polyval(np.polyder(N), n)*d-np.polyval(N, n)*np.polyval(np.polyder(D), n))/d**2
def roots(U, b):                                            # (2a) times b^2 s^3 with real coefficients
    s = math.sqrt(U); B = b*b*s**3; r = np.roots([-16*pi**2, 9*B, 16*pi**2, -6*B-16*pi**2*s*(1-s*s), 0, B]); return np.array([complex(x) for x in r])
def lapse(z, U, b):                                         # n of the saddle with horizon radius zeta: n=-i(1-xi)/v, v=b(1-3 zeta^2)/(4 pi xi)
    xi = z/math.sqrt(U); n = -1j*(1-xi)/(b*(1-3*z*z)/(4*pi*xi))
    for _ in range(4): h = 1e-6*abs(n); n = n-dF(n, U, b)/((dF(n+h, U, b)-dF(n-h, U, b))/(2*h))
    return n
def b1(U):                                                  # up to this b a real black hole with r_+<R2 fits (|u|<1); 0 for |u|>=1
    if U >= 1: return 0.
    s = math.sqrt(U); top = min(s, (-s+math.sqrt(4-3*U))/2); z = np.linspace(0, top, 20002)[1:-1]; return math.sqrt(np.max(16*pi**2*z*z*(s*(1-s*s)-z+z**3)/(s**3*(1-3*z*z)**2)))
def curve(n0, d, U, b, sign, stop=None):                    # ascent (+1) or descent (-1) curve; ends: 0, p (n_p), i (infinity)
    pole = -2j*pi/(U*b); n = n0+d; pts = [n0, n]; f0 = F(n0, U, b).real
    g = lambda z: sign*np.conj(dF(z, U, b))/abs(dF(z, U, b))
    for _ in range(20000):
        h = .02*min(abs(n), abs(n-pole)); k1 = g(n); k2 = g(n+h*k1/2); k3 = g(n+h*k2/2); k4 = g(n+h*k3); n = n+h*(k1+2*k2+2*k3+k4)/6; pts.append(n)
        if stop is not None:
            if sign*(F(n, U, b).real-f0) > stop: return pts
        elif abs(n) < 2e-2*min(abs(pole), 1, abs(n0)): return '0'
        elif abs(n-pole) < 2e-2*min(abs(pole), abs(n0-pole)): return 'p'
        elif abs(n) > 60*max(abs(pole), 1, abs(n0)): return 'i'
    return '?'
def start(n0, U, b, sign):
    h = 1e-5*abs(n0); f2 = (dF(n0+h, U, b)-dF(n0-h, U, b))/(2*h); th = -np.angle(sign*f2)/2; return 1e-3*min(abs(n0), abs(n0+2j*pi/(U*b)))*np.exp(1j*th)
def sort(U, b):                                             # N_+, conjugate, fifth, the two with negative zeta
    r = roots(U, b); c = [z for z in r if abs(z.imag) > 1e-9*abs(z)]; q = [z.real for z in r if abs(z.imag) <= 1e-9*abs(z)]; return c, sorted(q)
def ends(N0, D0, UU, BB, steps=40000):                      # where the ascent curves started at N0+D0 end: 0, p (n_p), i (infinity); all curves at once
    N0, D0, UU, BB = map(np.array, (N0, D0, UU, BB)); pole = -2j*pi/(UU*BB); n = N0+D0; u = -UU; c4, c3, c2, c1 = (3*u+4)*u*BB, -8j*pi*(u+1), -6*u*BB, 8j*pi; end = np.array(['?']*len(n)); go = np.arange(len(n))
    def slope(z, k):
        N = (((c4[k]*z+c3[k])*z+c2[k])*z+c1)*z-BB[k]; dN = ((4*c4[k]*z+3*c3[k])*z+2*c2[k])*z+c1; d = z*z*(u[k]*BB[k]*z-2j*pi); dd = z*(3*u[k]*BB[k]*z-4j*pi); g = np.conj(1j*(dN*d-N*dd)/d**2); return g/abs(g)
    for it in range(steps):
        z = n[go]; h = .02*np.minimum(abs(z), abs(z-pole[go])); a = slope(z, go); b_ = slope(z+h*a/2, go); c_ = slope(z+h*b_/2, go); d_ = slope(z+h*c_, go); z = z+h*(a+2*b_+2*c_+d_)/6; n[go] = z; o = N0[go]; w = pole[go]
        for mask, name in ((abs(z) < 2e-2*np.minimum(np.minimum(abs(w), 1), abs(o)), '0'), (abs(z-w) < 2e-2*np.minimum(abs(w), abs(o-w)), 'p'), (abs(z) > 60*np.maximum(np.maximum(abs(w), 1), abs(o)), 'i')): end[go[mask]] = name
        go = go[end[go] == '?']
        if not len(go): break
    return end

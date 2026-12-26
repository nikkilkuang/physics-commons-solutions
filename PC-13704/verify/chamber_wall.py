"""Finite boundary: value b*(u) where the saddle content switches between the 'b<b_c' and the Nariai ('b>b_c') pattern (path l->+iL).
At the switch the two n>0 saddles are on a Stokes line: Im F(N+)=Im F(N-).  High precision root (mpmath) + check of the pattern on both sides with pl.py.
Analytic large-|u| result: b* = (2 pi/sqrt3) sqrt(1-1/|u|) (1 + (2/9)|u|^{-3/2} + ...).   usage: chamber_wall.py |u| ..."""
import sys, numpy as np, mpmath as mp
from pl import *
mp.mp.dps = 40
def pair(ua, b):
    """the two saddles with n>0 and exponents F, high precision"""
    u = -mp.mpf(ua); I = mp.mpc(0, 1); m = Model(-float(ua), float(b))
    F = lambda n: I*b*((3*u+4)*u*b*n**4-8*mp.pi*I*(u+1)*n**3-6*u*b*n**2+8*mp.pi*I*n-b)/(n**2*(u*b*n-2*mp.pi*I))
    num = [(3*u+4)*u*b, -8*I*mp.pi*(u+1), -6*u*b, 8*I*mp.pi, -b]; den = [u*b, -2*I*mp.pi, 0, 0]
    def G(n):
        N, dN = mp.polyval(num, n, derivative=1); D, dD = mp.polyval(den, n, derivative=1); return dN*D-N*dD
    S = [mp.findroot(G, mp.mpc(complex(s))) for s in m.saddles if s.real > 1e-9]
    return S, [F(s) for s in S], [b*(1+u*n*n)/(4*I*mp.pi*n-2*u*b*n*n) for n in S]
def imdiff(ua, b):
    S, Fs, r = pair(ua, b); i, j = (0, 1) if r[0].real > r[1].real else (1, 0); return (Fs[i]-Fs[j]).imag
def pattern(ua, b):
    m = Model(-ua, b); CR, CL = dhl_contours(ua, b, -PI); o = {}
    for s in m.saddles:
        if abs(s.real) < 1e-9: continue
        t = thimbles(m, s); o[(s.real > 0, m.horizon(s).real)] = (abs(intersect(CR, t['K'])), abs(intersect(CL, t['K'])))
    k = sorted(o); return [o[x] for x in (sorted([y for y in k if y[0]], key=lambda y: -y[1])+sorted([y for y in k if not y[0]], key=lambda y: -y[1]))]
for ua in map(float, sys.argv[1:]):
    b0 = 2*mp.pi/mp.sqrt(3)*mp.sqrt(1-1/mp.mpf(ua)); g = b0*(1+mp.mpf(2)/9*mp.mpf(ua)**-1.5)
    lo, hi = g*(1-.12*mp.mpf(ua)**-1.5), g*(1+.12*mp.mpf(ua)**-1.5); flo, fhi = imdiff(ua, lo), imdiff(ua, hi)
    if flo*fhi > 0: print('|u|=%g: no sign change in bracket' % ua); continue
    for _ in range(60):
        mid = (lo+hi)/2; f = imdiff(ua, mid)
        if f*flo > 0: lo = mid
        else: hi = mid
    c = (lo/b0-1)*mp.mpf(ua)**1.5; d = float(.3*ua**-1.5)
    print('|u|=%-7g b*=%s  c=(b*/(b_c sqrt(1-1/|u|))-1)|u|^1.5 = %s (2/9=0.22222) | |n|(C_R,C_L) for N+,N-,Nbar+,Nbar- : below %s above %s' % (ua, mp.nstr(lo, 10), mp.nstr(c, 8), *((pattern(ua, float(lo)*(1-d)), pattern(ua, float(lo)*(1+d))) if ua <= 300 else ('not checked', 'not checked (saddles too close for the double-precision flow engine)'))), flush=True)

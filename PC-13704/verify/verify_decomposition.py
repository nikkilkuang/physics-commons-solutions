"""Independent check of the finite-boundary saddle coefficients in dS (path l->+iL):  Z_C = sum_s n_s J_s.
n_s: intersection numbers from pl.py (double precision flows). Z_C and J_s: ball arithmetic along polygons (J_s: coarse polygon following the thimble,
ends deep in the valleys).  usage: verify_decomposition.py |u| b K"""
import sys, time, numpy as np
from flint import acb, arb, ctx
from lapse import *
from pl import Model, dhl_contours, thimbles, intersect, PI
ua, bb, K = map(float, sys.argv[1:4]); ctx.prec = 300; t0 = time.time()
m = Model(-ua, bb); kap = K*ua/8; CR, CL = dhl_contours(ua, bb, -PI); u = acb(-ua); b = arb(bb); kk = arb(K)*arb(ua)/8
tol = arb(2)**-200
def integ(poly):
    A = acb(0)
    for p, q in zip(poly[:-1], poly[1:]):
        p, q = acb(p.real, p.imag), acb(q.real, q.imag); d = q-p
        A += d*acb.integral(lambda t, _: (kk*F(p+t*d, u, b)).exp(), 0, 1, rel_tol=tol, abs_tol=tol, eval_limit=60000)
    return A
def trim(z, cut=170.0):
    """cut a polyline where the integrand has dropped below e^{-cut}, then thin it out"""
    re = kap*m.F(z).real; i0 = int(np.argmax(re)); lo = i0
    while lo > 0 and re[lo] > -cut: lo -= 1
    hi = i0
    while hi < len(z)-1 and re[hi] > -cut: hi += 1
    w = z[lo:hi+1]; out = [w[0]]
    for p in w[1:-1]:
        if abs(p-out[-1]) > 0.25*min(abs(p), abs(p-m.np_), *(abs(p-s)+0.3*abs(s) for s in m.saddles)): out.append(p)
    return out+[w[-1]]
S = []; tot = {'R': acb(0), 'L': acb(0)}
for s in m.saddles:
    t = thimbles(m, s); nR, nL = intersect(CR, t['K']), intersect(CL, t['K']); J = integ(trim(t['J']))
    S.append((m.horizon(s)*np.sqrt(ua), s, nR, nL)); tot['R'] += nR*J; tot['L'] += nL*J
rp = 2*PI/(ua*bb); eps0 = min(np.sqrt(kap*bb*bb/(2*PI*170)), .2*rp); R = 170/(kap*bb*(3*ua-4))+4*rp+4; h = complex
DR = [h(0, -eps0), h(0, -.62*rp), h(.5*rp, -.9*rp), h(.9*rp, -2*rp), h(0, -3*rp), h(0, -R)]
LP = [h(0, -eps0), h(0, -.62*rp), h(.75*rp, -.6*rp), h(1.1*rp, .2*rp), h(.3*rp, rp), h(-.6*rp, .9*rp), h(-1.1*rp, 0), h(-.9*rp, -rp), h(-.5*rp, -2.2*rp), h(0, -3*rp), h(0, -R)]
if ua > 20:
    # large |u|: the contours of the proof (n=eps*nu): cluster curve nu^2(nu+ia)=-i tau, ray arg -pi/6, nu=1, then outgoing ray / upper unit semicircle
    e = ua**-.5; A = 2*PI*e/bb; prev = -2j*A/3; tau = 4*A**3/27; g = [h(0, -eps0), e*prev]
    while abs(prev) < .45:
        tau *= 1.6; r = [z for z in np.roots([1, 1j*A, 0, 1j*tau]) if z.real > 1e-12]; prev = min(r, key=lambda z: abs(z-prev)); g.append(e*prev)
    out = [e*(1+t*np.exp(-1j*PI/6)) for t in (0, .3, .6, 1.2, 2.5, 5)] + [complex(e*(1+5*np.exp(-1j*PI/6)).real, -R)]
    DR = g+out; LP = g+[e*np.exp(1j*PI*k/16) for k in range(17)]+[-z.conjugate() for z in out[1:]]
ZL, ZR = integ(DR), integ(LP)
print('|u|=%g b=%g K=%g  rel. mismatch C_L %.1e  C_R %.1e  | ' % (ua, bb, K, relerr(tot['L'], ZL), relerr(tot['R'], ZR)) + ' '.join('r/L=%.2f%+.2fi,%s:(%+d,%+d)' % (r.real, r.imag, 'n>0' if s.real > 1e-9 else 'n<0' if s.real < -1e-9 else 'Im', a, c) for r, s, a, c in S) + '  [%.0fs]' % (time.time()-t0))

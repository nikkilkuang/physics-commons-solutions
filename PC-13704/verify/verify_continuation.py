"""Rigorous-arithmetic test of the continuation of the DHL cycles C_L, C_R from AdS (u>0) to dS (u<-4/3) along l -> +iL,
i.e. u = |u| e^{-i phi}, phi: 0 -> pi, at fixed real boundary data (R1,R2), so fixed b and kappa.
 step test : Z evaluated at u_{j+1} on the old contour (j) and on the new contour (j+1) must agree (contours differ by a rotation of the end valley)
 class test: at phi=pi compare with independently drawn contours  C_L -> D_R (0_- , right of n_p, -i oo) and C_R -> loop + D_L
             (0_-, counter-clockwise once around n=0, left of n_p, -i oo).
 path test : the same steps along l -> -iL, i.e. u = |u| e^{+i phi}; the contours are the images under n -> -conj(n) of those of the other cycle.
 difference: Theorem 1(b): Z(l->iL)-Z(l->-iL) against the integral over a closed contour, once counter-clockwise around n=0, n_p outside.
             For the exact measure the branch of the root is the same near n=0 on both paths (principal value of log(n-n_p) at the start 0_-).
usage: verify_continuation.py |u| b K [steps] [prec] [plus|minus]   plus (default): path l -> +iL and class test; minus: path l -> -iL and difference"""
import sys, time, math
from flint import acb, arb, ctx
from lapse import *
ua, bb, K = map(float, sys.argv[1:4]); steps = int(sys.argv[4]) if len(sys.argv) > 4 else 16
ctx.prec = int(sys.argv[5]) if len(sys.argv) > 5 else 500; part = sys.argv[6] if len(sys.argv) > 6 else 'plus'
b = arb(bb); kap = arb(K)*arb(ua)/8; cut = 260.0; bits = ctx.prec - 60
rp = 2*math.pi/(ua*bb)
eps0 = math.sqrt(float(kap)*bb*bb/(2*math.pi*cut)); eps0 = min(eps0, 0.2*rp)
def big(u): return cut/(float(kap)*bb*abs(3*complex(float(u.real), float(u.imag))+4)*0.6) + 4*rp + 4
def polar(r, a): return arb(r)*expj(arb(a))
def contour(side, phi, u):
    """angles in radians, continuous in phi; n_p at angle pi/2+phi; end valley at pi/2 - arg(3u+4)"""
    ap = math.pi/2 + phi; w = 3*complex(float(u.real), float(u.imag)) + 4
    ainf = math.pi/2 - (math.atan2(w.imag, w.real) if phi < math.pi - 1e-9 else -math.pi)
    gap = 0.8; R = big(u)
    if side == 'L': a0 = 1.5*math.pi; am = ap + gap       # passes n_p on the left at phi=0
    else:           a0 = -0.5*math.pi; am = ap - gap      # passes n_p on the right at phi=0
    r1, r2 = 0.62*rp, 1.0*rp
    pts = [polar(eps0, a0), polar(r1, a0)]
    m = max(1, int(abs(am-a0)/0.35)+1)
    pts += [polar(r1 + (r2-r1)*i/m, a0+(am-a0)*i/m) for i in range(1, m+1)]
    r3 = max(2.2*rp, 0.0)
    m2 = max(1, int(abs(ainf-am)/0.35)+1)
    pts += [polar(r2 + (r3-r2)*i/m2, am+(ainf-am)*i/m2) for i in range(1, m2+1)]
    pts.append(polar(R, ainf)); return pts
t0 = time.time(); final = {}
for side in ('L', 'R'):
    wu = we = 0.0
    if part == 'minus':                                                                      # only the end of the path l -> +iL is needed
        final[side] = poly_integral(contour(side, math.pi, acb(-ua)), acb(-ua), b, kap, bits); continue
    for j in range(steps):
        p0, p1 = math.pi*j/steps, math.pi*(j+1)/steps
        u0 = arb(ua)*expj(-arb.pi()*j/steps); u1 = arb(ua)*expj(-arb.pi()*(j+1)/steps)
        if j == steps-1: u1 = acb(-ua)
        A0, E0 = poly_integral(contour(side, p0, u0), u1, b, kap, bits)
        A1, E1 = poly_integral(contour(side, p1, u1), u1, b, kap, bits)
        wu = max(wu, relerr(A0, A1)); we = max(we, relerr(E0, E1))
    final[side] = (A1, E1)
    print('C_%s |u|=%g b=%g K=%g: max step error unit measure %.1e, exact measure %.1e' % (side, ua, bb, K, wu, we), flush=True)
u = acb(-ua); h = lambda x, y: acb(arb(x), arb(y)); R = big(u); s = rp
DR = [h(0, -eps0), h(0, -.62*s), h(.5*s, -.9*s), h(.9*s, -2*s), h(0, -3*s), h(0, -R)]
LP = [h(0, -eps0), h(0, -.62*s), h(.75*s, -.6*s), h(1.1*s, .2*s), h(.3*s, 1.0*s), h(-.6*s, .9*s), h(-1.1*s, 0), h(-.9*s, -1*s), h(-.5*s, -2.2*s), h(0, -3*s), h(0, -R)]
for side, cont in (('L', DR), ('R', LP)) if part == 'plus' else ():
    A, E = poly_integral(cont, u, b, kap, bits)
    print('class test C_%s: unit %.1e exact %.1e' % (side, relerr(final[side][0], A), relerr(final[side][1], E)))
mirror = lambda P: [-z.conjugate() for z in P]; minus = {}
for side, other in (('L', 'R'), ('R', 'L')) if part == 'minus' else ():
    wu = we = 0.0
    for j in range(steps):
        p0, p1 = math.pi*j/steps, math.pi*(j+1)/steps; w0 = arb(ua)*expj(-arb.pi()*j/steps); w1 = arb(ua)*expj(-arb.pi()*(j+1)/steps) if j < steps-1 else acb(-ua); u1 = w1.conjugate()
        A0, E0 = poly_integral(mirror(contour(other, p0, w0)), u1, b, kap, bits); A1, E1 = poly_integral(mirror(contour(other, p1, w1)), u1, b, kap, bits)
        wu = max(wu, relerr(A0, A1)); we = max(we, min(relerr(E0, E1), relerr(E0, -E1)))              # the principal branch jumps once on this path: the root changes sign
    minus[side] = (A1, E1)
    print('path l->-iL C_%s: max step error unit measure %.1e, exact measure %.1e' % (side, wu, we), flush=True)
if part == 'minus':
    q = min(rp, 1/math.sqrt(ua)); LO = [h(0, -eps0), h(0, -.45*q), h(.45*q, -.5*q), h(.9*q, 0), h(.6*q, .8*q), h(0, .9*q), h(-.6*q, .8*q), h(-.9*q, 0), h(-.45*q, -.5*q), h(0, -.45*q), h(0, -eps0)]
    A, E = poly_integral(LO, u, b, kap, bits)
    for side in ('L', 'R'):
        print('difference of the two paths against the closed contour around n=0, C_%s: unit %.1e exact %.1e' % (side, relerr(final[side][0]-minus[side][0], A), relerr(final[side][1]-minus[side][1], E)))
print('time %.1fs' % (time.time()-t0))

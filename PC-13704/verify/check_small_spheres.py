#!/usr/bin/env python3
"""Theorem 1(b) for every sphere radius (ball arithmetic).  DHL's real cycle is the mean of C_L and C_R.  Its two continuations l->iL and l->-iL differ by the closed contour around n=0
  - for |u|>4/3 (R2>2L/sqrt3) with every measure that is single-valued around n=0,
  - for |u|<=4/3 with a measure that changes its sign on a turn around n_p.  For mu=1 and |u|<4/3 the difference is minus the integral around n_p.
Measures: 1 (DHL); Gauss = n^-1 (1-n/n_p)^(-1/2); FV = (1+u n^2) n^-2 (1-n/n_p)^(-3/2), that of arXiv:2112.00919.  The root is 1 at n=0 and is followed along each contour.
The contours are moved in small steps along u=|u|e^{-i phi}, phi: 0->pi; each step compares the old and the new contour at the same u.  The path l->-iL uses the mirror images.
usage: check_small_spheres.py |u| b K [steps]"""
import sys, math, time
from flint import acb, arb, ctx
from lapse import F, expj, relerr
T0 = time.time(); ua, bb, K = map(float, sys.argv[1:4]); steps = int(sys.argv[4]) if len(sys.argv) > 4 else 8; J = acb(0, 1)
b, kap, kf = arb(bb), arb(K)*arb(ua)/8, K*ua/8; Ud = arb(ua)              # exact binary numbers: with balls of positive radius acb.integral loses 30 digits
rp = 2*math.pi/(ua*bb); cut = 130.
eps0 = min(math.sqrt(kf*bb*bb/(2*math.pi*cut)), .2*rp); big = kf*bb*bb/(2*math.pi*(.62*rp)**2)+kf*bb*(3*ua+4)*2.2*rp; bits = int(110+1.45*min(big, 900)); ctx.prec = bits+120
polar = lambda r, a: arb(r)*expj(arb(a))
def integrals(P, u):
    """integrals with the three measures along the polygon P; L=log(1-n/n_p) starts at its principal value (close to 0) and is continuous"""
    npo = 2*arb.pi()*J/(u*b); L = (1-P[0]/npo).log(); tot = [acb(0)]*3; tol = arb(2)**(-bits)
    for p, q in zip(P[:-1], P[1:]):
        d = q-p; w0 = 1-p/npo
        def f(j):
            def g(t, an):
                n = p+t*d; e = (kap*F(n, u, b))
                if j == 0: return e.exp()
                lg = L+((1-n/npo)/w0).log(analytic=bool(an))
                return (e-lg/2).exp()/n if j == 1 else (e-3*lg/2).exp()*(1+u*n*n)/(n*n)
            return g
        for j in range(3): tot[j] += d*acb.integral(f(j), 0, 1, rel_tol=tol, abs_tol=tol, eval_limit=400000)
        L += ((1-q/npo)/w0).log()
    return tot
def contour(side, phi):
    """angle -pi/2 near n=0; pi/2+phi -/+ gap at |n|=|n_p| (n_p has the angle pi/2+phi); valley pi/2-arg(3u+4) at infinity, continuous in phi"""
    w = 3*ua*complex(math.cos(phi), -math.sin(phi))+4; a = -math.pi if phi > math.pi-1e-9 and ua > 4/3 else (0. if phi > math.pi-1e-9 else math.atan2(w.imag, w.real)); ainf = math.pi/2-a
    far = cut/(kf*bb*abs(w)*.6)+4*rp+4; a0, am = (1.5*math.pi, math.pi/2+phi+.8) if side == 'L' else (-.5*math.pi, math.pi/2+phi-.8); r1, r3 = .62*rp, 2.2*rp
    m, m2 = max(1, int(abs(am-a0)/.35)+1), max(1, int(abs(ainf-am)/.35)+1)
    return [polar(eps0, a0), polar(r1, a0)]+[polar(r1+(rp-r1)*i/m, a0+(am-a0)*i/m) for i in range(1, m+1)]+[polar(rp+(r3-rp)*i/m2, am+(ainf-am)*i/m2) for i in range(1, m2+1)]+[polar(r3*(far/r3)**(i/8), ainf) for i in range(1, 9)]
mirror = lambda P: [-z.conjugate() for z in P]; end = {}; worst = 0
for side in 'LR':
    for j in range(steps):
        u1 = Ud*expj(-arb.pi()*(j+1)/steps) if j < steps-1 else acb(-Ud)
        A, B = integrals(contour(side, math.pi*j/steps), u1), integrals(contour(side, math.pi*(j+1)/steps), u1); worst = max([worst]+[relerr(x, y) for x, y in zip(A, B)])
    end[side, 1] = B
um = acb(-Ud)
for side, other in (('L', 'R'), ('R', 'L')): end[side, -1] = integrals(mirror(contour(other, math.pi)), um)
q = .62*rp; C0 = [J*(-arb(eps0))]+[polar(q, -math.pi/2+2*math.pi*j/24) for j in range(25)]+[J*(-arb(eps0))]; NB = integrals(C0, um)                 # counter-clockwise around n=0, n_p outside
Cp = [-J*arb(rp)+polar(.5*rp, 2*math.pi*j/16) for j in range(17)]; Cp[-1] = Cp[0]; PP = integrals(Cp, um)[0]                                         # counter-clockwise around n_p (mu=1)
fl = lambda x: float(abs(x).mid()); out = []
for i, name in enumerate(('1', 'Gauss', 'FV')):
    dL, dR = end['L', 1][i]-end['L', -1][i], end['R', 1][i]-end['R', -1][i]; real = (dL+dR)/2; ref = NB[i] if (i or ua > 4/3) else -PP
    out.append(relerr(real, ref)); s = [fl(x-NB[i])/fl(NB[i]) for x in (dL, dR)]
    print(f"  measure {name}: real cycle, difference of the two paths {complex(float(real.real.mid()), float(real.imag.mid())):.10g}; closed contour around n=0 {complex(float(NB[i].real.mid()), float(NB[i].imag.mid())):.10g}"+(f"; minus the contour around n_p {float(-PP.real.mid()):.10g}" if i == 0 else '')+f"; relative error of the claim {out[-1]:.1e}; C_L and C_R alone against the contour around n=0: {s[0]:.1e}, {s[1]:.1e}")
print(f"SUMMARY small spheres |u|={ua:g} b={bb:g} K={K:g}: largest error of a step {worst:.1e}; real cycle, difference of the two paths: measure 1 against {'the contour around n=0' if ua > 4/3 else 'minus the contour around n_p'} {out[0]:.1e}, Gauss against the contour around n=0 {out[1]:.1e}, FV against the contour around n=0 {out[2]:.1e}  [{time.time()-T0:.0f}s]")

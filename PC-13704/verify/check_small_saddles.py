"""Theorem 3(d): the saddles of Psi_NB for spheres with R2 <= 2L/sqrt3 (|u|<=4/3). zeta=r_+/L, s=R2/L, |u|=s^2.
exact   (sympy) the identities of the proof: no saddle with complex zeta has a real exponent; number and position of the real roots of (2a); F on the imaginary n axis
flow    ascent curves of all five saddles on a grid 0.02<=|u|<=1.33: a saddle has coefficient +-1 in the closed contour around n=0 iff exactly one half of its curve ends at n=0
thimble (mpmath) at finite K: the closed contour against twice the real part of the integral over the descent curve of N_+ alone (measure 1); no asymptotics"""
import sys, time, math
import numpy as np
t0 = time.time(); pi = math.pi; mode = sys.argv[1]
from saddle_tools import *
if mode == 'exact':
    import sympy as sp
    x, y, z, Z = sp.symbols('x y zeta Z', real=True); s, b, B, n, nu, U = sp.symbols('s b B n nu U', positive=True); P = sp.pi; m = x**2+y**2; bad = 0; tot = 0
    def chk(name, e, zero=True):
        global bad, tot; e = sp.simplify(e); ok = e == 0; tot += 1; bad += not ok; print(('PASS ' if ok else 'FAIL ')+name)
    c = x+sp.I*y; Bs = 8*P**2*x*m/(1+3*m); q = lambda t: s*(1-s**2)-t+t**3; w = sp.symbols('w')
    # exponent E=kappa F/K=pi zeta^2+(B/4pi)(1/zeta-3zeta), saddle equation B(1/zeta-3zeta)^2=16pi^2 q(zeta), B=b^2 s^3
    k = sp.symbols('n0'); Fn = lambda k: sp.I*b*((4-3*s**2)*(-s**2)*b*k**4-8*P*sp.I*(1-s**2)*k**3+6*s**2*b*k**2+8*P*sp.I*k-b)/(k**2*(-s**2*b*k-2*P*sp.I)); v = b*(1-3*w**2)*s/(4*P*w); ns = -sp.I*(1-w/s)/v
    chk('E=(|u|/8)F(n) at n=-i(1-xi)/v, v=b(1-3zeta^2)/(4 pi xi), on the saddle equation', sp.rem(sp.numer(sp.together(s**2*Fn(ns)/8-(P*w**2+b**2*s**3/(4*P)*(1/w-3*w)))), sp.expand(b**2*s**3*(1-3*w**2)**2-16*P**2*w**2*q(w)), w))
    chk('dF/dn=0 there', sp.rem(sp.numer(sp.together(sp.diff(Fn(k), k).subs(k, ns))), sp.expand(b**2*s**3*(1-3*w**2)**2-16*P**2*w**2*q(w)), w))
    chk('Im E=0 with y!=0 means B=8 pi^2 x m/(1+3m)', sp.im(sp.expand_complex(P*c**2+B/(4*P)*(1/c-3*c))).subs(B, Bs))
    chk('then Im[B(1/zeta-3zeta)^2-16pi^2 q]=16 pi^2 y^3(1+m)/m, not zero', sp.im(sp.expand_complex(B*(1/c-3*c)**2-16*P**2*q(c))).subs(B, Bs)-16*P**2*y**3*(1+m)/m)
    chk('zeta=i y: the imaginary part is 16 pi^2 y(1+y^2), not zero', sp.im(sp.expand_complex(B*(1/(sp.I*y)-3*sp.I*y)**2-16*P**2*q(sp.I*y)))-16*P**2*y*(1+y**2))
    chk('q=(zeta-s)(zeta^2+s zeta+s^2-1)', sp.expand(q(z)-(z-s)*(z**2+s*z+s**2-1)))
    r3 = sp.sqrt(3); chk('q<=(zeta-1/sqrt3)^2(zeta+2/sqrt3): difference 2/(3 sqrt3)-s+s^3=(s-1/sqrt3)^2(s+2/sqrt3)', sp.expand((z-1/r3)**2*(z+2/r3)-q(z)-(s-1/r3)**2*(s+2/r3)))
    chk('zeta above the zeros of q, Z=sqrt3 zeta>1: (log G)\'/sqrt3 >= 2/Z+3(Z+1)/((Z-1)(Z+2))-4Z/(Z^2-1)=(Z^2+3Z+4)/(Z(Z+1)(Z+2))', 2/Z+3*(Z+1)/((Z-1)*(Z+2))-4*Z/(Z**2-1)-(Z**2+3*Z+4)/(Z*(Z+1)*(Z+2)))
    D = s**3*(1-3*z**2)**2-4*z**2*q(z); chk('D=s^3(1-3zeta^2)^2-4zeta^2 q: dD/ds=(3s^2-1)(1-2zeta^2+9zeta^4)+(1-3zeta^2)^2', sp.expand(sp.diff(D, s)-(3*s**2-1)*(1-2*z**2+9*z**4)-(1-3*z**2)**2))
    chk('D at s=1/sqrt3: (1-Z)^3(4Z^2+9Z+3)/(9 sqrt3)', sp.expand(D.subs(s, 1/r3).subs(z, Z/r3)-(1-Z)**3*(4*Z**2+9*Z+3)/(9*r3)))
    t, S = sp.symbols('t S'); Dt = sp.expand((D/s**3).subs(z, t*s)); Dt = sp.expand(Dt.subs(s, sp.sqrt(S))); chk('zeta=t s, S=s^2: d(D/s^3)/dS at S=1/3 is -2t^2(1-t)^2(1+2t), and it is linear and increasing in S', sp.expand(sp.diff(Dt, S).subs(S, sp.Rational(1, 3))+2*t**2*(1-t)**2*(1+2*t)))
    chk('second derivative in S: 18 t^4', sp.expand(sp.diff(Dt, S, 2)-18*t**4)); chk('q(-1/sqrt3)=2/(3 sqrt3)+s-s^3=(2/sqrt3-s)(s+1/sqrt3)^2 >0 for s<2/sqrt3', sp.expand(q(-1/r3)-(2/r3-s)*(s+1/r3)**2))
    chk('zeta=-y, y>1/sqrt3: 2/y-12y/(3y^2-1)=-(6y^2+2)/(y(3y^2-1))<0', 2/y-12*y/(3*y**2-1)+(6*y**2+2)/(y*(3*y**2-1)))
    C = sp.symbols('C', positive=True); e = C+sp.I*sp.sqrt(1-C**2); eq = sp.expand(B*((C-sp.I*sp.sqrt(1-C**2))-3*e)**2-16*P**2*(s-s**3-e+sp.expand(e**3))); re_, im_ = sp.expand((eq+eq.subs(sp.I, -sp.I))/2), sp.expand((eq-eq.subs(sp.I, -sp.I))/(2*sp.I))
    B1 = 2*P**2*(2*C**2-1)/C; chk('zeta=e^{i phi}, C=cos phi: the imaginary part vanishes for B=2 pi^2(2C^2-1)/C', im_.subs(B, B1)); chk('and then the real part is (8 pi^2/C)[2C^4-5C^2+4-2C(s-s^3)]', re_.subs(B, B1)-8*P**2/C*(2*C**4-5*C**2+4-2*C*(s-s**3)))
    chk('2C^4-5C^2+4=1+(1-C^2)(3-2C^2)', sp.expand(2*C**4-5*C**2+3-(1-C**2)*(3-2*C**2)))
    np_ = -2*P/(s**2*b); res = sp.limit(sp.together(Fn(sp.I*nu))*(nu-np_), nu, np_); chk('n=i nu: F has the residue -(b/(|u| nu_p^2))(1+|u| nu_p^2)^2 <0 at nu_p, so F->-oo above and +oo below n_p', res+b/(s**2*np_**2)*(1+s**2*np_**2)**2)
    chk('F ~ -b(4-3|u|) nu at infinity', sp.limit(Fn(sp.I*nu)/nu, nu, sp.oo)+b*(4-3*s**2)); chk('F ~ -b^2/(2 pi nu^2) at 0', sp.limit(Fn(sp.I*nu)*nu**2, nu, 0)+b**2/(2*P))
    print(f'SUMMARY small saddles exact: {tot-bad} of {tot} identities  [{time.time()-t0:.0f}s]'); sys.exit(bad > 0)
if mode == 'flow':                                          # all curves at once
    P = [(U, b) for U in (.02, .05, .1, .2, .3, .32, .345, .4, .45, .5, .6, .7, .8, .9, .97, 1., 1.1, 1.2, 1.3, 1.33) for b in [2*pi, 7, 9, 13, 20, 40]+([.5, 1, 2, 3, 2*pi/3**.5, 4.5] if U >= 1 else [1.02*b1(U), .5*(b1(U)+2*pi)])]
    N0, D0, UU, BB, shape, low, big, rad = [], [], [], [], [], 9., 9., 0.
    for U, b in P:
        c, q = sort(U, b); shape.append(len(c) == 2 and min(z.real for z in c) > 0 and len(q) == 3 and q[1] < 0 < math.sqrt(U) < q[2])
        for z in c+q: n0 = lapse(z, U, b); e = start(n0, U, b, 1); N0 += [n0, n0]; D0 += [e, -e]; UU += [U, U]; BB += [b, b]
        low = min([low]+[abs(F(lapse(z, U, b), U, b).imag)*U/8 for z in c]); big = min([big]+[F(lapse(z, U, b), U, b).real*U/8 for z in c]); rad = max([rad]+[abs(z) for z in c])
    end = ends(N0, D0, UU, BB)
    good = 0; last = None
    for k, (U, b) in enumerate(P):
        ends = [end[10*k+2*m]+end[10*k+2*m+1] for m in range(5)]; ok = shape[k] and '?' not in ''.join(ends) and [int((x[0] == '0') != (x[1] == '0')) for x in ends] == [1, 1, 0, 0, 0]; good += ok
        if U != last: print(f'\n|u|={U:g}, b_1={b1(U):.3f}: ', end=''); last = U
        print(('' if ok else 'FAIL ')+f'{b:.4g}:'+'/'.join(ends), end='  ')
    lo, hi = 1/3+1e-9, 1.                                    # |u| at which b_1=b_c
    for _ in range(40): mid = (lo+hi)/2; lo, hi = (mid, hi) if b1(mid) > 2*pi/3**.5 else (lo, mid)
    print(f'\nb_1=b_c at |u|={lo:.4f}, R2={math.sqrt(lo):.4f} L; largest b_1 for |u|<1/3: {max(b1(x) for x in np.linspace(.001, .333, 60)):.4f}')
    print(f'SUMMARY small saddles flow: N_+ and its conjugate have coefficient 1 and the three real saddles 0 at {good} of {len(P)} points; smallest |Im kappa F|/K at N_+: {low:.1e}, smallest Re kappa F/K: {big:.4f}, largest |zeta_+|: {rad:.3f}  [{time.time()-t0:.0f}s]')
if mode == 'thimble':
    import mpmath as mp
    mp.mp.dps = 40; X, W = np.polynomial.legendre.leggauss(20); X2 = []
    for x0 in X:                                            # nodes and weights with 40 digits
        x = mp.mpf(float(x0))
        for _ in range(4):
            p0, p1 = mp.mpf(1), x
            for j in range(2, 21): p0, p1 = p1, ((2*j-1)*x*p1-(j-1)*p0)/j
            d = 20*(x*p1-p0)/(x*x-1); x -= p1/d
        X2.append((x, 2/((1-x*x)*d*d)))
    worst = 0; tot = 0; heavy = 0
    for U, b, K in ((.05, 7, 60), (.1, 9, 40), (.2, 2*pi, 30), (.3, 7, 30), (.36, 7, 30), (.4, 6, 25), (.5, 4.5, 20), (.5, 9, 20), (.7, 5, 16), (.8, 3.7, 12), (.9, 12, 10), (1.05, 3.7, 10), (1.05, 2, 10), (1.2, 6, 8), (1.3, 3.7, 8), (1.3, 10, 6)):
        u, bb, kap = -mp.mpf(U), mp.mpf(b), mp.mpf(K)*mp.mpf(U)/8; I = mp.mpc(0, 1); f = lambda n: mp.exp(kap*I*bb*((3*u+4)*u*bb*n**4-8*mp.pi*I*(u+1)*n**3-6*u*bb*n**2+8*mp.pi*I*n-bb)/(n**2*(u*bb*n-2*mp.pi*I)))
        def line(p, q): p, q = mp.mpc(p), mp.mpc(q); return (q-p)/2*sum(w*f((p+q)/2+(q-p)/2*x) for x, w in X2)
        c, q = sort(U, b); z = [z for z in c if z.imag > 0][0]; n0 = lapse(z, U, b); e = start(n0, U, b, -1); stop = 60/float(kap)
        A = curve(n0, e, U, b, -1, stop); C = curve(n0, -e, U, b, -1, stop); path = A[::-1][::3]+[n0]+C[::3]+[C[-1]]; path = [A[-1]]+path if path[0] != A[-1] else path
        J = sum(line(p, q) for p, q in zip(path[:-1], path[1:]) if p != q); r = min((2*pi/(U*b)*t for t in np.geomspace(.02, .95, 60)), key=lambda r: max(F(r*np.exp(1j*np.linspace(0, 2*pi, 200)), U, b).real)); ring = [r*np.exp(1j*pi*j/60) for j in range(121)]; R = sum(line(p, q) for p, q in zip(ring[:-1], ring[1:]))
        E = [float(F(lapse(complex(t), U, b), U, b).real)*U/8 for t in [z]+q]; up = max(E[1:])-E[0]; heavy += up > 0; dev = float(abs(abs(2*mp.re(J)/R)-1)); worst = max(worst, dev); tot += 1
        print(f'|u|={U:g} b={b:.4g} K={K}: closed contour {mp.nstr(mp.re(R), 12)}, twice the real part of the integral over the descent curve of N_+ {mp.nstr(2*mp.re(J), 12)}, relative difference {dev:.1e}; exponents/K: N_+ {E[0]:.3f}, negative roots {E[1]:.3f} {E[2]:.3f}, fifth {E[3]:.3f}', flush=True)
    print(f'SUMMARY small saddles thimble: closed contour = N_+ and its conjugate, each once, at {tot} points to {worst:.1e} or better; at {heavy} of them another saddle has a larger real part  [{time.time()-t0:.0f}s]')

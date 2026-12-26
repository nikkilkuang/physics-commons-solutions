"""Theorem 3(e), (f), (g): the saddles of Psi_NB for all R1 and R2, bound on their weight, and the saddles of one continuation of DHL's cycle.  zeta=r_+/L, s=R2/L, |u|=s^2, b=R1/R2, a=b^2 s^3/(16 pi^2), c=s-s^3, E=Re kappa F/K.
exact   (sympy) identities of the proof: difference of the exponents of two saddles, reality conditions, bounds on the angles, position of the static black holes on the n axis, derivative of the exponent with respect to b
bounds  random points with 4/3<|u|<=1000, 0.01<=b<=100: |zeta_+|^2<1/3<|zeta_-|^2, |zeta_+ zeta_-|<1/3, Im(zeta_+ zeta_-)<0, and -2 pi < arg(difference of the exponents) < 0; Re kappa F<=pi K/3 for the black hole in Psi_NB at random points of all sizes
flow    ascent curves of N_+, N_- and the fifth saddle for |u|>4/3 and b from 0.03 b_c to 10 b_c, with the ends that (f) states; the length b_* where Im kappa F(N_+)=Im kappa F(N_-): one for each |u|, compared with (3)
short   R2<L, b<b_1: five real saddles; the curves Im F=0 that leave the axis: from the smaller static black hole M to the saddle on the positive n=i nu axis, from its neighbours to n=0 and to the last saddle
finite  (mpmath) closed contour at finite K without asymptotics: |u|>4/3, b<b_c against twice the real part of the integral over the descent curve of N_+; b<b_1 against the saddle M at K, 2K, 4K, and with the phase of kappa turned against the saddles M and X
onepath (mpmath) the two halves C_L, C_R of DHL's cycle after l->iL, |u|>4/3, on explicit paths at finite K: which combination with coefficients 0, 1, -1 of the integrals over the five descent curves they are
smallpath (mpmath) the same for |u|<4/3, b>b_1, with the phase of kappa turned by less than the angle to the next Stokes line
shortpath (mpmath) the same for R2<L, b<b_1, where all five saddles are real, with the phase of kappa turned by +-0.3"""
import sys, time, math
import numpy as np
from saddle_tools import *
t0 = time.time(); mode = sys.argv[1]; bc = 2*pi/math.sqrt(3)
if mode == 'exact':
    import sympy as sp
    bad = tot = 0
    def chk(name, e):
        global bad, tot; ok = sp.simplify(sp.expand(sp.together(e))) == 0; tot += 1; bad += not ok; print(('PASS ' if ok else 'FAIL ')+name)
    z1, z2, a, c, t = sp.symbols('z1 z2 a c t'); P, S = z1*z2, z1+z2; sad = lambda z: a*(1/z-3*z)**2-(z**3-z+c); e = lambda z: z**2+4*a*(1/z-3*z)
    sol = sp.solve([sad(z1), sad(z2)], [a, c], dict=True)[0]
    chk('two saddles: a=(1+P-S^2)P^2/(S(1-9P^2)), P=zeta1 zeta2, S=zeta1+zeta2', sol[a]-(1+P-S**2)*P**2/(S*(1-9*P**2)))
    chk('two saddles: E1-E2=pi(zeta1-zeta2)^3(1+P)/(S(1-3P))', (e(z1)-e(z2)).subs(a, sol[a])-(z1-z2)**3*(1+P)/(S*(1-3*P)))
    x, y = sp.symbols('x y', positive=True); m = x**2+y**2; I = sp.I
    chk('conjugate pair: Im E=-2 pi y^3(1+m)/(x(1-3m))', (2*I*y)**3*(1+m)/(2*x*(1-3*m))/(2*I)+2*y**3*(1+m)/(x*(1-3*m)))
    chk('(2a) is zeta^5-9a zeta^4-zeta^3+(6a+c)zeta^2-a=0 (sum of the roots 9a, sum of the products of four 0, product a)', sp.expand(-t**2*sad(t))-(t**5-9*a*t**4-t**3+(6*a+c)*t**2-a))
    x1, y1, x2, y2, r = sp.symbols('x1 y1 x2 y2 rho', positive=True); m1, m2 = sp.symbols('m1 m2', positive=True)
    q5 = sp.Poly(sp.expand((t**2-2*x1*t+m1)*(t**2+2*x2*t+m2)*(t-r)), t).all_coeffs(); chk('sum of the roots', -q5[1]-(2*x1-2*x2+r)); chk('sum of the products of four: m1 m2+2 rho(x1 m2-x2 m1)', q5[4]-(m1*m2+2*r*(x1*m2-x2*m1))); chk('product', -q5[5]-m1*m2*r)
    p, sr, si = sp.symbols('p sr si', real=True); sg = sr+I*si; chk('P real: Im[(1+P)/S-S]=-Im S(1+(1+P)/|S|^2)', sp.im(sp.expand_complex((1+p)/sg-sg))+si*(1+(1+p)/(sr**2+si**2)))
    j, g = sp.symbols('j g', positive=True); T1, T2 = j/(1-g), 3*j/(1+3*g); chk('tan(p1+p2)=4j/(1+2g-3|P|^2), P=-g-ij', (T1+T2)/(1-T1*T2)-4*j/(1+2*g-3*(g**2+j**2)))
    z, w = x1+I*y1, -x2+I*y2; chk('Re[(z1+z2)conj(z1-z2)]=|z1|^2-|z2|^2, Im=2(x1 y2+x2 y1)', sp.expand((z+w)*sp.conjugate(z-w))-(x1**2+y1**2-x2**2-y2**2+2*I*(x1*y2+x2*y1)))
    chk('z1 z2=-(x1 x2+y1 y2)-i(x2 y1-x1 y2)', sp.expand(z*w+(x1*x2+y1*y2)+I*(x2*y1-x1*y2)))
    s, ze, b = sp.symbols('s zeta b', positive=True); r3 = sp.sqrt(3); q = lambda v: s-s**3-v+v**3
    chk('no negative root for s>2/sqrt3: q(-y)=-(y-1/sqrt3)^2(y+2/sqrt3)-(s-2/sqrt3)(s+1/sqrt3)^2', q(-y)+(y-1/r3)**2*(y+2/r3)+(s-2/r3)*(s+1/r3)**2)
    chk('a->0: the other roots solve zeta^3-zeta+c=(zeta-s)(zeta^2+s zeta+s^2-1)', q(t)-(t-s)*(t**2+s*t+s**2-1)); chk('   and for zeta_-=(-s+i sqrt(3s^2-4))/2: |zeta_-|^2=s^2-1', sp.expand(((-s)**2+(3*s**2-4))/4-(s**2-1)))
    nu = -4*sp.pi*(ze/s)*(1-ze/s)/(b*(1-3*ze**2)); nup = -2*sp.pi/(s**2*b); chk('static black hole: nu/nu_p=2 zeta(s-zeta)/(1-3zeta^2)', nu/nup-2*ze*(s-ze)/(1-3*ze**2)); chk('   1-3zeta^2-2zeta(s-zeta)=1-zeta^2-2s zeta', 1-3*ze**2-2*ze*(s-ze)-(1-ze**2-2*s*ze))
    chk('   at a zero of zeta^2+s zeta+s^2-1: 1-zeta^2-2s zeta=s(s-zeta)', sp.expand(1-ze**2-2*s*ze-s*(s-ze)+(ze**2+s*ze+s**2-1)))
    G = 16*sp.pi**2*ze**2*q(ze)/(s**3*(1-3*ze**2)**2); chk('b->0: nu^2=1/(1-s^2) for zeta->0', sp.limit(sp.simplify(nu**2*b**2/G), ze, 0)-1/(1-s**2)); chk('b->0: nu/b=-1/(4 pi) for zeta->s', sp.simplify(sp.limit(sp.simplify(nu*b/G), ze, s)+1/(4*sp.pi)))
    ww = 1/t-3*t; chk('fixed |u|: dE/dlog b=4 pi a(1/zeta-3zeta) at every saddle, i.e. dE/da=2 pi(1/zeta-3zeta)', sp.diff(e(t), a)-sp.diff(e(t), t)*sp.diff(sad(t), a)/sp.diff(sad(t), t)-2*ww)
    mm, Z = sp.symbols('m Z'); chk('weight, non-real r_+: 1/3-3m(1-m)/(1+3m)=(1-3m)^2/(3(1+3m))', sp.Rational(1, 3)-3*mm*(1-mm)/(1+3*mm)-(1-3*mm)**2/(3*(1+3*mm)))
    chk('weight of M, Z=sqrt3 zeta: 1/3-Z^2/3-(4/9)Z(1-Z)(2+Z)/(1+Z)=(1-Z)^2(3+Z)/(9(1+Z))', sp.Rational(1, 3)-Z**2/3-sp.Rational(4, 9)*Z*(1-Z)*(2+Z)/(1+Z)-(1-Z)**2*(3+Z)/(9*(1+Z)))
    chk('short circles, a/c at c=q+zeta-zeta^3<=2/(3 sqrt3): (1-(3 sqrt3/2)(zeta-zeta^3))/(1/zeta-3 zeta)^2=Z^2(2+Z)/(6(1+Z)^2)', (1-3*sp.sqrt(3)/2*(Z/sp.sqrt(3)-Z**3/(3*sp.sqrt(3))))/(sp.sqrt(3)/Z-sp.sqrt(3)*Z)**2-Z**2*(2+Z)/(6*(1+Z)**2))
    chk('and 1/8-Z^2(2+Z)/(6(1+Z)^2)=(1-Z)(3+9Z+4Z^2)/(24(1+Z)^2)', sp.Rational(1, 8)-Z**2*(2+Z)/(6*(1+Z)**2)-(1-Z)*(3+9*Z+4*Z**2)/(24*(1+Z)**2))
    print(f'SUMMARY all sizes exact: {tot-bad} of {tot} identities  [{time.time()-t0:.0f}s]'); sys.exit(bad > 0)
if mode == 'bounds':
    rng = np.random.default_rng(11); N = 60000; good = 0; mn = [9.]*6
    for U, b in zip(4/3*(1+10**rng.uniform(-3, 2.87, N)), 10**rng.uniform(-2, 2, N)):
        s = math.sqrt(U); a = b*b*s**3/(16*pi**2); c = s-s**3; r = np.roots([1, -9*a, -1, c+6*a, 0, -a]); u = r[r.imag > 0]
        if len(u) != 2: continue
        z1, z2 = complex(u[np.argmax(u.real)]), complex(u[np.argmin(u.real)])
        for _ in range(3): z1, z2 = [z-((((z-9*a)*z-1)*z+(c+6*a))*z*z-a)/((((5*z-36*a)*z-3)*z+2*(c+6*a))*z) for z in (z1, z2)]
        arg = lambda v: math.atan2(v.imag, v.real); P = z1*z2; A = 3*arg(z1-z2)+arg(1+P)-arg(z1+z2)-arg(1-3*P); d = [1/3-abs(z1)**2, abs(z2)**2-1/3, 1/3-abs(P), -P.imag/abs(P), -A, A+2*pi]; good += z1.real > 0 > z2.real and min(d) > 0; mn = [min(p) for p in zip(mn, d)]
    print(f'SUMMARY all sizes bounds: all six inequalities hold at {good} of {N} points; smallest 1/3-|zeta_+|^2 {mn[0]:.1e}, |zeta_-|^2-1/3 {mn[1]:.1e}, 1/3-|P| {mn[2]:.1e}, -sin arg P {mn[3]:.1e}, -arg {mn[4]:.3f}, arg+2pi {mn[5]:.1e}  [{time.time()-t0:.0f}s]')
    n = [0, 0, 0]; mx = [-9., -9.]; low = top = 9.; rest = -9.; bad = 0; e = lambda z, a: z*z+4*a*(1/z-3*z)
    for U, b in zip(10**rng.uniform(-3, 3, 40000), 10**rng.uniform(-2, 2, 40000)):
        s = math.sqrt(U); a = b*b*s**3/(16*pi**2); z = roots(U, b); c = [v for v in z if v.imag > 1e-9*abs(v)]; q = [v.real for v in z if abs(v.imag) <= 1e-9*abs(v)]; bb = b1(U)
        if b < bb*(1-1e-6) and len(q) == 5: x = e(min(v for v in q if v > 0), a)-1/3; n[1] += 1; mx[1] = max(mx[1], x); y, r_ = e(min(q), a), max(e(v, a) for v in q if v > min(q)); top = min(top, y-1); rest = max(rest, r_-1); bad += (x > 0)+(y < 1)+(r_ > 1)
        elif b > bb*(1+1e-6) and c:
            x = e(max(c, key=lambda v: v.real), a).real-1/3; n[0] += 1; mx[0] = max(mx[0], x); bad += x > 0
            if U < 4/3: y = min(q); n[2] += 1; low = min(low, e(y, a)-1/3); bad += y > -1/math.sqrt(3) or e(y, a) < 1/3
    print(f'SUMMARY weights: Re kappa F/(pi K)-1/3 is negative for the black hole in Psi_NB at {n[0]} points with N_+ (largest {mx[0]:.1e}) and {n[1]} points with M (largest {mx[1]:.1e}), positive for the saddle Y with r_+<-L/sqrt3 at {n[2]} points with |u|<4/3 (smallest {low:.1e}); for b<b_1 kappa F/(pi K)-1 is at least {top:.1e} at Y and at most {rest:.1e} at the other four; exceptions: {bad}')
if mode == 'flow':
    P = [(U, f*bc) for U in (1.335, 1.36, 1.4, 1.55, 1.7, 2, 2.5, 3, 5, 10, 30, 100) for f in (.03, .1, .3, .5, .65, .75, .8, .85, .9, .95, .99, 1.02, 1.5, 3, 10)]; N0, D0, UU, BB, W = [], [], [], [], []
    for U, b in P:
        c, q = sort(U, b); u = [z for z in c if z.imag > 0]; zs = [max(u, key=lambda z: z.real), min(u, key=lambda z: z.real)]+q; assert len(u) == 2 and len(q) == 1; W.append([F(lapse(z, U, b), U, b)*U/8 for z in zs])
        for z in zs: n0 = lapse(z, U, b); e = start(n0, U, b, 1); N0 += [n0, n0]; D0 += [e, -e]; UU += [U, U]; BB += [b, b]
    end = ends(N0, D0, UU, BB); good = sw = fok = 0; low = 9.; last = None
    for k, (U, b) in enumerate(P):
        E = [end[6*k+2*m]+end[6*k+2*m+1] for m in range(3)]; below = abs(W[k][0].imag) < abs(W[k][1].imag); ok = '?' not in ''.join(E) and [int((x[0] == '0') != (x[1] == '0')) for x in E] == [1, 0, 0]; good += ok; low = min(low, W[k][0].real); sw += below; fok += [''.join(sorted(x)) for x in E] == ['0i' if below else '0p', 'ip', '00']
        if U != last: print(f'\n|u|={U:g} (b/b_c: ends of N_+/N_-/fifth): ', end=''); last = U
        print(('' if ok else 'FAIL ')+f'{b/bc:.3g}:'+'/'.join(E), end='  ')
    print(f'\nSUMMARY all sizes flow: N_+ has coefficient 1, N_- and the fifth saddle 0 at {good} of {len(P)} points ({sw} of them below the line where Im kappa F of N_+ and N_- agree); smallest Re kappa F/K at N_+: {low:.1e}  [{time.time()-t0:.0f}s]')
    print(f'SUMMARY one path flow: ascent curve of N_+ joins 0 with infinity below the line and 0 with n_p above it, that of N_- joins n_p with infinity, that of the fifth saddle returns to 0, at {fok} of {len(P)} points')
    def gap(U, b): s = math.sqrt(U); a = b*b*s**3/(16*pi**2); r = np.roots([1, -9*a, -1, s-s**3+6*a, 0, -a]); u = r[r.imag > 0]; e = lambda z: z*z+4*a*(1/z-3*z); return (e(u[np.argmax(u.real)])-e(u[np.argmin(u.real)])).imag
    def border(U):
        lo, hi = 1e-3*bc, bc
        for _ in range(50): m = (lo+hi)/2; lo, hi = (m, hi) if gap(U, m) > 0 else (lo, m)
        return lo/bc
    Us = 4/3*(1+np.geomspace(2e-3, 75, 60)); grid = np.linspace(.004, 3, 750)*bc; one = 0
    for U in Us: g = np.sign([gap(U, b) for b in grid]); one += g[0] > 0 > g[-1] and np.sum(g[1:] != g[:-1]) == 1
    T = [(U, border(U)) for U in (1.336, 1.4, 1.7, 2, 3, 5, 10, 100)]; print('b_*/b_c at |u|: '+', '.join(f'{U:g}: {x:.4f} (formula (3) {math.sqrt(1-1/U)*(1+2/9*U**-1.5):.4f})' for U, x in T))
    big = max(abs(gap(U, 1e4)/(-4*math.sqrt(1e8*U**1.5/(16*pi**2))*(math.sqrt(U**1.5-U**.5+2/3/math.sqrt(3))-math.sqrt(U**1.5-U**.5-2/3/math.sqrt(3))))-1) for U in (1.5, 2, 3, 5)); print(f'b=10^4: Im(difference)/its limit for long circles - 1, at most {big:.1e}')
    print(f'SUMMARY one path border: Im kappa F(N_+)-Im kappa F(N_-) changes its sign exactly once, from + to -, at {one} of {len(Us)} values of |u| between {Us[0]:.4g} and {Us[-1]:.4g} (b from 0.004 b_c to 3 b_c)  [{time.time()-t0:.0f}s]')
def axis(U, b):                                             # the five real saddles for b<b_1, ordered along n=i nu
    z = np.sort(roots(U, b).real); nu = np.array([lapse(complex(x), U, b).imag for x in z]); o = np.argsort(nu); return z[o], nu[o], np.array([F(1j*v, U, b).real*U/8 for v in nu[o]])
def arc(nu0, U, b, sign, targets):                          # the curve Im F=0 from the saddle i nu0 into Re n>0, downward (-1) or upward (+1); returns the saddle it reaches, or '0'
    pole = -2j*pi/(U*b); n = 1j*nu0+1e-3*min(abs(nu0), abs(nu0-pole.imag)); g = lambda v: sign*np.conj(dF(v, U, b))/abs(dF(v, U, b)); pts = [1j*nu0, n]
    for _ in range(20000):
        h = .02*min([abs(n), abs(n-pole)]+[20*abs(n-1j*t) for t in targets]); n = n+h*g(n+h*g(n)/2); n = n-1j*F(n, U, b).imag/dF(n, U, b); pts.append(n)
        for j, t in enumerate(targets):
            if abs(n-1j*t) < 3e-3*min(abs(t), abs(t-pole.imag)): return j, pts+[1j*t]
        if abs(n) < 1e-2*min(abs(pole), 1, abs(nu0)): return '0', pts
        if abs(n-pole) < 1e-3*abs(pole) or abs(n) > 1e3*max(1, abs(pole)): return '-', pts
    return '?', pts
if mode == 'short':
    good = tot = 0; w = [9., 9.]
    for U in (.02, .1, .2, .3, .32, .345, .4, .45, .5, .6, .7, .8, .9, .97):
        for f in (.05, .1, .2, .35, .5, .65, .8, .9, .97, .995):
            b = f*b1(U); z, nu, E = axis(U, b); tot += 1; small = min(z[z > 0]); ok = nu[0] < -2*pi/(U*b) < nu[1] < nu[2] < nu[3] < 0 < nu[4] and abs(z[2]-small) < 1e-9 and E[2] < min(E[1], E[3]) and E[2] > max(E[4], 0) and E[0] > E[1]
            ok = ok and arc(nu[2], U, b, -1, [nu[4], nu[0]])[0] == 0 and arc(nu[3], U, b, 1, [nu[2], nu[0]])[0] == '0' and arc(nu[1], U, b, 1, [nu[0], nu[2]])[0] == 0; good += ok; w = [min(w[0], E[2]-E[4]), min(w[1], min(E[1], E[3])-E[2])]
            if not ok: print('FAIL', U, f)
    print(f'SUMMARY all sizes short: M is the smaller static black hole and lies between two heavier saddles; its curve ends at the saddle with nu>0, those of its neighbours at n=0 and at the last saddle, at {good} of {tot} points; smallest E(M)-E(end) {w[0]:.1e}, smallest E(neighbour)-E(M) {w[1]:.1e}  [{time.time()-t0:.0f}s]')
if mode in ('finite', 'onepath', 'smallpath', 'shortpath'):
    import mpmath as mp
    mp.mp.dps = 50; X, _ = np.polynomial.legendre.leggauss(24); X2 = []
    for x0 in X:
        x = mp.mpf(float(x0))
        for _ in range(4):
            p0, p1 = mp.mpf(1), x
            for j in range(2, 25): p0, p1 = p1, ((2*j-1)*x*p1-(j-1)*p0)/j
            d = 24*(x*p1-p0)/(x*x-1); x -= p1/d
        X2.append((x, 2/((1-x*x)*d*d)))
    I = mp.mpc(0, 1)
    def setup(U, b, K): u, bb, kap = -mp.mpf(U), mp.mpf(b), mp.mpf(K)*mp.mpf(U)/8; ex = lambda n: kap*I*bb*((3*u+4)*u*bb*n**4-8*mp.pi*I*(u+1)*n**3-6*u*bb*n**2+8*mp.pi*I*n-bb)/(n**2*(u*bb*n-2*mp.pi*I)); return ex, lambda n: mp.exp(ex(n))/n
    def line(f, p, q): p, q = mp.mpc(p), mp.mpc(q); return (q-p)/2*sum(w*f((p+q)/2+(q-p)/2*x) for x, w in X2)
    def ring(f, U, b): r = min((2*pi/(U*b)*v for v in np.geomspace(.002, .97, 200)), key=lambda r: max(F(r*np.exp(1j*np.linspace(0, 2*pi, 400)), U, b).real)); R = [r*np.exp(1j*pi*j/60) for j in range(121)]; return sum(line(f, p, q) for p, q in zip(R[:-1], R[1:]))
    def turned(n0, U, b, rot, kap, g):                          # integral of g over the curve of steepest descent of Re(rot F) from the saddle n0
        pole = -2j*pi/(U*b); h = 1e-5*abs(n0); th = (pi-np.angle((dF(n0+h, U, b)-dF(n0-h, U, b))/(2*h)*rot))/2; w = []; sl = lambda m: -np.conj(rot*dF(m, U, b))/abs(dF(m, U, b))
        for d in (1, -1):
            n = n0+d*1e-3*min(abs(n0), abs(n0-pole))*np.exp(1j*th); p = [n0, n]
            while (rot*(F(n, U, b)-F(n0, U, b))).real > -75/kap: s_ = .01*min(abs(n), abs(n-pole)); k1 = sl(n); k2 = sl(n+s_*k1/2); k3 = sl(n+s_*k2/2); n = n+s_*(k1+2*k2+2*k3+sl(n+s_*k3))/6; p.append(n)
            w.append(p[:1]+p[1:-1:4]+p[-1:])
        path = w[1][::-1]+w[0][1:]; return sum(line(g, p, q) for p, q in zip(path[:-1], path[1:]) if p != q)
    if mode == 'smallpath':
        import itertools
        good = tot = 0; worst, nxt = 0., 9.
        for U, b, sg in ((1.2, 2, 1), (1.2, 2, -1), (1, 3, 1), (.6, 5, -1), (.5, 4, 1), (.36, 7, 1), (.3, 8, -1), (.25, 6.5, 1), (.25, 6.5, -1), (.15, 7, 1)):
            pole = -2j*pi/(U*b); c, q = sort(U, b); S = [lapse(z, U, b) for z in c]; zH = c[0] if S[0].real > 0 else c[1]; ax = sorted(lapse(complex(z), U, b).imag for z in q); S = [max(S, key=lambda n: n.real), min(S, key=lambda n: n.real), 1j*ax[1], 1j*ax[2], 1j*ax[0]]      # in Re n>0, mirror image, fifth, X, Y
            E = [F(n, U, b)*U/8 for n in S]; K = float(f'{5/max(max(abs(v.real), abs(v.imag)/3) for v in E):.2g}'); kap = K*U/8; B = kap*b*(4-3*U); R1 = abs(ax[0]); ph = sg*.35*min([.4]+[abs(math.atan2((E[0]-v).imag, abs((E[0]-v).real))) for v in E[2:]])
            ex, _ = setup(U, b, K); rot = np.exp(1j*ph); g = lambda m: mp.exp(mp.expj(ph)*ex(m))/m; J = [turned(n, U, b, rot, kap, g) for n in S]; r0 = .3*abs(pole); eps = b*math.sqrt(kap/(2*pi*100)); poly = lambda P: sum(line(g, p, q) for p, q in zip(P[:-1], P[1:]) if p != q)
            stem = [-1j*x for x in np.geomspace(eps, r0, 3+int(12*math.log(r0/eps)))]; arc_ = lambda r, a0, a1: [r*np.exp(1j*x) for x in np.linspace(a0, a1, 2+int(abs(a1-a0)/.05))]
            def ray(r, th):
                R = [r]
                while B*R[-1]*.5 < 100: R.append(R[-1]+min(.12*R[-1], 5/B))
                return [x*np.exp(1j*th) for x in R]
            ZR = poly(stem+arc_(r0, -pi/2, pi/3)[1:]+ray(r0, pi/3)[1:]); ZL = poly(stem+arc_(r0, -pi/2, -pi/4)[1:]+[x*np.exp(-.25j*pi) for x in np.geomspace(r0, R1, 2+int(12*abs(math.log(R1/r0))))][1:]+arc_(R1, -pi/4, -4*pi/3)[1:]+ray(R1, -4*pi/3)[1:]); got = []
            for Zt in (ZR, ZL): d = sorted(((float(abs(sum(x*j for x, j in zip(s, J))/Zt-1)), s) for s in itertools.product((-2, -1, 0, 1, 2), repeat=5)), key=lambda v: v[0]); worst = max(worst, d[0][0]); nxt = min(nxt, d[1][0]); got.append(tuple(abs(x) for x in d[0][1]))
            big = U > 1/3; ok = (zH.imag > 0) == big and (got[0] == (1, 0, 1, 1, 0) and got[1] in ((1, 0, 1, 0, 1), (1, 0, 1, 2, 1)) if big else got == [(1, 0, 0, 0, 0), (0, 1, 1, 0, 1)]); good += ok; tot += 1
            print(('' if ok else 'FAIL ')+f'|u|={U:g} b={b:g} K={K:g} arg kappa={ph:+.4f}: in Re n>0 lies {"N_+" if zH.imag > 0 else "Nbar_+"}; moduli of the coefficients of (this saddle, its mirror image, fifth, X, Y) in C_R {got[0]}, in C_L {got[1]}', flush=True)
        print(f'SUMMARY small spheres, one path: as in Theorem 3(g) at {good} of {tot} points; relative difference at most {worst:.1e}, for the next best of the 3125 combinations at least {nxt:.1e}  [{time.time()-t0:.0f}s]'); sys.exit(good != tot)
    if mode == 'shortpath':
        import itertools
        good = tot = 0; worst, nxt = 0., 9.
        for U, b, sg in ((.6, 1, 1), (.6, 1, -1), (.4, 3, 1), (.9, .1, -1), (.2, 4, 1), (.2, 4, -1), (.1, 3, 1), (.28, 5, -1)):
            pole = -2j*pi/(U*b); o = sorted(((lapse(z, U, b)/1j).real, z.real) for z in roots(U, b))[::-1]; v = [x[0] for x in o]; z = [x[1] for x in o]; S = [1j*x for x in v]      # from top to bottom X, A, M, B, Y
            E = [(F(n, U, b)*U/8).real for n in S]; K = float(f'{5/max(abs(x) for x in E):.2g}'); kap = K*U/8; B = kap*b*(4-3*U); R1 = abs(v[4]); ph = .3*sg
            ex, _ = setup(U, b, K); rot = np.exp(1j*ph); g = lambda m: mp.exp(mp.expj(ph)*ex(m))/m; J = [turned(n, U, b, rot, kap, g) for n in S]; r0 = .3*abs(pole); eps = b*math.sqrt(kap/(2*pi*100)); poly = lambda P: sum(line(g, p, q) for p, q in zip(P[:-1], P[1:]) if p != q)
            stem = [-1j*x for x in np.geomspace(eps, r0, 3+int(12*math.log(r0/eps)))]; arc_ = lambda r, a0, a1: [r*np.exp(1j*x) for x in np.linspace(a0, a1, 2+int(abs(a1-a0)/.05))]
            def ray(r, th):
                R = [r]
                while B*R[-1]*.5 < 100: R.append(R[-1]+min(.12*R[-1], 5/B))
                return [x*np.exp(1j*th) for x in R]
            ZR = poly(stem+arc_(r0, -pi/2, pi/3)[1:]+ray(r0, pi/3)[1:]); ZL = poly(stem+arc_(r0, -pi/2, -pi/4)[1:]+[x*np.exp(-.25j*pi) for x in np.geomspace(r0, R1, 2+int(12*abs(math.log(R1/r0))))][1:]+arc_(R1, -pi/4, -4*pi/3)[1:]+ray(R1, -4*pi/3)[1:]); got = []
            for Zt in (ZR, ZL): d = sorted(((float(abs(sum(x*j for x, j in zip(s, J))/Zt-1)), s) for s in itertools.product((-2, -1, 0, 1, 2), repeat=5)), key=lambda t: t[0]); worst = max(worst, d[0][0]); nxt = min(nxt, d[1][0]); got.append(d[0][1])
            m = [tuple(abs(x) for x in y) for y in got]; s_ = math.sqrt(U); pos = v[0] > 0 > v[1] > v[2] > v[3] > pole.imag > v[4] and z[4] < -1/math.sqrt(3) and abs(z[2]-min(x for x in z if x > 0)) < 1e-9 and (z[1] > s_ if U > 1/3 else z[2] < z[1] < s_)
            ok = pos and E[4] > pi > max(E[:4]) and m == ([(0, 1, 1, 0, 0), (1, 1, 0, 1, 1)] if sg > 0 else [(1, 1, 0, 0, 0), (0, 1, 1, 1, 1)]) and got[0][1] == got[1][1]; good += ok; tot += 1
            print(('' if ok else 'FAIL ')+f'|u|={U:g} b={b:g} K={K:g} arg kappa={ph:+.2f}: kappa F/(pi K) at X, A, M, B, Y: {" ".join(f"{x/pi:.4f}" for x in E)}; A is {"the saddle with r_+>R2" if z[1] > s_ else "the larger static black hole"}; coefficients in C_R {got[0]}, in C_L {got[1]}', flush=True)
        print(f'SUMMARY short circles, one path: as in Theorem 3(g) at {good} of {tot} points; relative difference at most {worst:.1e}, for the next best of the 3125 combinations at least {nxt:.1e}  [{time.time()-t0:.0f}s]'); sys.exit(good != tot)
    if mode == 'onepath':
        import itertools
        worst, nxt, good, tot, nb = 0., 9., 0, 0, 0
        for U, b in ((1.4, .9), (1.7, 1.5), (2, 1.5), (2, 2.3), (3, 1.5), (3, 2.8), (5, 2.5), (10, 3), (1.4, 1.5), (2, 2.8), (3, 3.2), (3, 5), (5, 3.5), (10, 4)):
            E = [F(lapse(z, U, b), U, b)*U/8 for z in roots(U, b)]; K = float(f'{6/max(max(abs(v.real), abs(v.imag)/3) for v in E):.2g}'); ex, f = setup(U, b, K);       # K such that no term hides the others; the relation is exact in K
            kap = K*U/8; r0 = .3*2*pi/(U*b); eps = b*math.sqrt(kap/(2*pi*125)); B = kap*b*(3*U-4); c, q = sort(U, b); u = [z for z in c if z.imag > 0]; zp, zm = max(u, key=lambda z: z.real), min(u, key=lambda z: z.real)
            def thimble(z):
                n0 = lapse(z, U, b); e = start(n0, U, b, -1); A = curve(n0, e, U, b, -1, 90/kap); C = curve(n0, -e, U, b, -1, 90/kap); path = A[::-1][:1]+A[::-1][1::3]+[n0]+C[::3]+C[-1:]; return sum(line(f, p, q) for p, q in zip(path[:-1], path[1:]) if p != q)
            stem = [-1j*x for x in np.geomspace(eps, r0, 2+int(12*math.log(r0/eps)))]; R = [r0]
            while B*R[-1]/2**.5 < 130: R.append(R[-1]+min(.12*R[-1], 6/B))
            ray = lambda th: [x*np.exp(1j*th) for x in R[1:]]; arc_ = lambda th: [r0*np.exp(1j*x) for x in np.linspace(-pi/2, th, 1+int(abs(th+pi/2)/.05))][1:]
            I2 = [sum(line(f, p, q) for p, q in zip(w[:-1], w[1:])) for w in (stem+arc_(-pi/4)+ray(-pi/4), stem+arc_(5*pi/4)+ray(5*pi/4))]
            Jp, Jm, J5 = thimble(zp), thimble(zm), thimble(complex(q[0])); J = [Jp, Jm, mp.conj(Jm), mp.conj(Jp), J5]; imd = float((F(lapse(zp, U, b), U, b)-F(lapse(zm, U, b), U, b)).imag); nb += imd > 0
            want = ((0, 1, 0, 0, 1), (1, 0, 1, 1, 1)) if imd > 0 else ((1, 1, 0, 0, 1), (1, 0, 1, 0, 1)); got = []
            for Z in I2:
                d = sorted(((float(abs(sum(x*j for x, j in zip(s, J))/Z-1)), s) for s in itertools.product((-1, 0, 1), repeat=5)), key=lambda v: v[0]); worst = max(worst, d[0][0]); nxt = min(nxt, d[1][0]); got.append(tuple(abs(x) for x in d[0][1]))
            ok = tuple(got) == want; good += ok; tot += 1
            print(('' if ok else 'FAIL ')+f'|u|={U:g} b={b:g} K={K} ({"b<b_*" if imd > 0 else "b>b_*"}): moduli of the coefficients of (N_+,N_-,Nbar_-,Nbar_+,fifth) in C_L {got[0]}, in C_R {got[1]}', flush=True)
        print(f'SUMMARY one path finite: C_L and C_R as in Theorem 3(f) at {good} of {tot} points, {nb} of them with b<b_*; relative difference at most {worst:.1e}, for the next best of the 243 combinations at least {nxt:.1e}  [{time.time()-t0:.0f}s]'); sys.exit(good != tot)
    worst = 0; tot = 0; up = 0
    for U, b, K in ((1.4, 1, 20), (1.4, 2.2, 20), (1.7, 2, 14), (2, 1, 14), (2, 2.76, 12), (2, 3.3, 10), (3, 1, 10), (3, 2, 8), (3, 3.1, 6), (5, 1.5, 5), (5, 3.3, 3)):
        ex, f = setup(U, b, K); c, q = sort(U, b); z = max((z for z in c if z.imag > 0), key=lambda z: z.real); zm = min((z for z in c if z.imag > 0), key=lambda z: z.real); n0 = lapse(z, U, b); e = start(n0, U, b, -1); stop = 70/(K*U/8)
        A = curve(n0, e, U, b, -1, stop); C = curve(n0, -e, U, b, -1, stop); path = A[::-1][:1]+A[::-1][1::3]+[n0]+C[::3]+C[-1:]; J = sum(line(f, p, q) for p, q in zip(path[:-1], path[1:]) if p != q); R = ring(f, U, b)       # dn/n is odd under n->-conj(n): the closed contour is 2i Im
        dev = float(abs(abs(2*mp.im(J))/abs(R)-1)); worst = max(worst, dev); tot += 1; Em, Ep = [float((F(lapse(v, U, b), U, b)*U/8).real) for v in (zm, z)]; up += Em > Ep
        print(f'|u|={U:g} b={b:g} K={K}: closed contour {mp.nstr(mp.im(R), 12)} i, from the descent curve of N_+ alone {mp.nstr(abs(2*mp.im(J)), 12)}, relative difference {dev:.1e}; E(N_+)={Ep:.3f}, E(N_-)={Em:.3f}', flush=True)
    r = []
    for U, b, K in ((.05, 3, 400), (.2, 4, 400), (1/3-1e-6, 5, 400), (.4, 3, 400), (.5, 1.5, 800), (.7, .5, 3000)):
        z, nu, E = axis(U, b); d = []
        for k in (K, 2*K, 4*K):
            ex, f = setup(U, b, k); n0 = mp.mpc(0, nu[2]); n0 = mp.findroot(lambda n: mp.diff(ex, n), n0); lead = mp.sqrt(2*mp.pi/abs(mp.diff(ex, n0, 2)))*mp.exp(ex(n0))/n0; d.append(float(abs(ring(f, U, b)/lead-1)))
        r.append((d[0]/d[1], d[1]/d[2], d[2])); print(f'|u|={U:.6g} b={b:g}: closed contour/leading term of the saddle M (zeta={z[2]:.4f}, E={E[2]:.4f}; heavier neighbours E={E[1]:.4f}, {E[3]:.4f}) minus 1 at K={K},{2*K},{4*K}: '+' '.join(f'{x:.2e}' for x in d), flush=True)
    print(f'SUMMARY all sizes finite: closed contour = N_+ and its conjugate, each once, at {tot} points with b<b_c, |u|>4/3 to {worst:.1e} or better (N_- heavier at {up}); short circles: ratio to the saddle M minus 1 falls by {min(min(x[:2]) for x in r):.2f} to {max(max(x[:2]) for x in r):.2f} when K doubles, at most {max(x[2] for x in r):.1e} at the largest K, {len(r)} points  [{time.time()-t0:.0f}s]')
    full, alone = 0., 9.
    for U, fr, K in ((.5, .5, 4), (.2, .6, 6)):                 # b<b_1: kappa>0 is a Stokes line (the descent curves of M end at X, the saddle with nu>0); turn the phase of kappa
        b = fr*b1(U); ex, _ = setup(U, b, K); kap = K*U/8; nu = axis(U, b)[1]; pole = -2j*pi/(U*b)
        for ph in (.3, -.3, .05, -.05):
            rot = np.exp(1j*ph); g = lambda m: mp.exp(mp.expj(ph)*ex(m))/m
            JM, JX, Z = turned(1j*nu[2], U, b, rot, kap, g), turned(1j*nu[4], U, b, rot, kap, g), ring(g, U, b); full = max(full, min(float(abs((x*JM+y*JX)/Z-1)) for x in (1, -1) for y in (1, -1))); alone = min(alone, min(float(abs(x*JM/Z-1)) for x in (1, -1)))
    print(f'SUMMARY all sizes turn: b<b_1, arg kappa=+-0.05, +-0.3, 8 cases: closed contour = descent curve of M plus or minus that of X to {full:.1e}; without X off by {alone:.1e} or more  [{time.time()-t0:.0f}s]')

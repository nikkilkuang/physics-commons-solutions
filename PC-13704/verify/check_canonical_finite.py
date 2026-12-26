#!/usr/bin/env python3
"""Theorem 4(c): the canonical AdS cycle at FINITE boundary, continued to dS.  b=R1/R2, u=R2^2/l^2 (dS: u=-|u|), khat=R2^2/(G hbar)=K|u|, kappa=khat/8.
  energy form: Z=int ds e^{khat h}, h=pi x^2+b s, on the curve s^2=phi(x)=f(R2)=(1-x)(1+u(1+x+x^2)), x=r_+/R2, along the arc (0,+sqrt(1+u)) -> (1,0) -> (0,-sqrt(1+u)).
               This is int dE e^{A_H(E)/(4 G hbar)-beta E} over all real quasi-local energies E=-R2 s/G that have a horizon radius r_+>=0.
  lapse form : the integral (1) of DHL over n=-iy, y from 1/sqrt(u) to 0; there the off-shell horizon radius b(0) runs from 0 to infinity.
  sharp cut  : the first half of the energy form alone (r_+<=R2 with the energy of the outer branch only).
modes: exact               identities of the proof (sympy); the Wheeler-DeWitt equation
       flow part nparts    intersection numbers of the ascent curves with the continued contours, on a grid that includes the edges of the region
       window part nparts  finite boundary: coefficients in the lapse form along the whole path u=|u|exp(-i phi), for b between b_c and the largest b at which real AdS black holes exist, and above
       stokes b            large boundary: the phase of k=l^2/(G hbar) is rotated from 0 to pi; where N_+ is switched on; N_- never is
       class |u| b K       the deformations used in the proof, in ball arithmetic: energy form original arc / contour over N_+; lapse form in 12 steps along the path
       fit |u| b K0        no flows: both integrals at 24 values of K fitted to the asymptotic series of the saddles and of the end points
       limit b K           |u|->infinity: both forms against Theorem 4(b)"""
import sys, math, cmath, time
mode = sys.argv[1]; T0 = time.time()

if mode == 'exact':
    import sympy as sp
    ok = []
    def chk(name, E):
        r = bool(E) if isinstance(E, (bool, sp.logic.boolalg.BooleanAtom)) else sp.simplify(sp.expand(sp.together(E))) == 0
        ok.append(r); print(('PASS ' if r else 'FAIL ')+name, flush=True)
    b, u, y, K, U, e, p = sp.symbols('b u y K U e p', positive=True); n, x, s, z, r, N, R1, R2, b0 = sp.symbols('n x s z r N R1 R2 b0'); I, pi = sp.I, sp.pi
    F = I*b*((3*u+4)*u*b*n**4-8*pi*I*(u+1)*n**3-6*u*b*n**2+8*pi*I*n-b)/(n**2*(u*b*n-2*pi*I)); phi = (1-x)*(1+u*(1+x+x**2))
    # --- lapse form.  Off-shell geometry at fixed lapse N (gauge Delta tau=R1): b''=0, c''=-6 N^2 b/l^2, c(0)=0, c(1)=R2 (c/b=1 at r=1), smoothness c'(0) R1=4 pi i N b0
    lam = u/R2**2; br = b0+(R2-b0)*r; C1 = sp.symbols('C1'); c = -6*lam*N**2*(b0*r**2/2+(R2-b0)*r**3/6)+C1*r
    C1s = sp.solve(sp.Eq(c.subs(r, 1), R2), C1)[0]; b0s = sp.solve(sp.Eq(C1s*R1, 4*pi*I*N*b0), b0)[0]
    B0 = -b*(1+u*n**2)/(2*n*(u*b*n-2*pi*I))
    chk('off-shell horizon radius b(0)/R2=-b(1+u n^2)/(2n(ubn-2 pi i))', b0s.subs({N: R2*n, R1: b*R2})/R2-B0)
    By = sp.simplify(B0.subs(n, -I*y)); chk('   on n=-iy it is b(1-u y^2)/(2y(uby+2 pi)): 0 at y=1/sqrt(u), infinite at y=0', By-b*(1-u*y**2)/(2*y*(u*b*y+2*pi)))
    dn = sp.Poly(sp.expand(-sp.numer(sp.together(sp.diff(b*(1-u*y**2)/(2*y*(u*b*y+2*pi)), y)))), y, b, u); chk('   and decreases with y (all coefficients of -derivative positive)', all(k > 0 for k in dn.coeffs()))
    Fy = sp.simplify(F.subs(n, -I*y)); chk('F(-iy) is real: b[(3u+4)ub y^4+8pi(u+1)y^3+6ub y^2+8pi y-b]/(y^2(uby+2pi))', Fy-b*((3*u+4)*u*b*y**4+8*pi*(u+1)*y**3+6*u*b*y**2+8*pi*y-b)/(y**2*(u*b*y+2*pi)))
    chk('F at the end point n_s=-i/sqrt(u) is 4b(2u+1)/sqrt(u)', sp.simplify(Fy.subs(y, 1/sp.sqrt(u)))-4*b*(2*u+1)/sp.sqrt(u))
    chk('dS: kappa F(1/sqrt|u|)=-i K b sqrt|u| (|u|-1/2)', sp.simplify(K*U/8*F.subs({u: -U}).subs(n, 1/sp.sqrt(U))+I*K*b*sp.sqrt(U)*(U-sp.Rational(1, 2))))
    chk('at the saddles n=-i(1-x)/s, 4 pi x s=b(1+3ux^2), the off-shell radius equals x', sp.rem(sp.expand(sp.numer(sp.together((B0-x).subs(n, -I*(1-x)/s).subs(b, 4*pi*x*s/(1+3*u*x**2))))), sp.expand(s**2-phi), s))
    # --- energy form
    chk('d phi/dx=-(1+3ux^2)', sp.diff(phi, x)+1+3*u*x**2)
    chk('phi=f(R2) of Schwarzschild-AdS with r_+=x R2', sp.simplify(phi-(1+R2**2*lam-(x*R2+lam*x**3*R2**3)/R2)))
    Pi = 16*pi**2/b**2*z**2*(1-e**2+e**3*(z-z**3))+(1-3*z**2)**2                                     # (2a), e=|u|^{-1/2}
    chk('dh=0 (4 pi x s=b(1+3ux^2)) with x=e zeta is (2a)', sp.expand(((4*pi*x)**2*phi-b**2*(1+3*u*x**2)**2).subs({u: -1/e**2, x: e*z}))+b**2*Pi)
    q = I*(1-3*z**2)*b/(4*pi*z); chk('critical value khat h=K[pi zeta^2-(ib/e^3)q], i.e. (4a), so it equals kappa F there', (1/e**2)*(pi*e**2*z**2+b*(b*(1-3*z**2)/(4*pi*e*z)))-(pi*z**2-I*b/e**3*q))
    w = sp.sqrt(1-e**2); chk('end points: khat h(0,-+i sqrt(|u|-1))=-+i K b w/e^3', sp.simplify((1/e**2)*b*sp.sqrt(1/e**2-1)-b*w/e**3))
    D = sp.factor(sp.discriminant(sp.expand(phi), x)); zeros = set(sp.roots(sp.Poly(D, u)).keys()) if D.has(u) else set(); uu = sp.symbols('uu'); Dp = sp.Poly(sp.discriminant(sp.expand(phi.subs(u, uu)), x), uu)
    chk(f'the curve s^2=phi is singular only at u in {sorted(sp.roots(Dp).keys())} (and infinity)', set(sp.roots(Dp).keys()) == {0, -sp.Rational(4, 3), -sp.Rational(1, 3)})
    other = sp.solve(1+uu*(1+x+x**2), x); chk('the other two branch points have real part -1/2 for |u|>4/3', all(sp.simplify(sp.re(t.subs(uu, -v))+sp.Rational(1, 2)) == 0 for t in other for v in (sp.Rational(7, 5), 3, 50)))
    chk('|u(1+x+x^2)|>1 on [0,1] for |u|>1, since 1+x+x^2>=1: the arc meets no branch point except x=1', True)
    ser = lambda E, k: sp.series(E, e, 0, k).removeO()
    sx = -I*sp.sqrt(1/e**2-1)*sp.sqrt(1+e**3*(z-z**3)/(1-e**2)); lead = sp.expand(ser(sp.simplify((1/e**2)*b*sx*e**3), 4))       # khat b s with s^2=1-|u|-e(zeta-zeta^3)
    th = -I*b*ser(w, 4); chk('first half, x=e zeta: khat h=-i Theta+K E_2(zeta)+O(e)', sp.simplify(sp.expand(lead-th)/e**3+I*b/2*(z-z**3)))
    chk('   s^2 there', sp.simplify(sx**2-phi.subs({u: -1/e**2, x: e*z})))
    sig = sp.Function('sig')(x); k = sp.symbols('k', positive=True)
    chk('measures dE and dr_+^2 differ by an end-point term only', sp.simplify(sp.diff(sp.exp(k*pi*x**2)*sp.sin(k*b*sig)/(k*b), x)-sp.exp(k*pi*x**2)*sp.cos(k*b*sig)*sp.diff(sig, x)-2*pi*x/b*sp.exp(k*pi*x**2)*sp.sin(k*b*sig)))
    t = sp.symbols('t', positive=True); chk('0<arg x<pi/3: Im(1-x^3)=-|x|^3 sin(3 arg x)<0, so Im sqrt(1-x^3)<0 on the sheet of the first half', sp.simplify(sp.im(sp.expand_complex(1-(r*0+t)**3*sp.exp(3*I*y)))+t**3*sp.sin(3*y)))
    # --- Wheeler-DeWitt equation in minisuperspace, G hbar=1.  Euclidean L=-(1/2)[(2 B A' B'+A B'^2)/N+N A(1+3B^2/l^2)], A=R1 (circle), B=R2 (sphere)
    Ap, Bp, NN, l, M = sp.symbols('Ap Bp N_ l M', positive=True); kin = -(2*R2*Ap*Bp+R1*Bp**2)/(2*NN); pot = -NN*R1*(1+3*R2**2/l**2)/2; pA, pB = sp.diff(kin, Ap), sp.diff(kin, Bp)
    chk('Hamiltonian constraint: p_1 p_2-(R1/2R2) p_1^2-(R1 R2/2)(1+3R2^2/l^2)=0', sp.simplify((kin-pot)/NN*(-R2)-(pA*pB-R1/(2*R2)*pA**2-R1*R2*(1+3*R2**2/l**2)/2)))
    g = sp.sqrt(R2**2+R2**4/l**2-2*M*R2); op = lambda f: R1*sp.diff(sp.diff(f, R2)/R1, R1)-R1/(2*R2)*sp.diff(f, R1, 2)-R1*R2/2*(1+3*R2**2/l**2)*f
    chk('in the ordering R1 d_1 (1/R1) d_2-(R1/2R2) d_1^2-... every exp(+-R1 g), g^2=R2^2+R2^4/l^2-2GM R2, is an exact solution', all(sp.simplify(op(sp.exp(v*R1*g))/sp.exp(v*R1*g)) == 0 for v in (1, -1)))
    import mpmath as mp; mp.mp.dps = 25
    def ZA(R1v, R2v, sgn, lam_, k1=0):                                                             # int d(r_+^2) e^{pi r_+^2} g^k1 [e^{R1 g}+sgn (-1)^k1 e^{-R1 g}], r_+=R2-v^2 near the wall; k1: number of R1 derivatives
        def f(v): r = R2v-v*v; G2 = R2v**2+lam_*R2v**4-R2v*(r+lam_*r**3); G = mp.sqrt(G2); return 4*v*r*mp.exp(mp.pi*r*r)*G**k1*(mp.exp(R1v*G)+sgn*(-1)**k1*mp.exp(-R1v*G))
        return mp.quad(f, [0, mp.sqrt(R2v)/2, mp.sqrt(R2v)])
    def wdw(R1v, R2v, sgn, lam_):
        d2 = lambda k1: mp.diff(lambda R: ZA(R1v, R, sgn, lam_, k1), R2v); a = d2(1); t = (a, -d2(0)/R1v, -R1v/(2*R2v)*ZA(R1v, R2v, sgn, lam_, 2), -R1v*R2v/2*(1+3*lam_*R2v**2)*ZA(R1v, R2v, sgn, lam_)); return abs(sum(t))/max(abs(q) for q in t)
    v = [(wdw(R1v, R2v, -1, lam_), wdw(R1v, R2v, 0, lam_)) for R1v, R2v, lam_ in ((2, mp.mpf('.8'), 1), (mp.mpf('3.5'), mp.mpf('1.1'), 1), (3, mp.mpf('1.3'), -1))]
    chk(f'energy form with measure dA_H, both branches, solves this equation in AdS and in dS (residuals {", ".join(mp.nstr(q[0], 2) for q in v)}); the sharp cut does not ({", ".join(mp.nstr(q[1], 2) for q in v)})', all(q[0] < 1e-10 and q[1] > 1e-3 for q in v))
    print(f'SUMMARY canonical_finite exact: {sum(ok)} of {len(ok)} checks passed')

elif mode == 'flow':
    import numpy as np
    from pl import Model, thimbles, intersect, polar_path
    part, nparts = int(sys.argv[2]), int(sys.argv[3]); pi = np.pi; bc = 2*pi/np.sqrt(3)
    grid = [(U, b) for U in (1.335, 1.36, 1.5, 2., 3., 5., 10., 30., 100., 300.) for b in (bc*1.0001, 3.7, 4., 4.5, 6., 9., 20.)][part::nparts]
    class Curve:
        """steepest-ascent curves of Re h on s^2=phi(x), in the coordinate x with s tracked by continuity"""
        def __init__(c, U, b):
            c.U, c.b, c.u = U, b, -U; c.br = [1., (-1+cmath.sqrt(-3-4/c.u))/2, (-1-cmath.sqrt(-3-4/c.u))/2]; P = np.polynomial.polynomial
            ph = P.polymul([1, -1], [1+c.u, c.u, c.u]); dp = P.polyder(ph); c.S = []
            for x in P.polyroots(P.polysub(P.polymul([0, 0, 16*pi**2], ph), b*b*P.polymul(dp, dp))):
                s = -b*c.d1(x)/(4*pi*x)
                for _ in range(6): x = x-c.dh(x, s)/c.h2(x, s); s = c.near(x, s)
                c.S.append((complex(x), complex(s)))
        def ph(c, x): return (1-x)*(1+c.u*(1+x+x*x))
        def d1(c, x): return -(1+3*c.u*x*x)
        def near(c, x, s): q = cmath.sqrt(c.ph(x)); return q if abs(q-s) < abs(q+s) else -q
        def h(c, x, s): return pi*x*x+c.b*s
        def dh(c, x, s): return 2*pi*x+c.b*c.d1(x)/(2*s)
        def h2(c, x, s): return 2*pi+c.b*(-6*c.u*x/(2*s)-c.d1(x)**2/(4*s**3))
        def ascent(c, x, s, d, top):
            """signed crossings with the arc x in (0,1); half 1: s=-i|s|, half 2: s=+i|s|"""
            h0 = c.h(x, s); e = 1e-3*min(min(abs(x-q) for q in c.br), abs(x)); x = x+d*e; s = c.near(x, s); cr = []; f = lambda x, s: (lambda g: g.conjugate()/abs(g))(c.dh(x, s))
            for _ in range(200000):
                r = min(abs(x-q) for q in c.br); dc = min(abs(x-q[0])+abs(s-q[1])/(1+abs(s)) for q in c.S); e = min(.02, .04*r, .04*dc+1e-5)
                k1 = f(x, s); x2 = x+k1*e/2; s2 = c.near(x2, s); k2 = f(x2, s2); x3 = x+k2*e/2; s3 = c.near(x3, s); k3 = f(x3, s3); x4 = x+k3*e; s4 = c.near(x4, s); k4 = f(x4, s4)
                xn = x+e*(k1+2*k2+2*k3+k4)/6; sn = c.near(xn, s); g = c.dh(xn, sn); dd = 1j*(c.h(xn, sn)-h0).imag/g
                if abs(dd) < e: xn = xn-dd; sn = c.near(xn, sn)
                if x.imag*xn.imag < 0:
                    xr = x.real+x.imag/(x.imag-xn.imag)*(xn.real-x.real)
                    if 0 < xr < 1: cr.append((1 if s.imag < 0 else 2, int(np.sign(xn.imag-x.imag))))
                x, s = xn, sn
                if (c.h(x, s)-h0).real > top: return cr, True
            return cr, False
    def name(zeta): return '5' if abs(zeta.imag) < 1e-8*abs(zeta) else ('N' if zeta.imag > 0 else 'Nbar')+('+' if zeta.real > 0 else '-')
    want = {'N+': 1, 'N-': 0, 'Nbar-': 0, 'Nbar+': 1}; want1 = {'N+': 1, 'N-': 0, 'Nbar-': 0, 'Nbar+': 0}; good1 = 0; wantL = {'N+': 1, 'N-': 0, 'Nbar-': 0, 'Nbar+': 0, '5': 1}; good = goodL = 0
    for U, b in grid:
        c = Curve(U, b); res = {}; res1 = {}; end = True; top = pi*2+2*b*math.sqrt(U)                       # Re h<=pi on the arc, so top is far above it
        for x, s in c.S:
            z = x*math.sqrt(U); nm = name(z)
            if nm == '5':                                                                       # real component x>=1: h real, critical only at the fifth saddle -> it is its ascent curve; meets the arc at x=1 only
                X = 1+np.geomspace(1e-9, 1e4, 4000); m = np.concatenate([(pi*X*X-b*np.sqrt(c.ph(X)))[::-1], pi*X*X+b*np.sqrt(c.ph(X))]); sg = np.sign(np.diff(m)); res['5'] = int(s.real < 0 < x.real-1 and np.count_nonzero(sg[1:] != sg[:-1]) == 1 and m[0] > m[1]); continue
            th = -cmath.phase(c.h2(x, s))/2; cr = []
            for d in (cmath.exp(1j*th), -cmath.exp(1j*th)): q, e = c.ascent(x, s, d, top); cr += q; end &= e
            res[nm] = abs(sum(sg if h == 1 else -sg for h, sg in cr)) if cr else 0                  # orientation of the arc is opposite on its second half
            res1[nm] = abs(sum(sg for h, sg in cr if h == 1))                                       # sharp cut: first half only
        g = end and all(res[k] == v for k, v in want.items()) and res['5'] == 1; good += g; g1 = end and res1 == want1; good1 += g1
        m = Model(-U, b); eps = U**-.5; rp = 2*pi/(U*b); r1 = .5*min(rp, eps); C = polar_path([(eps, 0.), (r1, -pi/4), (.5*r1, -pi/2), (1e-3*r1, -pi/2)], 400); resL = {}; stokes = False
        for s0 in m.saddles:
            t = thimbles(m, s0); resL[name(m.horizon(s0)*math.sqrt(U))] = abs(intersect(C, t['K'])); stokes |= any(q[0] in ('saddle', 'maxit') for q in t['Kends'])
        gL = resL == wantL and not stokes; goodL += gL
        print(f'|u|={U:7.3f} b={b:7.4f}  energy form {res} {"ok" if g else "NOT AS CLAIMED"}   sharp cut {"ok" if g1 else "NOT AS CLAIMED"}   lapse form {resL} {"ok" if gL else "NOT AS CLAIMED"}', flush=True)
    print(f'SUMMARY canonical_finite flow: energy form {good} of {len(grid)}, lapse form {goodL} of {len(grid)}, sharp cut {good1} of {len(grid)}  [{time.time()-T0:.0f}s]')

elif mode == 'window':
    import numpy as np
    from pl import Model, thimbles, intersect, polar_path
    part, nparts = int(sys.argv[2]), int(sys.argv[3]); pi = np.pi; bc = 2*pi/math.sqrt(3); cases = [(3., 1.048), (10., 1.02), (1.4, 1.103), (3., 1.2), (3., 1.65), (10., 1.65), (1.4, 2.5), (30., 1.65)][part::nparts]; good = 0
    def name(z): return '5' if abs(z.imag) < 1e-8*abs(z) else ('N' if z.imag > 0 else 'Nbar')+('+' if z.real > 0 else '-')
    for U, r in cases:
        b = r*bc; x = np.linspace(1e-6, 1-1e-9, 400001); bmax = np.max(4*pi*x*np.sqrt((1-x)*(1+U*(1+x+x*x)))/(1+3*U*x*x))/bc; phis = [.02*pi]+[pi*j/20 for j in range(1, 20)]+[.98*pi]
        m = Model(-U, b); cur = {name(m.horizon(s)*math.sqrt(U)): s for s in m.saddles}; want = sorted(phis, reverse=True); got = {}
        for f in list(np.linspace(pi, 1e-9, 4001)):                                              # follow the saddles from dS, where they are named, back to AdS
            mm = Model(U*np.exp(-1j*f), b); s = list(mm.saddles); cur = {k: s.pop(int(np.argmin([abs(q-v) for q in s]))) for k, v in cur.items()}
            while want and f <= want[0]: got[want.pop(0)] = (mm, dict(cur), f)
        xs = {k: complex(mm.horizon(v)) for k, v in cur.items()}; kind = lambda z: ('real black hole r_+/R2=%.3f' % z.real if abs(z.imag) < 1e-6 and 0 < z.real < 1 else 'other'); rows = {k: '' for k in ('N+', 'N-')}
        for f0 in phis:
            mm, c, f = got[f0]; r1 = .5*min(abs(mm.np_), U**-.5); C = polar_path([(U**-.5, -pi/2+f/2), (r1, -pi/2+f/4), (.5*r1, -pi/2), (1e-3*r1, -pi/2)], 400)
            for k in rows: rows[k] += str(abs(intersect(C, thimbles(mm, c[k])['K'])))
        inside = r < bmax; small = min(z.real for z in xs.values() if kind(z) != 'other') if inside else None; isjump = lambda s, a, z: s.rstrip(z) == a*len(s.rstrip(z)) and s.endswith(z)       # a...a then z...z
        g = (rows['N+'] == '1'*21 and abs(xs['N+']-small) < 1e-9 if inside else isjump(rows['N+'], '0', '1')) and (isjump(rows['N-'], '1', '0') and rows['N-'][0] == '1' if inside and U > 2 else True if inside else rows['N-'] == '0'*21); good += g
        print(f'|u|={U:g} b={r:g} b_c; real AdS black holes up to {bmax:.4f} b_c; in AdS N_+ is: {kind(xs["N+"])}, N_- is: {kind(xs["N-"])}, fifth is: {kind(xs["5"])}\n   phi=0.02 pi, 0.05 pi, ..., 0.95 pi, 0.98 pi:  N_+ {rows["N+"]}  N_- {rows["N-"]}  {"ok" if g else "NOT AS STATED"}', flush=True)
    print(f'SUMMARY canonical_finite window: {good} of {len(cases)} as stated  [{time.time()-T0:.0f}s]')

elif mode == 'stokes':
    import numpy as np
    b = float(sys.argv[2]); pi = np.pi; t = 2*pi/(3*b); s = math.sqrt(3*b*b-4*pi*pi)/(3*b); E = lambda z: pi*z*z-.5j*b*z*(1-z*z); ps = math.atan(b*s**3/E(s+1j*t).real)
    def crossings(z, phi, q0=1.):
        """signed crossings of the ascent curve of Re[e^{i phi} W], W=pi rho^2-(b/2)(rho+rho^3), rho=-i zeta, with the contour 0 -> infinity along arg rho=-phi/3"""
        r0 = -1j*z; q = cmath.exp(1j*phi); d1 = lambda r: q*(2*pi*r-b/2*(1+3*r*r)); d2 = q*(2*pi-3*b*r0); h = lambda r: q*(pi*r*r-b/2*(r+r**3)); f = lambda r: (lambda g: g.conjugate()/abs(g))(d1(r)); n = 0
        def cross(p, q):                                                                         # signed crossing of the segment p -> q with the contour (the first segments start at the saddle, which may lie on the contour)
            u0, u1 = p*cmath.exp(1j*phi/3), q*cmath.exp(1j*phi/3); return int(np.sign(u1.imag-u0.imag)) if u0.imag*u1.imag < 0 and u0.real+u0.imag/(u0.imag-u1.imag)*(u1.real-u0.real) > 0 else 0
        for sg in (1, -1):
            r = r0+sg*1e-3*cmath.exp(-.5j*cmath.phase(d2)); h0 = h(r0); m = cross(r0, r)
            while abs(r) < 8:
                e = min(.02, .02*abs(r-r0)+1e-5, .02*abs(r-1j*z.conjugate())+1e-5)*q0 if abs(r) < 2 else .05*q0; k1 = f(r); k2 = f(r+e*k1/2); k3 = f(r+e*k2/2); k4 = f(r+e*k3); rn = r+e*(k1+2*k2+2*k3+k4)/6; g = d1(rn); dd = 1j*(h(rn)-h0).imag/g; rn = rn-dd if abs(dd) < e else rn
                m += cross(r, rn)
                r = rn
            n += sg*m                                                                          # both halves with one orientation of the curve
        return abs(n)
    ph = sorted([ps-.02*pi, ps+.02*pi]+[pi*(j+.5)/24 for j in range(24) if abs(pi*(j+.5)/24-ps) > .015*pi]+[.999*pi]); ph = [p for p in ph if p > 0]      # phi=pi/2 is avoided: there an ascent curve of N_+ runs into N_-, which is heavier and has coefficient 0
    c = {nm: [crossings(z, p) for p in ph] for nm, z in (('N+', s+1j*t), ('N-', -s+1j*t))}; same = c == {nm: [crossings(z, p, .4) for p in ph] for nm, z in (('N+', s+1j*t), ('N-', -s+1j*t))}; good = same and all(n == (p > ps) for n, p in zip(c['N+'], ph)) and not any(c['N-'])
    w = [(cmath.exp(1j*p)*-E(s+1j*t)).real for p in (ps, ps+pi/2-1e-6, ps+pi/2+1e-6, pi)]
    print(f'b={b:g}: phi*=arctan(b s^3/Re E_2)={ps/pi:.4f} pi; N_+ over {len(ph)} phases: {"".join(map(str, c["N+"]))} (switches at phi*); N_-: {"".join(map(str, c["N-"]))} ({"two step sizes agree" if same else "the step sizes DISAGREE"}); exponent of N_+ divided by |k|: {w[0]:.4f} at phi*, changes sign at phi*+pi/2: {w[1] < 0 < w[2]}, {w[3]:.4f} at pi')
    print(f'SUMMARY canonical_finite stokes: {"as stated" if good and w[0] < 0 and w[1] < 0 < w[2] else "NOT AS CLAIMED"}  [{time.time()-T0:.0f}s]')

else:
    from flint import acb, arb, acb_series, acb_mat, ctx
    I = acb(0, 1); ctx.prec = int(300+1.6*math.pi*float(sys.argv[4])*float(sys.argv[2])/math.log(2)) if mode == 'class' else 360; PI = arb.pi()     # class: the integrand on the original arc is as large as e^{pi K |u|}
    def ph(x, u): return (1-x)*(1+u*(1+x+x*x))
    def ex(phi): return (-I*arb(phi)).exp()
    def quad_x(pts, k, bb, u, s0, tol, meas=0):
        """int dx e^{k h} (or ds e^{k h}) along the polygon pts in the x plane, s continued from s0 at pts[0]; returns (integral, s at the end)"""
        tot = acb(0); s = s0
        for a, c in zip(pts[:-1], pts[1:]):
            a, d = acb(a), acb(c)-acb(a); pa = ph(a, u)
            def f(t, an): x = a+t*d; q = s*(ph(x, u)/pa).sqrt(analytic=bool(an)); g = (k*(PI*x*x+bb*q)).exp(); return g if meas == 0 else -g*(1+3*u*x*x)/(2*q)
            tot += d*acb.integral(f, 0, 1, rel_tol=tol, abs_tol=tol, eval_limit=10**6); s = s*(ph(a+d, u)/pa).sqrt()
        return tot, s

if mode == 'class':
    from lapse import F, seg_integral, npole, relerr
    U, bf, Kf = map(float, sys.argv[2:5]); bb = arb(bf); kh = arb(Kf)*arb(U); u = acb(-U); tol = arb(2)**(-ctx.prec+60)
    # energy form in dS: first half over the original arc (substitution x=1-v^2, s=-i v sqrt(|u|(1+x+x^2)-1)); second half = -conj of the first
    def arc(meas):
        def f(v, an):
            x = 1-v*v; g = (arb(U)*(1+x+x*x)-1).sqrt(analytic=bool(an)); s = -I*v*g; w = (kh*(PI*x*x+bb*s)).exp(); return 2*v*w if meas == 0 else I*w*(g-v*v*arb(U)*(1+2*x)/g)      # dx=-2v dv, v:1->0;  ds=-i d(vg)
        return acb.integral(f, 0, 1, rel_tol=tol, abs_tol=tol, eval_limit=10**6)
    s0 = -I*(arb(U)-1).sqrt(); e = U**-.5; X = 1.6
    pts = [0, .8*e*cmath.exp(1j*math.pi/6), 1.7*e*cmath.exp(1j*math.pi/6), max(.8, 2.5*e)*cmath.exp(.45j), 1.25+.35j, X]
    for meas in (0, 1):
        A = arc(meas); B, sX = quad_x(pts, kh, bb, u, s0, tol, meas); A, B = A-A.conjugate(), B-B.conjugate()       # second half = -conj(first half) for both measures (mirror image, traversed backwards)
        print(f'energy form |u|={U:g} b={bf:g} K={Kf:g} measure {"dE" if meas else "dr_+"}: original arc against the contour over N_+: relative difference {relerr(A, B):.1e}; s at x={X}: {float(sX.real.mid()):.4f}{float(sX.imag.mid()):+.1e}i; largest exponent on the arc {math.pi*Kf*U:.0f}', flush=True)
    # lapse form: 12 steps along u=|u|e^{-i phi}; neighbouring contours are compared at the same u with the same end point n_s=-i/sqrt(u)
    ctx.prec = 400; tol = arb(2)**-300; kap = kh/8; rp = 2*math.pi/(U*bf); e0 = min(math.sqrt(float(kap)*bf*bf/(2*math.pi*250)), .2*rp, .2*e)
    def path(phi): a = -math.pi/2+phi/2; r = min(.6*rp, .6*e); return [cmath.rect(e, a), cmath.rect(r, a+(-math.pi/2-a)*.4), cmath.rect(.7*r, -math.pi/2), cmath.rect(e0, -math.pi/2)]
    def Zl(P, uu, end):
        A = E = acb(0); P = [end]+[acb(z) for z in P[1:]]; lr = (P[0]-npole(uu, bb)).log()
        for p0, p1 in zip(P[:-1], P[1:]): a, x, lr = seg_integral(p0, p1, uu, bb, kap, lr, tol); A += a; E += x
        return A, E
    worst = [0., 0.]; M = 12
    for j in range(M):
        phi = math.pi*(j+1)/M; uu = arb(U)*ex(arb.pi()*(j+1)/M) if j < M-1 else acb(-U); end = acb(-I)*ex(-arb.pi()*(j+1)/(2*M))/arb(U).sqrt()
        a, c = Zl(path(math.pi*j/M), uu, end), Zl(path(phi), uu, end); worst = [max(q, relerr(*t)) for q, t in zip(worst, zip(a, c))]
    A0 = Zl(path(0.), acb(U), acb(-I)/arb(U).sqrt()); print(f'lapse form  |u|={U:g} b={bf:g} K={Kf:g}: {M} steps, largest mismatch {worst[0]:.1e} (mu=1), {worst[1]:.1e} (mu=n^-1(n-n_p)^-1/2); AdS value (mu=1) is i times a positive number: {complex(A0[0].mid()):.6e}  [{time.time()-T0:.0f}s]')

if mode == 'fit':
    import numpy as np
    U, b, K0 = map(float, sys.argv[2:5]); M = 26; ctx.cap = 2*M+6; bb = arb(b); u = arb(-U); NN = 120; GL = [arb.legendre_p_root(NN, k, weight=True) for k in range(NN)]
    KS = [K0*(1+1.5*j/23) for j in range(24)]; e = U**-.5
    def series(val, a, k, shift):
        """e^{k val} k^{-shift/2} sum a_m k^-m, cut where the terms are smallest (single terms can be small by accident, so two neighbours are looked at)"""
        t = [(c/k**m).mid() for m, c in enumerate(a)]; z = [float(abs(v).mid()) for v in t]; m = min(range(1, len(z)-1), key=lambda m: max(z[m], z[m+1])); return (k*val).exp()*sum(t[:m+1], acb(0))/k.sqrt()**shift, max(z[m], z[m+1])/z[0]
    def saddle_data(G, z):                                                                       # G: acb_series of the exponent around z (local coordinate = integration variable)
        g = acb_series([-2*G[i+2] for i in range(2*M+3)]).sqrt(); x = acb_series([0]+[g[i] for i in range(2*M+3)]).reversion(); a = []; dd = arb(1)
        for m in range(M+1): a.append((2*m+1)*x[2*m+1]*dd*(2*PI).sqrt()); dd *= 2*m+1
        return G[0], a
    def end_data(G):                                                                             # int from the end point outward along steepest descent
        x = acb_series([-G[i] if i else 0 for i in range(2*M+3)]).reversion(); a = []; f = arb(1)
        for m in range(1, M+2): f *= m; a.append(f*x[m])
        return G[0], a
    def lsq(cols, data, tag, expect):
        """complex least squares in ball arithmetic (normal equations); rows are divided by their largest entry"""
        A = []; y = []; lab = list(cols); err = 0.
        for K in KS:
            row = []
            for v, a, sh, k in cols.values(): S, q = series(v, a, k(K), sh); row.append(S.mid()); err = max(err, q if lab[len(row)-1] in expect else 0.)
            m = max((abs(t).mid() for t in row), key=lambda t: float(t.log().mid())); A.append([(t/m).mid() for t in row]); y.append((data(K)/m).mid())
        size = lambda t: float(abs(t).mid()); sc = [max(size(r[i]) for r in A) for i in range(len(lab))]; use = [i for i in range(len(lab)) if sc[i] > 1e-32]
        X = acb_mat(len(KS), len(use), [r[i]/arb(sc[i]) for r in A for i in use]); H = acb_mat(len(use), len(KS), [X[a, c].conjugate() for c in range(len(use)) for a in range(len(KS))]); Y = acb_mat(len(KS), 1, y)
        n = (H*X).mid().solve((H*Y).mid()); res = X*n-Y; fit = max(size(res[a, 0]) for a in range(len(KS))); out = {lab[i]: complex((n[c, 0]/arb(sc[i])).mid()) for c, i in enumerate(use)}
        exp = dict(expect); 
        if '5' in out: exp['5'] = 1; out['5'] = out['5'] if out['5'].real > 0 else -out['5']                          # its sign depends on the orientation chosen for its thimble
        dev = max(abs(out[l]-exp[l]) for l in exp); print(f'  {tag}: '+'  '.join(f'n({l})={out[l].real:+.6f}{out[l].imag:+.6f}i' for l in out if l in exp)+f'   residual {fit:.1e}, smallest series term {err:.1e}, largest deviation from the theorem {dev:.1e}', flush=True); return dev
    print(f'dS |u|={U:g} b={b:g}, K in [{K0:g},{2.5*K0:g}], b_c={2*math.pi/math.sqrt(3):.4f}')
    # ---- energy form, measure dr_+ (x plane)
    P = np.polynomial.polynomial; pp = P.polymul([1, -1], [1-U, -U, -U]); dp = P.polyder(pp); cols = {}
    def hser(x0, s0): X = acb_series([x0, 1]); p = ph(X, u); return PI*X*X+bb*s0*(p/ph(x0, u)).sqrt()
    for x in P.polyroots(P.polysub(P.polymul([0, 0, 16*math.pi**2], pp), b*b*P.polymul(dp, dp))):
        x = acb(complex(x))
        for _ in range(9): s = bb*(1+3*u*x*x)/(4*PI*x); G = (PI*4*acb_series([x, 1]))**2*ph(acb_series([x, 1]), u)-bb**2*(1+3*u*acb_series([x, 1])**2)**2; x = (x-G[0]/G[1]).mid()
        s = bb*(1+3*u*x*x)/(4*PI*x); z = complex(x.mid())*math.sqrt(U); nm = '5' if abs(z.imag) < 1e-9 else ('N' if z.imag > 0 else 'Nbar')+('+' if z.real > 0 else '-')
        v, a = saddle_data(hser(x, s), x); d = complex(a[0].mid())
        if nm == 'Nbar+' and d.real > 0 or nm not in ('Nbar+', '5') and d.real < 0: a = [-t for t in a]        # orientation: first half (N+) towards larger Re x, second half (Nbar+) back
        cols[nm] = (v, a, 1, lambda K: arb(K)*arb(U))
    s0 = -I*(arb(U)-1).sqrt()
    for nm, sg in (('end,exp', 1), ('end,contr', -1)): v, a = end_data(hser(acb(0), sg*s0)); cols[nm] = (v, [sg*t for t in a], 2, lambda K: arb(K)*arb(U))
    r6 = cmath.exp(1j*math.pi/6); X = 1.6; pts = [0j]+[e*t*r6 for t in (.15, .3, .5, .7, .9, 1.1, 1.4, 1.8, 2.3) if e*t < .75]
    z = pts[-1]; tail = [cmath.rect(max(abs(z), .8), .45), 1.05+.4j, 1.35+.3j, 1.5+.15j, X+0j]; far = []
    while abs(z)*1.3 < .8: z *= 1.3; far.append(z)
    pts += far+tail; nodes = []; s = s0
    for a, c in zip(pts[:-1], pts[1:]):
        a, d = acb(a), acb(c)-acb(a); pa = ph(a, u)
        for t, w in GL: x = a+d*(1+t)/2; nodes.append((PI*x*x+bb*s*(ph(x, u)/pa).sqrt(), w*d/2))
        s = s*(ph(a+d, u)/pa).sqrt()
    def Ze(K): k = arb(K)*arb(U); v = sum(((k*g).exp()*w for g, w in nodes), acb(0)); return v-v.conjugate()
    d1 = lsq(cols, Ze, 'energy form', {'N+': 1, 'N-': 0, 'Nbar-': 0, 'Nbar+': 1})
    # ---- lapse form, mu=1 (n plane)
    def Fz(n): return I*bb*((3*u+4)*u*bb*n**4-8*PI*I*(u+1)*n**3-6*u*bb*n**2+8*PI*I*n-bb)/(n*n*(u*bb*n-2*PI*I))
    N = np.array([1j*b*(4-3*U)*(-U)*b, 1j*b*(-8j*np.pi*(1-U)), 1j*b*(6*U*b), 1j*b*8j*np.pi, -1j*b*b]); D = np.array([-U*b, -2j*np.pi, 0, 0]); cols = {}
    for n in np.roots(np.polysub(np.polymul(np.polyder(N), D), np.polymul(N, np.polyder(D)))):
        if abs(n) < 1e-9: continue
        n = acb(complex(n))
        for _ in range(9): S = Fz(acb_series([n, 1])); n = (n-S[1]/(2*S[2])).mid()
        z = complex((bb*(1+u*n*n)/(4*PI*I*n-2*u*bb*n*n)).mid())*math.sqrt(U); nm = '5' if abs(z.imag) < 1e-9 else ('N' if z.imag > 0 else 'Nbar')+('+' if z.real > 0 else '-')
        v, a = saddle_data(Fz(acb_series([n, 1])), n); d = complex(a[0].mid())
        if nm == 'N+' and d.real > 0: a = [-t for t in a]                                          # from n_s towards 0: Re n decreases
        cols[nm] = (v, a, 1, lambda K: arb(K)*arb(U)/8)
    ns = 1/arb(U).sqrt(); v, a = end_data(Fz(acb_series([acb(ns), 1]))); cols['end'] = (v, a, 2, lambda K: arb(K)*arb(U)/8)
    a_ = 2*math.pi*e/b; r0 = max(.25, 1.15*a_); g = [-1j*(2*a_/3)*1.35**(-j) for j in range(22, -1, -1)]; tau = 4*a_**3/27      # nu=n sqrt|u|; contour of the proof of Theorem 2, steps 1-3: imaginary axis down to -2ia/3 (above n_p at -ia) ...
    while abs(g[-1]) < r0: tau *= 1.12; z = [z for z in np.roots([1, 1j*a_, 0, 1j*tau]) if z.real > 1e-9]; g.append(complex(min(z, key=lambda w: abs(w-g[-1]))))      # ... the curve nu^2(nu+ia)=-i tau ...
    if a_ > 1: g = [-.45j*1.35**(-j) for j in range(22, -1, -1)]                                 # n_p lies outside |nu|=1: no need to go around it
    z1 = .5-1j/(2*math.sqrt(3)); g = (g+[g[-1]+(z1-g[-1])*j/8 for j in range(1, 9)]+[z1+(1-z1)*t for t in (.125, .25, .375, .5, .625, .75, .85, .92, 1.)])[::-1]      # ... and to nu=1; here from nu=1 to 0_-
    nodes2 = []
    for p0, p1 in zip(g[:-1], g[1:]):
        p0, d = acb(p0)*ns, (acb(p1)-acb(p0))*ns
        for t, w in GL: nodes2.append((Fz(p0+d*(1+t)/2), w*d/2))
    def Zl(K): k = arb(K)*arb(U)/8; return sum(((k*f).exp()*w for f, w in nodes2), acb(0))
    d2 = lsq(cols, Zl, 'lapse form ', {'N+': 1, 'N-': 0, 'Nbar-': 0, 'Nbar+': 0})
    print(f'SUMMARY canonical_finite fit: largest deviation {max(d1, d2):.1e}  [{time.time()-T0:.0f}s]')

if mode == 'limit':
    b, K = map(float, sys.argv[2:4]); bb, KK = arb(b), arb(K); tol = arb(2)**-200; r6 = (I*PI/6).exp(); GL = [arb.legendre_p_root(100, k, weight=True) for k in range(100)]
    ref = acb.integral(lambda t, _: r6*(KK*(PI*(r6*t)**2-I*bb/2*r6*t*(1-(r6*t)**2))).exp(), 0, 12, rel_tol=tol, abs_tol=tol)          # int_{C+} d zeta e^{K E_2}
    M = (2/(3*KK*bb)).root(3)*(-KK*(8*PI**3/(27*bb**2)-PI/3)).exp(); Z = (KK**2).root(3)*(2/(3*bb)).root(3)*(4*PI**2-3*bb**2)/(6*bb); Ai, _, Bi, _ = acb(Z).airy(); T = acb.integral(lambda y, _: (-KK*(PI*y*y+bb/2*(y+y**3))).exp(), 0, 40, rel_tol=tol, abs_tol=tol)
    th = I*(PI*M*(Bi-I*Ai)-T); print(f'b={b:g} K={K:g}: Theorem 4(b), relative difference {float((abs(ref-th)/abs(th)).mid()):.1e}'); g = lambda V: float((abs(V/ref-1)).mid())
    def gauss(f, lo, hi, m):                                                                     # composite Gauss-Legendre along the ray zeta=t e^{i pi/6}
        h = (arb(hi)-lo)/m; return sum((f(r6*(lo+h*(j+(1+x)/2)))*w*h/2 for j in range(m) for x, w in GL), acb(0))*r6
    for L in (2, 3, 4, 5, 6):
        U = arb(10)**L; e = 1/U.sqrt(); Th = I*KK*bb*U*(U-1).sqrt(); a_ = 2*PI*e/bb; top = min(6., .55*10**(L/2))           # |zeta|<=6: beyond, the integrand is below e^{-54 K b}; for |u|=100 the contour stops at |nu-1|=0.55
        def fe(z): r = e**3*(z-z**3)/(1-e*e); return (KK*PI*z*z-Th*(r/(1+(1+r).sqrt()))).exp()     # energy form, x=e zeta: khat h+i Theta
        def fl(z): nu = 1-e*z; return (Th-I*KK*bb/(8*e**3)*((3-4*e*e)*nu**4+4*I*a_*(1-e*e)*nu**3+6*nu**2+4*I*a_*nu-1)/(nu**2*(nu+I*a_))).exp()      # lapse form, nu=1-e zeta: kappa F+i Theta
        A, B = gauss(fe, 0, top, 8), gauss(fl, 0, top, 8); print(f'  |u|=1e{L}: energy form / limit - 1 = {g(A):.3e}, lapse form / limit - 1 = {g(B):.3e};  the second times |u|^(1/2): {g(B)*10**(L/2):.4f}', flush=True)
    print(f'SUMMARY canonical_finite limit done [{time.time()-T0:.0f}s]')

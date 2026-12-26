#!/usr/bin/env python3
"""Theorems 1(b), 2 and 4(d): the no-boundary contour that Fanaras and Vilenkin (arXiv:2112.00919) choose at Lambda>0, a closed contour C_0 around zero lapse, against the continued AdS cycles.
(The identity of Theorem 1(b) itself is tested in verify_continuation.py, in referee_ode.py and in quick_check.py.)
b=R1/R2, u=R2^2/l^2 (dS: u=-|u|), kappa=R2^2/(8 G hbar)=K|u|/8, eps=|u|^{-1/2}, nu=n/eps, a=2 pi eps/b, n_p=2 pi i/(ub).
modes: exact           (sympy) their action is kappa F of (1); their saddles N_1, N_2 have r_+=R2; the identities behind the two inequalities of the proof
       flow part n     (double precision) intersection numbers of a small circle around n=0 with the ascent curves: dS with |u|>4/3, dS with 1/3<|u|<4/3 where N_+ is complex, AdS
       circle |u| b K  (ball arithmetic) the integral over the circle |n|=|n_p|/2 itself against -2 Re Z_n+2 Re X, and for their measure against twice the real part over the contour through N_+
       fit |u| b K0    no flows: the integral at 24 values of K fitted to the asymptotic series of all five saddles
       limit b K       |u|->infinity for any b: the closed-contour integral against 2 pi M [Ai(Z) cos Theta+Bi(Z) sin Theta] of Theorem 2
       other           the other closed contours at |u|>4/3: around n_p, and around both singularities
       bent            the AdS contour that bends back to zero lapse, from 0_- through Re n>0 to 0_+: saddle content in AdS, where it differs from DHL's contour C_R only by saddles with Re r_+<0 on the second energy branch, and after continuation
       small |u| b     |u|<4/3: there the difference of the two continuations is minus the integral around n_p, not the one around n=0"""
import sys, math, cmath, time
mode = sys.argv[1]; T0 = time.time()

if mode == 'exact':
    import sympy as sp
    ok = []
    def chk(name, E):
        r = bool(E) if isinstance(E, (bool, sp.logic.boolalg.BooleanAtom)) else sp.simplify(sp.expand(sp.together(E))) == 0
        ok.append(r); print(('PASS ' if r else 'FAIL ')+name, flush=True)
    A, B, H, N, y, a, e, th, uF, NN = sp.symbols('A B H N y a e theta uF NN', positive=True); n = sp.symbols('n'); I, pi = sp.I, sp.pi; P = -sp.Rational(1, 2)
    SE = lambda N: pi*N/3*(H**2*B**2-3)-pi/N*A**2*B**2-pi*B**2/(4*N**2)*(A**2+H**2*N**2/3)**2/(2*P+H**2*N/3)          # their action with B'=0, P_A'=-1/2; A: radius of S^1, B: radius of S^2, H^2=Lambda, G=hbar=1
    F = lambda n, u, b: I*b*((3*u+4)*u*b*n**4-8*pi*I*(u+1)*n**3-6*u*b*n**2+8*pi*I*n-b)/(n**2*(u*b*n-2*pi*I))
    b, u = 2*pi*A/B, -B**2*H**2/3
    chk('-S_E(N=i A B n) = kappa F(n) with b=2 pi A/B, u=-R2^2/L^2=-(HB)^2/3, kappa=B^2/8', -SE(I*A*B*n)-B**2/8*F(n, u, b))
    chk('their singularity N=3/H^2 is n_p', I*A*B*(2*pi*I/(u*b))-3/H**2)
    dS = sp.numer(sp.together(sp.diff(SE(N), N).subs(B, 1/H).subs(A, sp.sqrt(uF)/H).subs(N, NN/H**2)))
    chk('at R2=1/H, i.e. |u|=1/3, the saddles are the roots of (N^2-2N+u)(N^3-4N^2-3Nu+6u) (their equation)', sp.rem(sp.Poly(sp.expand(dS), NN), sp.Poly(sp.expand((NN**2-2*NN+uF)*(NN**3-4*NN**2-3*NN*uF+6*uF)), NN)).is_zero)
    b0 = lambda n, u, b: -b*(1+u*n**2)/(2*n*(u*b*n-2*pi*I)); q = sp.symbols('q', positive=True); n12 = [(1+s*I*q)/(H**2*I*A*B) for s in (1, -1)]                                     # q^2=uF-1
    chk('their N_1, N_2 have horizon radius r_+=R2=1/H (positive), i.e. they are N_+ and its time reverse', all(sp.simplify((b0(m, u, b)-1).subs(B, 1/H).subs(A, sp.sqrt(1+q**2)/H)) == 0 for m in n12))
    chk('   and -S_E=pi/H^2 there (G=hbar=1), half the Nariai entropy', all(sp.simplify((-SE(I*A*B*m)-pi/H**2).subs(B, 1/H).subs(A, sp.sqrt(1+q**2)/H)) == 0 for m in n12))
    chk("their measure b'/(N sqrt(H^2 N-3)) is const (1+u n^2)/(n^2 (n-n_p)^{3/2})", sp.diff(sp.simplify((b0(n, u, b)*B/(I*A*B*n))**2/(H**2*I*A*B*n-3)/((1+u*n**2)**2/(n**4*(n-2*pi*I/(u*b))**3))), n))
    U, bb, x, z = sp.symbols('U bb x z', real=True); nn = x+I*z
    chk('F(-conj n)=conj F(n) for real u', sp.simplify(sp.expand_complex(sp.together(F(-sp.conjugate(nn), U, bb)-sp.conjugate(F(nn, U, bb))))))
    PP = lambda v: (3-4*e**2)*v**4+4*I*a*(1-e**2)*v**3+6*v**2+4*I*a*v-1; R = lambda v: PP(v)/(v**2*(v+I*a))
    chk('kappa F=-(iKb/8 eps^3) R(nu), kappa=K/(8 eps^2)', sp.simplify(F(e*n, -1/e**2, 2*pi*e/a)/(8*e**2)+I*(2*pi*e/a)/(8*e**3)*R(n)))
    s = sp.sin(th); v = sp.exp(I*th); num = sp.expand(PP(v)*(sp.exp(-I*th))**2*(sp.exp(-I*th)-I*a)); den = 1+a**2+2*a*s
    chk('|nu|=1: |nu+ia|^2 Im R=-4 sin^3-4 eps^2(1+a^2) sin-4a(1+2 eps^2) sin^2, negative for 0<theta<pi', sp.simplify((sp.im(sp.expand_complex(num))+4*s**3+4*e**2*(1+a**2)*s+4*a*(1+2*e**2)*s**2).rewrite(sp.exp).expand()))
    chk('   with |nu+ia|^2=1+a^2+2a sin', sp.simplify((sp.expand((v+I*a)*(sp.exp(-I*th)-I*a))-den).rewrite(sp.exp).expand()))
    chk('nu=iy: kappa F=(Kb/8 eps^3) P/(y^2(y+a))', sp.simplify(-I*R(I*y)-PP(I*y)/(y**2*(y+a))))
    chk('   and P=-1-3y^2-(1-y^2)(3y^2+4ay)-4 eps^2 y^3(y+a), negative for 0<y<=1', sp.expand(PP(I*y)+1+3*y**2+(1-y**2)*(3*y**2+4*a*y)+4*e**2*y**3*(y+a)))
    chk('n_s=eps is nu=1, where Re kappa F=0', sp.simplify(sp.im(sp.expand_complex(R(sp.Integer(1))))))
    Ai, Bi, Th = sp.symbols('Ai Bi Theta', real=True); rot = sp.exp(-I*Th)                                    # Theorem 2, in units of pi M N
    ZL, ZR = 2*Ai*rot, I*(Bi-I*Ai)*(rot-1/rot); goal = 2*(Ai*sp.cos(Th)+Bi*sp.sin(Th)); re_ = lambda z: sp.expand(sp.expand_complex(z)); cj = sp.conjugate
    chk('Theorem 2: Z(l->iL)-Z(l->-iL)=Z_L+conj(Z_R)=Z_R+conj(Z_L)=2 Re of the real cycle=2 pi M [Ai cos Theta+Bi sin Theta]', all(sp.simplify(re_(q-goal)) == 0 for q in (ZL+cj(ZR), ZR+cj(ZL), (ZL+ZR)/2+cj((ZL+ZR)/2))))
    print(f'SUMMARY no_boundary exact: {sum(ok)} of {len(ok)} checks passed')

elif mode == 'flow':
    import numpy as np
    from pl import Model, thimbles, intersect
    part, nparts = int(sys.argv[2]), int(sys.argv[3]); pi = np.pi; bc = 2*pi/math.sqrt(3); bs = (bc*1.0001, 3.7, 4., 4.5, 6., 9., 20.)
    grid = [('dS', U, b) for U in (1.335, 1.36, 1.5, 2., 3., 5., 10., 30., 100., 300.) for b in bs]+[('mid', U, b) for U in (.36, .5, .8, 1.1, 1.3) for b in (bc*1.0001, 4.5, 6.5, 9., 20.) if U > .4 or b > 6]+[('AdS', U, b) for U in (.3, 1., 3., 10., 100.) for b in (.5, 1.5, 2.5)]
    class Tilted(Model):
        """exponent times e^{i d}: moves off the Stokes line on which the AdS saddles lie for real kappa"""
        def __init__(m, u, b, d): super().__init__(u, b); m.t = cmath.exp(1j*d)
        def F(m, n): return m.t*super().F(n)
        def dF(m, n): return m.t*super().dF(n)
    def name(z): return '5' if abs(z.imag) < 1e-7*abs(z) else ('N' if z.imag > 0 else 'Nbar')+('+' if z.real > 0 else '-')
    good = {'dS': [0, 0], 'mid': [0, 0], 'AdS': [0, 0]}
    for kind, U, b in grid[part::nparts]:
        good[kind][1] += 1; m = Model(-U if kind != 'AdS' else U, b); r = .5*min([abs(m.np_)]+[abs(s) for s in m.saddles]); C = r*np.exp(1j*(np.linspace(0, 2*pi, 1201)+.013)); C[-1] = C[0]
        if kind == 'AdS':
            res = []
            for d in (.03, -.03):
                t = Tilted(U, b, d); bh = sorted((m.horizon(s).real, s) for s in t.saddles if abs(s.real) < 1e-9*abs(s) and s.imag < 0 and 0 < m.horizon(s).real < 1); assert len(bh) == 2
                res.append(tuple(abs(intersect(C, thimbles(t, s)['K'])) for x, s in bh))
            g = res == [(1, 0), (1, 0)]; txt = f'(small, large) black hole {res[0]}, {res[1]} for the two tilts of the phase'
        else:
            res = {}; st = False; k = 0
            for s0 in m.saddles:
                t = thimbles(m, s0); nm = name(m.horizon(s0)*math.sqrt(U)); c = abs(intersect(C, t['K'])); st |= nm in ('N+', 'Nbar+') and any(q[0] in ('saddle', 'maxit') for q in t['Kends'])
                if nm == '5': k = max(k, c)                                                       # for |u|<4/3 there are three real saddles
                else: res[nm] = c
            g = not st and k == 0 and res.get('N+') == 1 and res.get('Nbar+') == 1 and not res.get('N-', 0) and not res.get('Nbar-', 0); txt = f'{res}  real saddles {k}'
        good[kind][0] += g; print(f'{kind:3s} |u|={U:7.3f} b={b:7.4f}  {txt}  {"ok" if g else "NOT AS CLAIMED"}', flush=True)
    print('SUMMARY no_boundary flow: '+', '.join(f'{t} {good[k][0]} of {good[k][1]}' for k, t in (('dS', 'dS |u|>4/3'), ('mid', 'dS 1/3<|u|<4/3'), ('AdS', 'AdS')))+f'  [{time.time()-T0:.0f}s]')

elif mode == 'other':
    import numpy as np
    from pl import Model, thimbles, intersect
    pi = np.pi; bc = 2*pi/math.sqrt(3); good = 0; pts = [(1.4, 3.7), (1.5, 9.), (2., 4.5), (3., 5.), (3., 20.), (10., 3.7), (10., 6.), (30., 4.), (100., 8.)]
    def name(z): return '5' if abs(z.imag) < 1e-7*abs(z) else ('N' if z.imag > 0 else 'Nbar')+('+' if z.real > 0 else '-')
    for U, b in pts:
        m = Model(-U, b); p = m.np_; r = .5*min([abs(p)]+[abs(s-p) for s in m.saddles]); big = 1.6*max([abs(p)]+[abs(s) for s in m.saddles]); t = np.linspace(0, 2*pi, 2401)+.013; loops = {'n_p': p+r*np.exp(1j*t), 'both': big*np.exp(1j*t)}; res = {k: {} for k in loops}
        for s0 in m.saddles:
            th = thimbles(m, s0)
            for k, C in loops.items(): C = C.copy(); C[-1] = C[0]; res[k][name(m.horizon(s0)*math.sqrt(U))] = abs(intersect(C, th['K']))
        g = res['n_p'] == {'N+': 1, 'N-': 1, 'Nbar-': 1, 'Nbar+': 1, '5': 0} and res['both'] == {'N+': 0, 'N-': 1, 'Nbar-': 1, 'Nbar+': 0, '5': 0}; good += g
        print(f'|u|={U:5.1f} b={b:6.3f}: around n_p {dict(sorted(res["n_p"].items()))}; around both {dict(sorted(res["both"].items()))}  {"ok" if g else "NOT AS CLAIMED"}', flush=True)
    print(f'SUMMARY no_boundary other: {good} of {len(pts)} points  [{time.time()-T0:.0f}s]')

elif mode == 'bent':
    import numpy as np
    from pl import Model, thimbles, intersect
    pi = np.pi; bc = 2*pi/math.sqrt(3); arc = lambda r: np.concatenate([-1j*r*np.linspace(0, 1, 60), r*np.exp(1j*(np.linspace(-pi/2, pi/2, 1201)[1:]))*(1+1e-9), 1j*r*np.linspace(1, 0, 60)[1:]])
    def name(z): return '5' if abs(z.imag) < 1e-7*abs(z) else ('N' if z.imag > 0 else 'Nbar')+('+' if z.real > 0 else '-')
    good = [0, 0, 0]; dS = [(1.4, 3.7), (1.5, 9.), (2., 4.5), (3., 5.), (3., 20.), (10., 3.7), (10., 6.), (30., 4.), (100., 8.)]; AdS = [(1., 1.5), (3., 1.), (3., 2.5), (10., 1.5), (10., 3.), (100., 2.)]
    for U, b in dS:                                                                              # the contour stays at |n|<|n_p| and ends at n=0, where F does not depend on u: it is not deformed by the continuation
        m = Model(-U, b); r = .5*min([abs(m.np_)]+[abs(s) for s in m.saddles]); c = {name(m.horizon(s)*math.sqrt(U)): abs(intersect(arc(r), thimbles(m, s)['K'])) for s in m.saddles}; g = c == {'N+': 1, 'N-': 0, 'Nbar-': 0, 'Nbar+': 0, '5': 1}; good[0] += g
        print(f'dS  |u|={U:5.1f} b={b:6.3f}: {dict(sorted(c.items()))}  {"ok" if g else "NOT AS CLAIMED"}', flush=True)
    for U, b in AdS:
        out = []; k = 3.*U/8; M = Model(U, b); big = min((s for s in M.saddles if abs(s.real) < 1e-9*abs(s) and s.imag < 0 and M.horizon(s).real < 1), key=lambda s: -M.horizon(s).real)      # K=l^2/(G hbar)=3; the large black hole
        for d in (.03, -.03):                                                                    # two tilts of the phase of 1/G, off the Stokes line of the real AdS saddles
            class T(Model):
                def F(m, n): return cmath.exp(1j*d)*super().F(n)
                def dF(m, n): return cmath.exp(1j*d)*super().dF(n)
            m = T(U, b); r = .5*min([abs(m.np_)]+[abs(s) for s in m.saddles]); top = 40*max([abs(m.np_)]+[abs(s) for s in m.saddles]); w = .5*min([.6]+[abs(cmath.phase(s/1j)) for s in m.saddles if abs(s.real) > 1e-9*abs(s)])
            CR = np.concatenate([-1j*r*np.linspace(0, 1, 60), r*np.exp(1j*np.linspace(-pi/2, pi/2-w, 900)[1:]), np.geomspace(r, top, 1500)[1:]*np.exp(1j*(pi/2-w)), top*np.exp(1j*np.linspace(pi/2-w, pi/2, 90)[1:])])
            for s in m.saddles: K = thimbles(m, s)['K']; out.append((s, abs(intersect(arc(r), K)), abs(intersect(CR, K))))
        same = all(x == y == 1 for s, x, y in out if abs(s-big) < 1e-9*abs(s)); diff = [s for s, x, y in out if x != y]; g = same and bool(diff) and all(M.horizon(s).real < 0 for s in diff); good[1] += g
        rel = max(k*M.F(s).real for s in diff)-k*M.F(big).real; size = -2*8*k*b*math.sqrt(1+U); h = .8 < rel/size < 1.45; good[2] += h
        print(f'AdS u={U:5.1f} b={b:6.3f}: large black hole 1 in both contours for both tilts: {same}; the contours differ by saddles with Re r_+/R2 = {", ".join(sorted({"%.3f" % M.horizon(s).real for s in diff}))}; their relative size at K=3 is exp({rel:.2f}); -2 (R2^2/G hbar) b sqrt(1+u)={size:.2f}  {"ok" if g and h else "NOT AS CLAIMED"}', flush=True)
    print(f'SUMMARY no_boundary bent: dS {good[0]} of {len(dS)}, AdS saddles {good[1]} of {len(AdS)}, AdS size of the difference {good[2]} of {len(AdS)}  [{time.time()-T0:.0f}s]')

elif mode == 'small':
    import numpy as np
    U, b = float(sys.argv[2]), float(sys.argv[3]); pi = np.pi; X, W = np.polynomial.legendre.leggauss(40); PAN = 400; tt = (np.arange(PAN)[:, None]+(1+X)/2)/PAN; eps, rp = U**-.5, 2*pi/(U*b); r1 = .5*min(eps, rp); k = .02*U
    def F(n, u): return 1j*b*((3*u+4)*u*b*n**4-8j*pi*(u+1)*n**3-6*u*b*n**2+8j*pi*n-b)/(n**2*(u*b*n-2j*pi))
    def integ(C, u):
        s = 0
        for p, q in zip(C[:-1], C[1:]):
            r = p[0]+(q[0]-p[0])*tt; e = np.exp(1j*(p[1]+(q[1]-p[1])*tt)); x = k*F(r*e, u); s += np.sum(W/2/PAN*((q[0]-p[0])+1j*r*(q[1]-p[1]))*e*np.exp(np.where(x.real > -600, x, -600+0j)))
        return s
    def contour(side, phi):
        """from 0_- to infinity, n_p (angle pi/2+phi) passed on the left (L) or right (R); the end follows the valley pi/2-arg(3u+4), which comes back to pi/2 for |u|<4/3"""
        a = 3*pi/2 if side == 'L' else -pi/2; t = pi/2+phi+(.6 if side == 'L' else -.6); q = 4+3*U*np.exp(-1j*phi); v = pi/2-np.angle(q); R = 2*max(eps, rp); s = a+np.sign(t-a)*.6; z = 1e-3*r1; m = max(eps, r1)
        return ([(z, a), (r1, a), (r1, t), (m, t)] if abs(t-a) <= .6 else [(z, a), (r1, a), (r1, s), (m, s), (m, t)])+[(R, t), (2*R, v), (2*R+60/(k*b*abs(q)), v)]
    phis = np.minimum(pi*(1-(1-np.linspace(0, 1, 81))**1.5), pi-1e-12); end = {}; worst = 0
    for side in 'LR':
        for o, n in zip(phis[:-1], phis[1:]): u = U*np.exp(-1j*n); x, y = integ(contour(side, o), u), integ(contour(side, n), u); worst = max(worst, abs(x-y)/abs(y))
        end[side] = y
    zero = integ([(r1, -pi/2+j*pi/4) for j in range(9)], -U); n = -1j*rp+.5*rp*np.exp(2j*pi*tt); pole = np.sum(W/2/PAN*1j*pi*rp*np.exp(2j*pi*tt)*np.exp(k*F(n, -U))); d = [end['L']+np.conj(end['R']), end['R']+np.conj(end['L'])]
    want, other = (zero, -pole) if U > 4/3 else (-pole, zero)
    print(f'|u|={U:g} b={b:g} K=0.16: largest mismatch along the path {worst:.1e}; Z(l->iL)-Z(l->-iL)={d[0].real:.10g} (C_L), {d[1].real:.10g} (C_R); closed contour around n=0: {zero.real:.10g}; around n_p: {pole.real:.10g}')
    dev = max(abs(q-want) for q in d)/abs(want); print(f'SUMMARY no_boundary small: difference of the paths = {"closed contour around n=0" if U > 4/3 else "minus closed contour around n_p"} to {dev:.1e}; relative distance to the other one {min(abs(q-other) for q in d)/abs(other):.1e}  [{time.time()-T0:.0f}s]')

elif mode == 'limit':
    from flint import acb, arb, ctx
    b, K = arb(sys.argv[2]), arb(sys.argv[3]); ctx.prec = 200; J = acb(0, 1); p = arb.pi(); bf, Kf = float(b), float(K); prev = None
    for U in (1e2, 3e2, 1e3, 3e3, 1e4):
        u = arb(-U); k = K*arb(U)/8; e = 1/arb(U).sqrt(); ef = U**-.5; a_ = 2*math.pi*ef/bf; tol = arb(2)**-80; f = lambda n: J*b*((3*u+4)*u*b*n**4-8*p*J*(u+1)*n**3-6*u*b*n**2+8*p*J*n-b)/(n*n*(u*b*n-2*p*J))
        # 0_- , then to nu=1 along the ray arg(1-nu)=-pi/6 ... (the ray C_+ in zeta), then the unit circle to nu=i, then 0_+; the left half is the mirror image: Psi=2 Re
        z1 = .5-1j/(2*math.sqrt(3)); r0 = max(.25, 1.15*a_); import numpy as np
        g = [-1j*(2*a_/3)*1.35**(-j) for j in range(22, -1, -1)]; tau = 4*a_**3/27
        while abs(g[-1]) < r0: tau *= 1.12; z = [z for z in np.roots([1, 1j*a_, 0, 1j*tau]) if z.real > 1e-12]; g.append(complex(min(z, key=lambda w: abs(w-g[-1]))))
        P = g+[g[-1]+(z1-g[-1])*j/8 for j in range(1, 9)]+[z1+(1-z1)*(1-2.**-j) for j in range(1, 14)]+[1.]+[cmath.exp(1j*t) for t in [2.**-j for j in range(12, -1, -1)]+[1.3]]+[1j*1.25**(-j) for j in range(0, 34)]; s = acb(0)
        for x, y in zip(P[:-1], P[1:]): x, y = acb(x)*e, acb(y)*e; s += (y-x)*acb.integral(lambda t, _: (k*f(x+t*(y-x))).exp(), 0, 1, rel_tol=tol, abs_tol=tol, eval_limit=10**6)
        psi = 2*s.real; M = (2/(3*K*b)).root(3)*(-K*(8*p**3/(27*b*b)-p/3)).exp(); Z = K.root(3)**2*(2/(3*b)).root(3)*(4*p*p-3*b*b)/(6*b); Th = K*b*arb(U)*(arb(U)-1).sqrt(); nn = 1/(arb(U)*(arb(U)-1)).sqrt()
        A = acb(Z).airy(); pred = nn*2*p*M*(A[0].real*Th.cos()+A[2].real*Th.sin()); amp = nn*2*p*M*(A[0].real**2+A[2].real**2).sqrt(); d = float((abs(psi-pred)/amp).mid())
        print(f'b={bf:g} ({bf/(2*math.pi/math.sqrt(3)):.3f} b_c) K={Kf:g} |u|={U:g}: closed contour / N = {(psi/nn).str(10, radius=False)}, 2 pi M [Ai cos+Bi sin] = {(pred/nn).str(10, radius=False)}, difference / amplitude {d:.2e}, times |u|^(1/2) {d*math.sqrt(U):.3f}', flush=True); last = (d, prev); prev = d
    print(f'SUMMARY no_boundary limit: difference at |u|=1e4 {last[0]:.1e}  [{time.time()-T0:.0f}s]')

else:
    import numpy as np
    from flint import acb, arb, acb_series, acb_mat, ctx
    U, b, K0 = map(float, sys.argv[2:5]); J = acb(0, 1); PI = arb.pi; e = U**-.5; a_ = 2*math.pi*e/b
    def Fz(n): p = PI(); u, bb = arb(-U), arb(b); return J*bb*((3*u+4)*u*bb*n**4-8*p*J*(u+1)*n**3-6*u*bb*n**2+8*p*J*n-bb)/(n*n*(u*bb*n-2*p*J))
    def paths():
        """(from n_s to 0_- through N_+, as in the proof of Theorem 2; from n_s along the unit circle |nu|=1 to nu=i and down to 0_+), in nu"""
        r0 = max(.25, 1.15*a_); g = [-1j*(2*a_/3)*1.35**(-j) for j in range(22, -1, -1)]; tau = 4*a_**3/27
        while abs(g[-1]) < r0: tau *= 1.12; z = [z for z in np.roots([1, 1j*a_, 0, 1j*tau]) if z.real > 1e-9]; g.append(complex(min(z, key=lambda w: abs(w-g[-1]))))
        if a_ > 1: g = [-.45j*1.35**(-j) for j in range(22, -1, -1)]
        z1 = .5-1j/(2*math.sqrt(3)); g = (g+[g[-1]+(z1-g[-1])*j/8 for j in range(1, 9)]+[z1+(1-z1)*t for t in (.125, .25, .375, .5, .625, .75, .85, .92, 1.)])[::-1]
        return g, [cmath.exp(1j*t) for t in (0, .02, .05, .1, .2, .35, .55, .8, 1.05, 1.3)]+[1j*1.25**(-j) for j in range(0, 34)]
    if mode == 'circle':
        K = K0; rp = 2*math.pi/(U*b); r = rp/2; kf = K*U/8; top = kf*b*(6*U*b*r**2+8*math.pi*r+b+8*math.pi*abs(1-U)*r**3+abs(4-3*U)*U*b*r**4)/(r*r*math.pi)                       # bound for |kappa F| on the circle
        ctx.prec = int(300+3*top/math.log(2)); np_ = 2*PI()*J/(arb(-U)*arb(b)); k = arb(K)*arb(U)/8; meas = [lambda n: acb(1), lambda n: (1-arb(U)*n*n)/(n*n)*(1-n/np_).sqrt()/(1-n/np_)**2]
        def circle(M):
            t = [acb(0), acb(0)]
            for j in range(M):
                n = arb(r)*(2*PI()*J*(2*j+1)/(2*M)).exp(); w = (k*Fz(n)).exp()*n*(2*PI()*J/M); t = [q+w*m(n) for q, m in zip(t, meas)]
            return t
        M = int(4*top)+400; c1, c2 = circle(M), circle(int(1.25*M)); ctx.prec = 500; tol = arb(2)**-380
        def line(P): return [sum((acb.integral(lambda t, _: (k*Fz(p*e+t*(q-p)*e)).exp()*m(p*e+t*(q-p)*e), 0, 1, rel_tol=tol, abs_tol=tol, eval_limit=10**6)*((q-p)*e) for p, q in zip([acb(z) for z in P[:-1]], [acb(z) for z in P[1:]])), acb(0)) for m in meas]
        pz, px = paths(); Zn, X = line(pz), line(px); rel = lambda x, y: max(1e-300, float((abs(x-y)/abs(y)).upper()))
        out = [(rel(c1[i], c2[i]), rel(c2[i], acb(2)*(X[i]-Zn[i]).real)) for i in (0, 1)]                        # both measures are real under n -> -conj n: (1-n/n_p) -> its conjugate
        re = lambda z: float(z.real.mid()); L = (math.pi/2+1)*e
        print(f'|u|={U:g} b={b:g} K={K:g}: circle |n|=|n_p|/2 with {M} and {int(1.25*M)} points agree to {out[0][0]:.1e}, {out[1][0]:.1e} (mu=1; their measure)')
        print(f'   circle against 2 Re int over (0_- -> n_s -> 0_+): relative difference {out[0][1]:.1e}, {out[1][1]:.1e}')
        print(f'   mu=1: circle {re(c2[0]):.6e}; -2 Re Z_n {-2*re(Zn[0]):.6e}; 2 Re X {2*re(X[0]):.3e}, bound {2*L:.3e}: {"within the bound" if abs(2*re(X[0])) <= 2*L else "BOUND VIOLATED"}')
        print(f'SUMMARY no_boundary circle: largest difference {max(max(o) for o in out):.1e}  [{time.time()-T0:.0f}s]')
    else:
        ctx.prec = 360; M = 26; ctx.cap = 2*M+6; NN = 120; GL = [arb.legendre_p_root(NN, j, weight=True) for j in range(NN)]; KS = [K0*(1+1.5*j/23) for j in range(24)]; bb = arb(b)
        def saddle_data(n):
            """coefficients a_m of e^{k F0} k^{-1/2} sum a_m k^-m (series reversion)"""
            G = Fz(acb_series([n, 1])); g = acb_series([-2*G[i+2] for i in range(2*M+3)]).sqrt(); x = acb_series([0]+[g[i] for i in range(2*M+3)]).reversion(); a = []; dd = arb(1)
            for m in range(M+1): a.append((2*m+1)*x[2*m+1]*dd*(2*PI()).sqrt()); dd *= 2*m+1
            return G[0], a
        def series(v, a, k):
            t = [(c/k**m).mid() for m, c in enumerate(a)]; z = [float(abs(q).mid()) for q in t]; m = min(range(1, len(z)-1), key=lambda m: max(z[m], z[m+1])); return (k*v).exp()*sum(t[:m+1], acb(0))/k.sqrt()
        N = np.array([1j*b*(4-3*U)*(-U)*b, 1j*b*(-8j*np.pi*(1-U)), 1j*b*(6*U*b), 1j*b*8j*np.pi, -1j*b*b]); D = np.array([-U*b, -2j*np.pi, 0, 0]); cols = {}
        for n in np.roots(np.polysub(np.polymul(np.polyder(N), D), np.polymul(N, np.polyder(D)))):
            if abs(n) < 1e-9: continue
            n = acb(complex(n))
            for _ in range(9): S = Fz(acb_series([n, 1])); n = (n-S[1]/(2*S[2])).mid()
            z = complex((bb*(1-arb(U)*n*n)/(4*PI()*J*n+2*arb(U)*bb*n*n)).mid())*math.sqrt(U); nm = '5' if abs(z.imag) < 1e-9 else ('N' if z.imag > 0 else 'Nbar')+('+' if z.real > 0 else '-'); v, a = saddle_data(n)
            if nm in ('N+', 'Nbar+') and complex(a[0].mid()).real < 0: a = [-t for t in a]           # C_0 counter-clockwise: Re n increases through N_+ and through its mirror image
            cols[nm] = (v, a)
        pz, px = paths(); nodes = []
        for P, sg in ((pz, -1), (px, 1)):
            for p, q in zip(P[:-1], P[1:]):
                p, d = acb(p)*e, (acb(q)-acb(p))*e
                for t, w in GL: nodes.append((Fz(p+d*(1+t)/2), w*d*sg/2))
        lab = [l for l in cols if l != '5' or float(cols[l][0].real.mid())*KS[0]*U/8 > -60]; rows = []; y = []
        for K in KS:
            k = arb(K)*arb(U)/8; r = [series(*cols[l], k).mid() for l in lab]; m = max((abs(t).mid() for t in r), key=lambda t: float(t.log().mid())); rows.append([(t/m).mid() for t in r]); y.append((acb(2)*sum(((k*g).exp()*w for g, w in nodes), acb(0)).real/m).mid())
        X = acb_mat(len(KS), len(lab), [t for r in rows for t in r]); Hh = acb_mat(len(lab), len(KS), [X[i, j].conjugate() for j in range(len(lab)) for i in range(len(KS))]); n = (Hh*X).mid().solve((Hh*acb_mat(len(KS), 1, y)).mid()); c = {l: complex(n[i, 0].mid()) for i, l in enumerate(lab)}
        want = {'N+': 1, 'N-': 0, 'Nbar-': 0, 'Nbar+': 1, '5': 0}; dev = max(abs(c[l]-want[l]) for l in lab)
        print(f'dS |u|={U:g} b={b:g}, K in [{K0:g},{2.5*K0:g}]: '+'  '.join(f'n({l})={c[l].real:+.6f}{c[l].imag:+.6f}i' for l in lab)+('' if '5' in lab else '   (the fifth saddle is too light to be seen)'))
        print(f'SUMMARY no_boundary fit: largest deviation {dev:.1e}  [{time.time()-T0:.0f}s]')

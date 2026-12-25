#!/usr/bin/env python3
"""Checks for section 12.7 (Theorem L) and the last part of Theorem K(d).
  exact    computer algebra: (12.24) from (11.4); the differential equation of the kernel K=rho^4 P_n(x), for all n, and its boundary values; (12.27), (12.26); the integrals of section 12.8 for l>=3;
           the Beta-function formula in the proof of Theorem K(d) (n=0..8, all w) and its agreement with (13.5)
  jacobi   the exact relations (12.19), (12.20) and (gamma) for metrics -(1-k11)du^2-2du dr+2V_A du dx^A+G_AB dx^A dx^B with random functions k11, V, G (50 digits)
  formula  the solution formula (12.25) for l=2..10, for exact test functions (relative error)
  source   the nonlinear Bondi-Sachs metric of bondi_series.py with radiation: (12.21), i.e. r^7 P_gbar Psi_0 -> 4 eth'(sigma^0 Psi_1^0), also after changes of coordinates;
           convergence of r^7 P_gbar psi with the order that belongs to z0=7/2 (Lemma 12.5(iv))
  proj N   (12.23) for the same metric: the l=2 component of the limit A of r^7 P_gbar psi equals d_u B_m; Gauss-Legendre quadrature with N nodes in cos(theta)
  gain     the gain of one power for l>=3 by the orthogonality (12.26): source r^-7 A(u) against r^(-6.5) A(u)
usage: check_W_homogeneous.py exact | jacobi | formula | source | proj N | gain"""
import sys, time
t0 = time.time(); what = sys.argv[1] if len(sys.argv) > 1 else ''
def done(ok=True):
    assert ok, 'FAILED'
    print('ALL OK   (%.0f s)' % (time.time()-t0))

def exact():
    import sympy as sp, mpmath as mp
    u, v, U, V, r, s, w = sp.symbols('u v U V r s w', positive=True); ok = True
    # (12.24): psi=Om(u,r) r^-5 times 2Y_lm, eth ethbar -> -(l+2)(l-1)
    Om = sp.Function('Om')(u, r); l = sp.Symbol('l'); psi = Om/r**5; n = l-2
    P = sp.diff(r**4*(2*sp.diff(r*psi, u)-sp.diff(r*psi, r)), r)/(2*r**5)+(l+2)*(l-1)*psi/(2*r**2)
    Xp = r*sp.diff(psi, r)+5*psi; lhs = sp.diff(Xp, u)-sp.diff(Xp, r)/2                       # d_u at fixed v=u+2r
    e = sp.simplify(sp.expand(lhs-r*P+n*(n+5)/(2*r)*psi)); print('(12.24):', e); ok &= e == 0
    # kernel; (u,v) = point of integration, (U,V) = point of evaluation
    x = 1-2*(U-u)*(V-v)/((V-U)*(v-u)); rp = (v-u)/2; rho = (v-U)/2
    # K=rho^4 P(x), P any solution of the Jacobi equation (1-x^2)P''+(4-6x)P'+n(n+5)P=0:  d_v(r^-4 d_u K)+n(n+5)/4 r^-6 K = lam*(Jacobi equation), lam=rho^4/(4 r^6)
    lam = rho**4/(4*rp**6); a = sp.simplify(sp.diff(x, u)*sp.diff(x, v)*rho**4/rp**4-lam*(1-x**2)); b = sp.simplify(sp.diff(rho**4*sp.diff(x, u)/rp**4, v)-lam*(4-6*x)); y = sp.Symbol('y')
    je = [sp.expand((1-y**2)*sp.diff(q, y, 2)+(4-6*y)*sp.diff(q, y)+k*(k+5)*q) for k in range(9) for q in [sp.jacobi(k, 0, 4, y)]]
    bd = [sp.simplify(q) for q in (x.subs(v, V)-1, x.subs(u, U)-1, x.subs(v, U)+1)]
    print('kernel: coefficients of P\'\' and P\' in d_v(r^-4 d_u K)+n(n+5)/4 r^-6 K minus rho^4/(4r^6)*(Jacobi equation): %s, %s;  Jacobi equation for P_n^(0,4), n=0..8: %s;  x-1 at v=V and at u=U, x+1 at v=U: %s' % (a, b, set(je), bd))
    ok &= a == b == 0 and set(je) == {0} and bd == [0, 0, 0] and all(sp.jacobi(k, 0, 4, 1) == 1 for k in range(9))
    S = (V-u)*(v-U)/((V-U)*(v-u)); e1 = sp.simplify((1+x)/2-S); e2 = sp.simplify(rho**4/rp**6-4*(V-U)**5/((V-u)**5*(U-u))*S**4*sp.diff(S, v)); e3 = sp.simplify(1/rp-2*((1-S)/(U-u)+S/(V-u)))
    print('(12.27):', e1, e2, e3); ok &= e1 == e2 == e3 == 0
    q = [sp.Poly(sp.expand(sp.jacobi(k, 0, 4, 2*s-1)), s) for k in range(9)]; mom = lambda k, f: sum(c*f(j) for (j,), c in q[k].terms())
    I0 = [mom(k, lambda j: sp.Rational(1, 5+j)) for k in range(9)]; I1 = [mom(k, lambda j: sp.Rational(1, 5+j)-sp.Rational(1, 6+j)) for k in range(9)]
    print('int s^4 P_n(2s-1) ds =', I0, '\nint s^4 (1-s) P_n(2s-1) ds =', I1); ok &= I0 == [sp.Rational(1, 5)]+[0]*8 and I1 == [sp.Rational(1, 30), -sp.Rational(1, 42)]+[0]*7
    # int s^(4+j) (1-s)^(w-6) ds = Gamma(5+j) Gamma(w-5)/Gamma(w+j); divide the asserted formula by Gamma(w-5)/Gamma(w)
    res = []
    for k in range(9):
        L = k+2; a = mom(k, lambda j: sp.factorial(4+j)/sp.rf(w, j)); b = sp.Integer(-1)**k/sp.factorial(k)*sp.factorial(L+2)*sp.prod([w-5-i for i in range(1, L-1)])*sp.prod([w+i for i in range(0, L-2)])**(-1)
        res.append(sp.simplify(sp.together(a-b)))                                               # Gamma(w-5)/Gamma(w-3-l)=(w-6)...(w-3-l),  Gamma(w)/Gamma(w+l-2)=1/(w)_(l-2)
    print('Beta-function formula, n=0..8, difference:', res); ok &= all(e == 0 for e in res)
    mp.mp.dps = 30; worst = 0
    for z in ('3.1', '3.4', '3.8', '4.3', '4.7', '4.95'):
        z = mp.mpf(z); W = z+2
        for L in range(2, 10):
            I = (-1)**L/mp.factorial(L-2)*mp.gamma(W-5)**2*mp.gamma(L+3)*mp.rgamma(W-3-L)/mp.gamma(W+L-2); a = (W-5)*(W-4)*(W-3)*(W-2)*2**W*(5-W)*I/32/(mp.factorial(L+2)/mp.factorial(L-2)/4)
            worst = max(worst, abs(a/(2**(z-1)*mp.gamma(z+1)*mp.gamma(L+2-z)/(mp.gamma(3-z)*mp.gamma(L+z)))-1))
    print('amplitude on scri from (13.11) against (13.5), l=2..9, six values of z0: largest relative difference', mp.nstr(worst, 3)); ok &= worst < 1e-25
    e = sp.simplify(sp.gammasimp(sp.Rational(5, 32)*24/((w-1)*(w-2)*(w-3)*(w-4)*(w-5))*(w-2)*(w-3)*(w-4)*(w-5)/6-sp.Rational(5, 8)/(w-1))); print('l=2, (13.4):', e); ok &= e == 0; done(ok)

def jacobi():
    import random; import mpmath as mp; from jets import J, riemann, sin, cos
    mp.mp.dps = 50; random.seed(5); ok = True
    for trial in range(3):
        c = [mp.mpf(random.randint(-40, 40))/100 for _ in range(60)]; p = [mp.mpf(random.randint(30, 90))/100 for _ in range(4)]; p[1] += 3; it = iter(c)
        def fun(z):                                                                              # random function of (u,r,x,y)
            a = [next(it) for _ in range(10)]; u, r, x, y = z; return sin(u*a[0]+x*a[1]+y*a[2]+a[3])*r*a[4]+cos(r*a[5]+x*a[6]-u*a[7])*a[8]+(1/r)*u*x*a[9]
        z = [J.var(p[i], i) for i in range(4)]; one = J(mp.mpf(1)); nul = J(mp.mpf(0)); r = z[1]
        k11, V1, V2, h1, h2, h3 = [fun(z) for _ in range(6)]; G = [[r*r*(one+h1*mp.mpf('0.3')), r*r*h3*mp.mpf('0.2')], [r*r*h3*mp.mpf('0.2'), r*r*(one*2+h2*mp.mpf('0.3'))]]
        M = [[k11-1, -one, V1, V2], [-one, nul, nul, nul], [V1, nul, G[0][0], G[0][1]], [V2, nul, G[1][0], G[1][1]]]; R = riemann(M)[0]; R0 = p[1]
        gg = [[G[a][b]/(r*r) for b in range(2)] for a in range(2)]; val = lambda A, f: mp.matrix([[f(A[a][b]) for b in range(2)] for a in range(2)])
        g0, g1, g2 = val(gg, lambda j: j.v), val(gg, lambda j: j.g[1]), val(gg, lambda j: j.h[1][1]); gi = g0**-1; Y = gi*g1/2; dY = (gi*g2-gi*g1*gi*g1)/2
        Rm = (gi/R0**2)*mp.matrix([[R[1][2+a][1][2+b] for b in range(2)] for a in range(2)])
        e1 = R0**2*dY+2*R0*Y+R0**2*Y*Y+R0**2*Rm                                                # (12.19)
        dV = mp.matrix([V1.g[1], V2.g[1]]); d2V = mp.matrix([V1.h[1][1], V2.h[1][1]]); RV = mp.matrix([R[1][0][1][2], R[1][0][1][3]])
        e2 = d2V/R0-dV/R0**2-(Y.T*dV)/R0+2*RV/R0                                               # (12.20)
        e3 = k11.h[1][1]/2-(dV.T*(gi/R0**2)*dV)[0]/4+R[1][0][1][0]                             # (gamma)
        m = max([abs(e1[i, j]) for i in range(2) for j in range(2)]+[abs(e2[0]), abs(e2[1]), abs(e3)]); sz = min(mp.norm(R0**2*Rm), mp.norm(RV), abs(R[1][0][1][0]))
        print('random metric %d: residual of (12.19), (12.20), (gamma): %s   (size of the curvature terms >= %s)' % (trial, mp.nstr(m, 3), mp.nstr(sz, 3))); ok &= m < 1e-40 and sz > 1e-4
    done(ok)

def formula():
    import numpy as np, sympy as sp, random
    from numpy.polynomial.legendre import leggauss
    from scipy.special import eval_jacobi
    u, v = sp.symbols('u v'); r = (v-u)/2; xg, wg = leggauss(60); random.seed(2); R = lambda: sp.Rational(random.randint(1, 9), random.randint(3, 11)); worst = 0
    for n in range(9):
        for Om in (r**(n+5)*(1+R()*u+R()*v*u+R()*v**2+R()*u**2*v), r**(n+5)*(1+R()*v)/(1+R()*u+v)**2):
            l = n+2; T, U, V = 1.0, 2.5, 4.5; psi = Om/r**5; X = 2*r*sp.diff(psi, v)+5*psi; f = (2*sp.diff(X, u)+(l+3)*(l-2)*psi/r)/(2*r)          # (12.24)
            X, f = [sp.lambdify((u, v), sp.factor(sp.simplify(q)), 'numpy') for q in (X, f)]
            vv = U+(V-U)*(xg+1)/2; wv = wg*(V-U)/2; uu = T+(U-T)*(xg+1)/2; wu = wg*(U-T)/2; ze = lambda a, b: (U-a)*(V-b)/((V-U)*(b-a))
            A = np.sum(wv*((vv-U)/2)**4*eval_jacobi(n, 0, 4, 1-2*ze(T, vv))*X(T, vv)); UU, VV = np.meshgrid(uu, vv, indexing='ij')
            B = np.sum(wu[:, None]*wv[None, :]*((VV-U)/2)**4*eval_jacobi(n, 0, 4, 1-2*ze(UU, VV))*(VV-UU)/2*f(UU, VV)); ex = float(Om.subs({u: U, v: V})); e = 0.5*(A+B)/ex-1; worst = max(worst, abs(e))
            print('l=%2d  r^5 psi = %.12g   data part %.6g, source part %.6g   relative error %.1e' % (l, ex, A/2, B/2, e))
    print('largest relative error %.1e' % worst); done(worst < 1e-10)

# ---- nonlinear Bondi-Sachs metric, used by 'source', 'proj' (and by check_X_order7.py nolog)
def setup():
    global mp, bs, J, sin, cos, cx, riemann, contract, adapted, half, s2, u0
    import mpmath as mp, bondi_series as bs
    from jets import J, sin, cos, cx, riemann, contract, adapted
    mp.mp.dps = 200; half = mp.mpf(1)/2; s2 = mp.sqrt(2); u0 = mp.mpf('0.7')
    bs.pG, bs.pB, bs.pW, bs.pV = bs.prep(bs.G, bs.KM), bs.prep(bs.B, bs.KM+2), bs.prep(bs.W, bs.KM+2), bs.prep(bs.V, bs.KM-2)
def metric(U, r, th):
    one = J(mp.mpf(1)); z = J(mp.mpf(0)); X = r**(-0.5); Y = cos(th); s = sin(th); upw = [one]; ypw = [one]
    for _ in range(bs.D): upw.append(upw[-1]*U)
    for _ in range(bs.E_): ypw.append(ypw[-1]*Y)
    g = bs.ev(bs.pG, upw, ypw, X)*s*s; b_ = bs.ev(bs.pB, upw, ypw, X); w = bs.ev(bs.pW, upw, ypw, X)*s; v = bs.ev(bs.pV, upw, ypw, X)
    f = lambda a_: a_.fn(mp.exp(a_.v), mp.exp(a_.v), mp.exp(a_.v)); e2b = f(b_*2); e2g = f(g*2); em = f(g*(-2))
    guu = -(v/r)*e2b+r*r*e2g*w*w; gur = -e2b; gut = -(r*r*e2g*w); return [[guu, gur, gut, z], [gur, z, z, z], [gut, z, r*r*e2g, z], [z, z, z, r*r*em*s*s]]
def psis(u_, r0, t_, change=None):                    # Psi_0..Psi_4 in the tetrad adapted to gbar (section 5.1)
    u, r, th = J.var(u_, 0), J.var(r0, 1), J.var(t_, 2); one = J(mp.mpf(1)); z = J(mp.mpf(0))
    if change is None: M = metric(u, r, th)
    else:
        (s, su, sr, st), (b, bu, br, bt) = change(u, r, th); M0 = metric(u-s, r, th-b); Jac = [[one-su, -sr, -st], [z, one, z], [-bu, -br, one-bt]]       # Bondi (U,R,TH)=(u-s,r,th-b)
        M3 = [[sum((Jac[a][i]*Jac[c][j]*M0[a][c] for a in range(3) for c in range(3)), z) for j in range(3)] for i in range(3)]; M = [M3[i]+[z] for i in range(3)]+[[z, z, z, M0[3][3]]]
    sn = sin(th); Rm = riemann(M)[0]; fr = [[z, one*half, z, z], [one, one*(-half), z, z], [z, z, 1/r, z], [z, z, z, 1/(r*sn)]]; Mb = [[-one, -one, z, z], [-one, z, z, z], [z, z, r*r, z], [z, z, z, r*r*sn*sn]]
    K = [[sum((fr[i][m]*fr[j][n]*(M[m][n]-Mb[m][n]) for m in range(4) for n in range(4)), z) for j in range(4)] for i in range(4)]; toc = lambda W_: [sum((cx(W_[a])*fr[a][m] for a in range(4)), z) for m in range(4)]
    l, n, m = [[c.v for c in toc(W_)] for W_ in adapted(K)]; mb = [mp.conj(c) for c in m]
    return [mp.re(p) for p in (contract(Rm, l, m, l, m), contract(Rm, l, n, l, m), contract(Rm, l, m, mb, n), contract(Rm, l, n, mb, n), contract(Rm, n, mb, n, mb))]
def rot(P):                                           # null rotation about n to Psi_1=0: psi and its parameter
    b = -P[1]/(3*P[2])
    for _ in range(60):
        F = P[1]+3*b*P[2]+3*b*b*P[3]+b**3*P[4]; d = F/(3*P[2]+6*b*P[3]+3*b*b*P[4]); b -= d
        if abs(d) < abs(b)*mp.mpf(10)**(-190): break
    return P[0]-6*b*b*P[2]-8*b**3*P[3]-3*b**4*P[4], b
def PG(F, u_, r0, t_):                                # the flat operator (11.4) on an axisymmetric function of spin weight 2, central differences
    h = mp.mpf(10)**-30; hr = r0*h; c = F(u_, r0, t_); rp, rm = F(u_, r0+hr, t_), F(u_, r0-hr, t_); up, um = F(u_+h, r0, t_), F(u_-h, r0, t_); tp, tm = F(u_, r0, t_+h), F(u_, r0, t_-h)
    fur = (F(u_+h, r0+hr, t_)-F(u_+h, r0-hr, t_)-F(u_-h, r0+hr, t_)+F(u_-h, r0-hr, t_))/(4*h*hr); fr = (rp-rm)/(2*hr); frr = (rp-2*c+rm)/hr**2; fu = (up-um)/(2*h); ft = (tp-tm)/(2*h); ftt = (tp-2*c+tm)/h**2
    G = 2*r0*fu-c-r0*fr; Gr = 2*fu+2*r0*fur-2*fr-r0*frr; ct = mp.cot(t_); return (4*G/r0+Gr)/(2*r0)-(ftt+ct*ft-2*c/mp.sin(t_)**2-2*ct**2*c)/(2*r0**2)
def etp(f, t, s): h = mp.mpf(10)**-30; return ((f(t+h)-f(t-h))/(2*h)+s*mp.cot(t)*f(t))/s2          # eth'=2^(-1/2) ethbar on spin weight s
def change(p):                                        # u -> u+r^-p a(u,theta), theta -> theta+r^-(p+1) c(u,theta)
    def ch(u, r, th):
        a = sin(u*2+0.3)*cos(th)+0.7; au = cos(u*2+0.3)*cos(th)*2; at = sin(u*2+0.3)*sin(th)*(-1); c = sin(u)*sin(th)*0.9; cu = cos(u)*sin(th)*0.9; ct = sin(u)*cos(th)*0.9; R = r**(-p); Q = r**(-p-1)
        return (R*a, R*au, R/r*a*(-p), R*at), (Q*c, Q*cu, Q/r*c*(-p-1), Q*ct)
    return ch
def test_a(arg):
    ch, r0, t_ = arg; ch = change(mp.mpf(ch)) if ch else None; sg = lambda t: mp.sin(t)**2*(1+mp.cos(t)/2)*(u0**2/7+u0/3+mp.mpf(1)/5)       # sigma^0
    return PG(lambda u, r, t: psis(u, r, t, ch)[0], u0, r0, t_)*r0**7, 4*etp(lambda t: sg(t)*psis(u0, r0, t, ch)[1]*r0**4, t_, 3)
def test_b(arg): r0, t_ = arg; return PG(lambda u, r, t: rot(psis(u, r, t))[0], u0, r0, t_)*r0**7
def test_c(arg):
    y, r0 = arg; t_ = mp.acos(y); A = []; dB = []; h = mp.mpf(10)**-30
    for r in (r0, r0/4):                              # the remainders are O(r^(-1/2)): 2 F(4r)-F(r)
        A.append(test_b((r, t_)))
        def B(u): f = lambda t: rot(psis(u, r, t)); c = f(t_); p, m = f(t_+h), f(t_-h); return 4*c[1]*r*((p[0]-m[0])/(2*h)+2*mp.cot(t_)*c[0])/s2*r**5
        dB.append((B(u0+h)-B(u0-h))/(2*h))
    return 2*A[0]-A[1], 2*dB[0]-dB[1]

def source():
    from multiprocessing import Pool
    setup(); t_ = mp.mpf('1.07'); R1, R2 = mp.mpf(10)**12, mp.mpf(10)**16; ok = True
    with Pool(2) as p:
        res = p.map(test_a, [(c, R, t_) for c in (None, '1.9', '1.6') for R in (R1, R2)], chunksize=1); b = p.map(test_b, [(mp.mpf(10)**k, t_) for k in (10, 14, 18)], chunksize=1)
    for k, (name, o) in enumerate((('Bondi coordinates', 1), ("u'=u+O(r^-1.9), theta'=theta+O(r^-2.9)", 0.9), ("u'=u+O(r^-1.6), theta'=theta+O(r^-2.6)", 0.6))):
        d = [abs(x-y) for x, y in res[2*k:2*k+2]]; q = float(-mp.log(d[1]/d[0])/mp.log(R2/R1)); print('%s: r^7 P Psi_0 = %s,  4 eth\'(sigma0 Psi1^0) = %s,  order of the difference %.4f' % (name, mp.nstr(res[2*k+1][0], 12), mp.nstr(res[2*k+1][1], 12), q))
        ok &= abs(q-o) < 0.02 and d[1] < 1e-8
    q = float(-mp.log(abs(b[1]-b[2])/abs(b[0]-b[1]))/mp.log(mp.mpf(10)**4)); print('r^7 P psi -> %s,  order of convergence %.4f (z0=7/2: 1/2)' % (mp.nstr(b[2], 12), q)); done(ok and abs(q-0.5) < 0.01)

def proj():
    from multiprocessing import Pool
    setup(); n = int(sys.argv[2]); mp.mp.dps = 60; nodes = mp.polyroots(mp.taylor(lambda t: mp.legendre(n, t), 0, n)[::-1], maxsteps=500, extraprec=500); wt = [2/((1-t*t)*mp.diff(lambda s: mp.legendre(n, s), t)**2) for t in nodes]; mp.mp.dps = 200
    with Pool(4) as p: val = p.map(test_c, [(y, mp.mpf(10)**16) for y in nodes], chunksize=1)
    A, B = [mp.fsum([w*(1-y*y)*v[i] for w, y, v in zip(wt, nodes, val)]) for i in (0, 1)]; e = abs(A-B)/abs(A)
    print('%d nodes: int A sin^2(theta) d cos(theta) = %s,  d_u of the same integral of 4 varsigma_0 eth\'psi^0 = %s,  relative difference %s;  largest |A| on the nodes %s' % (n, mp.nstr(A, 12), mp.nstr(B, 12), mp.nstr(e, 3), mp.nstr(max(abs(v[0]) for v in val), 6))); done(e < 1e-5)

def gain():
    import numpy as np
    from numpy.polynomial.legendre import leggauss
    from scipy.special import eval_jacobi
    xg, wg = leggauss(48); ok = True
    def cut(x): y = np.clip((x-0.25)*4, 1e-12, 1-1e-12); a = np.exp(-1/y); b = np.exp(-1/(1-y)); return a/(a+b)          # 0 for x<1/4, 1 for x>1/2
    def gl(P): return np.concatenate([(P[i]+P[i+1])/2+(P[i+1]-P[i])/2*xg for i in range(len(P)-1)]), np.concatenate([(P[i+1]-P[i])/2*wg for i in range(len(P)-1)])
    def psi(n, a, q, U, V, T=1.0):
        uu, wu = gl(np.unique(np.concatenate([np.geomspace(T, U/2, int(np.log2(U/2/T))+2), U-(U/2)*np.geomspace(1, 1e-6, 24), [U]]))); vv, wv = gl(U+(V-U)*np.concatenate([[0], np.geomspace(1e-5, 1, 18)]))
        uu = uu[:, None]; r = (vv-uu)/2; ze = (U-uu)*(V-vv)/((V-U)*(vv-uu)); f = r**(-q)*uu**(q-3-a)*cut(r/uu); return 0.5*np.sum(wu[:, None]*wv*((vv-U)/2)**4*eval_jacobi(n, 0, 4, 1-2*ze)*r*f)/((V-U)/2)**5
    print('source r^-q u^(q-3-a) for r>~u/4, a=6.5; exponent of the decay of psi_l at r=u (u=2^8..2^10, 2^10..2^12).  q=7: a+1=7.5;  q=6.5, no orthogonality: q-1=5.5')
    for n in (1, 2, 3, 4):
        e = {}
        for q in (7.0, 6.5): s = [psi(n, 6.5, q, U, 3*U) for U in (2.0**8, 2.0**10, 2.0**12)]; e[q] = [-np.log2(abs(s[i+1]/s[i]))/2 for i in (0, 1)]
        print('  l=%d:  q=7: %.3f, %.3f    q=6.5: %.3f, %.3f' % (n+2, *e[7.0], *e[6.5])); ok &= abs(e[7.0][1]-7.5) < 0.05 and abs(e[6.5][1]-5.5) < 0.05
    done(ok)

if __name__ == '__main__':
    if what not in ('exact', 'jacobi', 'formula', 'source', 'proj', 'gain'): sys.exit(__doc__)
    globals()[what]()

#!/usr/bin/env python3
"""Checks for Theorem 6 (bodies in tubes, case (a)), Sections 4.7-4.10 of solution.md. See also bar_pocket_check.py.

Symbolic (sympy):
 (1) scalar curvature of h + l^2 dt^2, h = dr^2+f^2 dphi^2, l = 1 - f k(t).e_phi, f' = cos(vt) (round cross-section);
 (1b) the same for the double of a bent tube with a general convex cross-section: formula (4.6) of Lemma 4.9 with
      kappa_1^* = k_*, kappa_2^* = -(k.n)/l;
 (2) scalar curvature 2K_h - 2 Lap_h l / l for a general conformal metric h and general l(x,y,t);
 (3) Hess t, the trace of the Killing-type tensor of d/dt, and tr_Pi of the covariant derivative of a horizontal field Y;
 (4) metric of the tube map and mean curvature of the round tube.
Numerical (numpy):
 (5) the profile of Lemma 4.9 (the function y(s) of its proof): it closes up, and R > 0, tr_Pi A >= 0 on the edge for random kappa_i;
 (6) an explicit body with H > 0 whose two ends overlap.
usage: tube_pocket_check.py [part ...], parts 1, 1b, 23 (= (2) and (3)), 4, 5, 6; without argument all parts
"""
import sympy as sp, numpy as np, sys

def christoffel(g, X):
    n = len(X); gi = g.inv()
    return [[[sp.together(sum(gi[i, l]*(sp.diff(g[l, j], X[k]) + sp.diff(g[l, k], X[j]) - sp.diff(g[j, k], X[l])) for l in range(n))/2)
              for k in range(n)] for j in range(n)] for i in range(n)]

def scalar(g, X):
    n = len(X); G = christoffel(g, X); gi = g.inv()
    R = 0
    for j in range(n):
        for k in range(n):
            if gi[j, k] == 0: continue
            r = sum(sp.diff(G[i][j][k], X[i]) - sp.diff(G[i][j][i], X[k]) for i in range(n))
            r += sum(G[i][i][l]*G[l][j][k] - G[i][k][l]*G[l][j][i] for i in range(n) for l in range(n))
            R += gi[j, k]*r
    return R

ok = True
def report(name, cond):
    global ok
    ok &= bool(cond); print(('PASS ' if cond else 'FAIL ') + name)

want = lambda part: len(sys.argv) < 2 or part in sys.argv[1:]        # parts 1, 1b, 23, 4, 5, 6; without argument all
r, ph, t = sp.symbols('r phi t', real=True)
k1 = sp.Function('k1')(t); k2 = sp.Function('k2')(t)
# ---------------------------------------------------------------- (1)
if want('1'):
    vt = sp.Function('vt')(r); f = sp.Function('f')(r)
    ke = k1*sp.cos(ph) + k2*sp.sin(ph)
    l = 1 - f*ke
    R = scalar(sp.diag(1, f**2, l**2), (r, ph, t))
    R = R.subs(sp.diff(f, r, 2), sp.diff(sp.cos(vt), r)).subs(sp.diff(f, r), sp.cos(vt)).doit()
    claim = 2*sp.sin(vt)/(f*l)*(sp.diff(vt, r)*(1 - 2*f*ke) - ke*sp.sin(vt))
    report('(1) R = (2 sin vt/(f l)) [vt\'(1-2f k.e) - (k.e) sin vt]', sp.simplify(R - claim) == 0)

# ---------------------------------------------------------------- (1b) general convex cross-section
if want('1b'):
    # edge of the smoothed plate: position (q(sg)+rh(s) n(sg), -z(s)), q' = (cos A, sin A), n = (sin A, -cos A), A' = kO(sg), rh' = cos vt
    s, sg = sp.symbols('s sigma', real=True)
    kO = sp.Function('kO')(sg); A_ = sp.Function('A')(sg); q1_ = sp.Function('q1')(sg); q2_ = sp.Function('q2')(sg)
    v_ = sp.Function('vt')(s); rh = sp.Function('rh')(s)
    nn = (sp.sin(A_), -sp.cos(A_))
    le = 1 - k1*(q1_ + rh*nn[0]) - k2*(q2_ + rh*nn[1])
    kn = k1*nn[0] + k2*nn[1]; ks = kO/(1 + kO*rh)
    Rb = scalar(sp.diag(1, (1 + kO*rh)**2, le**2), (s, sg, t))
    def red(E):
        for _ in range(3):
            E = E.subs({sp.diff(q1_, sg, 2): sp.diff(sp.cos(A_), sg), sp.diff(q2_, sg, 2): sp.diff(sp.sin(A_), sg), sp.diff(A_, sg, 2): sp.diff(kO, sg), sp.diff(rh, s, 2): sp.diff(sp.cos(v_), s)})
            E = E.subs({sp.diff(q1_, sg): sp.cos(A_), sp.diff(q2_, sg): sp.sin(A_), sp.diff(A_, sg): kO, sp.diff(rh, s): sp.cos(v_)}).doit()
        return E
    claimb = 2*sp.sin(v_)/le*(sp.diff(v_, s)*(ks*le - kn) - ks*kn*sp.sin(v_))
    report('(1b) formula (4.6) for a bent tube: R = (2 sin vt/l) [vt\'(k_* l - k.n) - k_*(k.n) sin vt]', sp.simplify(red(Rb) - claimb) == 0)

# ---------------------------------------------------------------- (2), (3)
if want('23'):
    x, y = sp.symbols('x y', real=True)
    w = sp.Function('w')(x, y); L = sp.Function('L')(x, y, t)     # h = e^{2w}(dx^2+dy^2), l = L
    g = sp.diag(sp.exp(2*w), sp.exp(2*w), L**2); X = (x, y, t)
    K = -sp.exp(-2*w)*(sp.diff(w, x, 2) + sp.diff(w, y, 2))
    lap = sp.exp(-2*w)*(sp.diff(L, x, 2) + sp.diff(L, y, 2))
    report('(2) R = 2K_h - 2 Lap_h l / l', sp.simplify(scalar(g, X) - (2*K - 2*lap/L)) == 0)

    G = christoffel(g, X); lam = sp.log(L)
    hess_t = sp.Matrix(3, 3, lambda i, j: -G[2][i][j])
    dt = sp.Matrix([0, 0, 1]); dlam = sp.Matrix([sp.diff(lam, v) for v in X])
    report('(3a) Hess t = -(dlam dt + dt dlam) + lam_t dt^2',
           sp.simplify(hess_t + dlam*dt.T + dt*dlam.T - sp.diff(lam, t)*dt*dt.T) == sp.zeros(3, 3))
    # Lie derivative of g along d/dt
    report('(3b) (1/2) L_{d/dt} g = l l_t dt^2', sp.simplify(sp.diff(g, t)/2 - L*sp.diff(L, t)*dt*dt.T) == sp.zeros(3, 3))
    Y1 = sp.Function('Y1')(x, y); Y2 = sp.Function('Y2')(x, y); Yv = [Y1, Y2, 0]
    def cov(V):    # (nabla_j V)^i
        return sp.Matrix(3, 3, lambda i, j: sp.diff(V[i], X[j]) + sum(G[i][j][m]*V[m] for m in range(3)))
    DY = g*cov(Yv)                       # <nabla_j Y, e_i> at (i,j)
    al, be = sp.symbols('alpha beta', real=True)
    e = sp.Matrix([sp.cos(al), sp.sin(al), 0])*sp.exp(-w); e2 = sp.Matrix([-sp.sin(al), sp.cos(al), 0])*sp.exp(-w); N = sp.Matrix([0, 0, 1/L])
    b1 = e2; b2 = -sp.sin(be)*N + sp.cos(be)*e          # orthonormal basis of the plane with normal cos(be) N + sin(be) e
    tr = (b1.T*DY*b1 + b2.T*DY*b2)[0]
    divh = sp.exp(-2*w)*(sp.diff(sp.exp(2*w)*Y1, x) + sp.diff(sp.exp(2*w)*Y2, y))
    Yl = Y1*sp.diff(lam, x) + Y2*sp.diff(lam, y)
    report('(3c) tr_Pi nabla Y = div_h Y - sin^2(beta) (<nabla_e Y,e> - Y(lam))',
           sp.simplify(tr - (divh - sp.sin(be)**2*((e.T*DY*e)[0] - Yl))) == 0)
    report('(3d) l^2 |dt|_Pi|^2 = sin^2(beta)', sp.simplify(L**2*((b1[2])**2 + (b2[2])**2) - sp.sin(be)**2) == 0)

# ---------------------------------------------------------------- (4)
if want('4'):
    x1, x2, a, th, kk = sp.symbols('x1 x2 a theta k', real=True)
    q1, q2 = sp.symbols('k1 k2', real=True)
    # frame (T,e1,e2) with T' = k1 e1 + k2 e2, e_i' = -k_i T: components of d_t Psi, d_x1 Psi, d_x2 Psi in this frame
    J = sp.Matrix([[1 - q1*x1 - q2*x2, 0, 0], [0, 1, 0], [0, 0, 1]])
    report('(4a) tube map pulls back delta to |dx|^2 + (1-k.x)^2 dt^2', sp.simplify(J.T*J - sp.diag((1-q1*x1-q2*x2)**2, 1, 1)) == sp.zeros(3, 3))
    A = sp.symbols('A', positive=True)
    Htube = sp.diff(sp.log(A*(1 - kk*A*sp.cos(th))), A)     # derivative of the log of the area density in the normal direction
    report('(4b) H(tube) = (1-2ak cos)/(a(1-ak cos))', sp.simplify(Htube - (1 - 2*A*kk*sp.cos(th))/(A*(1 - A*kk*sp.cos(th)))) == 0)

# ---------------------------------------------------------------- (5)
if want('5'):
    # y(s) = C0 (s-d/2) - 1/s + 1/(d-s), vt = 2 arctan e^y, rh' = cos vt; edge curvatures vt', k1* sin vt, k2* sin vt, k* = k/(1+rh k)
    rng = np.random.default_rng(1); mnR = mnT = np.inf; cl = 0.0; inside = True
    for dl in (0.05, 0.02, 0.005):
        CK, c0 = 2.0, 0.3                                       # bounds for |k_i^*| and k_1^*+k_2^*
        C0 = 2*CK + CK**2/c0
        # substitute s = d/(1+e^{-u}); the integrand of rh is resolved on a uniform grid in u
        u = np.linspace(-30, 30, 200001); s_ = dl/(1 + np.exp(-u)); ds_ = dl/(4*np.cosh(u/2)**2); sc = dl/(1 + np.exp(u))   # sc = d - s
        yy = np.clip(C0*(s_ - dl/2) - 1/s_ + 1/sc, -700, 700); dy = C0 + 1/s_**2 + 1/sc**2
        sv = 1/np.cosh(yy); cv = -np.tanh(yy)                   # sin vt, cos vt (vt = 2 arctan e^y)
        h_ = u[1] - u[0]; rh_ = np.concatenate([[0], np.cumsum(0.5*(cv[1:]*ds_[1:] + cv[:-1]*ds_[:-1])*h_)])
        cl = max(cl, abs(rh_[-1])/dl); inside &= rh_.min() > -1e-9*dl and rh_.max() < dl
        m = sv > 1e-250
        for _ in range(300):
            while True:                                         # random principal curvatures that satisfy the bounds on the whole collar
                q = rng.uniform(-CK, CK, 2)
                if min(1 + dl*q) < 0.5: continue
                ks_ = [q[i]/(1 + rh_[m]*q[i]) for i in (0, 1)]
                if (ks_[0] + ks_[1]).min() >= c0 and max(abs(ks_[0]).max(), abs(ks_[1]).max()) <= CK: break
            R2 = dy[m]*(ks_[0] + ks_[1]) + ks_[0]*ks_[1]        # R/(2 sin^2 vt)
            mnR = min(mnR, (R2 - (C0*c0 - CK**2)).min())
            ev = np.sort(np.stack([dy[m], ks_[0], ks_[1]]), axis=0); mnT = min(mnT, (ev[0] + ev[1] - c0).min())   # tr_Pi A/sin vt >= sum of the two smallest
    print(f'    |rh(d)|/d = {cl:.1e}, 0 <= rh < d: {inside}; min of R/(2 sin^2 vt) - (C0 c0 - CK^2) = {mnR:.3g}; min of tr_Pi A/sin vt - c0 = {mnT:.3g}')
    report('(5) profile of Lemma 4.9: closes up, R > 0 and tr_Pi A >= 0 on the edge', cl < 1e-8 and inside and mnR > 0 and mnT > -1e-12)

# ---------------------------------------------------------------- (6)
if want('6'):
    # body {|x|^2 + phi(t)^2 <= a^2} in the tube about the unit circle (k = (1,0), x1 = direction to the centre)
    aa = 0.2; t1, t2 = 0.0, 2*np.pi - 0.1
    def ph0(t):
        s = np.maximum(t - t2, 0) + np.maximum(t1 - t, 0); sg = np.where(t > t2, 1.0, -1.0)
        with np.errstate(divide='ignore', over='ignore', invalid='ignore'):
            E = np.where(s > 0, np.exp(-0.05/np.where(s > 0, s, 1)), 0.0)
            p = s*E; d1 = np.where(s > 0, E*(1 + 0.05/np.where(s > 0, s, 1)), 0.0); d2 = np.where(s > 0, E*0.05**2/np.where(s > 0, s, 1)**3, 0.0)
        return p, sg*d1, d2
    # level set function u = x1^2+x2^2+phi^2 in the metric dx^2 + l^2 dt^2, l = 1-x1: H = div(grad u/|grad u|)
    def meanH(X1, X2, T):
        p, p1, p2 = ph0(T); l = 1 - X1
        u1, u2, ut = 2*X1, 2*X2, 2*p*p1
        utt = 2*(p1**2 + p*p2)
        # Hessian in the orthonormal frame (d1, d2, d_t/l); nabla_{dt}dt = -l grad l => Hess(dt,dt) = utt + l*l_i*u_i (l_1 = -1), Hess(d1,dt) = -(l_1/l) ut
        h11 = 2 + 0*X1; h22 = 2 + 0*X1; h33 = (utt + l*(-1)*u1)/l**2; h13 = (ut/l)/l
        n = np.array([u1, u2, ut/l]); W = np.sqrt((n**2).sum(0)); n = n/W
        tr = h11 + h22 + h33; nn = h11*n[0]**2 + h22*n[1]**2 + h33*n[2]**2 + 2*h13*n[0]*n[2]
        return (tr - nn)/W
    # parametrise the boundary
    from numpy import cos, sin
    def inv_phi(target):      # s >= 0 with phi(s) = target
        lo, hi = np.zeros_like(target), np.full_like(target, 5.0)
        for _ in range(80):
            mid = 0.5*(lo + hi); val = ph0(t2 + mid)[0]; lo = np.where(val < target, mid, lo); hi = np.where(val < target, hi, mid)
        return 0.5*(lo + hi)
    tht = np.linspace(0, 2*np.pi, 181)
    psi = np.linspace(1e-4, np.pi/2, 400)                       # |x| = a sin(psi), phi = a cos(psi)
    P, TH = np.meshgrid(psi, tht, indexing='ij'); s = inv_phi(aa*np.cos(P))
    Hs = [meanH(aa*sin(P)*cos(TH), aa*sin(P)*sin(TH), t2 + s), meanH(aa*sin(P)*cos(TH), aa*sin(P)*sin(TH), t1 - s)]
    Tm, TH2 = np.meshgrid(np.linspace(t1, t2, 50), tht, indexing='ij')
    Hs.append(meanH(aa*cos(TH2), aa*sin(TH2), Tm))
    mH = min(h.min() for h in Hs); s_end = float(inv_phi(np.array([aa]))[0])
    print(f'    body: a={aa}, kappa=1, parameter interval of the axis [{t1-s_end:.4f}, {t2+s_end:.4f}], length {t2-t1+2*s_end:.4f} > 2 pi; min H = {mH:.4f}, 1/a = {1/aa}')
    # overlap: the axis points t and t+2 pi, both strictly inside, have the same image
    ov = (t2 + s_end) - (t1 - s_end) - 2*np.pi
    report('(6) H > 0 everywhere and the two ends overlap in the interior', mH > 0 and ov > 0 and aa < 0.5)
print('ALL PASS' if ok else 'SOME CHECKS FAILED'); sys.exit(0 if ok else 1)

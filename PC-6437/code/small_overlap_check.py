"""Checks for Section 4.12 (Theorem 7). Floating point / truncated Taylor arithmetic; not a part of the proof.
 A  (4.28), (4.29): change of the Hessian if only d_r h changes; trace over ker d zeta
 B  (4.13), the trace in Lemma 4.14(c), and Lemma 4.19, with the ACTUAL collar metric (2.1)-(2.3): eikonal equation, footpoint map, f = zeta(E_theta(p',r)); direct
    computation of tr_{ker df} Hess f in the metric g^c, compared with zeta_r b^2 N^-2 Q(e,e), Q = lim (A^c - A) = (sigma-1) T/alpha
 C  (4.26): trace of Hess(t + a v) over the kernel, metric h + dt^2
 D  Lemma 4.16: Delta(q k) >= q k''/4 on a grid
 E  Lemma 4.15: R(delta + k*J) >= (c_0 - C/j^2) m
 F  (4.30): conformal change of the trace
"""
import sys, itertools
import numpy as np
from jets import J, SH, N, matinv, scalar_curvature
import collar_local_test as cl
rng = np.random.default_rng(5); OK = True
def report(name, good, txt):
    global OK; OK = OK and bool(good); print(f"[{'PASS' if good else 'FAIL'}] {name}: {txt}")

def christoffel(g):
    n = 3; gi = matinv(g); d = [[[g[a][b].d(c) for c in range(n)] for b in range(n)] for a in range(n)]
    G = np.zeros((3, 3, 3))
    for i in range(3):
        for j in range(3):
            for k in range(3):
                G[i, j, k] = sum(0.5*gi[i][l].v()*(d[l][j][k].v()+d[l][k][j].v()-d[j][k][l].v()) for l in range(3))
    return G
def hess(g, f):
    G = christoffel(g); df = np.array([f.d(i).v() for i in range(3)])
    return np.array([[f.d(i).d(j).v()-sum(G[k, i, j]*df[k] for k in range(3)) for j in range(3)] for i in range(3)]), df
def val(g): return np.array([[g[i][j].v() for j in range(3)] for i in range(3)])
def tr_ker(g0, B, df):
    """trace of B over ker df with respect to the metric g0"""
    gi = np.linalg.inv(g0); n = gi@df; n2 = df@n; return np.trace(gi@B)-n@B@n/n2

# ---------------------------------------------------------------- A
def partA():
    worst = 0
    for _ in range(20):
        M = rng.normal(size=(2, 2)); h0 = M@M.T+np.eye(2); A1 = rng.normal(size=(2, 2)); A1 = A1+A1.T; A2 = rng.normal(size=(2, 2)); A2 = A2+A2.T
        R = J.var(2)
        def met(A): return [[J.const(h0[0, 0])+R*(2*A[0, 0]), J.const(h0[0, 1])+R*(2*A[0, 1]), J.const(0.)],
                            [J.const(h0[1, 0])+R*(2*A[1, 0]), J.const(h0[1, 1])+R*(2*A[1, 1]), J.const(0.)], [J.const(0.), J.const(0.), J.const(1.)]]
        z = cl.rpoly(1.0)+R*rng.normal()+R*J.var(0)*rng.normal()
        H1, df = hess(met(A1), z); H2, _ = hess(met(A2), z); Q = A1-A2; gt = np.linalg.inv(h0)@df[:2]
        pred = np.zeros((3, 3)); pred[:2, :2] = df[2]*Q; pred[2, :2] = -Q@gt; pred[:2, 2] = -Q@gt
        worst = max(worst, abs(H1-H2-pred).max())
        b2 = df[:2]@gt; N2 = b2+df[2]**2; e = gt/np.sqrt(b2); g0 = np.zeros((3, 3)); g0[:2, :2] = h0; g0[2, 2] = 1
        t1 = tr_ker(g0, pred, df); t2 = df[2]*np.trace(np.linalg.inv(h0)@Q)+df[2]*b2/N2*(e@Q@e); worst = max(worst, abs(t1-t2))
    report("A (4.28),(4.29)", worst < 1e-10, f"max error {worst:.1e}")

# ---------------------------------------------------------------- B
from math import comb
def shift(q, s):
    """re-expand a jet with base point sigma=1 (third variable) about sigma = 1+s"""
    c = np.zeros(SH)
    for k in range(N+1):
        for k2 in range(k, N+1): c[:, :, k] += comb(k2, k)*s**(k2-k)*q.c[:, :, k2]
    return J(c)
def subst(q, X, Y):
    """q(x,y) (jet in the first two variables) at x = X, y = Y (jets)"""
    r = J.const(0.0); px = [J.const(1.0)]; py = [J.const(1.0)]
    for i in range(N): px.append(px[-1]*X); py.append(py[-1]*Y)
    for i in range(N+1):
        for j in range(N+1-i):
            if q.c[i, j, 0] != 0: r = r+q.c[i, j, 0]*(px[i]*py[j])
    return r
def partB():
    for beta_on in (False, True):
        data = cl.setup(beta_on, seed_u=0.5); f, g, nu, A, H, al, be, P = data
        lin = rng.normal(size=3); lin /= np.linalg.norm(lin)
        for s0 in (0.0, 0.4, 0.8):
            errs = []
            for th in (1e-2, 1e-3, 1e-4):
                gs, T, gt, At = cl.collar(data, th, 1.0)          # base point sigma = 1
                gi = matinv(gs); X0, Y0 = J.var(0), J.var(1); s = J.const(0.0); xp, yp = X0, Y0
                grad = lambda a, b: sum((gi[i][j]*a.d(i)*b.d(j) for i in range(2) for j in range(2)), J.const(0.0))
                Pd = lambda a: P[0]*a.d(0)+P[1]*a.d(1)
                for _ in range(N+2):                                # Picard iteration in sigma
                    root = (1.0-th*th*grad(s, s)).sqrt(); s = (th*Pd(s)+al*root).integ(2)
                for _ in range(N+2):
                    root = (1.0-th*th*grad(s, s)).sqrt()
                    xn = X0+(th*Pd(xp)-th*th*al*grad(s, xp)/root).integ(2); yn = Y0+(th*Pd(yp)-th*th*al*grad(s, yp)/root).integ(2); xp, yp = xn, yn
                sh = lambda q: shift(q, s0-1.0)
                ft = [f[a]+th*(be*nu[a]) for a in range(3)]; _, nut, Att = cl.surf(ft)
                S_, XP, YP = sh(s), sh(xp), sh(yp); r = th*S_
                E = [subst(ft[a], XP, YP)+r*subst(nut[a], XP, YP) for a in range(3)]
                z = lin[0]*E[0]+lin[1]*E[1]+lin[2]*E[2]
                Gm = cl.g3([[sh(gs[i][j]) for j in range(2)] for i in range(2)], al, P, th)
                B, df = hess(Gm, z); G0 = val(Gm); tr = tr_ker(G0, B, df)
                Br, dr = hess(Gm, r)                                # Hess r = A^c on the levels of r; eikonal equation |dr| = 1
                eik = abs(dr@np.linalg.inv(G0)@dr-1); trAc = np.trace(np.linalg.inv(G0)@Br)
                # prediction for theta -> 0
                g0 = np.array([[g[i][j].v() for j in range(2)] for i in range(2)]); T0 = np.array([[T[i][j].v() for j in range(2)] for i in range(2)])
                zt = np.array([sum(lin[a]*f[a].d(i).v() for a in range(3)) for i in range(2)]); zr = sum(lin[a]*nu[a].v() for a in range(3))
                gtz = np.linalg.solve(g0, zt); b2 = zt@gtz; e = gtz/np.sqrt(b2)
                pred = zr*b2*((s0-1)/al.v())*(e@T0@e); convex = b2      # contribution of psi'' dr^2 for N = 1
                Bp, dfp = hess(Gm, z+3.0*(0.5*r*r)); trp = tr_ker(G0, Bp, dfp)
                errs.append((abs(tr-pred), abs(trp-pred-3.0*convex), eik, abs(trAc-H.v())))
            e = np.array(errs); lin_ok = all(e[2, k] < 0.2*e[1, k]+1e-7 or e[2, k] < 1e-6 for k in (0, 1, 3))
            report(f"B Y={'beta nu' if beta_on else '0'} sigma={s0}", lin_ok and e[:, 2].max() < 1e-6 and e[2, 0] < 5e-2 and e[2, 1] < 5e-2,
                   f"pred {pred:+.4f}; errors for theta=1e-2,1e-3,1e-4: trace {e[0,0]:.1e} {e[1,0]:.1e} {e[2,0]:.1e}; with psi {e[2,1]:.1e}; |dr|^2-1 {e[:,2].max():.1e}; tr A^c-H {e[0,3]:.1e} {e[1,3]:.1e} {e[2,3]:.1e}")
# ---------------------------------------------------------------- C
def partC():
    worst = 0; neg = np.inf
    for _ in range(30):
        lam = cl.rpoly(0.6); h = (2.0*lam).exp(); Z = J.const(0.)
        g = [[h, Z, Z], [Z, h, Z], [Z, Z, J.const(1.)]]; T = J.var(2)
        v = cl.rpoly(1.0)+T*cl.rpoly(1.0)+0.5*T*T*cl.rpoly(1.0)+cl.rpoly(0.7, c0=0.3)
        for a in (0.3, 0.03):
            B, df = hess(g, T+a*v); g0 = val(g); t1 = tr_ker(g0, B, df)
            hv = h.v(); L = lam; dv = np.array([v.d(i).v() for i in range(3)]); G = christoffel(g)
            Hv = np.array([[v.d(i).d(j).v()-sum(G[k, i, j]*dv[k] for k in range(3)) for j in range(3)] for i in range(3)])
            lap = (Hv[0, 0]+Hv[1, 1])/hv; nz = np.linalg.inv(g0)@df; nz /= np.sqrt(df@np.linalg.inv(g0)@df)
            nh = nz[:2]; nh2 = hv*(nh@nh); t2 = a*(lap+nh2*Hv[2, 2]-2*nz[2]*(Hv[2, :2]@nh)-nh@Hv[:2, :2]@nh)
            worst = max(worst, abs(t1-t2))
    report("C identity behind (4.26)", worst < 1e-11, f"max error {worst:.1e}")

# ---------------------------------------------------------------- D
def partD():
    """metric dr^2+h1(x,r)dx^2+h2(x,r)dy^2, r = rho-d(x), d = theta(1+0.3 sin 3x), beta = x (1-x) (0<x<1): q = exp(-1/beta) vanishes at x = 0, 1.
    Delta(q k) by exact differentiation (chain rule), compared with q k''/4."""
    C9 = 40.0; worst = np.inf; rows = []
    x = np.linspace(0.004, 0.996, 1500)[:, None]
    be = x*(1-x); b1 = 1-2*x; b2 = -2.0+0*x; q = np.exp(-1/be); q1 = q*b1/be**2; q2 = q*((1/be**4-2/be**3)*b1**2+b2/be**2)
    for eps, th, sg in ((1e-2, 2e-7, 1), (1e-2, 1e-7, -1), (1e-3, 2e-8, -1), (1e-3, 5e-9, -1)):
        rho1 = 0.004; assert 5*th*C9 <= rho1*eps*(1+1e-12)          # the condition before (4.22)
        def kpp(r): 
            u = np.clip((r-4*th)/th, 0, 1); w = np.where(u <= 0, 1.0, np.where(u >= 1, 0.0, 1/(1+np.exp(np.clip(1/np.maximum(1-u, 1e-9)-1/np.maximum(u, 1e-9), -700, 700)))))
            return 1.0+(C9/eps-1.0)*w
        r = np.unique(np.concatenate([np.linspace(0, 6*th, 4001), np.geomspace(6*th, rho1, 3000)])); k2 = kpp(r)
        k1 = np.concatenate([[0], np.cumsum(0.5*(k2[1:]+k2[:-1])*np.diff(r))]); k0 = np.concatenate([[0], np.cumsum(0.5*(k1[1:]+k1[:-1])*np.diff(r))])
        idx = np.unique(np.linspace(1, len(r)-1, 700).astype(int)); R, K0, K1, K2 = r[idx][None], k0[idx][None], k1[idx][None], k2[idx][None]
        d = th*(1+0.3*np.sin(3*x)); d1 = th*0.9*np.cos(3*x); d2 = -th*2.7*np.sin(3*x); rr = R-d
        h1 = (1+sg*8*rr)**2; h2 = (1-0.5*rr*np.cos(x))**2*(1.2+0.1*x)       # metrics of the surfaces r = const
        s1, s2 = np.sqrt(h1), np.sqrt(h2); ds1r = sg*8.0; ds2r = -0.5*np.cos(x)*np.sqrt(1.2+0.1*x)
        ds1x = 0.0; ds2x = (0.5*rr*np.sin(x))*np.sqrt(1.2+0.1*x)+(1-0.5*rr*np.cos(x))*0.05/np.sqrt(1.2+0.1*x)
        # u = q(x) k(rho), rho = r+d(x): u_r = q k', u_x = q' k + q k' d', etc. (at fixed r)
        u_r = q*K1; u_rr = q*K2; u_x = q1*K0+q*K1*d1; u_xx = q2*K0+2*q1*K1*d1+q*K2*d1**2+q*K1*d2
        lap = u_rr+u_r*(ds1r/s1+ds2r/s2)+u_xx/h1+u_x/h1*(ds2x/s2-ds1x/s1)
        ratio = (lap/(q*K2)).min(); worst = min(worst, ratio); rows.append(f"eps={eps:g},theta={th:g},sign={sg}: {ratio:.3f}")
    # the profile of Section 4.13: k'' = C9/theta on [0,4 theta], K = 20 C9/c2 after 5 theta, rho_1 = c2/4 (here C9 = 1, c2 = 0.05)
    for th in (1e-6, 1e-7):
        C9b, c2 = 1.0, 0.05; K = 20*C9b/c2; rho1 = c2/4; sg = -1
        r = np.unique(np.concatenate([np.linspace(0, 6*th, 4001), np.geomspace(6*th, rho1, 3000)])); u = np.clip((r-4*th)/th, 0, 1)
        w = np.where(u <= 0, 1.0, np.where(u >= 1, 0.0, 1/(1+np.exp(np.clip(1/np.maximum(1-u, 1e-9)-1/np.maximum(u, 1e-9), -700, 700))))); k2 = K+(C9b/th-K)*w
        k1 = np.concatenate([[0], np.cumsum(0.5*(k2[1:]+k2[:-1])*np.diff(r))]); k0 = np.concatenate([[0], np.cumsum(0.5*(k1[1:]+k1[:-1])*np.diff(r))]); cond = ((k1+k0)/k2).max()
        idx = np.unique(np.linspace(1, len(r)-1, 700).astype(int)); R, K0, K1, K2 = r[idx][None], k0[idx][None], k1[idx][None], k2[idx][None]
        d = th*(1+0.3*np.sin(3*x)); d1 = th*0.9*np.cos(3*x); d2 = -th*2.7*np.sin(3*x); rr = R-d; s1 = 1+sg*8*rr; h1 = s1**2
        lap = q*K2+q*K1*(sg*8.0/s1)+(q2*K0+2*q1*K1*d1+q*K2*d1**2+q*K1*d2)/h1      # metric dr^2+h1 dx^2+dy^2, h1 independent of x
        ratio = (lap/(q*K2)).min(); worst = min(worst, ratio); rows.append(f"4.13: theta={th:g}: {ratio:.3f}, max (k'+k)/k'' = {cond:.4f} (c2 = {c2})")
        worst = worst if cond <= c2 else -1
    report("D Lemma 4.16", worst >= 0.25, "min Delta(qk)/(q k'') = "+"; ".join(rows))

# ---------------------------------------------------------------- E
def partE():
    """metric dr^2+(1-c r_-^2)^2(dx^2+dy^2): R = 8c/(1-c r^2)-8 c^2 r^2/(1-c r^2)^2 for r < 0, flat for r > 0. Convolution with a 3-dim. mollifier of radius
    1/j acts on functions of r by its marginal J1(u) = int_{|w|<sqrt(1-u^2)} J dw. k, k', k'' are convolved separately (k is C^{1,1})."""
    from numpy.polynomial.legendre import leggauss
    from scipy.interpolate import CubicSpline
    xg, wg = leggauss(400); w2, ww = leggauss(200); ug = np.linspace(-1, 1, 4001)
    def marg(u):
        a = 1-u*u; t = 0.5*a*(w2+1); return np.pi*np.sum(0.5*a*ww*np.exp(-1/np.maximum(a-t, 1e-300)))   # t = |w|^2
    J1 = CubicSpline(ug, [marg(u) for u in ug]); full = np.sum(wg*J1(xg)); c = 0.7; rows = []; good = True
    ph = lambda r: (1-c*r*r)**2-1; ph1 = lambda r: -4*c*r*(1-c*r*r); ph2 = lambda r: -4*c*(1-3*c*r*r)
    for j in (3, 10, 30, 100):
        worst = np.inf
        for y in np.linspace(-2.0, 0.99, 600)/j:
            lo = max(-1.0, y*j); u = lo+(1-lo)*0.5*(xg+1); W = 0.5*(1-lo)*wg*J1(u)/full      # part of the ball with y-u/j < 0
            z = y-u/j; m = np.sum(W); k, k1, k2 = (np.sum(W*F(z)) for F in (ph, ph1, ph2))
            P2 = 1+k; P = np.sqrt(P2); Pp = k1/(2*P); Ppp = k2/(2*P)-k1**2/(4*P**3); R = -4*Ppp/P-2*(Pp/P)**2
            worst = min(worst, R/m)
        rows.append(f"j={j}: {worst:.4f}"); good = good and (j < 10 or worst > 8*c*(1-20/j**2)-1e-6)
    report("E Lemma 4.15", good, f"min R/m (limit c_0 = {8*c}): "+", ".join(rows))

# ---------------------------------------------------------------- F
def partF():
    worst = 0
    for _ in range(20):
        r3 = lambda sc, c0=0.0: cl.rpoly(sc, c0=c0)+J.var(2)*cl.rpoly(sc)+J.var(2)*J.var(2)*cl.rpoly(sc)
        a = [[r3(0.2) for _ in range(3)] for _ in range(3)]
        g = [[(1.0 if i == j else 0.0)+a[i][j]+a[j][i] for j in range(3)] for i in range(3)]; f = r3(1.0)+J.var(2); w = 1.0+r3(0.3)
        w4 = w*w*w*w; gg = [[w4*g[i][j] for j in range(3)] for i in range(3)]
        B, df = hess(g, f); Bt, _ = hess(gg, f); g0 = val(g); dw = np.array([w.d(i).v() for i in range(3)])
        t1 = w.v()**4*tr_ker(val(gg), Bt, df); t2 = tr_ker(g0, B, df)+4/w.v()*(dw@np.linalg.inv(g0)@df); worst = max(worst, abs(t1-t2))
    report("F (4.30)", worst < 1e-10, f"max error {worst:.1e}")

if __name__ == "__main__":
    partA(); partB(); partC(); partD(); partE(); partF()
    print("ALL PASS" if OK else "SOME FAIL"); sys.exit(0 if OK else 1)

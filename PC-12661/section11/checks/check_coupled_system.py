# Numerical test for B5-B7 (existence of a solution of (S1)-(S3), Theorem 4.1, on a general orbit surface).
# It is a test, not a part of a proof.
#
# Surface: half plane minus two half discs (Sigma_1, Sigma_2) minus a disc (its boundary is a circle of Gamma), with one
# exceptional orbit e of order 3 inside D_a.  The compactified orbit surface is an annulus, so it is not a disc.
#
# The solver in coupled_system/ (geom.py, fixmesh.py, solve.py, refine_tests.py: P1 finite elements, homotopy of [A 5.1]) was written
# by reviewer P of round 7; only q and b near the circle of Gamma were changed, so that the metric of M is smooth there (see geom.py).
# The data satisfy tr K = 0 and theta_+ <= 0, but not the constraint equations; E_1 in (4.2) is replaced by 1000 (then lambda_E = 0).
# This driver runs the solver on other meshes than the reviewer, until the iteration has converged on every mesh, and
# then tests the result with separate code (class Own below, written from (3.5), (4.1)-(4.3) and the formula for the matrix A in B5):
#   (1) the coupling N is computed again from rho_bar by (4.3), with an adaptive quadrature for G_gamma;
#   (2) flux balance of the equation for rho_bar on discs, on half discs at sigma (natural condition) and on discs around e;
#   (3) balance of equation (3.5) in its divergence form (3.6) (compared with (3.5) symbolically in "symbolic") on the discs of (2).
#
# usage:  python3 check_coupled_system.py WORKDIR H0 SEED T NREF        (WORKDIR: for the meshes and solutions, up to 15 MB per run)
import sys, os, time, subprocess
import numpy as np
from scipy.spatial import cKDTree
from scipy.integrate import quad
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'coupled_system'); sys.path.insert(0, here)
import geom as G, solve as S, refine_tests as RT


class Own:
    """Evaluation of the computed solution with formulas written again from the text."""
    def __init__(o, s, par, f, rho, Ep):
        o.s, o.par, o.f, o.rho, o.Ep = s, par, f, rho, Ep
        o.tree = cKDTree(s.p[s.t].mean(1)); o.cache = {}
        X = s.p[s.t]; o.X0 = X[:, 0]
        o.Minv = np.linalg.inv(np.stack([X[:, 1] - X[:, 0], X[:, 2] - X[:, 0]], axis=2))

    def locate(o, x):
        out = np.full(len(x), -1); lam = np.zeros((len(x), 3)); best = np.full(len(x), -np.inf)
        idx = o.tree.query(x, k=16)[1]
        for k in range(16):
            e = idx[:, k]; l = np.einsum('nij,nj->ni', o.Minv[e], x - o.X0[e]); L = np.c_[1 - l.sum(1), l]; m = L.min(1)
            up = m > best; best[up] = m[up]; out[up] = e[up]; lam[up] = L[up]
        assert best.min() > -0.2, best.min()        # points in the slivers between a boundary polygon and the curve
        return out, lam

    def chi0(o, t): return G.smooth(np.atleast_1d(np.asarray(t, float)) - 1)

    def lam(o, x, b):
        p = o.par
        return p.l1 * (o.chi0(-np.log(b) / p.ja) + o.chi0(1 + G.EPS2 * np.log(np.hypot(x[:, 0], x[:, 1]) / G.R3)) + o.chi0(o.Ep / p.E1))

    def ctilde(o, y):
        M = o.par.M
        return y if y <= M else (1.5 * M if y >= 2 * M else y - (y - M) ** 2 / (2 * M))

    def logGg(o, Y):
        """log of G_gamma(Y) = int_0^Y gamma ctilde^{gamma-1}"""
        g, M = o.par.gamma, o.par.M
        if Y <= M: return g * np.log(Y)
        top = max(o.ctilde(Y), M)
        pts = [v for v in (2 * M,) if M < v < Y]
        I = quad(lambda y: g * np.exp((g - 1) * np.log(o.ctilde(y) / top)), M, Y, points=pts or None, epsabs=0, epsrel=1e-11, limit=400)[0]
        return (g - 1) * np.log(top) + np.log(I + np.exp(g * np.log(M) - (g - 1) * np.log(top)))

    def N(o, x, b, Y):
        p = o.par; l = o.lam(x, b); out = np.empty(len(x))
        for i in range(len(x)):
            lg = p.gamma * (-np.log(p.delta) - l[i]) + o.logGg(Y[i]); G1 = lg if lg > 40 else None
            if G1 is not None: out[i] = p.delta * np.exp((lg + np.log1p(-0.5 * np.exp(-lg))) / p.gamma); continue
            t = np.exp(lg) - 1; w = 0.0 if t <= 0 else (t - 0.5 if t >= 1 else t * t / 2)
            out[i] = p.delta * (1 + w) ** (1 / p.gamma)
        far = (b < 0.5 * np.exp(-2 * p.ja)) | (np.hypot(x[:, 0], x[:, 1]) > G.R / 2); out[far] = p.delta
        return out

    def at(o, x):
        """gradients (constant on elements), coefficients of both equations at the points x"""
        e, L = o.locate(x); s, p = o.s, o.par; T = s.t[e]
        b = G.b(x); m2 = np.exp(2 * G.mu(x)); rho = (L * o.rho[T]).sum(1); f = (L * o.f[T]).sum(1)
        gf = np.einsum('nij,ni->nj', s.B[e], o.f[T]); gr = np.einsum('nij,ni->nj', s.B[e], o.rho[T])
        N = o.N(x, b, rho / b); S2 = N ** 2 * (gf ** 2).sum(1) / m2; C = np.sqrt(1 + S2)
        # A = sqrt(det qb) qb^{-1}, qb = m2 (delta_ij) + N^2 f_i f_j, by inverting the 2x2 matrix
        q11, q12, q22 = m2 + N ** 2 * gf[:, 0] ** 2, N ** 2 * gf[:, 0] * gf[:, 1], m2 + N ** 2 * gf[:, 1] ** 2; D = np.sqrt(q11 * q22 - q12 ** 2)
        Ar = np.stack([q22 * gr[:, 0] - q12 * gr[:, 1], -q12 * gr[:, 0] + q11 * gr[:, 1]], axis=1) / D[:, None]
        W = np.sqrt(1 + S2 / p.c); k = p.c / (p.c + S2)
        # K_eps(e_1,e_1): trace free tensor psi (3 n n - g) near each Sigma_i
        n = np.sqrt((gf ** 2).sum(1)) + 1e-300; K = np.zeros(len(x))
        for z, a in ((G.Z1, G.A1), (G.Z2, G.A2)):
            v = x - np.array([0, z]); r = np.hypot(v[:, 0], v[:, 1]); psi = (1 / a + p.eps1 / 2) * (1 - G.smooth((r - a - 0.1) / 0.4))
            K += psi * (3 * ((gf * v).sum(1) / (n * r)) ** 2 - 1)
        return dict(b=b, m2=m2, rho=rho, f=f, gf=gf, Ar=Ar, N=N, W=W, C=C, k=k, K=K, e=e)

    def flux_rho(o, x, nu, w):
        d = o.at(x); q = (d['Ar'] * nu).sum(1); g = np.sqrt((d['Ar'] ** 2).sum(1)); return (q * w).sum(), (g * w).sum()

    def balance(o, c, rad):
        """Equation (3.6), i.e. (3.5) times N/W, W^2 = 1 + S^2/c:  div_g(N/W grad f) + k N/W <grad log N, grad f> + (C_S/W)[(1-k) K_11 - kappa f] = 0.
        Flux through the circle plus volume integral of the other terms; grad log N from differences of N, computed again from (4.3) at
        neighbouring points (step 1e-3)."""
        th = (np.arange(720) + .5) * 2 * np.pi / 720; nu = np.c_[np.cos(th), np.sin(th)]; x = c + rad * nu; d = o.at(x); w = 2 * np.pi * rad / 720
        flux = (d['b'] * d['N'] / d['W'] * (d['gf'] * nu).sum(1)).sum() * w; gross = np.abs(d['b'] * d['N'] / d['W'] * np.hypot(*d['gf'].T)).sum() * w
        # volume: Gauss in r (substitution r = rad*t^3 because of the factor e^{2 mu} ~ d^{-4/3} near e), midpoint in theta
        xs, wt = np.polynomial.legendre.leggauss(24); t = (xs + 1) / 2; r = rad * t ** 3; jac = wt / 2 * 3 * rad * t ** 2 * r
        th = (np.arange(48) + .5) * 2 * np.pi / 48; R_, T_ = np.meshgrid(r, th, indexing='ij'); y = c + np.c_[(R_ * np.cos(T_)).ravel(), (R_ * np.sin(T_)).ravel()]
        J = np.repeat(jac, 48) * 2 * np.pi / 48; d = o.at(y); h = 1e-3; gl = np.zeros_like(y)
        for i in range(2):
            v = np.zeros(2); v[i] = h; gl[:, i] = (np.log(o.at(y + v)['N']) - np.log(o.at(y - v)['N'])) / (2 * h)
        vol = d['b'] * d['N'] / d['W'] * d['k'] * (gl * d['gf']).sum(1) + d['b'] * d['m2'] * d['C'] / d['W'] * ((1 - d['k']) * d['K'] - o.par.kappa * d['f'])
        volabs = np.abs(d['b'] * d['m2'] * d['C'] / d['W'] * (1 - d['k']) * d['K']) + np.abs(d['b'] * d['N'] / d['W'] * d['k'] * (gl * d['gf']).sum(1))
        return flux + (vol * J).sum(), gross + (volabs * J).sum()


    def energy(o):
        """E' of (4.5), with sharp cut-offs at b = e^{-2 j_a}/2, r = R/2, Y = delta/2: 2 pi int rho_bar <A grad U, grad U> dx, grad U = grad rho_bar/rho_bar - grad b/b with
        grad b from differences of b (the solver differentiates the interpolant of log b instead, which converges slowly near the axis)"""
        s, p = o.s, o.par; x = s.q.reshape(-1, 2); b = G.b(x); rho = np.einsum('qi,ei->eq', s.ph, o.rho[s.t]).ravel(); e = np.repeat(np.arange(len(s.t)), 3)
        ok = (b >= 0.5 * np.exp(-2 * p.ja)) & (np.hypot(x[:, 0], x[:, 1]) < G.R / 2) & (rho / np.maximum(b, 1e-300) > p.delta / 2); x, b, rho, e = x[ok], b[ok], rho[ok], e[ok]; h = 1e-6
        db = np.stack([(G.b(x + d) - G.b(x - d)) / (2 * h) for d in (np.array([h, 0]), np.array([0, h]))], axis=1)
        gf = np.einsum('nij,ni->nj', s.B[e], o.f[s.t[e]]); gU = np.einsum('nij,ni->nj', s.B[e], o.rho[s.t[e]]) / rho[:, None] - db / b[:, None]
        lN = S.coupling(s, p, np.where(s.bn > 1e-12, o.rho / np.maximum(s.bn, 1e-12), 0), o.Ep)[0]; N = np.exp(lN[s.t[e]].mean(1)); m2 = np.exp(2 * G.mu(x))
        S2 = N ** 2 * (gf ** 2).sum(1) / m2; C = np.sqrt(1 + S2); return 2 * np.pi * (rho * (C * (gU ** 2).sum(1) - N ** 2 / m2 / C * (gU * gf).sum(1) ** 2) * s.a[e] / 3).sum()


def symbolic():
    """div_g(N/W grad f) + k N/W <grad log N, grad f> = N/W [ (g^ij - N^2 f^i f^j/(c+S^2)) f_ij + 2k <grad log N, grad f> ] for g = e^{2mu}(dx^2+dy^2) + b^2 dphi^2"""
    import sympy as sy
    x, y = sy.symbols('x y'); c = sy.Rational(56, 55); f = x**3 - 2*x*y + y**2/3 + x; N = 1 + x**2/5 + x*y/7 + y**2/3; m = 1 + x/3 + y**2/4; b = 1 + x*y/5 + x**2/2   # m = e^{2mu}
    X = (x, y); g = sy.diag(m, m, b**2); gi = g.inv(); Z = (x, y, sy.Symbol('phi')); d = lambda u: [sy.diff(u, z) for z in Z]
    Ga = [[[sum(gi[k, l]*(sy.diff(g[l, i], Z[j]) + sy.diff(g[l, j], Z[i]) - sy.diff(g[i, j], Z[l])) for l in range(3))/2 for j in range(3)] for i in range(3)] for k in range(3)]
    df = d(f); H = [[sy.diff(f, Z[i], Z[j]) - sum(Ga[k][i][j]*df[k] for k in range(3)) for j in range(3)] for i in range(3)]; up = [gi[i, i]*df[i] for i in range(3)]
    g2 = sum(up[i]*df[i] for i in range(3)); S2 = N**2*g2; k = c/(c + S2); W = sy.sqrt(1 + S2/c); pf = sum(up[i]*sy.diff(sy.log(N), Z[i]) for i in range(3))
    rhs = N/W*(sum(gi[i, i]*H[i][i] for i in range(3)) - N**2/(c + S2)*sum(up[i]*up[j]*H[i][j] for i in range(3) for j in range(3)) + 2*k*pf)
    lhs = sum(sy.diff(b*N/W*df[i], X[i]) for i in range(2))/(b*m) + k*N/W*pf
    return max(abs(sy.N((lhs - rhs).subs({x: p, y: r}), 30)) for p, r in ((sy.Rational(1, 3), sy.Rational(2, 7)), (sy.Rational(-3, 5), sy.Rational(4, 9)), (sy.Rational(5, 4), sy.Rational(-1, 6))))


def sets(rng, n):
    """random discs inside O and r < 6 that keep the distance 0.05 from the boundary; e is outside or well inside"""
    out = []
    while len(out) < n:
        c = rng.uniform([0, -6], [6, 6]); rad = rng.uniform(0.15, 1.2); th = np.linspace(0, 2 * np.pi, 200); x = c + rad * np.c_[np.cos(th), np.sin(th)]
        x = np.vstack([x, c + rad / 2 * np.c_[np.cos(th), np.sin(th)], c[None]])
        if G.sdf(x).max() < -0.05 and abs(np.hypot(*(c - G.E)) - rad) > 0.05: out.append((c, rad))
    return out


def tests(s, par, f, rho, Ep, D):
    o = Own(s, par, f, rho, Ep); r1 = []; r2 = []
    th = (np.arange(1440) + .5) * 2 * np.pi / 1440; nu = np.c_[np.cos(th), np.sin(th)]
    for c, rad in D:
        a, g = o.flux_rho(c + rad * nu, nu, np.full(1440, 2 * np.pi * rad / 1440)); r1.append(abs(a) / g); a, g = o.balance(c, rad); r2.append(abs(a) / g)
    e1 = []; e2 = []
    for rad in (0.1, 0.2, 0.4, 0.7):
        a, g = o.flux_rho(G.E + rad * nu, nu, np.full(1440, 2 * np.pi * rad / 1440)); e1.append(abs(a) / g); a, g = o.balance(G.E, rad); e2.append(abs(a) / g)
    h1 = []
    for z, a0 in ((G.Z1, G.A1), (G.Z2, G.A2)):           # circles around points of sigma, the part outside of the half disc
        for al in (0.6, 1.2, 1.9, 2.5):
            c = np.array([a0 * np.sin(al), z + a0 * np.cos(al)]); rad = 0.3; x = c + rad * nu; k = np.hypot(x[:, 0], x[:, 1] - z) > a0
            if x[k, 0].min() < 0.03: continue
            a, g = o.flux_rho(x[k], nu[k], np.full(k.sum(), 2 * np.pi * rad / 1440)); h1.append(abs(a) / g)
    # coupling at random nodes with w > 0 and at e
    N = np.exp(S.coupling(s, par, np.where(s.bn > 1e-12, rho / np.maximum(s.bn, 1e-12), 0), Ep)[0]); i = np.random.default_rng(1).choice(np.where((s.bn > 0.02) & (s.rn < 8))[0], 400, replace=False)
    dN = np.abs(o.N(s.p[i], s.bn[i], rho[i] / s.bn[i]) / N[i] - 1).max()
    print('   own code: N from (4.3) at 400 nodes, largest relative difference %.1e | E\' = %.1f (< E_1 = %g, so lambda_E = 0)' % (dN, o.energy(), par.E1))
    print('   flux of rho_bar (relative to the gross flux): %d discs median %.1e, max %.1e | around e max %.1e | half discs at sigma (%d) max %.1e' % (len(r1), np.median(r1), max(r1), max(e1), len(h1), max(h1)))
    print('   balance of (3.5) (relative): discs median %.1e, max %.1e | around e max %.1e' % (np.median(r2), max(r2), max(e2)), flush=True)


if __name__ == '__main__':
    work, h0, seed, T, nref = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
    t0 = time.time(); os.makedirs(work, exist_ok=True); tag = os.path.join(work, 'h%g_s%d_T%g' % (h0, seed, T))
    p, t, q = G.mesh(h0, 60, seed); np.savez(tag + '_raw.npz', p=p, t=t)
    print('divergence form of (3.5), symbolic check at 3 points: largest difference %.0e' % symbolic()); print('H0 = %g, seed %d, T = %g' % (h0, seed, T))
    print(subprocess.run([sys.executable, os.path.join(here, 'fixmesh.py'), tag + '_raw.npz', tag + '_m0.npz'], capture_output=True, text=True, check=True).stdout.strip())
    s = S.Dom(tag + '_m0.npz'); par = S.params(T=T); print('gamma >= gamma_0:', par.g0ok, ' R = %.3f  kappa R^2 = %.1f' % (G.R, par.kappa * G.R ** 2))
    f, rho, logN, ww, A, S2, Ep, hist = S.solve(s, par, verbose=False, nit=1000); D = sets(np.random.default_rng(7), 40)
    for lev in range(nref + 1):
        if lev:
            p, t, (f, rho) = RT.refine(s.p, s.t, [f, rho]); np.savez(tag + '_m%d.npz' % lev, p=p, t=t); s = S.Dom(tag + '_m%d.npz' % lev); f[s.sig] = T; A = S.Amat(s, f, np.exp(S.coupling(s, par, np.where(s.bn > 1e-12, rho / np.maximum(s.bn, 1e-12), 0), Ep)[0][s.t].mean(1)))[0]; Ep = S.Eprime(s, par, rho, A)
        for it in range(1000):
            fn, rn, logN, ww, A, S2 = S.step(s, par, f, rho, Ep, T, 0.0); df, dr = np.abs(fn - f).max(), np.abs(rn - rho)[s.inn].max(); f = f + .6 * (fn - f); rho = rho + .6 * (rn - rho); Ep = S.Eprime(s, par, rho, A)
            if df + dr < 1e-9: break
        N = np.exp(logN); i = np.argmin(G.de(s.p)); lam = RT.poincare(s); np.savez(tag + '_sol%d.npz' % lev, f=f, rho=rho, logN=logN, Ep=Ep)
        print('nodes %6d: %3d steps, last increment %.0e | max S = %.3f | max rho_bar/R on B_R = %.4f (B1a: <= pi) | f in [%.1e, %.3f] | N in [%.3f, %.3f] (N1: [%.2f, %g]) | at e: Y = %.4f, N = %.4f, w = %.2f | E\' in the solver %.0f | C_R in (B6.1) = %.2f   (%.0f s)'
              % (s.n, it + 1, df + dr, np.sqrt(S2[s.tin].max()), rho[s.inn].max() / G.R, f[s.inn].min(), f.max(), N.min(), N.max(), par.delta, 3 * par.M, rho[i] / s.bn[i], N[i], ww[i], Ep, 1 / lam, time.time() - t0), flush=True)
        tests(s, par, f, rho, Ep, D)

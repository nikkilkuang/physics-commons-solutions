"""Independent numerical realisation of the exterior data (g~,K~) of Step 1-3 of Theorem 2.1.

Everything is written in Cartesian coordinates y (rescaled, S_r <-> |y|=1) with jets (jets.py), so none of the
spherical identities (1.3), (1.4), (2.1), (2.2) of the solution is used when the result is TESTED.
Conventions: 16 pi mu = R + (tr K)^2 - |K|^2,  8 pi J_i = D^j K_ij - D_i tr K.
"""
import jets                                   # sets the thread limits before numpy is imported
from jets import Jet, table, compose3
import numpy as np, itertools, math
R3 = range(3); PI = np.pi; V0 = 4 * PI / 3
EPS = np.zeros((3, 3, 3))
for i, j, k in itertools.permutations(R3):
    EPS[i, j, k] = np.linalg.det(np.eye(3)[[i, j, k]])

# ------------------------------------------------------------------ geometry with jets (generic, no symmetry)
def det3(g):
    return (g[0][0] * (g[1][1] * g[2][2] - g[1][2] * g[2][1]) - g[0][1] * (g[1][0] * g[2][2] - g[1][2] * g[2][0])
            + g[0][2] * (g[1][0] * g[2][1] - g[1][1] * g[2][0]))
def inv3(g):
    di = det3(g).power(-1); o = [[None] * 3 for _ in R3]
    for i in R3:
        for j in R3:
            a, b = [q for q in R3 if q != j]; c, e = [q for q in R3 if q != i]
            o[i][j] = ((g[a][c] * g[b][e] - g[a][e] * g[b][c]) * ((-1) ** (i + j))) * di
    return o
def christoffel(g, gi):
    dg = [[[g[i][j].d(k) for k in R3] for j in R3] for i in R3]
    low = [[[(dg[j][l][i] + dg[i][l][j] - dg[i][j][l]) * 0.5 for l in R3] for j in R3] for i in R3]
    return [[[sum(gi[k][l] * low[i][j][l] for l in R3) for j in R3] for i in R3] for k in R3]    # Gam[k][i][j]
def scalar_curvature(g, gi, G):
    G0 = [[[G[k][i][j].trunc(0) for j in R3] for i in R3] for k in R3]
    out = 0
    for i in R3:
        for j in R3:
            r = sum(G[k][i][j].d(k) - G[k][i][k].d(j) for k in R3)
            r = r + sum(G0[k][k][l] * G0[l][i][j] - G0[k][j][l] * G0[l][i][k] for k in R3 for l in R3)
            out = out + gi[i][j].trunc(0) * r.trunc(0)
    return out.v
def constraints(g, K):
    """returns 16 pi mu, 8 pi J_i (covector) and |8 pi J|_g at the base points."""
    g = [[g[i][j].trunc(2) for j in R3] for i in R3]; K = [[K[i][j].trunc(1) for j in R3] for i in R3]
    gi = inv3(g); G = christoffel(g, gi); R = scalar_curvature(g, gi, G)
    trK = sum(gi[i][j].trunc(1) * K[i][j] for i in R3 for j in R3)
    giv = np.array([[gi[i][j].v for j in R3] for i in R3]); Kv = np.array([[K[i][j].v for j in R3] for i in R3])
    Gv = np.array([[[G[k][i][j].v for j in R3] for i in R3] for k in R3])
    dK = np.array([[[K[i][j].d(k).v for k in R3] for j in R3] for i in R3])                      # dK[i][j][k]
    cov = dK - np.einsum("lkip,ljp->ijkp", Gv, Kv) - np.einsum("lkjp,ilp->ijkp", Gv, Kv)
    J8 = np.einsum("jkp,ijkp->ip", giv, cov) - np.array([trK.d(i).v for i in R3])
    K2 = np.einsum("ikp,jlp,ijp,klp->p", giv, giv, Kv, Kv, optimize=True)
    mu16 = R + trK.v ** 2 - K2
    return mu16, J8, np.sqrt(np.maximum(np.einsum("ijp,ip,jp->p", giv, J8, J8), 0))
def normal(g, s):
    """unit normal nu^i of the level sets of s, and lapse N = 1/|ds|."""
    gi = inv3(g); ds = [s.d(i) for i in R3]
    up = [sum(gi[i][j] * ds[j] for j in R3) for i in R3]
    N = sum(up[i] * ds[i] for i in R3).power(-0.5)
    return [up[i] * N for i in R3], N
def mean_curvature(g, s):
    nu, _ = normal(g, s); sq = det3(g).sqrt()
    return sum((sq * nu[i]).d(i) for i in R3) / sq.trunc(sq.N - 1)
def L_flat(h):
    """linearised scalar curvature at delta: d_i d_j h_ij - Lap tr h."""
    t = h[0][0] + h[1][1] + h[2][2]
    return sum(h[i][j].d(i).d(j) for i in R3 for j in R3) - sum(t.d(i).d(i) for i in R3)
def D_flat(k):
    t = k[0][0] + k[1][1] + k[2][2]
    return [sum(k[i][j].d(j) for j in R3) - t.d(i) for i in R3]
def Hprime_flat(h, n):
    """derivative at t=0 of the mean curvature of |y|=const in delta+t h (derived here from H = div_g nu)."""
    hn = [sum(h[i][j] * n[j] for j in R3) for i in R3]; hnn = sum(hn[i] * n[i] for i in R3)
    t = h[0][0] + h[1][1] + h[2][2]
    return sum((hnn * n[i] * 0.5 - hn[i]).d(i) for i in R3) + sum(n[i] * t.d(i) for i in R3) * 0.5
def proj(n):
    return [[(1.0 if i == j else 0.0) - n[i] * n[j] for j in R3] for i in R3]
def sandwich(P, h):
    Ph = [[sum(P[i][k] * h[k][j] for k in R3) for j in R3] for i in R3]
    o = [[None] * 3 for _ in R3]
    for i in R3:
        for j in range(i, 3):
            o[i][j] = o[j][i] = sum(Ph[i][k] * P[k][j] for k in R3)
    return o

# ------------------------------------------------------------------ sphere quadrature and harmonic polynomials
def sphere_quad(nt=16, nf=32):
    x, w = np.polynomial.legendre.leggauss(nt); ph = 2 * PI * (np.arange(nf) + 0.37) / nf
    X, F = np.meshgrid(x, ph, indexing="ij"); S = np.sqrt(1 - X ** 2)
    return np.stack([S * np.cos(F), S * np.sin(F), X], -1).reshape(-1, 3), np.repeat(w, nf) * 2 * PI / nf
LMAX = 6
def harmonic_basis(q, w):
    out = []
    for l in range(LMAX + 1):
        ms = [m for m in itertools.product(range(l + 1), repeat=3) if sum(m) == l]
        lo = {m: i for i, m in enumerate([m for m in itertools.product(range(l + 1), repeat=3) if sum(m) == l - 2])}
        A = np.zeros((max(len(lo), 1), len(ms)))
        for c, m in enumerate(ms):
            for i in R3:
                if m[i] >= 2:
                    mm = list(m); mm[i] -= 2; A[lo[tuple(mm)], c] += m[i] * (m[i] - 1)
        ns = np.linalg.svd(A)[2][len(ms) - (2 * l + 1):]
        ev = np.stack([q[:, 0] ** m[0] * q[:, 1] ** m[1] * q[:, 2] ** m[2] for m in ms])
        B = ns @ ev; C = np.linalg.cholesky((B * w) @ B.T)
        out.append((ms, np.linalg.solve(C, ns)))
    return out

# ------------------------------------------------------------------ radial cutoffs (C^infinity)
def cutoff(s, sa, sb, K):
    """Taylor coefficients (K+1, points) of a smooth cutoff = 1 for s<=sa, = 0 for s>=sb."""
    t = (s - sa) / (sb - sa); out = np.zeros((K + 1, len(s)), s.dtype); out[0] = t <= 1e-3
    mid = (t > 1e-3) & (t < 1 - 1e-3)
    if mid.any():
        T = Jet.var(t[mid], 0, K, 1)
        e1 = (-(T.power(-1))).exp(); e2 = (-((1 - T).power(-1))).exp()
        out[:, mid] = (e2 / (e1 + e2)).c * (1 / (sb - sa)) ** np.arange(K + 1)[:, None]
    return out
def shift(t):                                  # Taylor coefficients of the derivative
    return t[1:] * np.arange(1, len(t))[:, None]

# ------------------------------------------------------------------ local data at p
def riem_from(P):                              # algebraic curvature tensor from P = Ric - R/4 delta (last axes free)
    I = np.eye(3)
    return (np.einsum("ik,jl...->ijkl...", I, P) + np.einsum("jl,ik...->ijkl...", I, P)
            - np.einsum("il,jk...->ijkl...", I, P) - np.einsum("jk,il...->ijkl...", I, P))
class LocalData:
    """random Ric, nabla Ric (contracted Bianchi), K, nabla K, plus random higher order terms; |J| = ratio*mu."""
    def __init__(self, seed, ratio=0.7, vacuum=False, amp=1.0):
        g = np.random.default_rng(seed); sy = lambda A: (A + np.swapaxes(A, 0, 1)) / 2
        self.K0 = amp * sy(g.normal(size=(3, 3))); self.DK = amp * sy(g.normal(size=(3, 3, 3)))       # DK[i,j,m]
        J8 = np.einsum("ijj->i", self.DK) - np.einsum("jji->i", self.DK)
        if vacuum:
            v = -J8 / 2; self.DK = self.DK + np.einsum("mi,j->ijm", np.eye(3), v) + np.einsum("mj,i->ijm", np.eye(3), v)
            J8 = np.einsum("ijj->i", self.DK) - np.einsum("jji->i", self.DK)
        self.b = J8 / (8 * PI)
        self.a = 0.0 if vacuum else float(np.linalg.norm(self.b) / ratio)
        Ric = amp * sy(g.normal(size=(3, 3))); gauge = np.trace(self.K0) ** 2 - np.sum(self.K0 ** 2)
        Ric += np.eye(3) * (16 * PI * self.a - gauge - np.trace(Ric)) / 3; self.Ric = Ric
        DR = amp * sy(g.normal(size=(3, 3, 3)))                                                       # DR[i,j,m]
        B = np.einsum("iji->j", DR) - 0.5 * np.einsum("iij->j", DR)
        self.DR = DR - (np.einsum("mi,j->ijm", np.eye(3), B) + np.einsum("mj,i->ijm", np.eye(3), B)) / 3
        I = np.eye(3)
        self.G2 = -riem_from(Ric - I * np.trace(Ric) / 4) / 3
        self.G3 = -riem_from(self.DR - np.einsum("ij,m->ijm", I, np.einsum("iim->m", self.DR)) / 4) / 6
        self.G4 = -riem_from(amp * sy(g.normal(size=(3, 3, 3, 3)))) / 10
        self.Kq = amp * sy(g.normal(size=(3, 3, 3, 3))) / 2
    def g2(self, y): return self._even(self.G2[..., None], y, 0)
    def _even(self, G, y, extra):              # -> sum G_ikjl(...) y_k y_l (contracted with extra y's)
        yy = [[y[k] * y[l] for l in R3] for k in R3]; o = [[None] * 3 for _ in R3]
        for i in R3:
            for j in range(i, 3):
                t = 0
                for k in R3:
                    for l in R3:
                        if extra == 0: c = float(G[i, k, j, l, 0]); t = t + yy[k][l] * c
                        elif extra == 1: t = t + yy[k][l] * sum(y[m] * float(G[i, k, j, l, m]) for m in R3)
                        else: t = t + yy[k][l] * sum(yy[m][n] * float(G[i, k, j, l, m, n]) for m in R3 for n in R3)
                o[i][j] = o[j][i] = t
        return o
    def K1(self, y): return [[sum(y[m] * float(self.DK[i, j, m]) for m in R3) for j in R3] for i in R3]
    def rescaled(self, r, y):
        """(g_r, K_r): y/|y| lines are geodesics since g_ij(y) y_j = y_i, so |y|=1 is the geodesic sphere S_r."""
        g2, g3, g4 = self.g2(y), self._even(self.G3, y, 1), self._even(self.G4, y, 2); K1 = self.K1(y)
        g = [[g2[i][j] * r ** 2 + g3[i][j] * r ** 3 + g4[i][j] * r ** 4 + (1.0 if i == j else 0.0) for j in R3] for i in R3]
        K = [[K1[i][j] * r ** 2 + sum(y[m] * y[n] * float(self.Kq[i, j, m, n]) for m in R3 for n in R3) * r ** 3
              + r * self.K0[i, j] for j in R3] for i in R3]
        return g, K

# ------------------------------------------------------------------ the construction
class Exterior:
    def __init__(self, data, delta, za=1.05, zb=1.5, dtype=float):
        self.D, self.delta, self.za, self.zb, self.dt = data, delta, za, zb, dtype
        self.da, self.db = 1 + delta / 4, 1 + delta
        self.q, self.w = sphere_quad(); self.H = harmonic_basis(self.q, self.w)
        x, gw = np.polynomial.legendre.leggauss(16); self.gl = (x, gw)
        self.solve_linear()
        self.cdelta = 4 * PI * self.radial_integrals(np.array([2.0]))["d"][0]
        self.Ed = (V0 + self.cdelta) * data.a + 8 * PI * delta          # claimed values
        self.Pd = (V0 + self.cdelta) * data.b
    # -- evaluation of harmonic polynomials with jets
    def harm(self, l, coef, y):                                          # sum_j coef_j H_lj(y), homogeneous degree l
        ms, B = self.H[l]; c = coef @ B; pw = [[None, y[i]] for i in R3]
        for i in R3:
            for _ in range(2, l + 1): pw[i].append(pw[i][-1] * y[i])
        if l == 0: return Jet.const(np.full_like(y[0].v, c[0]), y[0].N, 3)
        t = 0
        for m, cc in zip(ms, c):
            f = None
            for i in R3:
                if m[i]: f = pw[i][m[i]] if f is None else f * pw[i][m[i]]
            t = t + f * float(cc)
        return t
    def project(self, f):                                                # f at quadrature nodes -> coefficients
        co, rec = [], 0
        for l in range(LMAX + 1):
            ms, B = self.H[l]; ev = B @ np.stack([np.prod(self.q ** np.array(m), 1) for m in ms])
            c = ev @ (self.w * f); co.append(c); rec = rec + c @ ev
        return co, float(np.max(np.abs(rec - f)))
    def solve_linear(self):
        D, q, w = self.D, self.q, self.w; n = q
        y = [Jet.var(q[:, i].copy(), i, 3, 3) for i in R3]; s = (y[0] * y[0] + y[1] * y[1] + y[2] * y[2]).sqrt(); si = s.power(-1)
        nn = [y[i] * si for i in R3]; Pj = proj(nn)
        h2 = self.h2(y); h2T = sandwich(Pj, h2)
        L0, L1, L2 = [L_flat([[h2T[i][j] * f for j in R3] for i in R3]).v for f in (1.0, s, s * s)]
        a0 = L0; b0 = L1 - a0; c0 = (L2 - a0 - 2 * b0) / 2                # L(zeta h) = zeta a0 + s zeta' b0 + s^2 zeta'' c0
        u1 = (Hprime_flat(h2T, nn) - Hprime_flat(h2, nn)).v
        (self.ca, e1), (self.cb, e2), (self.cc, e3), (self.cu, e4) = map(self.project, (a0, b0, c0, u1))
        # momentum part
        K1 = np.array([[k.v for k in r] for r in D.K1(y)]); K1n = np.einsum("ijp,pj->pi", K1, n)
        knn = np.einsum("pi,pi->p", K1n, n); p1 = np.einsum("iip->p", K1) - knn; om1 = K1n - knn[:, None] * n
        self.alpha = 3 / (4 * PI) * (w * p1) @ n; self.beta = 3 / (8 * PI) * w @ om1
        self.eq23 = float(np.max(np.abs(-(4 * PI / 3) * self.alpha + (8 * PI / 3) * self.beta - 8 * PI * V0 * D.b)))
        self.ang = float(np.max(np.abs(w @ np.cross(n, om1))))
        p1p = p1 - n @ self.alpha; om1p = om1 - (self.beta - (n @ self.beta)[:, None] * n)
        self.cp, e5 = self.project(p1p); self.cphi, self.cpsi, rec = [np.zeros(1)], [np.zeros(1)], 0
        for l in range(1, LMAX + 1):
            f1, f2 = [], []
            for j in range(2 * l + 1):
                Y = self.harm(l, np.eye(2 * l + 1)[j], [t.trunc(1) for t in y]); G = np.stack([Y.d(i).v for i in R3], 1)
                G = G - np.sum(G * n, 1)[:, None] * n; T = np.cross(n, G); f1.append(G); f2.append(T)
            c1 = np.array([np.sum(w[:, None] * om1p * G) for G in f1]) / (l * (l + 1)); c2 = np.array([np.sum(w[:, None] * om1p * T) for T in f2]) / (l * (l + 1))
            self.cphi.append(c1); self.cpsi.append(c2)
            rec = rec + np.einsum("j,jpi->pi", c1, np.array(f1)) + np.einsum("j,jpi->pi", c2, np.array(f2))
        self.proj_res = max(e1, e2, e3, e4, e5, float(np.max(np.abs(rec - om1p))))
        self.first_harm = max(float(np.max(np.abs(c[1]))) for c in (self.cp, self.cphi, self.cpsi))
    def h2(self, y):
        g2 = self.D.g2(y); dq = [sum(y[j] * float(self.D.K0[i, j]) for j in R3) for i in R3]
        return [[g2[i][j] + dq[i] * dq[j] for j in R3] for i in R3]
    # -- radial integrals over [1,s] by composite Gauss-Legendre
    def radial_integrals(self, su):
        x, gw = self.gl; out = {("I", l, m): np.zeros(len(su)) for l in range(LMAX + 1) for m in R3}; out["d"] = np.zeros(len(su))
        brk = np.concatenate([np.linspace(1, self.db, 13), np.linspace(self.db, self.zb, 25)[1:]])
        sc = np.minimum(su, brk[-1]); kk = np.clip(np.searchsorted(brk, sc, side="right") - 1, 0, len(brk) - 2)
        hb = np.diff(brk) / 2; tb = brk[:-1, None] + hb[:, None] * (x + 1)            # full panels
        hs = (sc - brk[kk]) / 2; ts = brk[kk][:, None] + hs[:, None] * (x + 1)        # last, partial panel
        def cum(fun):
            full = np.concatenate([[0], np.cumsum(hb * (fun(tb.ravel()).reshape(tb.shape) @ gw))])
            return full[kk] + hs * (fun(ts.ravel()).reshape(ts.shape) @ gw)
        z = lambda t: cutoff(t, self.za, self.zb, 2)
        for l in range(LMAX + 1):
            lam = l * (l + 1) / 2
            for m in R3:
                out["I", l, m] = cum(lambda t: t ** (lam + 2 + m) * z(t)[m] * math.factorial(m))
        out["d"] = cum(lambda t: t ** 2 * cutoff(t, self.da, self.db, 0)[0])
        return out
    # -- everything that depends on s only, as Taylor coefficients at the unique radii
    def radial(self, su, K):
        z = cutoff(su, self.za, self.zb, K + 3); zd = cutoff(su, self.da, self.db, K + 1)
        J1 = lambda t: Jet(t[:K + 1], K, 1); S = Jet.var(su, 0, K, 1)
        Z, Z1, Z2, Zd = J1(z), J1(shift(z)), J1(shift(shift(z))), J1(zd)
        I = self.radial_integrals(su); o = dict(z=Z, z1=Z1, zd=Zd, S=S); a = self.D.a
        x1 = lambda J: Jet(J.c[..., None], K, 1)
        W = []
        for l in range(LMAX + 1):
            lam = l * (l + 1) / 2
            w0 = (su ** (-lam))[:, None] * (self.cu[l] - 0.5 * (I["I", l, 0][:, None] * self.ca[l] + I["I", l, 1][:, None] * self.cb[l] + I["I", l, 2][:, None] * self.cc[l]))
            F = -(x1(Z) * self.ca[l] + x1(S * Z1) * self.cb[l] + x1(S * S * Z2) * self.cc[l])
            if l == 0:
                e = 1 / float(self.H[0][1][0, 0])                        # constant function 1 = e*H_00
                w0 = w0 + (8 * PI * e * (a * I["d"] + self.delta * 2 * (1 - su ** -0.5)))[:, None]
                F = F + x1((Zd * a + S.power(-3.5) * self.delta) * (16 * PI * e))
            src = x1(S * S * 0.5) * F; Si = x1(S.power(-1)); w = Jet.const(w0, K, 1)
            for _ in range(K):                                           # Taylor coefficients from w' = -lam w/s + s^2 F/2
                rhs = src - Si * w * lam; c = w.c.copy(); c[1:] = rhs.c[:-1] / np.arange(1, K + 1)[:, None, None]; w = Jet(c, K, 1)
            W.append(w)
        o["W"] = W
        b, al = self.D.b, self.alpha; Pd = b * (V0 + self.cdelta_val())
        Phi0 = 8 * PI * (V0 + 4 * PI * I["d"])                            # Phi = Phi_s * b
        ph = Jet.const(Phi0, K, 1); r = S * S * Zd * (32 * PI ** 2); c = ph.c.copy(); c[1:] = r.c[:-1] / np.arange(1, K + 1)[:, None]
        Phis = Jet(c, K, 1); S2 = S.power(-2)
        A = x1(Z) * al - x1((1 - Z) * S2 * 3.0) * Pd
        zz = J1(shift(z)); S3 = S.power(-3)
        dA = x1(zz) * al + x1(zz * S2 * 3.0 + (1 - Z) * S3 * 6.0) * Pd
        B = (A + x1(Phis * S2 * (3 / (4 * PI))) * b) * 0.5
        C = x1(S * Zd * (4 * PI)) * b + B + A * 0.5 + x1(S) * dA * 0.5
        o.update(A=A, B=B, C=C)
        return o
    def cdelta_val(self):
        if not hasattr(self, "_cd"): self._cd = 4 * PI * self.radial_integrals(np.array([2.0]))["d"][0]
        return self._cd
    # -- linear solution h~, k~ and the pre-correction data g#, K#
    def linear(self, pts, N=4):
        y = [Jet.var(pts[:, i].copy(), i, N, 3) for i in R3]; s = (y[0] * y[0] + y[1] * y[1] + y[2] * y[2]).sqrt(); si = s.power(-1)
        n = [y[i] * si for i in R3]; P = proj(n)
        su, inv = np.unique(s.v, return_inverse=True); rad = self.radial(su, N)
        on = lambda J, j=None: s.of(J.c[:N + 1][:, inv] if j is None else J.c[:N + 1][:, inv, j])
        z, z1, zd = on(rad["z"]), on(rad["z1"]), on(rad["zd"])
        h2T = sandwich(P, self.h2(y)); u = 0
        for l in range(LMAX + 1):
            if max(np.max(np.abs(c[l])) for c in (self.ca, self.cb, self.cc, self.cu)) < 1e-12 and l > 0: continue
            for j in range(2 * l + 1):
                u = u + on(rad["W"][l], j) * self.harm(l, np.eye(2 * l + 1)[j], n)
        u = u * si
        ht = [[z * h2T[i][j] + u * n[i] * n[j] for j in R3] for i in R3]
        # k'
        kap, tr, om, khat = 0, 0, [0, 0, 0], [[0] * 3 for _ in R3]
        for l in range(2, LMAX + 1):
            cp, cf, cs = self.cp[l], self.cphi[l], self.cpsi[l]; L = l * (l + 1.0)
            if max(np.max(np.abs(c)) for c in (cp, cf, cs)) < 1e-12: continue
            Yp, Yf, Ys = [self.harm(l, c, n) for c in (cp, cf, cs)]       # 0-homogeneous functions of y
            tr = tr + z * Yp; kp = (z + s * z1) * Yp * 0.5 + si * z * Yf * (L / 2); kap = kap + kp
            dYf = [Yf.d(i) for i in R3]; dYs = [Ys.d(i) for i in R3]
            tor = [sum(n[j] * dYs[k] * EPS[i, j, k] for j in R3 for k in R3 if EPS[i, j, k]) for i in R3]
            om = [om[i] + z * (dYf[i] + tor[i]) for i in R3]
            # spheroidal potential of V_A = D_A[ -z' f - 2 z f/s + kappa + p/2 ], toroidal -z' psi - 2 z psi/s
            fac = 2 / (2 - L); s2 = s * s
            for Yq, cr in ((Yp, (z * 2.0 + s * z1) * 0.5), (Yf, -z1 - si * z * 2.0 + si * z * (L / 2))):
                He = sandwich(P, [[Yq.d(i).d(j) for j in R3] for i in R3]); t = (He[0][0] + He[1][1] + He[2][2]) * 0.5
                khat = [[khat[i][j] + s2 * cr * fac * (He[i][j] - t * P[i][j]) for j in R3] for i in R3]
            dt = [[tor[i].d(j) for j in R3] for i in R3]
            sy = sandwich(P, [[(dt[i][j] + dt[j][i]) * 0.5 for j in R3] for i in R3]); cr = (-z1 - si * z * 2.0) * fac * s2
            khat = [[khat[i][j] + cr * sy[i][j] for j in R3] for i in R3]
        k1 = [[kap * n[i] * n[j] + om[i] * n[j] + om[j] * n[i] + tr * P[i][j] * 0.5 + khat[i][j] for j in R3] for i in R3]
        # k''
        A, B, C = [[on(rad[X], i) for i in R3] for X in "ABC"]; dot = lambda X: X[0] * n[0] + X[1] * n[1] + X[2] * n[2]
        An, Bn, Cn = dot(A), dot(B), dot(C); BT = [B[i] - Bn * n[i] for i in R3]
        k2 = [[Cn * n[i] * n[j] + BT[i] * n[j] + BT[j] * n[i] + An * P[i][j] * 0.5 for j in R3] for i in R3]
        kt = [[k1[i][j] + k2[i][j] for j in R3] for i in R3]
        q = sum(y[i] * y[j] * float(self.D.K0[i, j]) for i in R3 for j in R3) * 0.5; f = z * q; df = [f.d(i) for i in R3]
        return dict(y=y, s=s, si=si, n=n, P=P, z=z, zd=zd, u=u, ht=ht, kt=kt, k1=k1, k2=k2, f=f, df=df,
                    Hf=[[df[i].d(j) for j in R3] for i in R3])
    def sharp(self, r, Q):
        g = [[(Q["ht"][i][j] - Q["df"][i] * Q["df"][j]) * r ** 2 + (1.0 if i == j else 0.0) for j in R3] for i in R3]
        K = [[Q["Hf"][i][j] * r + Q["kt"][i][j] * r ** 2 for j in R3] for i in R3]
        return g, K
    def bdata(self, g, K, Q):
        """the four boundary data on level sets of s as jets (tensors as tangential Cartesian components)."""
        n, P, s = Q["n"], Q["P"], Q["s"]; nu, N = normal(g, s); H = mean_curvature(g, s); gi = inv3(g)
        Kn = [sum(K[i][j] * nu[j] for j in R3) for i in R3]; Knn = sum(Kn[i] * nu[i] for i in R3)
        p = sum(gi[i][j] * K[i][j] for i in R3 for j in R3) - Knn
        om = [sum(P[i][j] * Kn[j] for j in R3) for i in R3]
        return dict(gam=sandwich(P, g), H=H, p=p, om=om, nu=nu, N=N)
    def corrected(self, r, Q, dirs, inv):
        """g~, K~ of Step 3 at the points of Q; dirs[inv] = y/|y|.  Exact matching of the four data."""
        g, K = self.sharp(r, Q); Q1 = self.linear(dirs, 4); g1, K1 = self.sharp(r, Q1)
        gr, Kr = self.D.rescaled(r, Q1["y"]); bd = self.bdata(gr, Kr, Q1); P1, n1 = Q1["P"], Q1["n"]
        dG = sandwich(P1, [[gr[i][j] - g1[i][j] for j in R3] for i in R3])        # gamma_r - gamma#, meaningful on |y|=1
        maps1 = [t for t in n1]; ext = lambda F: compose3(F, maps1)               # s-independent extension of functions
        gss = [[g1[i][j] + ext(dG[i][j]) * Q1["si"] * Q1["si"] for j in R3] for i in R3]   # zeta = 1 near s = 1
        b2 = self.bdata(gss, K1, Q1); gr1 = bd["gam"]
        trs = sum(inv3(gss)[i][j] * P1[i][j] for i in R3 for j in R3)             # tr_{gamma_r} sigma at s=1
        nu2 = b2["nu"]; Pnn = sum(P1[i][j] * nu2[i] * nu2[j] for i in R3 for j in R3); trs = trs - Pnn
        beta = (bd["H"] - b2["H"]) * b2["N"] * 2.0 / trs
        lam = bd["p"] - b2["p"]; X = [n1[i] - b2["N"] * nu2[i] for i in R3]
        gX = [sum(gr1[i][j] * X[j] for j in R3) for i in R3]
        th = [b2["N"] * (bd["om"][i] - b2["om"][i]) + lam * gX[i] * 0.5 for i in R3]
        th = [sum(P1[i][j] * th[j] for j in R3) for i in R3]
        take = lambda F: Jet(F.c[:, inv], F.N, 3); m = Q["n"]; co = lambda F: compose3(take(F), m)
        si2 = Q["si"] * Q["si"]; z = Q["z"]; sm = Q["s"] - 1.0; be, la = co(beta), co(lam); thy = [co(t) for t in th]
        gt = [[g[i][j] + z * si2 * (co(dG[i][j]) + sm * be * Q["P"][i][j]) for j in R3] for i in R3]
        Kt = [[K[i][j] + z * (la * co(gr1[i][j]) * si2 * 0.5 + Q["si"] * (thy[i] * m[j] + thy[j] * m[i])) for j in R3] for i in R3]
        sizes = dict(beta=np.max(np.abs(beta.v)), lam=np.max(np.abs(lam.v)), theta=max(np.max(np.abs(t.v)) for t in th),
                     dgam=max(np.max(np.abs(dG[i][j].v)) for i in R3 for j in R3))
        return gt, Kt, sizes

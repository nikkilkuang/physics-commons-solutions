"""m-mode discretisation of the linearised Einstein equations on Kerr (harmonic chart components).

Coordinates: tau = T - r - 2M ln r (hyperboloidal, horizon penetrating), x=1/r in [0,1/r_+], theta, phit.
Unknowns   : h_AB = x * sum_l u^{AB}_l(tau,x) Theta_l^{|mu|}(theta) e^{i mu phit},  mu = m - s_A - s_B.
Radial     : Legendre-Gauss-Lobatto domains covering [0,1/r_+], one interface at x=1/r0 where u is continuous and u_x jumps;
             weak-form coupling of the domains, the delta source is the load of the interface node (exact, no smearing).
Result     : M0 u'' + M1 u' + M2 u = -(G1 J'(tau) + G2 J(tau)),   J = jump vector of u_x per channel (G1=0 in the weak form).
No boundary condition is imposed: x=0 (scri+) and x=1/r_+ (horizon) are characteristic, the equation is collocated there.
"""

import os, pickle
import numpy as np
from coeffs import COMP, SPIN, IDX, EV, scaled_tables, oneform_tables, gauge_tables, map_tables, geometry


def legendre(mu, ls, ct):
    """normalised associated Legendre functions (int Theta^2 sin = 1, no Condon-Shortley phase) and d/dtheta"""
    mu = abs(mu)
    ct = np.asarray(ct, float)
    st = np.sqrt((1 - ct) * (1 + ct))
    L = max(ls) + 1
    P = np.zeros((L + 2,) + ct.shape)
    p = np.sqrt(0.5) * np.ones_like(ct)
    for k in range(1, mu + 1):
        p = p * st * np.sqrt((2 * k + 1) / (2 * k))
    P[mu] = p
    P[mu + 1] = np.sqrt(2 * mu + 3) * ct * p
    for l in range(mu + 2, L + 2):
        A = np.sqrt((4 * l * l - 1) / (l * l - mu * mu))
        B = np.sqrt(((l - 1) ** 2 - mu * mu) / (4 * (l - 1) ** 2 - 1))
        P[l] = A * (ct * P[l - 1] - B * P[l - 2])
    out = np.array([P[l] for l in ls])
    # sin dTheta/dtheta = l c_{l+1} Theta_{l+1} - (l+1) c_l Theta_{l-1},  c_l = sqrt((l^2-mu^2)/(4l^2-1))
    c = lambda l: np.sqrt(max(l * l - mu * mu, 0) / (4 * l * l - 1)) if l > 0 else 0.0
    d = np.array([(l * c(l + 1) * P[l + 1] - ((l + 1) * c(l) * P[l - 1] if l > mu else 0)) for l in ls]) / st
    return out, d


def cheb(N, a, b):
    """Chebyshev-Lobatto nodes (increasing) on [a,b] and differentiation matrices"""
    k = np.arange(N + 1)
    xi = -np.cos(np.pi * k / N)
    c = np.ones(N + 1)
    c[0] = c[-1] = 2
    c = c * (-1.0) ** k
    # differences via trigonometric identity for accuracy
    dX = np.array([[2 * np.sin((i + j) * np.pi / (2 * N)) * np.sin((i - j) * np.pi / (2 * N)) for j in k] for i in k])
    D = np.outer(c, 1 / c) / (dX + np.eye(N + 1))
    D -= np.diag(D.sum(axis=1))
    D *= 2 / (b - a)
    D2 = D @ D
    D2 -= np.diag(D2.sum(axis=1))
    x = a + (b - a) * np.where(xi < 0, np.sin(np.pi * k / (2 * N)) ** 2, 1 - np.cos(np.pi * k / (2 * N)) ** 2)
    x[0], x[-1] = a, b
    return x, D, D2


def lgl(N, a, b):
    """Legendre-Gauss-Lobatto nodes (increasing) on [a,b], differentiation matrices and quadrature weights (diagonal-norm SBP)"""
    P = np.polynomial.legendre
    c = np.zeros(N + 1)
    c[N] = 1
    dc = P.legder(c)
    xi = np.concatenate([[-1.0], np.sort(P.legroots(dc).real), [1.0]])
    for _ in range(4):
        xi[1:-1] -= P.legval(xi[1:-1], dc) / P.legval(xi[1:-1], P.legder(dc))
    xi = (xi - xi[::-1]) / 2
    L = P.legval(xi, c)
    dX = xi[:, None] - xi[None, :] + np.eye(N + 1)
    D = L[:, None] / L[None, :] / dX
    np.fill_diagonal(D, 0.0)
    D -= np.diag(D.sum(axis=1))
    D *= 2 / (b - a)
    D2 = D @ D
    D2 -= np.diag(D2.sum(axis=1))
    x = (a + b) / 2 + (b - a) / 2 * xi
    x[0], x[-1] = a, b
    return x, D, D2, (b - a) / (N * (N + 1) * L**2)


def bary(xs, x):
    """interpolation matrix from Chebyshev-Gauss nodes xs (on their interval) to x"""
    n = len(xs)
    k = np.arange(n)
    w = (-1.0) ** k * np.sin((2 * k + 1) * np.pi / (2 * n))
    I = np.zeros((len(x), n))
    for i, xx in enumerate(x):
        d = xx - xs
        j = np.argmin(abs(d))
        if d[j] == 0:
            I[i, j] = 1
        else:
            t = w / d
            I[i] = t / t.sum()
    return I


def bary_lgl(xs, x):
    """interpolation matrix from Legendre-Gauss-Lobatto nodes xs (a whole element, end points included) to x; exact for polynomials of degree len(xs)-1"""
    N = len(xs) - 1
    xi = (2 * np.asarray(xs) - xs[0] - xs[-1]) / (xs[-1] - xs[0])
    w = 1 / np.polynomial.legendre.legval(xi, [0] * N + [1])
    I = np.zeros((len(x), N + 1))
    for i, xx in enumerate(x):
        d = xx - xs
        j = np.argmin(abs(d))
        if d[j] == 0:
            I[i, j] = 1
        else:
            t = w / d
            I[i] = t / t.sum()
    return I


def total_j(comps, ch, m):
    """Channel combinations with definite l and total angular momentum J (J^2=L^2+S^2+2L.S acting by Lie derivative on the tensor field).
    Returns lists of (J, l, channel indices, weights-scaled orthonormal vector) and the scaling w that makes J^2 symmetric."""
    k = len(comps[0])
    nrm = {"T": 1, "Z": 1, "+": 2, "-": 2}
    w = np.array([np.sqrt(np.prod([nrm[s] for s in c]) * (2 if k == 2 and c[0] != c[1] else 1)) for c in comps], float)
    sp = {"Z": {"+": -1.0}, "-": {"Z": 2.0}}
    sm = {"Z": {"-": 1.0}, "+": {"Z": -2.0}}  # S_+- acting on dX^A
    idx = {c: i for i, c in enumerate(comps)}
    idx.update({c[::-1]: i for i, c in enumerate(comps)})
    nc = len(comps)

    def rep(s):  # (S h)_{CD} on the independent components
        T = np.zeros((nc, nc))
        for i, c in enumerate(comps):
            for pos in range(k):
                for A in s:
                    if c[pos] in s[A]:
                        d = list(c)
                        d[pos] = A
                        T[i, idx[tuple(d)]] += s[A][c[pos]]
        return T

    P, Q = rep(sp), rep(sm)
    sz = np.array([sum(SPIN[s] for s in c) for c in comps], float)
    S2 = np.diag(sz**2) + (P @ Q + Q @ P) / 2
    sg = lambda mu: (-1.0) ** mu if mu >= 0 else 1.0
    lad = lambda l, mu, s: sg(mu) * sg(mu + s) * np.sqrt(max(l * (l + 1) - mu * (mu + s), 0))
    out = []
    for l in sorted({c[2] for c in ch}):
        ii = [i for i, c in enumerate(ch) if c[2] == l]
        cc = [ch[i][0] for i in ii]
        mu = [ch[i][1] for i in ii]
        J2 = np.array(
            [
                [
                    (l * (l + 1) + 2 * mu[q] * sz[cc[q]] if p == q else 0)
                    + S2[cc[p], cc[q]]
                    + Q[cc[p], cc[q]] * lad(l, mu[q], 1)
                    + P[cc[p], cc[q]] * lad(l, mu[q], -1)
                    for q in range(len(ii))
                ]
                for p in range(len(ii))
            ]
        )
        J2 = w[cc][:, None] * J2 / w[cc][None, :]
        assert np.abs(J2 - J2.T).max() < 1e-9 * (l + 1) ** 2, "J^2 not symmetric"
        e, V = np.linalg.eigh(J2)
        j = np.round(-0.5 + np.sqrt(0.25 + np.maximum(e, 0)))
        assert np.abs(e - j * (j + 1)).max() < 1e-8 * (l + 1) ** 2, "J not integer"
        out += [(int(j[k_]), l, ii, V[:, k_]) for k_ in range(len(ii))]
    return out, np.array([w[c[0]] for c in ch])


CACHE = os.environ.get("KERR_TABLES", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tables"))


def limit_threads(n):
    """context manager: at most n BLAS threads (OpenBLAS cannot enlarge its pool after the start of the process)"""
    from threadpoolctl import threadpool_info, threadpool_limits

    return threadpool_limits(min([n] + [p["num_threads"] for p in threadpool_info()]))


def cached_tables(M, a, r0, gauge, nth=48, nc=None, kind="tensor", edges=None, cache=CACHE):
    """Tables with an on-disk cache (directory: environment variable KERR_TABLES, default ../tables; about 20 MB per file)"""
    if "@" in gauge:  # filtered driver: the tables are those without driver
        t = cached_tables(M, a, r0, gauge.split(":")[0], nth, nc, kind, edges, cache)
        t.gauge = gauge
        return t
    os.makedirs(cache, exist_ok=True)
    tag = "" if edges is None else "_e" + "_".join("%.6g" % e for e in edges)
    tag += "" if nc is None else "_c" + "_".join(map(str, nc))
    fn = f"{cache}/{kind}_{gauge}_M{M}_a{a}_r{r0}_{nth}{tag}.pkl"
    if os.path.exists(fn):
        with open(fn, "rb") as f:
            return pickle.load(f)
    t = Tables(M, a, r0, gauge, nth, nc, kind, edges)
    tmp = fn + f".{os.getpid()}"
    with open(tmp, "wb") as f:
        pickle.dump(t, f, protocol=4)
    os.replace(tmp, fn)
    return t


class Tables:
    """coefficient tables on a sampling grid; independent of m, reusable"""

    def __init__(self, M, a, r0, gauge, nth=48, nc=None, kind="tensor", edges=None):
        """edges: interior domain boundaries in units of 1/r0 (must contain 1); default: a single interface at the particle"""
        self.M, self.a, self.r0, self.gauge, self.kind = M, a, r0, gauge, kind
        gauge = gauge.split(":")[0] if "@" in gauge else gauge  # with a filter the driver is added in Mode
        self.rp, self.rm = M + np.sqrt(M * M - a * a), M - np.sqrt(M * M - a * a)
        inner = [1.0] if edges is None else sorted(edges)
        assert 1.0 in inner
        b = [0.0] + [e / r0 for e in inner] + [1 / self.rp]
        self.edges = list(zip(b[:-1], b[1:]))
        self.isrc = inner.index(1.0)
        nc = nc or ((36, 44) if edges is None else (32,) * len(self.edges))
        self.ct, self.w = np.polynomial.legendre.leggauss(nth)
        self.xs = []
        self.t = []
        for (xa, xb), n in zip(self.edges, nc):
            k = np.arange(n)
            xg = (xa + xb) / 2 - (xb - xa) / 2 * np.cos((2 * k + 1) * np.pi / (2 * n))
            R, C = np.meshgrid(1 / np.asarray(xg, np.longdouble), self.ct, indexing="ij")
            f = (
                scaled_tables(R, C, M, a, gauge)
                if kind == "tensor"
                else (
                    oneform_tables(R, C, M, a)
                    if kind == "oneform"
                    else gauge_tables(R, C, M, a, gauge) if kind == "gauge" else map_tables(R, C, M, a, kind, gauge)
                )
            )
            self.xs.append(xg)
            self.t.append({k_: np.asarray(v, complex) for k_, v in f.items()})


class Mode:
    def __init__(self, tab, m, lmax, N=(26, 34), equatorial=True, parity=0, interface="weak", trunc="J", jmin=0):
        """jmin: drop the multiplets J<jmin (only meaningful for a=0, where J is conserved).  trunc='J': keep complete multiplets of total angular momentum J<=lmax (channels up to l=lmax+2); trunc='l': cut every component at
        l<=lmax (breaks the highest multiplets and creates spurious growing modes at the truncation edge).
        equatorial: keep only the parity sector of the orbital-plane reflection (parity=0: even fields).
        interface='weak'  : LGL nodes; the interface node obeys the weighted mean of the two one-sided equations plus the flux jump
                            (spectral-element weak form, energy stable for the scalar wave operator); the delta source is its load;
        interface='strong': Chebyshev nodes, u_x matching imposed exactly and interface values eliminated. This variant has spurious
                            exponentially growing grid modes (see spectrum_full.py) and is kept for frequency-domain cross-checks.
        """
        self.tab, self.m, self.lmax = tab, m, lmax
        self.reflection, self.parity = equatorial, parity
        M, a = tab.M, tab.a
        self.M, self.a = M, a
        comps = COMP if tab.kind == "tensor" else [("T",), ("+",), ("-",), ("Z",)]
        ltop = lmax + (len(comps[0]) if trunc == "J" else 0)
        self.comps = comps
        self.ch = []
        self.blk = []
        for i, c in enumerate(comps):
            mu = m - sum(SPIN[s] for s in c)
            nz = sum(s == "Z" for s in c)
            ls = [l for l in range(abs(mu), ltop + 1) if (not equatorial) or (l + mu + nz + parity) % 2 == 0]
            self.blk.append((len(self.ch), len(self.ch) + len(ls), mu, ls))
            self.ch += [(i, mu, l) for l in ls]
        self.nf = len(self.ch)
        self.trunc = trunc
        self._basis(lmax, jmin)
        self.N = N
        self.scheme = interface
        getattr(self, "_radial_" + interface)(N)
        self.outer, self.inner = np.where(self.x < 1 / tab.r0)[0], np.where(self.x > 1 / tab.r0)[0]
        self.n = self.nq * self.nx
        self._assemble()
        if "@" in tab.gauge:  # driver with filtered functionals, l <= lmax - offset
            from filtered import add_filtered

            add_filtered(self, lmax - int(tab.gauge.split("@")[1]))

    def _basis(self, lmax, jmin=0):
        """E: evolved -> full channels, R: full -> evolved (R E = 1); self.lq, self.jq: l and J of the evolved channels"""
        nf = self.nf
        if self.trunc == "l":
            self.nq = nf
            self.E = self.R = None
            self.lq = np.array([c[2] for c in self.ch])
            self.jq = self.lq
            return
        jl, w = total_j(self.comps, self.ch, self.m)
        E = []
        R = []
        self.lq, self.jq = [], []
        low = {
            l for l in {c[2] for c in self.ch} if all(jmin <= j <= lmax for j, l_, *_ in jl if l_ == l)
        }  # complete l-shells keep the component basis
        for i, c in enumerate(self.ch):
            if c[2] in low:
                v = np.zeros(nf)
                v[i] = 1
                E.append(v)
                R.append(v)
                self.lq.append(c[2])
                self.jq.append(c[2])
        for j, l, ii, v in jl:
            if l not in low and jmin <= j <= lmax:
                q = np.zeros(nf)
                q[ii] = v
                E.append(q / w)
                R.append(q * w)
                self.lq.append(l)
                self.jq.append(j)
        self.E, self.R = np.array(E).T, np.array(R)
        self.nq = self.E.shape[1]
        self.lq, self.jq = np.array(self.lq), np.array(self.jq)

    def expand(self, u):
        """evolved unknowns (…) -> array [full channel, node]"""
        U = u.reshape(self.nq, -1)
        return U if self.E is None else self.E @ U

    def restrict(self, U):
        return U if self.R is None else self.R @ U

    def _radial_weak(self, N):
        tab = self.tab
        K = len(tab.edges)
        assert len(N) == K
        D = [lgl(n, *e) for n, e in zip(N, tab.edges)]
        st = np.concatenate([[0], np.cumsum(N)])
        nx = self.nx = st[-1] + 1
        Q1 = np.zeros((nx, nx))
        Q2 = np.zeros((nx, nx))
        W = np.zeros(nx)
        self.x = np.zeros(nx)
        self.dom = np.zeros(nx, int)
        for k, (xk, d1, d2, w) in enumerate(D):
            r = slice(st[k], st[k] + N[k] + 1)
            Q1[r, r] += w[:, None] * d1
            Q2[r, r] += w[:, None] * d2
            W[r] += w
            self.x[r] = xk
            self.dom[r] = k
            if k > 0:
                Q2[st[k], r] += d1[0]
            if k < K - 1:
                Q2[st[k + 1], r] -= d1[-1]
        self.Dx, self.Dxx, self.W = Q1 / W[:, None], Q2 / W[:, None], W
        self.iI = st[tab.isrc + 1]
        self.d1 = np.zeros(nx)
        self.d2 = np.zeros(nx)
        self.d2[self.iI] = -1 / W[self.iI]
        self.wI = np.eye(nx)[self.iI]
        self.aI = 0.0
        self.interfaces = st[1:-1]
        self.dI = np.zeros((2, nx))
        k = tab.isrc  # one-sided d/dx at the particle: [outside, inside]
        self.dI[0, st[k] : st[k + 1] + 1] = D[k][1][-1]
        self.dI[1, st[k + 1] : st[k + 2] + 1] = D[k + 1][1][0]
        self.dII = np.zeros((2, nx))
        self.dII[0, st[k] : st[k + 1] + 1] = D[k][2][-1]
        self.dII[1, st[k + 1] : st[k + 2] + 1] = D[k + 1][2][0]
        self.wlr = (D[k][3][-1], D[k + 1][3][0])

    def _radial_strong(self, N):
        tab = self.tab
        K = len(tab.edges)
        assert len(N) == K
        D = [cheb(n, *e) for n, e in zip(N, tab.edges)]
        st = np.concatenate([[0], np.cumsum(N)])
        nf = st[-1] + 1
        F1 = np.zeros((nf, nf))
        F2 = np.zeros((nf, nf))
        xf = np.zeros(nf)
        df = np.zeros(nf, int)
        Cn = np.zeros((K - 1, nf))
        for k, (xk, d1, d2) in enumerate(D):
            r = slice(st[k], st[k] + N[k] + 1)
            F1[r, r] = d1
            F2[r, r] = d2
            xf[r] = xk
            df[r] = k  # interface rows are discarded below
            if k > 0:
                Cn[k - 1, r] += d1[0]
            if k < K - 1:
                Cn[k, r] -= d1[-1]
        I = st[1:-1]
        o = np.setdiff1d(np.arange(nf), I)
        CI = np.linalg.inv(Cn[:, I])
        W = -CI @ Cn[:, o]
        e = CI[:, tab.isrc]
        self.Dx, self.d1 = F1[np.ix_(o, o)] + F1[np.ix_(o, I)] @ W, F1[np.ix_(o, I)] @ e
        self.Dxx, self.d2 = F2[np.ix_(o, o)] + F2[np.ix_(o, I)] @ W, F2[np.ix_(o, I)] @ e
        self.wI, self.aI = W[tab.isrc], e[tab.isrc]
        self.x, self.dom = xf[o], df[o]
        nx = self.nx = len(o)

    def _assemble(self):
        tab, M, a = self.tab, self.M, self.a
        x = self.x
        rp, rm = tab.rp, tab.rm
        nq, nx = self.nf, self.nx
        ct, w = tab.ct, tab.w
        B = []
        dB = []
        for i0, i1, mu, ls in self.blk:
            if ls:
                b, d = legendre(mu, ls, ct)
            else:
                b = d = np.zeros((0, len(ct)))
            B.append(b)
            dB.append(d)
        nd = len(tab.edges)
        I = [bary(tab.xs[d], x[self.dom == d]) for d in range(nd)]
        Ct = np.zeros((nq, nq, nx), complex)
        Cx = np.zeros((nq, nq, nx), complex)
        C0 = np.zeros((nq, nq, nx), complex)
        for d in range(nd):
            sel = self.dom == d
            t = tab.t[d]
            for i, (i0, i1, mu_i, li) in enumerate(self.blk):
                Pw = B[i] * w
                for j, (j0, j1, mu_j, lj) in enumerate(self.blk):
                    if i1 == i0 or j1 == j0:
                        continue
                    sh = (i1 - i0, j1 - j0, -1)
                    WB = (Pw[:, None, :] * B[j][None]).reshape(-1, len(ct))
                    WD = (Pw[:, None, :] * dB[j][None]).reshape(-1, len(ct))
                    pr = lambda f, W: ((W @ f.T) @ I[d].T).reshape(sh)
                    Ct[i0:i1, j0:j1, sel] = pr(t["t"][i, j], WB)
                    Cx[i0:i1, j0:j1, sel] = pr(t["x"][i, j], WB)
                    C0[i0:i1, j0:j1, sel] = pr(t["z"][i, j] + 1j * mu_j * t["ph"][i, j], WB) + pr(t["th"][i, j], WD)
        xg = tab.xs[0]
        eps = 1e-3 * tab.edges[0][1]
        W = (bary(xg, np.array([eps])) - bary(xg, np.array([-eps])))[0] / (2 * eps)
        W2 = (bary(xg, np.array([2 * eps])) - bary(xg, np.array([-2 * eps])))[0] / (4 * eps)
        W = (4 * W - W2) / 3
        self.d0 = dict(x=np.zeros((nq, nq), complex), z=np.zeros((nq, nq), complex))
        t = tab.t[0]
        for i, (i0, i1, mu_i, li) in enumerate(self.blk):
            for j, (j0, j1, mu_j, lj) in enumerate(self.blk):
                if i1 == i0 or j1 == j0:
                    continue
                pr0 = lambda f, bb: (B[i] * w * (W @ f)) @ bb.T
                self.d0["x"][i0:i1, j0:j1] = pr0(t["x"][i, j], B[j])
                self.d0["z"][i0:i1, j0:j1] = pr0(t["z"][i, j] + 1j * mu_j * t["ph"][i, j], B[j]) + pr0(t["th"][i, j], dB[j])
        for p, (c, mu_, l_) in enumerate(self.ch):
            self.d0["x"][p, p] += 2
            self.d0["z"][p, p] += -2 * M - 2j * mu_ * a
        q = 1 / (1 - rm * x)
        D = (1 - rp * x) * (1 - rm * x)
        k = 2 + 2 * M * x * (1 + q)
        gtt = -2 * M * k * (2 * M + rp - a * a * x)
        gtx = -2 * (-1 - a * a * x * x + 2 * M * x * x * (2 * M + rp - a * a * x))
        btau = 2 * M * D * (1 + q * q) - k * (2 * M - 2 * a * a * x) - 2 * a * a * x
        s2 = np.zeros((nq, nq))
        for i, (i0, i1, mu, ls) in enumerate(self.blk):
            s2[i0:i1, i0:i1] = (B[i] * w * (1 - ct**2)) @ B[i].T
        mu = np.array([c[1] for c in self.ch])
        l = np.array([c[2] for c in self.ch])
        dq = np.arange(nq)
        for iq in range(nq):
            Ct[iq, iq] += btau + 2j * mu[iq] * a * (1 - k)
            Cx[iq, iq] += 2 * x - 6 * M * x**2 + 4 * a * a * x**3 - 2j * mu[iq] * a * x**2
            C0[iq, iq] += -2 * M * x + 2 * a * a * x**2 - 2j * mu[iq] * a * x - l[iq] * (l[iq] + 1)
        if self.E is not None:
            tr = lambda K: np.einsum("pqi,qs->psi", np.tensordot(self.R, K, (1, 0)), self.E)
            Ct, Cx, C0, s2 = tr(Ct), tr(Cx), tr(C0), self.R @ s2 @ self.E
            self.d0 = {k_: self.R @ v @ self.E for k_, v in self.d0.items()}
        self.gtt, self.s2, self.gtx, self.Ct, self.Cx, self.C0 = gtt, s2, gtx, Ct, Cx, C0
        self.cxx = x * x * D
        self.B, self.dB = B, dB

    # --- matrices, ordering index = q*nx + i
    def matrices(self):
        nq, nx = self.nq, self.nx
        e = np.eye(nx)
        M1 = np.zeros((nq, nx, nq, nx), complex)
        M2 = np.zeros((nq, nx, nq, nx), complex)
        i = np.arange(nx)
        for p in range(nq):
            M1[p, i, :, i] = self.Ct[p].T
            M2[p] = self.Cx[p].T[:, :, None] * self.Dx[:, None, :]
            M2[p, i, :, i] += self.C0[p].T
            M1[p, :, p, :] += self.gtx[:, None] * self.Dx
            M2[p, :, p, :] += self.cxx[:, None] * self.Dxx
        M0 = np.zeros((nq, nq, nx))
        M0[:] = (self.a**2 * self.s2)[:, :, None]
        for p in range(nq):
            M0[p, p] += self.gtt
        n = self.n
        return M0, M1.reshape(n, n), M2.reshape(n, n)

    def pencil(self, lam):
        """K(lam) = lam^2 M0 + lam M1 + M2, assembled directly in Fortran order (one matrix in memory)"""
        nq, nx, n = self.nq, self.nx, self.n
        K = np.zeros((n, n), complex, order="F")
        K4 = K.reshape((nx, nq, nx, nq), order="F")
        i = np.arange(nx)
        for p in range(nq):
            K4[:, p, :, :] = self.Cx[p].T[:, None, :] * self.Dx[:, :, None]
            d = lam * self.Ct[p] + self.C0[p] + lam**2 * self.a**2 * self.s2[p][:, None]
            K4[i, p, i, :] += d.T
            K4[:, p, :, p] += (lam * self.gtx)[:, None] * self.Dx + self.cxx[:, None] * self.Dxx
            K4[i, p, i, p] += lam**2 * self.gtt
        return K

    def static_rows(self, M2):
        """omega=0, m=0: the l=0 rows at x=0 vanish identically (x^2 u''+2x u'+...=O(x)); replace them by the
        x-derivative of the equation at x=0, i.e. by the regularity condition of a static solution."""
        out = M2.copy()
        for p, l in enumerate(self.lq):
            if l == 0:
                cx1, c01 = self.d0["x"][p], self.d0["z"][p]
                row = np.zeros((self.nq, self.nx), complex)
                row += np.outer(cx1, self.Dx[0])
                row[:, 0] += c01
                row += np.outer(self.C0[p, :, 0], self.Dx[0])
                out[p * self.nx] = row.reshape(-1)
        return out

    def jump_forcing(self, J, static=False):
        """g1,g2 with rhs = -(g1 J' + g2 J) for the (full) channel jump vector J (jump of u_x)"""
        J = self.restrict(J)
        g1 = np.outer(J, self.gtx * self.d1)
        g2 = np.outer(J, self.cxx * self.d2) + np.einsum("pqi,q,i->pi", self.Cx, J, self.d1)
        if static:
            for p, l in enumerate(self.lq):
                if l == 0:
                    g2[p, 0] = (self.d0["x"][p] + self.C0[p, :, 0]) @ J * self.d1[0]
        return g1.reshape(-1), g2.reshape(-1)

    def interface(self, u, J=None):
        """value of u at r0, per full channel"""
        v = self.expand(u.reshape(self.nq, self.nx) @ self.wI)[:, 0]
        return v + self.aI * J if J is not None else v

    def interface_dx(self, u, v=None, acc=None, consistent=True):
        """one-sided x-derivatives at r0 per full channel: array [2 (outside, inside), channel]. consistent=True: variationally consistent flux
        (nodal derivative corrected with the one-sided residual of the equation), which superconverges like the nodal values.
        v, acc: first and second tau derivative of u."""
        U = u.reshape(self.nq, self.nx)
        i = self.iI
        out = []
        V = np.zeros_like(U) if v is None else v.reshape(self.nq, self.nx)
        A = np.zeros(self.nq) if acc is None else acc.reshape(self.nq, self.nx)[:, i]
        for s_, d1, d2, w in zip((-1, 1), self.dI, self.dII, self.wlr):
            ux = U @ d1
            if consistent:
                R = (
                    self.gtt[i] * A
                    + self.a**2 * self.s2 @ A
                    + self.gtx[i] * (V @ d1)
                    + self.Ct[:, :, i] @ V[:, i]
                    + self.cxx[i] * (U @ d2)
                    + self.Cx[:, :, i] @ ux
                    + self.C0[:, :, i] @ U[:, i]
                )
                ux = ux + s_ * w * R / self.cxx[i]
            out.append(self.expand(ux)[:, 0])
        return np.array(out)

    def project(self, f):
        """f(x,ct)-> list per component of callables evaluated on grid: arrays [ncomp,nx,nth] of h_AB/x at phit=0"""
        out = np.zeros((self.nf, self.nx), complex)
        for i, (i0, i1, mu, ls) in enumerate(self.blk):
            if i1 > i0:
                out[i0:i1] = np.einsum("pa,xa->px", self.B[i] * self.tab.w, f[i])
        return self.restrict(out).reshape(-1)


def M0mul(M0, u):
    nq, _, nx = M0.shape
    return np.einsum("pqi,qi->pi", M0, u.reshape(nq, nx)).reshape(-1)


class LocalMap:
    """first-order differential map between two channel sets on the same radial grid: y = Ct u_tau + Cx u_x + C0 u"""

    def __init__(self, tab, out, inp):
        self.inp, self.out = inp, out
        x = inp.x
        ct, w = tab.ct, tab.w
        sh = (out.nf, inp.nf, inp.nx)
        self.Ct, self.Cx, self.C0 = (np.zeros(sh, complex) for _ in range(3))
        for d in range(len(tab.edges)):
            sel = inp.dom == d
            I = bary(tab.xs[d], x[sel]).T
            t = tab.t[d]
            for i, (i0, i1, mu_i, li) in enumerate(out.blk):
                for j, (j0, j1, mu_j, lj) in enumerate(inp.blk):
                    if i1 == i0 or j1 == j0:
                        continue
                    WB = ((out.B[i] * w)[:, None, :] * inp.B[j][None]).reshape(-1, len(ct))
                    WD = ((out.B[i] * w)[:, None, :] * inp.dB[j][None]).reshape(-1, len(ct))
                    pr = lambda f, W: ((W @ f.T) @ I).reshape(i1 - i0, j1 - j0, -1)
                    self.Ct[i0:i1, j0:j1, sel] = pr(t["t"][i, j], WB)
                    self.Cx[i0:i1, j0:j1, sel] = pr(t["x"][i, j], WB)
                    self.C0[i0:i1, j0:j1, sel] = pr(t["z"][i, j] + 1j * mu_j * t["ph"][i, j], WB) + pr(t["th"][i, j], WD)
        for k in ("Ct", "Cx", "C0"):
            K = getattr(self, k)
            K = K if out.R is None else np.tensordot(out.R, K, (1, 0))
            setattr(self, k, K if inp.E is None else np.einsum("pqi,qs->psi", K, inp.E))

    def __call__(self, u, ut=None, J=None):
        md = self.inp
        J = None if J is None else md.restrict(J)
        U = u.reshape(md.nq, md.nx)
        y = np.einsum("pqi,qi->pi", self.C0, U)
        ux = U @ md.Dx.T + (0 if J is None else np.outer(J, md.d1))
        y += np.einsum("pqi,qi->pi", self.Cx, ux)
        if ut is not None:
            y += np.einsum("pqi,qi->pi", self.Ct, ut.reshape(md.nq, md.nx))
        return y.reshape(-1)

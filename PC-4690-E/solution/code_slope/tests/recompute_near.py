"""Test (not a step of the proof): a second implementation of the numbers of Section S5 of slope_bound.md, in floating point (80 bits), compared with certify_near_one.py.

python3 recompute_near.py PROCESSES [I,J,...]        I, J, ...: positions in the list JOBS
The program contributes only its choices for a cell (the 36 elements at the nodes, N, J, tau_m, the matrices A_pq) and the radius E.  Everything else is computed here from the formulas of the
text.  H is not taken from (S14): it is tau Y' + Y(. - omega)(1 + m Y - Y^2), m^2 = rho, by convolution, divided by sqrt(s) or 4 m s.  Its derivatives come from difference quotients and Cauchy
integrals, suprema over a cell from a grid.  The sixth derivatives (rows T6 and R6) are calculated with 400 bits, because 80 bits are not enough for them.
(A) bounds of the program / own numbers: must be >= 1 and not much larger (except for T6 and R6, for which the program uses crude bounds).
(B) |D_x H(x) - D_x H(xbar)| and the change of the derivative along the curve, at random and at extreme points of balls with the large radii 0.02 and 0.3, divided by the bounds K and K_T: <= 1.
(C) the enclosure of (S17) with radii E, varrho <= 0.0001: the values at extreme points of the product of the intervals that the program inserts (printed is the largest
|value - centre|/radius, which must be <= 1 and should be near 1), and for changes of single coordinates, also of the modes n+1, n+2."""

import itertools, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import certify_near_one as cn
from flint import acb, acb_poly, arb, ctx

LD, CLD = np.longdouble, np.clongdouble
CELLS = []
old = cn.Cell.compare


def compare(self, *args):
    old(self, *args)
    CELLS.append(self)


cn.Cell.compare = compare
NODE = np.array([LD(2 * i - 5) / 10 for i in range(6)])
PQ = [(p, q) for p in range(3) for q in range(3 - p)]


def lagrange(t):
    return np.array([np.prod([(t - NODE[b]) / (NODE[a] - NODE[b]) for b in range(6) if b != a]) for a in range(6)])


def lagrange1(t):
    return np.array([sum(np.prod([(t - NODE[b]) / (NODE[a] - NODE[b]) for b in range(6) if b not in (a, q)]) / (NODE[a] - NODE[q]) for q in range(6) if q != a) for a in range(6)])


def number(x):
    first = float(x.mid())
    return LD(first) + LD(float((x - first).mid()))


def residual(tau, s, z, omega, rho):
    """the coefficients of tau Y' + Y(. - omega)(1 + m Y - Y^2), divided by sqrt(s) (odd index) or 4 m s (even index)"""
    n = len(z) // 2
    k = np.arange(-n, n + 1)
    s = CLD(s) if abs(s) > 1e-30 else CLD(1e-30)  # H is a polynomial in s and rho
    m = np.sqrt(CLD(rho)) if abs(rho) > 1e-30 else CLD(1e-15)
    root = np.sqrt(s)
    y = np.where(k % 2 != 0, root, 4 * m * s) * z
    inner = -np.convolve(y, y)
    inner[n : 3 * n + 1] += (k == 0) + m * y
    r = np.convolve(np.exp(-1j * k * CLD(omega)) * y, inner)
    r[2 * n : 4 * n + 1] += 1j * k * tau * y
    return r / np.where(np.arange(-3 * n, 3 * n + 1) % 2 != 0, root, 4 * m * s)


def sixth(C, T, R, along_T):
    """the sixth derivative of H with respect to T or R at a point of the cell: Cauchy's integral over the circle with the radius 1/2 (24 points) with 400 bits; H as in residual"""
    keep, ctx.prec = ctx.prec, 400
    try:
        n = C.n
        mid = lambda v: acb(v.real.mid(), v.imag.mid()) if isinstance(v, acb) else acb(v.mid())
        branch = lambda v: v.sqrt() if v.real > 0 else acb(0, 1) * (-v).sqrt()  # away from the cut; H does not depend on the branch
        node = [acb(2 * i - 5) / 10 for i in range(6)]

        def lag(t):
            out = []
            for a in range(6):
                v = acb(1)
                for b in range(6):
                    if b != a:
                        v *= (t - node[b]) / (node[a] - node[b])
                out.append(v)
            return out

        X = [[[mid(v) for v in x] for x in row] for row in C.X]
        fixed = lag(acb(float(R if along_T else T)))
        line = [[sum((fixed[b] * (X[a][b][i] if along_T else X[b][a][i]) for b in range(6)), acb(0)) for i in range(2 * n + 3)] for a in range(6)]
        shift, total = acb_poly([0] * n + [1]), [acb(0)] * (6 * n + 1)
        for j in range(24):
            u = (acb(0, 2) * arb.pi() * j / 24).exp()
            point = acb(float(T if along_T else R)) + u / 2
            L = lag(point)
            tau, s, *z = [sum((L[a] * line[a][i] for a in range(6)), acb(0)) for i in range(2 * n + 3)]
            t, r = (point, acb(float(R))) if along_T else (acb(float(T)), point)
            omega, rho = (mid(C.par[0]) + t * mid(C.par[1])) * tau, mid(C.c[0]) + r * mid(C.c[1])
            s = s if abs(complex(s)) > 1e-40 else acb(1e-40)  # H is a polynomial in s and rho
            m = branch(rho) if abs(complex(rho)) > 1e-40 else acb(1e-20)
            factor = [4 * m * s, branch(s)]
            y = [factor[k % 2] * z[k + n] for k in range(-n, n + 1)]
            Y = acb_poly(y)
            inner = shift * shift + shift * Y * m - Y * Y
            h = acb_poly([(acb(0, -k) * omega).exp() * y[k + n] for k in range(-n, n + 1)]) * inner + shift * shift * acb_poly([acb(0, k) * tau * y[k + n] for k in range(-n, n + 1)])
            weight = 720 * 2**6 / (24 * u**6)
            for i in range(6 * n + 1):
                total[i] += h[i] * weight / factor[(i - 3 * n) % 2]
        assert max(float(v.real.rad()) + float(v.imag.rad()) for v in total) < 1e-30
        return np.array([complex(v) for v in total], dtype=CLD)
    finally:
        ctx.prec = keep


def weightq(s, rp, evens):
    return LD(1) / 4 if evens == 0 else 4 * rp * s


def weightt(s, rp, evens):
    return s if evens <= 1 else 16 * rp * s * s


def majorant(s, rp, *pairs):
    """q (two pairs) or t (three pairs) of (iv): the sum over all parities"""
    w = weightq if len(pairs) == 2 else weightt
    return sum(w(s, rp, par.count(0)) * np.prod([p[a] for p, a in zip(pairs, par)]) for par in itertools.product((1, 0), repeat=len(pairs)))


def majorant1(s, rp, *pairs):
    """the derivative with respect to s (the weights are polynomials of degree <= 2)"""
    return (majorant(s + 1, rp, *pairs) - majorant(s - 1, rp, *pairs)) / 2


class Own:
    def __init__(self, C):
        self.C, self.n, self.N, self.J = C, C.n, C.N, C.J
        self.tm = LD(C.tau_m)
        self.p0, self.d, self.rm, self.e = (number(v) for v in (C.par[0], C.par[1], C.c[0], C.c[1]))
        value = lambda v: number(v.real) + 1j * number(v.imag) if isinstance(v, cn.acb) else CLD(number(v))
        self.nodes = np.array([[[value(v) for v in x] for x in row] for row in C.X], dtype=CLD)
        self.A = {u: C.As[u].astype(CLD) for u in PQ}
        N = self.N
        self.k = np.arange(-self.n, self.n + 1)
        self.w = np.concatenate([[16, 8], [abs(k) for k in range(-N, N + 1) if abs(k) >= 2]])

    def centre(self, T, R):
        x = np.einsum("a,b,abi->i", lagrange(T), lagrange(R), self.nodes)
        return x[0], x[1], x[2:]

    def place(self, T, R):
        t, s, z = self.centre(T, R)
        return t, s, z, (self.p0 + T * self.d) * t, self.rm + R * self.e

    def low(self, h):
        L = len(h) // 2
        return np.array([h[i + L] if abs(i) <= L else 0 for i in range(-self.N, self.N + 1) if i != 0], dtype=CLD)

    def high(self, h):
        """the sum of |k| |h_k|/(|k| tau_m) for |k| > N"""
        L = len(h) // 2
        return abs(h[abs(np.arange(-L, L + 1)) > self.N]).sum() / self.tm

    def at(self, T, R):
        return sum(T**p * R**q * self.A[p, q] for p, q in PQ)

    def image(self, h, T, R):
        return (self.w * abs(self.at(T, R) @ self.low(h))).sum() + self.high(h)

    def columns(self, T, R, js, x=None):
        """the columns of D_x H for the parameters of the point (T, R) (complex numbers are possible), at the centre or at x, as rows of an array with |k| <= 3 L"""
        L = self.J + 42 if x is not None else self.J + 1
        t, s, z, _, rho = self.place(T, R)
        alpha = self.p0 + T * self.d
        if x is None:
            zz = np.zeros(2 * L + 1, CLD)
            zz[L - self.n : L + self.n + 1] = z
            x = (t, s, zz)
        out = []
        for i in js:
            step = (LD(1e-5), LD(1e-2))[i] if i in (0, 1) else LD(1e-6)
            v = []
            for sign in (1, -1):
                y = [x[0], x[1], x[2].copy()]
                if i in (0, 1):
                    y[i] = y[i] + sign * step
                else:
                    y[2][L + i] += sign * step
                v.append(residual(y[0], y[1], y[2], alpha * y[0], rho))
            out.append((v[0] - v[1]) / (2 * step))
        return out


def recompute(C):
    o = Own(C)
    n, N, J, tm, k, w, E = o.n, o.N, o.J, o.tm, o.k, o.w, LD(float(C.E))
    out, mine = {}, {}
    weight = np.array([16, 8] + list(range(2, J + 1)))
    grid = [LD(v) / 4 for v in (-2, -1, 0, 1, 2)]
    corners = [(a, b) for a in (-LD(1) / 2, LD(0), LD(1) / 2) for b in (-LD(1) / 2, LD(0), LD(1) / 2)]
    sup = sum(LD(2) ** -(p + q) * abs(o.A[p, q]) for p, q in PQ)
    # constants and M
    fine = [LD(i) / 4000 for i in range(-2000, 2001)]
    L0 = max(abs(lagrange(t)).sum() for t in fine)
    L1 = max(abs(lagrange1(t)).sum() for t in fine)
    e0 = max(abs(np.prod(t - NODE)) for t in fine) / 720
    mine.update(L0=L0, L1=L1, e0=e0, M=max(1 / tm, (w[:, None] * sup).sum(0).max()))
    out.update(L0=cn.LEB0, L1=cn.LEB1, e0=cn.ERR0, M=C.M)
    # (i)
    norm = lambda h: (w * abs(o.A[0, 0] @ o.low(h))).sum() + o.high(h) + sum(LD(2) ** -(p + q) * (w * abs(o.A[p, q] @ o.low(h))).sum() for p, q in PQ if p + q)
    hs = max(norm(residual(*o.place(T, R))) for T in NODE for R in NODE)
    six = {name: max(norm(sixth(C, T, R, name == "T6")) for T, R in corners) for name in ("T6", "R6")}
    Y0 = L0**2 * hs + e0 * (six["T6"] + L0 * six["R6"])
    mine.update(nodes=hs, T6=six["T6"], R6=six["R6"], Y0=Y0)
    # the program does not store Y_0; it follows from E = 1.5 Y_0/(1 - Z_0)
    out.update(nodes=C.nodes, T6=C.T6, R6=C.R6, Y0=C.E * (1 - arb(C.info["Z0"])) / 1.5)
    # (ii): the Taylor coefficients of D from Cauchy's formula on the torus |T| = |R| = 1/4
    js = list(range(J + 1))
    c8 = [np.exp(2j * np.pi * CLD(m) / 8) for m in range(8)]
    rr = LD(1) / 4
    D = {u: 0 for u in PQ}
    for u in c8:
        for v in c8:
            X = np.array(o.columns(rr * u, rr * v, js))
            for p, q in PQ:
                D[p, q] = D[p, q] + X * u**-p * v**-q / (64 * rr ** (p + q))
    Dl = {u: np.array([o.low(h) for h in D[u]]).T for u in PQ}
    L = len(D[0, 0][0]) // 2
    allk = np.arange(-L, L + 1)
    names = [None, None] + [[i for i in range(-N, N + 1) if abs(i) >= 2].index(j) + 2 if j <= N else None for j in js[2:]]
    total = np.zeros(J + 1)
    for p in range(5):
        for q in range(5 - p):
            X = -sum(o.A[i, l] @ Dl[p - i, q - l] for i, l in PQ if (p - i, q - l) in Dl)
            hi = np.zeros(J + 1, LD)
            if (p, q) in D:
                Y = np.where(abs(allk) > N, D[p, q] / tm, 0)  # times 1/i, which does not matter for the absolute values
                if p == q == 0:
                    for j in js:
                        if j > N:
                            Y[j, L + j] -= 1j * j
                        elif j < 2:
                            X[j, j] += 1
                        else:
                            X[names[j], j] += 1
                hi = abs(Y).sum(1)
            c = ((w[:, None] * abs(X)).sum(0) + hi) / weight * LD(2) ** -(p + q)
            total = total + c
            mine["C%d%d" % (p, q)], out["C%d%d" % (p, q)] = c.max(), C.parts.get((p, q), 0)
    rest = np.zeros(J + 1)
    for (u1, u2), factor in (((LD(1) / 2, 0), 2), ((0, LD(1) / 2), 2), ((LD(1) / 2, LD(1) / 2), 1), ((LD(1) / 2, -LD(1) / 2), 1)):
        most = np.zeros(J + 1)
        for T, R in corners[::2]:
            X = sum(np.array(o.columns(T + u * u1, R + u * u2, js)) * u**-3 for u in c8) / 8
            most = np.maximum(most, ((w[:, None] * (sup @ abs(np.array([o.low(h) for h in X]).T))).sum(0) + np.array([o.high(h) for h in X])) / weight)
        rest = rest + factor * most
    mine["rest"], out["rest"] = rest.max(), C.parts["rest"]
    # I - A D at points of the cell, and (iii)
    largest = far = 0
    for T, R in [(-LD(1) / 2, -LD(1) / 2), (LD(1) / 2, LD(1) / 2), (-LD(1) / 2, LD(1) / 2), (LD(1) / 2, -LD(1) / 2)]:
        X = np.array(o.columns(T, R, js))
        Y = np.where(abs(allk) > N, X / tm, 0)
        Z = -o.at(T, R) @ np.array([o.low(h) for h in X]).T
        for j in js:
            if j > N:
                Y[j, L + j] -= 1j * j
            else:
                Z[j if j < 2 else names[j], j] += 1
        largest = max(largest, (((w[:, None] * abs(Z)).sum(0) + abs(Y).sum(1)) / weight).max())
        zero = np.zeros(2 * (J + 42) + 1, CLD)
        t, s, z = o.centre(T, R)
        zero[J + 42 - n : J + 42 + n + 1] = z
        for j in (J + 1, J + 2, J + 9, J + 40):
            h = o.columns(T, R, (j,), (t, s, zero))[0]
            l = len(h) // 2
            y = np.where(abs(np.arange(-l, l + 1)) > N, h / tm, 0)
            y[l + j] -= 1j * j
            far = max(far, ((w * abs(o.at(T, R) @ o.low(h))).sum() + abs(y).sum()) / j)
    mine.update(defect=largest, far=far)
    out.update(defect=(total + rest).max(), far=C.info["far"])

    def symbols(T, R, j):
        """the sum of |A_l| + |B_l| over |l| > J - N for the columns j (only the parity of j matters), from the definition of D_x H and (S14)"""
        t, s, z, om, rho = o.place(T, R)
        p = np.exp(-1j * k * om) * z
        part = lambda u, q: np.where(k % 2 == q, u, 0)
        pad = lambda u: np.concatenate([np.zeros(n), u, np.zeros(n)])
        a = sum(weightq(s, rho, 2 - j % 2 - q) * pad(part(z, q)) for q in (0, 1))
        b = sum(weightq(s, rho, 2 - j % 2 - q) * pad(part(p, q)) for q in (0, 1))
        for q1, q2 in itertools.product((0, 1), repeat=2):
            w3 = weightt(s, rho, 3 - j % 2 - q1 - q2)
            a = a - w3 * np.convolve(part(z, q1), part(z, q2))
            b = b - 2 * w3 * np.convolve(part(p, q1), part(z, q2))
        return (abs(a) + abs(b))[abs(np.arange(-2 * n, 2 * n + 1)) > J - N].sum()

    fine_pts = [(T, R) for T in grid for R in grid]
    zs = [o.centre(T, R) for T, R in fine_pts]
    O, V = (max(abs(x[2][k % 2 == q]).sum() for x in zs) for q in (1, 0))
    S, rp = max(abs(x[1]) for x in zs), o.rm + o.e / 2
    sigma = max(2 * (O / 4 + 4 * rp * S * V) + 3 * S * (O * O + 2 * O * V + 16 * rp * S * V * V), 8 * rp * S * (O + V) + 3 * S * (O * O + 16 * rp * S * (2 * O * V + V * V)))
    tails = max(symbols(T, R, j) for T, R in corners for j in (1, 2))
    mine["(iii), formula"] = (max(abs(x[0] - tm) for x in zs) + (1 + sigma) / (J + 1)) / tm + mine["M"] * tails / (J + 1)
    out["(iii), formula"] = C.info["far"]
    mine["(iii), tails"], out["(iii), tails"] = mine["M"] * tails / (J + 1), LD(C.info["far"]) - (mine["(iii), formula"] - mine["M"] * tails / (J + 1))
    mine["Z0"], out["Z0"] = max(total + rest), C.info["Z0"]
    # (iv), (vi)
    pts = [(T, R) for T in grid for R in grid]
    xs = {P: o.centre(*P) for P in pts}
    sums = [[max((abs(k[k % 2 == q]) ** i * abs(x[2][k % 2 == q])).sum() for x in xs.values()) for q in (0, 1)] for i in range(3)]
    S, rp, al = max(abs(x[1]) for x in xs.values()), o.rm + o.e / 2, o.p0 + o.d / 2
    vs = {P: np.einsum("a,b,abi->i", lagrange1(P[0]), lagrange(P[1]), o.nodes) for P in pts}
    v_tau, v_s = max(abs(v[0]) for v in vs.values()), max(abs(v[1]) for v in vs.values())
    v_i = [{q: max((abs(k[k % 2 == q]) ** i * abs(v[2:][k % 2 == q])).sum() for v in vs.values()) for q in (0, 1)} for i in (0, 1)]
    tau_sup = max(abs(x[0]) for x in xs.values())
    pair = lambda i: {1: sums[i][1], 0: sums[i][0]}
    q_ = lambda s, *a: majorant(s, rp, *a)
    q1_ = lambda s, *a: majorant1(s, rp, *a)

    def K(E):
        delta = al * E / 16
        z0, z1_ = pair(0), {1: sums[0][1] + E / 3, 0: sums[0][0] + E / 2}
        pp = {1: z0[1] + E / 3 + delta * sums[1][1], 0: z0[0] + E / 2 + delta * sums[1][0]}
        p1, p1p = pair(1), {q: sums[1][q] + E + delta * sums[2][q] for q in (0, 1)}
        inc = lambda f, new, old: f(S + E / 8, *new) - f(S, *old)
        k_tau = (E + al * (E + delta * (sums[2][0] + sums[2][1]) + inc(q_, (p1p, z1_), (p1, z0)) + inc(q_, (p1p, z1_, z1_), (p1, z0, z0)))) / 16
        k_s = (inc(q1_, (pp, z1_), (z0, z0)) + inc(q1_, (pp, z1_, z1_), (z0, z0, z0))) / 8
        ks = [k_tau, k_s]
        for unit, j in (({1: 1, 0: 0}, 3), ({1: 0, 0: 1}, 2)):
            ks.append(
                E / 16
                + delta * (1 + q_(S, unit, z0) + q_(S, unit, z0, z0))
                + (inc(q_, (unit, z1_), (unit, z0)) + inc(q_, (pp, unit), (z0, unit)) + inc(q_, (unit, z1_, z1_), (unit, z0, z0)) + 2 * inc(q_, (pp, unit, z1_), (z0, unit, z0))) / j
            )
        return max(ks)

    def KT(E):
        delta = al * E / 16
        W, dW = abs(o.d) * tau_sup + al * v_tau, abs(o.d) * E / 16
        z0, z1_ = pair(0), {1: sums[0][1] + E / 3, 0: sums[0][0] + E / 2}
        pp = {1: z0[1] + E / 3 + delta * sums[1][1], 0: z0[0] + E / 2 + delta * sums[1][0]}
        g = {q: v_i[0][q] + W * sums[1][q] for q in (0, 1)}
        gp = {q: g[q] + delta * (v_i[1][q] + W * sums[2][q]) + (W + dW) * E + dW * sums[1][q] for q in (0, 1)}
        inc = lambda f, new, old: f(S + E / 8, *new) - f(S, *old)
        v0 = v_i[0]
        return (
            v_tau * E
            + E / 16 * (v_i[1][0] + v_i[1][1])
            + (gp[0] - g[0] + gp[1] - g[1])
            + inc(q_, (gp, z1_), (g, z0))
            + inc(q_, (pp, v0), (z0, v0))
            + v_s * inc(q1_, (pp, z1_), (z0, z0))
            + inc(q_, (gp, z1_, z1_), (g, z0, z0))
            + 2 * inc(q_, (pp, v0, z1_), (z0, v0, z0))
            + v_s * inc(q1_, (pp, z1_, z1_), (z0, z0, z0))
        )

    V = C.at(cn.unit, cn.unit, 1, 0, 1)
    for name, size in (("E", C.E), ("0.02", arb("0.02"))):
        inc = cn.Increments(C, C.box, size)
        mine["K " + name], out["K " + name] = K(LD(float(size))), inc.derivative()
        mine["K_T " + name], out["K_T " + name] = KT(LD(float(size))), inc.tangent(V)
    mine["rho"], out["rho"] = (six["T6"] / 5**5 + L1 * L0 * hs + L1 * e0 * six["R6"] + mine["M"] * mine["K_T E"]) / (1 - LD(C.info["Z"])), C.rho
    # the combinations (S18), E, Z, (S19), formed from the components that the program itself reports
    t6, r6, hs_, Z0, Z = (LD(float(v)) for v in (C.T6, C.R6, C.nodes, C.info["Z0"], C.info["Z"]))
    mine["(S18)"], out["(S18)"] = L0**2 * hs_ + e0 * (t6 + L0 * r6), out["Y0"]
    mine["Z"], out["Z"] = Z0 + mine["M"] * LD(float(out["K E"])), Z
    mine["(S19)"], out["(S19)"] = (t6 / 5**5 + L1 * L0 * hs_ + L1 * e0 * r6 + mine["M"] * LD(float(out["K_T E"]))) / (1 - Z), C.rho
    mine["Y0 + Z E"], out["Y0 + Z E"] = LD(float(out["Y0"])) + Z * E, E
    table = {q: float(LD(float(out[q])) / mine[q]) if mine[q] else np.nan for q in mine}
    return table, balls(C, o, V), enclosure(C, o)


def balls(C, o, V):
    """(B)"""
    rng = np.random.default_rng(3)
    n, J = o.n, o.J
    L = J + 42
    norm1 = lambda h: abs(h).sum() - abs(h[len(h) // 2])
    result = {}
    for E in (0.02, 0.3):
        inc = cn.Increments(C, C.box, arb(E))
        K16, K17, q16, q17 = float(inc.derivative()), float(inc.tangent(V)), 0, 0
        for trial in range(18):
            T, R = (LD(v) for v in rng.choice((-0.5, 0.5, 0.1), 2))
            t, s, z = o.centre(T, R)
            x = [t, s, np.zeros(2 * L + 1, CLD)]
            x[2][L - n : L + n + 1] = z
            u = np.eye(6)[trial % 6] if trial < 12 else rng.dirichlet(np.ones(6))
            sign = rng.choice((-1, 1), 2)
            y = [t + sign[0] * E * u[0] / 16, s + sign[1] * E * u[1] / 8, x[2].copy()]
            for i, j in zip((2, 3, 4, 5), (2, 3, 4, 5)):
                v = E * u[i] / (2 * j) * np.exp(2j * np.pi * rng.uniform())
                y[2][L + j] += v
                y[2][L - j] += np.conj(v)
            js = (0, 1, 2, 3, 4, 5, -2, -3, 8, 9)
            w = (16, 8, 2, 3, 4, 5, 2, 3, 8, 9)
            q16 = max(q16, max(norm1(a - b) / v for a, b, v in zip(o.columns(T, R, js, y), o.columns(T, R, js, x), w)) / K16)
            v = np.einsum("a,b,abi->i", lagrange1(T), lagrange(R), o.nodes)
            vz = np.zeros(2 * L + 1, CLD)
            vz[L - n : L + n + 1] = v[2:]
            h, rho, al = LD(1e-5), o.rm + R * o.e, o.p0 + T * o.d
            along = lambda x: (residual(x[0] + h * v[0], x[1] + h * v[1], x[2] + h * vz, (al + h * o.d) * (x[0] + h * v[0]), rho) - residual(x[0] - h * v[0], x[1] - h * v[1], x[2] - h * vz, (al - h * o.d) * (x[0] - h * v[0]), rho)) / (
                2 * h
            )
            q17 = max(q17, norm1(along(y) - along(x)) / K17)
        result["(3.16), E = %g" % E], result["(3.17), E = %g" % E] = float(q16), float(q17)
    return result


def enclosure(C, o):
    """(C): the program inserts independent intervals for tau, s, Re z_k, Im z_k and their derivatives, so the extreme points of the product of these intervals are used: every real coordinate is
    moved by its radius in the direction of the gradient of (S17).  In a second series single coordinates and the modes n+1, n+2 are moved.  All this is done with the weights 16 and 8 of
    tau and s and with three other choices of the weights and radii, for which the radius of tau, of s, s' or of tau' is a large part of the whole."""
    rng = np.random.default_rng(4)
    keep = C.E, C.rho, cn.W_TAU, cn.W_S
    n, pi = o.n, np.arctan(LD(1)) * 4
    k = np.arange(1, n + 3)

    def value(T, x, v, u):
        """(S17) for xbar + u, where u = (tau, tau', s, s', z_2, ..., z_(n+2), z_2', ...)"""
        al, m = o.p0 + LD(T) * o.d, n + 1
        z, dz = np.zeros(n + 3, CLD), np.zeros(n + 3, CLD)
        z[: n + 1], dz[: n + 1] = x[2 + n :], v[2 + n :]
        z[2:] += u[4 : 4 + m]
        dz[2:] += u[4 + m :]
        tau, dtau, s, ds = x[0].real + u[0].real, v[0].real + u[1].real, x[1].real + u[2].real, v[1].real + u[3].real

        def gamma(h):
            q = abs(z[1:] + h * dz[1:]) ** 2
            g = pi / 2 - (al + h * o.d) * (tau + h * dtau)
            sine = np.where(k % 2 == 1, (-1.0) ** ((k - 1) // 2) * q * (np.sin(k * g) / g), 0).sum()
            return -16 * (s + h * ds) * np.where(k % 2 == 0, (-1.0) ** (k // 2) * q * np.cos(k * g), 0).sum() / sine

        h, om = LD(1e-5), al * tau
        return 2 / om**2 * (2 * om * gamma(0) + pi * al * (gamma(h) - gamma(-h)) / (2 * h) / o.d)

    worst = [0, 0]
    for trial in range(12):
        w_tau, w_s, E, V = ((16, 8, 1e-4, 1e-4), (0.25, 8, 1e-4, 1e-4), (16, 0.125, 1e-4, 1e-4), (0.00390625, 8, 1e-7, 1e-4))[trial % 4]
        cn.W_TAU, cn.W_S, C.E, C.rho = w_tau, w_s, arb(E), arb(V)
        radius = np.concatenate([[LD(E) / w_tau, LD(V) / w_tau, LD(E) / w_s, LD(V) / w_s], LD(E) / (2 * np.arange(2, n + 3)), LD(V) / (2 * np.arange(2, n + 3))]).astype(LD)
        T, R = (float(t) for t in rng.uniform(-0.5, 0.5, 2))
        try:
            box = C.excess(arb(T), arb(R))
        except ArithmeticError:
            continue
        mid, rad = float(box.mid()), float(box.rad())
        x = np.einsum("a,b,abi->i", lagrange(LD(T)), lagrange(LD(R)), o.nodes)
        v = np.einsum("a,b,abi->i", lagrange1(LD(T)), lagrange(LD(R)), o.nodes)
        size = len(radius)
        grad, e = np.zeros(size, CLD), LD(1e-7)
        for i in range(size):
            for unit in (1, 1j) if i >= 4 else (1,):
                u = np.zeros(size, CLD)
                u[i] = e * unit
                grad[i] += unit * (value(T, x, v, u) - value(T, x, v, -u)) / (2 * e)
        direction = (np.sign(grad.real) + 1j * np.sign(grad.imag)) * radius
        direction[[3 + n, 4 + n, 4 + 2 * n, 5 + 2 * n]] = 0  # the modes n+1, n+2 are not in the product of the balls
        for sign in (1, -1):
            worst[0] = max(worst[0], abs(float(value(T, x, v, sign * direction)) - mid) / rad)
        for i in [0, 1, 2, 3, 4, 5, 6, 7, 3 + n, 4 + n, 5 + n, 6 + n, 4 + 2 * n, 5 + 2 * n]:
            u = np.zeros(size, CLD)
            u[i] = radius[i] * (rng.choice((-1, 1)) if i < 4 else np.exp(2j * np.pi * rng.uniform()))
            worst[1] = max(worst[1], abs(float(value(T, x, v, u)) - mid) / rad)
    C.E, C.rho, cn.W_TAU, cn.W_S = keep
    return {"(S17), extreme": worst[0], "(S17), single": worst[1]}


JOBS = [
    (0.0, 0.005, 0.0, 1.6),
    (0.045, 0.05, 0.0, 1.62),
    (0.045, 0.05, 1.9, 1.96),
    (0.02, 0.025, 2.6, 2.66),
    (0.0, 0.0025, 3.4, 3.44),
    (0.045, 0.0475, 4.2, 4.23),
    (0.03, 0.0325, 5.0, 5.02),
]


def one(job):
    CELLS.clear()
    try:
        cn.block(*job)
    except ArithmeticError as error:
        return job, None, "the program stops: " + str(error)[:100]
    C = CELLS[-1] if job[2] else CELLS[0]
    return job, (float(C.par[0].mid()), C.n, C.N), recompute(C)


if __name__ == "__main__":
    jobs = [JOBS[int(i)] for i in sys.argv[2].split(",")] if len(sys.argv) > 2 else JOBS
    with ProcessPoolExecutor(int(sys.argv[1])) as pool:
        answers = list(pool.map(one, jobs))
    stopped = [a for a in answers if a[1] is None]
    for a in stopped:
        print(a[0], a[2])
    answers = [a for a in answers if a[1] is not None]
    wrong = []
    if answers:
        print("cells (alpha_m, n, N): " + "  ".join("(%.3f, %d, %d)" % a[1] for a in answers))
        for part, title, bad in (
            (0, "(A) bound of the program / own number, must be >= 1", lambda v: v < 1 - 1e-6),
            (1, "(B) sampled value / bound, must be <= 1", lambda v: v > 1 + 1e-6),
            (2, "(C) |value - centre|/radius, must be <= 1", lambda v: v > 1 + 1e-6),
        ):
            print(title)
            for q in answers[0][2][part]:
                v = [a[2][part][q] for a in answers]
                flag = [i for i, u in enumerate(v) if bad(u)]
                wrong += ["%s: %.4g" % (q, v[i]) for i in flag]
                print("  %-18s %s %s" % (q, " ".join("%8.3f" % u for u in v), "WRONG" if flag else ""))
    print("%d cells, %s" % (len(answers), "no contradiction" if not wrong and not stopped else "%d WRONG: %s" % (len(wrong) + len(stopped), "; ".join(wrong[:4]))))

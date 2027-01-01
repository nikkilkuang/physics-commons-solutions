"""Computer-assisted part of the proof for the family f_c, 0 <= c <= 1: Proposition 3.3 of extension.md.

python3 certify_family.py all OUT.json PROCESSES [i/k]      all strips (or every k-th strip, beginning with the i-th one)
python3 certify_family.py MODE C0 C1 A0 [log=1] [start=..] [step=..] [stop=..]      one strip; start, step, stop only for tests

The numbers (3.x) and the paragraphs (i) to (vii) are those of Section 3 of extension.md.  Floating-point numbers are used (a) to propose the centres, the matrix A_N, the mesh
and the cutoffs, which need no trust (that the centres and A_N are symmetric is checked), and (b) for products of matrices and for sums of absolute values, with the error bounds of
Section 3.6.  Everything else is ball arithmetic (Arb); `need` stops the program unless the comparison is true for all points of the balls."""

import json, random, sys, time
from concurrent.futures import ProcessPoolExecutor, wait, FIRST_COMPLETED
import numpy as np
from flint import arb, acb, acb_poly, arb_series, ctx
import family_fourier as ff

ctx.prec = 64  # precision of the balls in bits
ctx.cap = 2  # the power series in margin() are cut after the linear term
W_TAU, W_S = arb(16), arb(8)
half, unit, I = arb(1) / 2, arb(0, arb(1) / 2), acb(0, 1)  # unit = the interval [-1/2, 1/2]


def need(ok, what):
    """stop unless ok is True"""
    if ok is not True:
        raise ArithmeticError("NOT VERIFIED: " + what)


def up(x):
    return arb(x.upper())


def largest(balls):
    r = arb(0)
    for x in balls:
        r = up(arb.max(r, up(x)))
    return r


def total(balls):
    return sum(balls, arb(0))


# ---- finite sequences and truncated power series (Arb) ------------------------------------------------------------------------------------------
class Seq:
    """a finite sequence (a_k), |k| <= L, of balls; the product of two sequences is the convolution"""

    __slots__ = ("L", "a", "poly")

    def __init__(self, L, a):
        self.L, self.a, self.poly = L, a, None

    def __getitem__(self, k):
        return self.a[k + self.L] if abs(k) <= self.L else acb(0)

    def p(self):
        if self.poly is None:
            self.poly = acb_poly(self.a)
        return self.poly

    def map(self, f):
        return Seq(self.L, [f(k, v) for k, v in enumerate(self.a, -self.L)])

    def norm(self, i=0, parity=None):
        return total(abs(k) ** i * abs(v) for k, v in enumerate(self.a, -self.L) if parity is None or k % 2 == parity)


def mul(u, v):  # None stands for zero
    if u is None or v is None:
        return None
    if isinstance(u, Seq) and isinstance(v, Seq):
        a = (u.p() * v.p()).coeffs()
        L = u.L + v.L
        return Seq(L, a + [acb(0)] * (2 * L + 1 - len(a)))
    if isinstance(u, Seq):
        return Seq(u.L, [v * x for x in u.a])
    if isinstance(v, Seq):
        return Seq(v.L, [u * x for x in v.a])
    return u * v


def add(u, v):
    if u is None or v is None:
        return v if u is None else u
    if not isinstance(u, Seq):
        return u + v
    if u.L < v.L:
        u, v = v, u
    a = list(u.a)
    m = u.L - v.L
    a[m : m + 2 * v.L + 1] = [x + y for x, y in zip(a[m:], v.a)]
    return Seq(u.L, a)


class Jet:
    """a power series in one variable, truncated after the last coefficient given; the coefficients are numbers or sequences"""

    __slots__ = ("c",)

    def __init__(self, *c):
        self.c = tuple(c)

    def product(self, o, f):
        out = []
        for m in range(len(self.c)):
            t = None
            for i in range(m + 1):
                t = add(t, f(self.c[i], o.c[m - i]))
            out.append(t)
        return Jet(*out)

    def __add__(self, o):
        return Jet(*[add(u, v) for u, v in zip(self.c, o.c)])

    def __mul__(self, o):
        return self.product(o, mul) if isinstance(o, Jet) else Jet(*[mul(o, u) for u in self.c])

    __rmul__ = __mul__

    def __sub__(self, o):
        return self + (-1) * o

    def map(self, f):
        return Jet(*[None if u is None else u.map(f) for u in self.c])

    def entrywise(self, o):
        return self.product(o, lambda u, v: None if u is None or v is None else Seq(v.L, [u[k] * b for k, b in enumerate(v.a, -v.L)]))


def odd(x):
    return x.map(lambda k, v: v if k % 2 else acb(0))


def even(x):
    return x.map(lambda k, v: acb(0) if k % 2 else v)


def phase(omega, L):
    """e^{-ik omega}, |k| <= L, for a power series omega"""
    w = [u if u is not None else arb(0) for u in omega.c]
    e = Seq(L, [(-I * k * w[0]).exp() for k in range(-L, L + 1)])
    out = [e]
    for m in range(1, len(w)):  # E' = -ik omega' E
        t = None
        for i in range(1, m + 1):
            t = add(t, mul(arb(i) * w[i], out[m - i]))
        out.append(t.map(lambda k, v: -I * k * v / m))
    return Jet(*out)


# ---- the equation -----------------------------------------------------------------------------------------------------------------------------------
class Point:
    """(tau, s, z), the path parameter and c as power series, and the products that occur in (3.3), (3.5) and (3.6).
    o, v: odd and even part of z;  a, b: odd and even part of p = (e^{-ik omega} z_k)"""

    def __init__(self, mode, par, c, tau, s, z):
        self.tau, self.s, self.z, self.c = tau, s, z, c
        self.d = Jet(1 - c.c[0], *[None if u is None else -u for u in c.c[1:]])  # d = 1 - c
        self.kappa = None if mode == "omega" else par
        self.omega = par if mode == "omega" else par * tau
        p = self.p = phase(self.omega, z.c[0].L).entrywise(z)
        self.o, self.v, self.a, self.b = odd(z), even(z), odd(p), even(p)
        self.oo, self.ov, self.vv = self.o * self.o, self.o * self.v, self.v * self.v

    def QC(self, a, b):
        """the quadratic and the cubic sum in (3.3) for p = a + b (a odd, b even), and their derivatives with respect to s"""
        s = self.s
        q1 = a * self.v + b * (self.o + self.v)
        c1, c2 = (a + b) * self.oo + 2 * (a * self.ov), a * self.vv + b * (2 * self.ov + self.vv)
        return a * self.o + s * q1, s * c1 + s * s * c2, q1, c1 + 2 * s * c2

    def H(self):
        """(3.3)"""
        q, r, _, _ = self.QC(self.a, self.b)
        return self.tau * self.z.map(lambda k, v: I * k * v) + self.p + self.d * q - self.c * r

    def column_tau(self):
        """(3.5), (3.6)"""
        t = self.z.map(lambda k, v: I * k * v)
        if self.kappa is None:
            return t
        f = lambda k, v: -I * k * v
        q, r, _, _ = self.QC(self.a.map(f), self.b.map(f))
        return t + self.kappa * (self.p.map(f) + self.d * q - self.c * r)

    def column_s(self):
        """(3.6)"""
        _, _, q, r = self.QC(self.a, self.b)
        return self.d * q - self.c * r

    def symbols(self):
        """A[i], B[i] with D_{kj} = delta_{kj} (ij tau + e_j) + e_j A[i]_{k-j} + B[i]_{k-j}, e_j = e^{-ij omega}, for the columns j = i modulo 2; (3.6)"""
        o, v, a, b, s, c, d, oo, ov, vv = self.o, self.v, self.a, self.b, self.s, self.c, self.d, self.oo, self.ov, self.vv
        ss = s * s
        ao, av, bo, bv = a * o, a * v, b * o, b * v
        return (
            {1: d * (o + s * v) - c * (s * (oo + 2 * ov) + ss * vv), 0: d * (s * (o + v)) - c * (s * oo + ss * (2 * ov + vv))},
            {1: d * (a + s * b) - 2 * (c * (s * (ao + av + bo) + ss * bv)), 0: d * (s * (a + b)) - 2 * (c * (s * ao + ss * (av + bo + bv)))},
        )


# ---- matrices in double precision with error bounds, see Section 3.6 ------------------------------------------------------------------------------
UP = 1 + 2.0**-30  # covers the relative rounding errors of sums, products and square roots of nonnegative doubles (fewer than 10^6 operations)
TINY = 1e-280  # covers underflow


def doubles(balls):
    """midpoints and radii: |ball - mid| <= rad"""
    m = np.array([complex(float(b.real.mid()), float(b.imag.mid())) for b in balls])
    r = np.array([float(b.real.rad()) + float(b.imag.rad()) for b in balls])
    return m, r * UP + 2.0**-52 * abs(m) * UP + 1e-300


def matmul(A, B):
    """A B for complex matrices as four real products"""
    return (A.real @ B.real - A.imag @ B.imag) + 1j * (A.real @ B.imag + A.imag @ B.real)


class Columns:
    """the columns tau, s, 2..J of D_x H (order 0) or of its derivative (order 1): the rows 0 < |k| <= N as doubles with radii, and bounds for the sums of |D_kj| over |k| > N"""

    def __init__(self, P, order, N, J, tau_m=None):
        A, B = P.symbols()
        js = np.arange(2, J + 1)
        ks = np.concatenate([np.arange(-N, 0), np.arange(1, N + 1)])
        ph = phase(P.omega, J)
        T = P.tau.c[order]
        self.js, self.ks, self.N, self.J = js, ks, N, J
        e = [doubles([ph.c[m][int(j)] for j in js]) for m in range(order + 1)]
        L = max(x.c[m].L for x in (A[0], A[1], B[0], B[1]) for m in range(order + 1))
        l = ks[:, None] - js[None, :]
        inside = abs(l) <= L
        l = np.where(inside, l + L, 0)
        M, R, size = np.zeros(l.shape, complex), np.zeros(l.shape), np.zeros(l.shape)
        high = np.zeros(len(js))
        self.tails = []
        for i in (0, 1):
            a, b = [[doubles([x[i].c[m][q] for q in range(-L, L + 1)]) for m in range(order + 1)] for x in (A, B)]
            c = np.where(js % 2 == i)[0]
            lc, ins = l[:, c], inside[:, c]
            m, r = b[order][0][lc], b[order][1][lc]
            q = abs(m)
            one = abs(b[order][0]) + b[order][1]
            for u in range(order + 1):
                (em, er), (am, ar) = e[u], a[order - u]
                m = m + em[c] * am[lc]
                r = r + abs(em[c]) * ar[lc] + er[c] * (abs(am) + ar)[lc]
                q = q + abs(em[c]) * abs(am)[lc]
                one = one + (abs(em) + er).max() * (abs(am) + ar)
            M[:, c], R[:, c], size[:, c] = m * ins, r * ins, q * ins
            self.tails.append(one * UP)
            if order == 0:  # sums over |k| > N: exact absolute values for order 0, the triangle inequality for order 1
                for n_, j in zip(c, js[c]):
                    k = np.arange(j - L, j + L + 1)
                    w = abs(k) > N
                    high[n_] = (
                        abs(b[0][0][w] + e[0][0][n_] * a[0][0][w])
                        + b[0][1][w]
                        + abs(e[0][0][n_]) * a[0][1][w]
                        + e[0][1][n_] * (abs(a[0][0][w]) + a[0][1][w])
                        + 2.0**-48 * (abs(b[0][0][w]) + abs(a[0][0][w]))
                    ).sum()
                    if j > N:
                        x = a[0][0][L] * e[0][0][n_] + b[0][0][L]
                        high[n_] -= abs(x) * (1 - 2.0**-40)
            else:
                cum = np.concatenate([[0], np.cumsum(one)])
                hi = np.clip(N + 1 - js[c] + L, 0, 2 * L + 1)
                lo = np.clip(-N - js[c] + L, 0, 2 * L + 1)
                high[c] = (cum[-1] - cum[hi] + cum[lo]) * UP + cum[-1] * 2.0**-40
        # the diagonal: ij tau + e_j (order 0) or its derivative (order 1); for j > N the number ij tau_m is subtracted, because A acts there as 1/(ij tau_m)
        g = doubles([I * int(j) * (T if tau_m is None or j <= N else T - tau_m) + ph.c[order][int(j)] for j in js])
        q = np.arange(len(js))
        low = js <= N
        at = N - 1 + js[low]
        M[at, q[low]] += g[0][low]
        R[at, q[low]] += g[1][low]
        size[at, q[low]] += abs(g[0][low])
        for n_ in q[~low]:
            i = js[n_] % 2
            high[n_] += abs(g[0][n_]) + g[1][n_]
            if order == 0:
                a, b = A[i].c[0][0], B[i].c[0][0]
                high[n_] += float((abs(a) + abs(b)).upper())
        first, tail = [], []
        for u in (P.column_tau().c[order], P.column_s().c[order]):
            x, y = doubles([u[int(k)] for k in ks])
            first.append((x, y))
            tail.append(float(total(abs(v) for k, v in enumerate(u.a, -u.L) if abs(k) > N).upper()))
        self.M = np.column_stack([first[0][0], first[1][0], M])
        self.R = np.column_stack([first[0][1], first[1][1], R * UP + 2.0**-48 * size])
        self.high = np.concatenate([tail, high]) * UP + 1e-300
        self.weights = np.concatenate([[float(W_TAU), float(W_S)], js])

    def norms(self, A, absA, w, tau_m, defect=False):
        """upper bounds for |A D e_c|/w_c, or for |(I - A D) e_c|/w_c if defect, for all columns c"""
        X = matmul(A, self.M)
        n = A.shape[0]
        if defect:
            X[0, 0] -= 1
            X[1, 1] -= 1
            j = np.arange(2, self.N + 1)
            X[self.N - 1 + j, j] -= 1  # the columns are tau, s, 2..J, the rows tau, s, -N..-2, 2..N
        E = absA @ (self.R + 2.0**-53 * (2 * n + 16) * 2 * abs(self.M)) + 2.0**-50 * abs(X) + (2.0**-50 if defect else 0)
        return ((w @ (abs(X) + E) + self.high / tau_m) * UP / self.weights + TINY) * UP


def times_A(A, absA, w, N, tau_m, u):
    """upper bound for |A u| for a sequence u of balls"""
    m, r = doubles(u.a)
    size = max(u.L, N)
    k = np.arange(-u.L, u.L + 1)
    M, R = np.zeros(2 * size + 1, complex), np.zeros(2 * size + 1)
    M[k + size], R[k + size] = m, r
    k = np.arange(-size, size + 1)
    low = (abs(k) <= N) & (k != 0)
    high = abs(k) > N
    x = matmul(A, M[low][:, None])[:, 0]
    n = A.shape[0]
    E = absA @ (R[low] + 2.0**-53 * (2 * n + 16) * 2 * abs(M[low]))
    return arb(float(((w * (abs(x) * UP + E)).sum() + (abs(M[high]) + R[high]).sum() / tau_m + TINY) * UP * UP))


# ---- one cell --------------------------------------------------------------------------------------------------------------------------------------
NODES = [-half, -arb(1) / 6, arb(1) / 6, half]


def cubic(f):
    """the coefficients of 1, T, T^2, T^3 of the cubic polynomial with the values f at T = -1/2, -1/6, 1/6, 1/2"""
    s, d, u, v = (f[3] + f[0]) / 2, f[3] - f[0], (f[2] + f[1]) / 2, f[2] - f[1]
    q = (s - u) * 9 / 2
    c = (d - 3 * v) * 9 / 2
    return s - q / 4, d - c / 4, q, c


class Cell:
    """The set {(T, R): |T|, |R| <= 1/2} with par = par_m + T d, c = c_m + R e and the centre xbar(T, R), cubic in T and in R, given by its values at T, R = -1/2, -1/6, 1/6, 1/2 (nodes[a][b])."""

    def __init__(self, mode, par, c, nodes, N, seed=0):
        self.mode, self.par, self.c = mode, par, c
        n = self.n = max(len(x) // 2 for row in nodes for x in row)
        self.N = N
        self.J = J = N + (n + 1) // 2
        need(N >= n >= 2, "cutoffs")
        X = self.X = [[self.exact(x, n) for x in row] for row in nodes]
        self.coef = []
        for i in range(2 * n + 3):
            byR = [cubic([X[a][b][i] for b in range(4)]) for a in range(4)]
            self.coef.append([cubic([byR[a][q] for a in range(4)]) for q in range(4)])  # coef[i][q][p] belongs to T^p R^q
        P = self.at(arb(0), arb(0))
        self.tau_m = float(P.tau.c[0].mid())
        need(self.tau_m > 0, "tau_m > 0")
        self.mid = Columns(P, 0, N, J, arb(self.tau_m))
        self.inverse()
        self.test(P, seed)
        self.args = (self.A, self.absA, self.w, self.tau_m)

    @staticmethod
    def exact(x, n):
        """the value of the centre at a node: real tau and s, and (z_k), |k| <= n, symmetric and normalised as in (3.2)"""
        tau, s, z = ff.full(ff.resize(x, n))
        need(np.array_equal(z[::-1], z.conj()) and bool(z[n] == 0) and bool(z[n + 1] == 1), "the centre is symmetric, z_0 = 0, z_1 = 1")
        return [arb(tau.real), arb(s.real)] + [acb(v.real, v.imag) for v in z]

    def at(self, T, R, uT=0, uR=0, order=0):
        """the point (T + uT eps, R + uR eps) as a power series in eps up to the given order"""
        zero = [None] * (order - 1)
        lin = lambda q, X, u: Jet(*([q[0] + X * q[1]] + ([u * q[1]] + zero if order else [])))
        one = Jet(*([arb(1)] + [None] * order))
        powers = lambda x, u: self.powers(one, Jet(*([x] + ([arb(u)] + zero if order else []))), x is unit)
        pT, pR = powers(T, uT), powers(R, uR)
        mono = [[pT[p] * pR[q] for p in range(4)] for q in range(4)]
        terms = [[(mono[q][p].c[m], q, p) for q in range(4) for p in range(4) if mono[q][p].c[m] is not None] for m in range(order + 1)]
        value = lambda i: [sum((v * self.coef[i][q][p] for v, q, p in terms[m]), acb(0) if i > 1 else arb(0)) for m in range(order + 1)]
        z = [value(i) for i in range(2, 2 * self.n + 3)]
        return Point(
            self.mode,
            lin(self.par, T, uT),
            lin(self.c, R, uR),
            Jet(*value(0)),
            Jet(*value(1)),
            Jet(*[Seq(self.n, [v[m] for v in z]) for m in range(order + 1)]),
        )

    def node(self, a, b):
        """the point at the node T = NODES[a], R = NODES[b], where the centre is the given value"""
        v = self.X[a][b]
        return Point(
            self.mode,
            Jet(self.par[0] + NODES[a] * self.par[1]),
            Jet(self.c[0] + NODES[b] * self.c[1]),
            Jet(v[0]),
            Jet(v[1]),
            Jet(Seq(self.n, v[2:])),
        )

    @staticmethod
    def powers(one, x, wide):
        p = [one, x, x * x, x * x * x]
        if wide:
            p[2].c = (arb(1, 1) / 8,) + p[2].c[1:]  # T^2 lies in [0, 1/4] for |T| <= 1/2
        return p

    def inverse(self):
        """A_N: floating-point inverse, made to commute exactly with the mirror map; rows tau, s, j (2 <= |j| <= N), columns k (0 < |k| <= N)"""
        N = self.N
        right = self.mid.M[:, : N + 1]
        D = np.column_stack([right[:, :2], right[::-1, 2:].conj()[:, ::-1], right[:, 2:]])
        A = np.linalg.inv(D)
        mirror = lambda B: np.vstack([B[:2, ::-1].conj(), B[2:][::-1, ::-1].conj()])
        A = (A + mirror(A)) / 2
        need(np.array_equal(A, mirror(A)), "A commutes with the mirror map")
        self.A, self.absA = A, abs(A) * UP
        self.w = np.concatenate([[float(W_TAU), float(W_S)], abs(np.concatenate([np.arange(-N, -1), np.arange(2, N + 1)]))])
        self.M = arb(max(1 / self.tau_m, float((self.w @ self.absA).max())) * UP * UP)

    def bound(self, u):
        return times_A(self.A, self.absA, self.w, self.N, self.tau_m, u)

    def residual(self):
        """(i): |A H(xbar(T, R))| <= Y0 on the cell, (3.14)"""
        fourth = lambda uT, uR: self.bound(mul(arb(24), self.at(unit, unit, uT, uR, 4).H().c[4]))
        self.nodes = largest([self.bound(self.node(a, b).H().c[0]) for a in range(4) for b in range(4)])
        self.T4, self.R4 = fourth(1, 0), fourth(0, 1)
        return up(arb("2.69") * self.nodes + arb("0.000515") * (self.T4 + arb("1.64") * self.R4))

    def contraction(self, factor=1.5):
        """(ii)-(iv): the criterion (3.9) with a radius E"""
        P = self.box = self.at(unit, unit)
        z = P.z.c[0]
        self.sums = [(up(z.norm(i, 1)), up(z.norm(i, 0))) for i in range(3)]
        (O, V), S = self.sums[0], up(abs(P.s.c[0]))
        cu, du = up(abs(P.c.c[0])), up(1 - P.c.c[0])
        zero = self.mid.norms(*self.args, defect=True)
        DT = Columns(self.at(unit, unit, 1, 0, 1), 1, self.N, self.J).norms(*self.args)
        DR = Columns(self.at(unit, unit, 0, 1, 1), 1, self.N, self.J).norms(*self.args)
        need(S <= 1, "s <= 1")  # then the bound for odd columns covers the even ones
        # (3.15), columns |j| > J: entries with |k| <= N occur only for |k - j| > J - N; they are bounded with M, the others with 1/tau_m
        A, B = P.symbols()
        cut = self.J - self.N
        rest = largest([total(abs(x[i].c[0][l]) for x in (A, B) for l in range(-x[i].c[0].L, x[i].c[0].L + 1) if abs(l) > cut) for i in (0, 1)])
        far = up(
            (abs(P.tau.c[0] - self.tau_m) + (1 + 2 * du * (O + S * V) + 3 * cu * S * (O * O + 2 * O * V + S * V * V)) / (self.J + 1)) / self.tau_m
            + self.M * rest / (self.J + 1)
        )
        Z0 = largest([far, arb(float(((zero + DT / 2 + DR / 2) * UP).max()))])
        self.columns = (zero, DT / 2, DR / 2)
        need(Z0 < 1, "Z_0 < 1")
        Y0 = self.residual()
        E = up(arb(factor) * Y0 / (1 - Z0))
        inc = Increments(self, P, E)
        Z = up(Z0 + self.M * inc.derivative())
        self.info = dict(
            n=self.n,
            N=self.N,
            E=float(E),
            Y0=float(Y0),
            Z0=float(Z0),
            Z=float(Z),
            M=float(self.M),
            mid=float(zero.max()),
            T=float(DT.max() / 2),
            R=float(DR.max() / 2),
            far=float(far),
            nodes=float(self.nodes),
            T4=float(self.T4),
            R4=float(self.R4),
        )
        need(Z < 1 and Y0 + Z * E < E, "contraction " + str(self.info))
        need(P.tau.c[0] - E / W_TAU > 0, "tau > 0")
        self.E, self.Z = E, Z
        return E

    def tangent(self, first):
        """(v)-(vii): the signs of s and of the derivatives along the path; rho is (3.18)"""
        E, P, d = self.E, self.box, self.par[1]
        v = self.at(unit, unit, 1, 0, 1)
        inc = Increments(self, P, E)
        h_T = arb("0.0371") * self.T4 + 33 * self.nodes + arb("0.0104") * self.R4
        pm = arb(0, 1)
        rho = up((h_T + self.M * inc.tangent(v)) / (1 - self.Z))
        vtau, vs = v.tau.c[1] + pm * rho / W_TAU, v.s.c[1] + pm * rho / W_S
        tau, s = P.tau.c[0] + pm * E / W_TAU, P.s.c[0] + pm * E / W_S
        self.info.update(rho=float(rho / abs(d)), dtau=float((vtau / d).mid()), dtau_rad=float((vtau / d).rad()))
        if self.mode == "omega":
            need(d < 0 and d * tau - P.omega.c[0] * vtau > 0, "alpha increases " + str(self.info))
        else:
            need(d > 0 and vtau < 0, "tau decreases " + str(self.info))
        if first:
            need(vs > 0, "s increases " + str(self.info))
            error = []  # (vii): the Hopf point (3.7) is affine in c, so 1.64 times the largest error at the four nodes suffices
            for R in NODES:
                x = self.at(-half, R)
                z2 = (1 - x.c.c[0]) * acb(2, -1) / 5
                z = x.z.c[0]
                error.append(
                    W_TAU * abs(x.tau.c[0] - 1)
                    + W_S * abs(x.s.c[0])
                    + total(
                        abs(k) * abs(z[k] - (z2 if k == 2 else z2.conjugate() if k == -2 else 0)) for k in range(-self.n, self.n + 1) if abs(k) > 1
                    )
                )
            need(arb("1.64") * largest(error) < E, "Hopf point")
        else:
            need(s > 0, "s > 0")

    def test(self, P, seed):
        """Test of the program, not a step of the proof: D_x H v against the derivative of H in a random symmetric direction v (rows |k| <= N)"""
        rnd = np.random.default_rng(seed)
        N = self.N
        g = rnd.normal(size=N - 1) + 1j * rnd.normal(size=N - 1)
        vt, vs = rnd.normal(size=2)
        full = np.concatenate([g[::-1].conj(), [0, 0, 0], g])
        zv = Seq(N, [acb(x.real, x.imag) for x in full])
        z0 = Seq(N, [P.z.c[0][k] for k in range(-N, N + 1)])
        par = Jet(P.omega.c[0] if self.mode == "omega" else P.kappa.c[0], None)
        h = Point(self.mode, par, Jet(P.c.c[0], None), Jet(P.tau.c[0], arb(vt)), Jet(P.s.c[0], arb(vs)), Jet(z0, zv)).H().c[1]
        C = self.mid
        y = C.M[:, 0] * vt + C.M[:, 1] * vs + C.M[:, 2 : N + 1] @ g + (C.M[:, 2 : N + 1] @ g)[::-1].conj()
        exact = np.array([complex(float(h[int(q)].real.mid()), float(h[int(q)].imag.mid())) for q in C.ks])
        need(bool(abs(exact - y).max() < 1e-9 * (1 + abs(exact).max())), "test of D_x H")


class Increments:
    """(iv), (vi): bounds for the change of D_x H and of the derivative along the path when xbar is replaced by x, |x - xbar| <= E.  A pair stands for the sums over the odd and over the even indices."""

    def __init__(self, cell, P, E):
        self.E, self.kap = E, arb(0) if cell.mode == "omega" else up(P.kappa.c[0])
        dl = self.dl = self.kap * E / W_TAU
        (O, V), (O1, V1), (O2, V2) = cell.sums
        self.cu, self.du = up(abs(P.c.c[0])), up(1 - P.c.c[0])
        self.cell = cell
        self.s, self.su = up(abs(P.s.c[0])), up(abs(P.s.c[0])) + E / W_S
        self.z, self.zu = (O, V), (O + E / 3, V + E / 2)
        self.p, self.pu = (O, V), (O + E / 3 + dl * O1, V + E / 2 + dl * V1)
        self.z1, self.z2 = (O1, V1), (O2, V2)
        self.taumax = up(P.tau.c[0])
        self.d = up(abs(cell.par[1]))

    @staticmethod
    def q(s, a, b):
        return a[0] * b[0] + s * (a[0] * b[1] + a[1] * b[0] + a[1] * b[1])

    @staticmethod
    def qs(s, a, b):
        return a[0] * b[1] + a[1] * b[0] + a[1] * b[1]

    @staticmethod
    def c(s, a, b, g):
        return s * (a[0] * b[0] * g[0] + a[1] * b[0] * g[0] + a[0] * b[1] * g[0] + a[0] * b[0] * g[1]) + s * s * (
            a[0] * b[1] * g[1] + a[1] * b[0] * g[1] + a[1] * b[1] * g[0] + a[1] * b[1] * g[1]
        )

    @staticmethod
    def cs(s, a, b, g):
        return (
            a[0] * b[0] * g[0]
            + a[1] * b[0] * g[0]
            + a[0] * b[1] * g[0]
            + a[0] * b[0] * g[1]
            + 2 * s * (a[0] * b[1] * g[1] + a[1] * b[0] * g[1] + a[1] * b[1] * g[0] + a[1] * b[1] * g[1])
        )

    def inc(self, f, old, new):
        return f(self.su, *new) - f(self.s, *old)

    def derivative(self):
        """(iv): bound K for |D_x H(x) - D_x H(xbar)|, (3.16)"""
        E, dl, kap, du, cu, z, zu, p, pu = self.E, self.dl, self.kap, self.du, self.cu, self.z, self.zu, self.p, self.pu
        p1 = self.z1
        p1u = tuple(a + E + dl * b for a, b in zip(self.z1, self.z2))
        out = [
            (
                E
                + kap
                * (E + dl * (self.z2[0] + self.z2[1]) + du * self.inc(self.q, (p1, z), (p1u, zu)) + cu * self.inc(self.c, (p1, z, z), (p1u, zu, zu)))
            )
            / W_TAU,
            (du * self.inc(self.qs, (p, z), (pu, zu)) + cu * self.inc(self.cs, (p, z, z), (pu, zu, zu))) / W_S,
        ]
        for e, jmin in (((1, 0), 3), ((0, 1), 2)):
            out.append(
                E / W_TAU
                + dl * (1 + du * self.q(self.s, e, z) + cu * self.c(self.s, e, z, z))
                + (
                    du * (self.inc(self.q, (e, z), (e, zu)) + self.inc(self.q, (p, e), (pu, e)))
                    + cu * (self.inc(self.c, (e, z, z), (e, zu, zu)) + 2 * self.inc(self.c, (p, e, z), (pu, e, zu)))
                )
                / jmin
            )
        return largest(out)

    def tangent(self, v):
        """(vi): bound K_T for the change of the derivative of H in the direction (v, d), (3.17)"""
        E, dl, kap, du, cu, z, zu, p, pu = self.E, self.dl, self.kap, self.du, self.cu, self.z, self.zu, self.p, self.pu
        vtau, vs, y = up(abs(v.tau.c[1])), up(abs(v.s.c[1])), v.z.c[1]
        v0, v1 = (up(y.norm(0, 1)), up(y.norm(0, 0))), (up(y.norm(1, 1)), up(y.norm(1, 0)))
        w, dw = (self.d, arb(0)) if self.cell.mode == "omega" else (self.d * self.taumax + kap * vtau, self.d * E / W_TAU)
        g = tuple(a + w * b for a, b in zip(v0, self.z1))
        dg = tuple(dl * (a + w * b) + (w + dw) * E + dw * b1 for a, b, b1 in zip(v1, self.z2, self.z1))
        gu = tuple(a + b for a, b in zip(g, dg))
        return (
            vtau * E
            + E / W_TAU * (v1[0] + v1[1])
            + dg[0]
            + dg[1]
            + du * (self.inc(self.q, (g, z), (gu, zu)) + self.inc(self.q, (p, v0), (pu, v0)) + vs * self.inc(self.qs, (p, z), (pu, zu)))
            + cu
            * (
                self.inc(self.c, (g, z, z), (gu, zu, zu))
                + 2 * self.inc(self.c, (p, v0, z), (pu, v0, zu))
                + vs * self.inc(self.cs, (p, z, z), (pu, zu, zu))
            )
        )


# ---- one strip ---------------------------------------------------------------------------------------------------------------------------------------
def size(x, c):
    """(1 + the sum of the off-diagonal entries of a column) / tau, in floating point"""
    tau, s, z = ff.full(x)
    k = np.arange(-(len(x) // 2), len(x) // 2 + 1)
    O, V = abs(z[k % 2 != 0]).sum(), abs(z[k % 2 == 0]).sum()
    s = abs(s)
    return (1 + 2 * (1 - c) * (O + s * V) + 3 * c * s * (O * O + 2 * O * V + s * V * V)) / tau.real


def strip(mode, c0, c1, a0, log=None, T_goal=0.55, N_goal=0.6, Z_goal=0.88, start=None, step=None, stop=None):
    """follow the curve for all c in [c0, c1] from the Hopf point until alpha >= a0; returns the results of the cells and the last cell"""
    cs = [c0 + (c1 - c0) * i / 3 for i in range(4)]
    now = [ff.hopf(c) for c in cs]
    par, pa = np.pi / 2, arb.pi() / 2
    sign = -1 if mode == "omega" else 1
    step = step or (0.004 if mode == "omega" else 0.04)
    first, cells, tries, before = True, [], 0, None
    c_ball = ((arb(c0) + arb(c1)) / 2, arb(c1) - arb(c0))
    alpha = lambda x, p: p / x[0].real if mode == "omega" else p
    if start is not None:  # for tests: begin somewhere on the curve, reached in floating point only
        for i in range(60):
            new = np.pi / 2 + (start - np.pi / 2) * (i + 1) / 60
            now = [ff.follow(x, mode, par, new, c) for x, c in zip(now, cs)]
            par = new
        pa, first = arb(par), False
    n = max(8, len(now[0]) // 2 + 4)
    while True:
        new = par + sign * step
        last = False
        if mode == "alpha" and new >= a0 - 1e-9:
            new, last = a0, True
        rows = [now]  # the values of the centre at the 4 x 4 nodes: Newton's method, starting from an extrapolation in the path parameter
        for i in range(1, 4):
            p = par + (new - par) * i / 3
            prev = rows[-2] if i > 1 else before
            q = (new - par) / 3 / (rows and (h_prev if i == 1 and before else (new - par) / 3)) if prev else 0
            guess = (
                [ff.resize(x, n) + q * (ff.resize(x, n) - ff.resize(y, n)) for x, y in zip(rows[-1], prev)]
                if prev
                else [ff.resize(x, n) + (new - par) / 3 * ff.slope(ff.resize(x, n), mode, par, c) for x, c in zip(now, cs)]
            )
            rows.append([ff.newton(x, mode, p, c) for x, c in zip(guess, cs)])
        ends = rows[-1]
        m = max(ff.modes(x, 1e-8) for x in ends)
        if m > n - 1:
            n = int(1.1 * m) + 3
            continue  # too few modes: repeat with more
        G = max(size(x, c) for x, c in zip(ends, cs))
        top = max(n, len(now[0]) // 2)
        N = int(max(1.1 * top, G / N_goal - top / 2, 12))
        C = Cell(mode, ((pa + arb(new)) / 2, arb(new) - pa), c_ball, rows, N, seed=len(cells))
        try:
            C.contraction()
            C.tangent(first)
            ok = True
        except ArithmeticError as error:
            ok, why = False, str(error)
        if ok:
            C.info.update(par=[par, new], alpha=[float(alpha(x, new)) for x in ends])
            cells.append(C.info)
            before, h_prev = rows[-2], (new - par) / 3
            now, par, pa, first = ends, new, arb(new), False
            n = max(8, int(1.06 * m) + 2)
            if log:
                log(C.info)
            if mode == "omega" and min(alpha(x, new) for x in ends) >= a0 + 1e-4:
                last = True
            if last or (stop and len(cells) >= stop):
                return cells, C, now, tries
            z, t, r = C.columns
            room = float(((Z_goal - z - r) / np.maximum(t, 1e-6)).min())
            step *= min(1.6, max(0.5, min(room, T_goal / max(C.info["T"], 1e-3))))  # proposal: Z_0 = Z_goal, but T <= T_goal
        else:
            tries += 1
            step *= 0.6
            if log:
                log("failed: " + why[:400])
            if tries > 40 + len(cells) or step < 1e-7:
                raise ArithmeticError("strip [%r, %r]: no success at par = %r: %s" % (c0, c1, par, why))


# ---- the end of a strip, Section 3.5 ------------------------------------------------------------------------------------------------------------------
ETA = arb("0.03")
LEVELS = [
    (0.0, 0.28, "omega", 3.6),
    (0.28, 0.34, "omega", 3.8),
    (0.34, 0.4, "alpha", 3.8),
    (0.4, 0.7, "alpha", 3.7),
    (0.7, 0.8, "alpha", 4.0),
    (0.8, 0.9, "alpha", 4.4),
    (0.9, 1.0, "alpha", 4.8),
]  # (3.1): c from, c to, mode, a_0(c)


def log_quotient(u):
    """log(1 + u) / u for a power series u with two terms and values in [0, 1]; the alternating series for small u"""
    if bool(u[0] > 0.2):
        return (1 + u).log() / u
    n, size, slope = 60, up(abs(u[0])), up(abs(u[1]))
    need(size < half, "small u")
    r, t = arb_series([0]), arb_series([1])
    for k in range(n):
        r, t = r + t * ((-1) ** k * arb(1) / (k + 1)), t * u
    return r + arb_series([arb(0, 2) * size**n, arb(0, 2) * slope * size ** (n - 1)])  # remainder and its derivative: geometric series


def margin(cell, theta, R):
    """y(theta) - f_c(X), X = a - l(1) + l(e^{-pa}) - eta, and a, for the centre at the end T = 1/2 of the last cell, as power series in R"""
    x = cell.at(half, R, 0, 1, 1)
    take = lambda j: arb_series([v if v is not None else arb(0) for v in j.c])
    c, tau, s = take(x.c), take(x.tau), take(x.s)
    e = [(I * k * theta).exp() for k in range(cell.n + 1)]
    part = lambda parity: arb_series([2 * sum((x.z.c[m][k] * e[k] for k in range(1, cell.n + 1) if k % 2 == parity), acb(0)).real for m in (0, 1)])
    o, v = part(1), part(0)
    y = s.sqrt() * o + s * v
    a = take(x.omega) / tau if cell.mode == "omega" else take(x.kappa)
    p = 1 + c
    eps = (-p * a).exp()
    X = a - log_quotient(c) + eps * log_quotient(c * eps) - ETA
    w = (p * X).exp()
    return y - (w - 1) / (1 + c * w), a, (y, s, o, v, tau, w, c)


def junction(cell, a0, pieces=16):
    """(3.19) for all c in the strip; returns the smallest margin of the first inequality, in units of x"""
    E = cell.E
    need(cell.par[0] + half * cell.par[1] > 0, "junction: the path parameter is positive")
    g = np.linspace(0, 2 * np.pi, 4001)
    x = cell.at(half, arb(0))
    z = np.array([complex(float(v.real.mid()), float(v.imag.mid())) for v in x.z.c[0].a])
    k = np.arange(-cell.n, cell.n + 1)
    amp = np.where(k % 2 != 0, np.sqrt(float(x.s.c[0].mid())), float(x.s.c[0].mid()))
    theta = arb(float(g[np.argmax(((amp * z)[:, None] * np.exp(1j * k[:, None] * g)).sum(0).real)]))
    worst = None
    for i in range(pieces):
        r = arb(1) / (2 * pieces)
        m = -half + (2 * i + 1) * r
        box = m + arb(0, 1) * r
        D0, a_0, _ = margin(cell, theta, m)
        D1, a_1, (y, s, o, v, tau, w, c) = margin(cell, theta, box)
        D = D0[0] + D1[1] * arb(0, 1) * r
        a = a_0[0] + a_1[1] * arb(0, 1) * r
        s_hi, s_lo, F1 = s[0] + E / 8, s[0] - E / 8, (1 + c[0]) ** 2 * w[0] / (1 + c[0] * w[0]) ** 2
        need(s_lo > 0, "junction: s > 0")  # F1 = f_c'(X)
        dy = up(s_hi.sqrt() * E / 3 + abs(o[0]) * E / 16 / s_lo.sqrt() + s_hi * E / 2 + abs(v[0]) * E / 8)
        da = up(a * E / (16 * tau[0] - E)) if cell.mode == "omega" else arb(0)
        need(D - dy - arb("1.1") * F1 * da > 0, "junction: good orbit, piece %d: %s" % (i, D))
        need(a - da >= arb(a0) and da <= arb("0.04"), "junction: a >= a_0")
        q = float(((D - dy - arb("1.1") * F1 * da) / F1).lower())
        worst = q if worst is None else min(worst, q)
    return worst


# ---- all strips -------------------------------------------------------------------------------------------------------------------------------------------
def width(c, mode):
    """proposed width of a strip (no influence on the proof)"""
    T = (
        [
            (0, 0.0011),
            (0.02, 0.0019),
            (0.05, 0.003),
            (0.1, 0.004),
            (0.15, 0.0044),
            (0.2, 0.004),
            (0.25, 0.0034),
            (0.2799, 0.0028),
            (0.28, 0.0016),
            (0.34, 0.0013),
        ]
        if mode == "omega"
        else [
            (0.34, 0.0012),
            (0.3999, 0.0018),
            (0.4, 0.0019),
            (0.45, 0.0024),
            (0.5, 0.0033),
            (0.6, 0.0043),
            (0.6999, 0.0043),
            (0.7, 0.0031),
            (0.7999, 0.0031),
            (0.8, 0.0015),
            (0.8999, 0.0015),
            (0.9, 0.0008),
            (1, 0.0009),
        ]
    )
    return float(np.interp(c, [t[0] for t in T], [t[1] for t in T]))


def job(arg):
    mode, c0, c1, a0 = arg
    t0 = time.time()
    try:
        cells, C, now, tries = strip(mode, c0, c1, a0)
        mar = junction(C, a0)
    except (ArithmeticError, np.linalg.LinAlgError) as error:
        return dict(ok=False, mode=mode, c=[c0, c1], a0=a0, why=str(error)[:300], seconds=round(time.time() - t0, 1))
    top = lambda q: max(r[q] for r in cells)
    return dict(
        ok=True,
        mode=mode,
        c=[c0, c1],
        a0=a0,
        cells=len(cells),
        tries=tries,
        alpha=cells[-1]["alpha"],
        Z=top("Z"),
        M=top("M"),
        N=top("N"),
        n=top("n"),
        rho=top("rho"),
        E=top("E"),
        good=mar,
        sign=min(abs(r["dtau"]) / max(r["dtau_rad"], 1e-300) for r in cells),
        seconds=round(time.time() - t0, 1),
        path=[r["par"][0] for r in cells] + [cells[-1]["par"][1]],  # the numbers sigma_0, sigma_1, ... of Section 3.2
    )


def all_strips(out, workers, only=None):
    todo = []
    for lo, hi, mode, a0 in LEVELS:
        c = lo
        while c < hi:
            d = float(round(c + width(c, mode), 6))
            d = hi if d > hi - 0.3 * width(c, mode) else d
            todo.append((mode, c, d, a0))
            c = d
    if only:
        todo = todo[only[0] :: only[1]]
    done, t0 = [], time.time()
    print(len(todo), "strips", flush=True)
    with ProcessPoolExecutor(workers) as ex:
        running = {ex.submit(job, a) for a in sorted(todo, key=lambda a: (a[0] != "omega", a[1]))}
        while running:
            finished, running = wait(running, return_when=FIRST_COMPLETED)
            for f in finished:
                r = f.result()
                print(json.dumps({k: v for k, v in r.items() if k != "path"}), "%.0f s" % (time.time() - t0), flush=True)
                if r["ok"]:
                    done.append(r)
                    continue
                c0, c1 = r["c"]
                m = (c0 + c1) / 2
                need(c1 - c0 > 1e-5, "strip too narrow")
                for c in ((c0, m), (m, c1)):
                    running.add(ex.submit(job, (r["mode"], *c, r["a0"])))
    done.sort(key=lambda r: r["c"])
    if not only:
        for lo, hi, mode, a0 in LEVELS:  # the strips of each level cover [lo, hi]
            q = [r for r in done if r["a0"] == a0 and r["mode"] == mode]
            need(q[0]["c"][0] == lo and q[-1]["c"][1] == hi and all(a["c"][1] == b["c"][0] for a, b in zip(q, q[1:])), "the strips cover the level")
        need(LEVELS[0][0] == 0 and LEVELS[-1][1] == 1 and all(a[1] == b[0] for a, b in zip(LEVELS, LEVELS[1:])), "the levels cover [0, 1]")
    with open(out, "w") as file:
        file.write("[\n" + ",\n".join(json.dumps(r) for r in done) + "\n]\n")
    print(
        "VERIFIED%s: %d strips, %d cells, max Z %.3f, min margin of the junction %.4f, %.0f s"
        % (
            " (part)" if only else "",
            len(done),
            sum(r["cells"] for r in done),
            max(r["Z"] for r in done),
            min(r["good"] for r in done),
            time.time() - t0,
        )
    )


if __name__ == "__main__" and sys.argv[1] == "all":
    all_strips(sys.argv[2], int(sys.argv[3]), [int(v) for v in sys.argv[4].split("/")] if len(sys.argv) > 4 else None)
elif __name__ == "__main__":
    mode, c0, c1, a0 = sys.argv[1], *[float(v) for v in sys.argv[2:5]]
    t0 = time.time()
    kw = {k: float(v) for k, v in (q.split("=") for q in sys.argv[5:])}
    show = kw.pop("log", 0)

    def log(q):
        print(
            " ".join("%s %.3g" % (k, v) for k, v in q.items() if not isinstance(v, list)) if isinstance(q, dict) else q,
            "%.1f s" % (time.time() - t0),
            flush=True,
        )

    cells, C, now, tries = strip(mode, c0, c1, a0, log=log if show else None, **kw)
    top = lambda q: max(r[q] for r in cells)
    good = junction(C, a0) if not kw.get("stop") else float("nan")
    print(
        "%s [%.5f, %.5f]: %d cells, %d failed tries, alpha end %s, max Z %.3f, Z0 %.3f, M %.1f, mid %.3f, T %.3f, R %.3f, N %d, n %d, rho %.3f, good %.4f  time %.1f s"
        % (
            mode,
            c0,
            c1,
            len(cells),
            tries,
            cells[-1]["alpha"],
            top("Z"),
            top("Z0"),
            top("M"),
            top("mid"),
            top("T"),
            top("R"),
            top("N"),
            top("n"),
            top("rho"),
            good,
            time.time() - t0,
        )
    )

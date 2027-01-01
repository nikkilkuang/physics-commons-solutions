"""Computer-assisted proof of Proposition S.6 of slope_bound.md: P'(alpha) > 4 for 4/5 <= c < 1 and pi/2 < alpha <= 7.

python3 certify_near_one.py all PROCESSES OUT.jsonl        all blocks; the last line of the output is the result
python3 certify_near_one.py R0 R1 A0 A1                    one block [R0, R1] x [A0, A1] of (rho, alpha) with a line for every cell; A0 = 0 stands for alpha = pi/2

The parameter is rho = (1-c)^2/c in [0, 1/20]; the equations are (S14).  The program uses certify_family.py of extension.md (power series, matrices with error bounds, the class Cell);
new are the equations in the symmetric form (Point, Increments), the centres of degree 5, the approximate inverse of second order in (T, R) and the comparison (S17) in Cell.excess.
(Equation numbers S...: slope_bound.md; 3.x: extension.md.  The roman numbers are those of Section S5.)"""

import hashlib, json, math, sys, time
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
import numpy as np
from flint import acb, arb, fmpq, fmpq_poly
import certify_family as cf
import symmetric_fourier as sf
from certify_family import Columns, I, Jet, Seq, W_S, W_TAU, even, half, largest, mul, need, odd, phase, total, unit, up

ETA = arb(1) / 4
assert sf.ETA == 1 / 4

# rho from, rho to, alpha to, width of the first blocks in rho; all regions begin at alpha = pi/2
REGIONS = [(0.0, 0.05, 7.0, 0.005)]


DEG = 5
NODES = [fmpq(2 * i - DEG, 2 * DEG) for i in range(DEG + 1)]  # T_i = -1/2 + i/5


def interpolation():
    """The coefficients of the Lagrange polynomials l_i of the nodes, and bounds on [-1/2, 1/2] for sum |l_i|, sum |l_i'| and |product (T - T_i)|/6!"""
    lagrange = []
    for i, t in enumerate(NODES):
        q = fmpq_poly([1])
        for j, u in enumerate(NODES):
            if j != i:
                q *= fmpq_poly([-u, 1]) * (1 / (t - u))
        lagrange.append(q)
    product = fmpq_poly([1])
    for u in NODES:
        product *= fmpq_poly([-u, 1])
    value = lambda q, x: sum((arb(c) * x**i for i, c in enumerate(q.coeffs())), arb(0))
    L0, L1, e0 = arb(0), arb(0), arb(0)
    for i in range(1000):
        x = (arb(2 * i - 999) + arb(0, 1)) / 2000
        L0 = largest([L0, total(abs(value(q, x)) for q in lagrange)])
        L1 = largest([L1, total(abs(value(q.derivative(), x)) for q in lagrange)])
        e0 = largest([e0, abs(value(product, x))])
    return [[arb(q[p]) for p in range(DEG + 1)] for q in lagrange], L0, L1, up(e0 / 720)


LAGRANGE, LEB0, LEB1, ERR0 = interpolation()
ERR1 = up(arb(1) / DEG**DEG)  # 5^-5, for the derivative of the interpolation error, see (vi)


class Point(cf.Point):
    """(tau, s, z), alpha and rho as power series, and the products that occur in the equations.  The second parameter of the cells is rho; it is stored in the attribute c."""

    def __init__(self, mode, par, rho, tau, s, z):
        self.tau, self.s, self.z, self.c = tau, s, z, rho
        self.kappa, self.omega = par, par * tau
        p = self.p = phase(self.omega, z.c[0].L).entrywise(z)
        self.o, self.v, self.a, self.b = odd(z), even(z), odd(p), even(p)
        self.oo, self.ov, self.vv = self.o * self.o, self.o * self.v, self.v * self.v
        self.r1, self.r2 = rho * (1 / ETA), rho * (1 / ETA**2)

    def QC(self, a, b):
        """the quadratic and the cubic sum for p = a + b (a odd, b even), and their derivatives with respect to s"""
        s, r1, r2 = self.s, self.r1, self.r2
        q1 = a * self.v + b * (self.o + self.v)
        c1, c2 = (a + b) * self.oo + 2 * (a * self.ov), a * self.vv + b * (2 * self.ov + self.vv)
        return ETA * (a * self.o) + r1 * (s * q1), s * c1 + r2 * (s * (s * c2)), r1 * q1, c1 + 2 * (r2 * (s * c2))

    def H(self):
        q, r, _, _ = self.QC(self.a, self.b)
        return self.tau * self.z.map(lambda k, v: I * k * v) + self.p + q - r

    def column_tau(self):
        f = lambda k, v: -I * k * v
        q, r, _, _ = self.QC(self.a.map(f), self.b.map(f))
        return self.z.map(lambda k, v: I * k * v) + self.kappa * (self.p.map(f) + q - r)

    def column_s(self):
        _, _, q, r = self.QC(self.a, self.b)
        return q - r

    def symbols(self):
        """A[i], B[i] with D_{kj} = delta_{kj} (ij tau + e_j) + e_j A[i]_{k-j} + B[i]_{k-j}, e_j = e^{-ij omega}, for the columns j = i modulo 2"""
        o, v, a, b, s, oo, ov, vv = self.o, self.v, self.a, self.b, self.s, self.oo, self.ov, self.vv
        rs, rss = self.r1 * s, self.r2 * (s * s)
        ao, av, bo, bv = a * o, a * v, b * o, b * v
        return (
            {1: ETA * o + rs * v - (s * (oo + 2 * ov) + rss * vv), 0: rs * (o + v) - (s * oo + rss * (2 * ov + vv))},
            {1: ETA * a + rs * b - 2 * (s * (ao + av + bo) + rss * bv), 0: rs * (a + b) - 2 * (s * ao + rss * (av + bo + bv))},
        )


class Increments(cf.Increments):
    """the majorants q, t and their derivatives with respect to s for the coefficients of the symmetric form; the formulas (3.16), (3.17) are those of certify_family.py with both prefactors 1"""

    def __init__(self, cell, P, E):
        super().__init__(cell, P, E)
        self.cu = self.du = arb(1)
        self.r1, self.r2 = up(P.r1.c[0]), up(P.r2.c[0])

    def q(self, s, a, b):
        return ETA * a[0] * b[0] + self.r1 * s * (a[0] * b[1] + a[1] * b[0] + a[1] * b[1])

    def qs(self, s, a, b):
        return self.r1 * (a[0] * b[1] + a[1] * b[0] + a[1] * b[1])

    @staticmethod
    def few(a, b, g):
        return a[0] * b[0] * g[0] + a[1] * b[0] * g[0] + a[0] * b[1] * g[0] + a[0] * b[0] * g[1]

    @staticmethod
    def many(a, b, g):
        return a[0] * b[1] * g[1] + a[1] * b[0] * g[1] + a[1] * b[1] * g[0] + a[1] * b[1] * g[1]

    def c(self, s, a, b, g):
        return s * self.few(a, b, g) + self.r2 * s * s * self.many(a, b, g)

    def cs(self, s, a, b, g):
        return self.few(a, b, g) + 2 * self.r2 * s * self.many(a, b, g)


cf.Point, cf.Increments = Point, Increments  # the methods at, node, residual and test of cf.Cell now belong to the symmetric form


def total_(terms):
    return sum(terms, 0)


def ball(r):
    return acb(arb(0, 1), arb(0, 1)) * r


def psi(x):
    """(x cos x - sin x)/x^2; for |x| <= 1 the alternating series -x/3 + x^3/30 - ..."""
    if bool(abs(x) > 0.5):
        return (x * x.cos() - x.sin()) / x**2
    if bool(abs(x) <= 1):
        return -x / 3 * (1 - x * x / 10 * arb(0.5, 0.5))
    return arb(0, 0.44)


ORDERS = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]  # the exponents (p, q) of T^p R^q in the approximate inverse and in the Taylor polynomial of D_x H


class Cell(cf.Cell):
    """The set {(T, R): |T|, |R| <= 1/2} with alpha = alpha_m + T d, rho = rho_m + R e and the centre xbar(T, R), a polynomial of degree 5 in T and in R, given by its values at the nodes.

    The approximate inverse depends on the point of the cell: A(T, R) = sum_{p+q <= 2} T^p R^q A_pq, where A_00 is the operator A of Section 3.2 of extension.md (A_N and 1/(ik tau_m) for |k| > N)
    and A_pq acts only on the components with |k| <= N."""

    def __init__(self, par, rho, nodes, N, seed=0):
        self.mode, self.par, self.c = "alpha", par, rho
        n = self.n = max(len(x) // 2 for row in nodes for x in row)
        self.N, self.J = N, N + (n + 1) // 2
        need(N >= n >= 2, "cutoffs")
        self.X = [[self.exact(x, n) for x in row] for row in nodes]
        self.refine(nodes)
        X = self.X
        D = range(DEG + 1)
        self.coef = []  # coef[i][q][p] belongs to T^p R^q
        for i in range(2 * n + 3):
            byR = [[total_(LAGRANGE[b][q] * X[a][b][i] for b in D) for q in D] for a in D]
            self.coef.append([[total_(LAGRANGE[a][p] * byR[a][q] for a in D) for p in D] for q in D])
        P = self.at(arb(0), arb(0))
        self.tau_m = float(P.tau.c[0].mid())
        need(self.tau_m > 0, "tau_m > 0")
        self.mid = Columns(P, 0, N, self.J, arb(self.tau_m))
        self.inverse()
        self.test(P, seed)

    def refine(self, nodes):
        """adds to the value at every node one Newton correction, computed from H in ball arithmetic: the values are then sums of two doubles (a better proposal for the centre)"""
        for a, row in enumerate(nodes):
            for b, x in enumerate(row):
                h = self.node(a, b).H().c[0]
                par, r = float(self.par[0].mid()) + float(NODES[a]) * float(self.par[1].mid()), float(self.c[0].mid()) + float(NODES[b]) * float(self.c[1].mid())
                M = sf.solve_data(sf.resize(x, self.n), par, r)[1]
                u = np.array([complex(float(h[k].real.mid()), float(h[k].imag.mid())) for k in range(-self.n, self.n + 1) if k])
                y = self.exact(sf.symmetrise(np.linalg.solve(M, -u)), self.n, correction=True)
                self.X[a][b] = [v + w for v, w in zip(self.X[a][b], y)]

    @staticmethod
    def exact(x, n, correction=False):
        """the value of the centre at a node (or the correction): real tau and s, and (z_k), |k| <= n, symmetric and normalised as in (3.2)"""
        tau, s, z = sf.full(sf.resize(x, n))
        if correction:
            z[n - 1] = z[n + 1] = 0
        need(np.array_equal(z[::-1], z.conj()) and bool(z[n] == 0) and bool(z[n + 1] == (0 if correction else 1)), "the centre is symmetric, z_0 = 0, z_1 = 1")
        return [arb(tau.real), arb(s.real)] + [acb(v.real, v.imag) for v in z]

    def at(self, T, R, uT=0, uR=0, order=0):
        """the point (T + uT eps, R + uR eps) as a power series in eps up to the given order"""
        D, zero = range(DEG + 1), [None] * (order - 1)
        lin = lambda q, X, u: Jet(*([q[0] + X * q[1]] + ([u * q[1]] + zero if order else [])))

        def powers(x, u):  # the coefficient of eps^m in (x + u eps)^p
            x, u, wide = arb(x), arb(u), x is unit
            pw = [arb(1)]
            for p in range(DEG):
                pw.append(arb(1, 1) / 2 ** (p + 2) if wide and p % 2 else pw[-1] * x)  # T^p lies in [0, 2^-p] for even p
            return [[pw[p - m] * math.comb(p, m) * u**m if m <= p else None for m in range(order + 1)] for p in D]

        pT, pR = powers(T, uT), powers(R, uR)
        weights = []
        for m in range(order + 1):
            w = []
            for q in D:
                for p in D:
                    v = [pT[p][i] * pR[q][m - i] for i in range(m + 1) if pT[p][i] is not None and pR[q][m - i] is not None and not (i and uT == 0) and not (m - i and uR == 0)]
                    if v:
                        w.append((total(v), q, p))
            weights.append(w)
        value = lambda i: [total_(v * self.coef[i][q][p] for v, q, p in weights[m]) for m in range(order + 1)]
        real = lambda i: Jet(*[acb(v).real for v in value(i)])
        z = [value(i) for i in range(2, 2 * self.n + 3)]
        return Point("alpha", lin(self.par, T, uT), lin(self.c, R, uR), real(0), real(1), Jet(*[Seq(self.n, [acb(v[m]) for v in z]) for m in range(order + 1)]))

    def node(self, a, b):
        """the point at the node T = NODES[a], R = NODES[b], where the centre is the given value"""
        v = self.X[a][b]
        return Point("alpha", Jet(self.par[0] + NODES[a] * self.par[1]), Jet(self.c[0] + NODES[b] * self.c[1]), Jet(v[0]), Jet(v[1]), Jet(Seq(self.n, v[2:])))

    def residual(self):
        """(i): |A(T, R) H(xbar(T, R))| <= Y0 on the cell, (S18)"""
        sixth = lambda uT, uR: self.bound(mul(arb(720), self.at(unit, unit, uT, uR, 6).H().c[6]))
        self.nodes = largest([self.bound(self.node(a, b).H().c[0]) for a in range(DEG + 1) for b in range(DEG + 1)])
        self.T6, self.R6 = sixth(1, 0), sixth(0, 1)
        return up(LEB0**2 * self.nodes + ERR0 * (self.T6 + LEB0 * self.R6))

    def inverse(self):
        super().inverse()
        N, J = self.N, self.J
        zero, pol = arb(0), lambda uT, uR, k: Columns(self.at(zero, zero, uT, uR, k), k, N, J)
        D = self.D = {(0, 0): self.mid, (1, 0): pol(1, 0, 1), (0, 1): pol(0, 1, 1), (2, 0): pol(1, 0, 2), (0, 2): pol(0, 1, 2)}
        x, y, z = pol(1, 1, 2), D[2, 0], D[0, 2]  # the mixed coefficient is the difference
        x.R = (x.R + y.R + z.R + 2.0**-51 * (abs(x.M) + abs(y.M) + abs(z.M))) * cf.UP
        x.M, x.high = x.M - y.M - z.M, (x.high + y.high + z.high) * cf.UP
        D[1, 1] = x
        square = lambda C: np.column_stack([C.M[:, :2], C.M[::-1, 2 : N + 1].conj()[:, ::-1], C.M[:, 2 : N + 1]])
        mirror = lambda B: np.vstack([B[:2, ::-1].conj(), B[2:][::-1, ::-1].conj()])
        S, As = {u: square(D[u]) for u in ORDERS}, {(0, 0): self.A}
        for p, q in ORDERS[1:]:  # the Taylor coefficients of the inverse matrix (proposals)
            X = sum(cf.matmul(S[i, j], As[p - i, q - j]) for i, j in ORDERS[1:] if i <= p and j <= q)
            X = -cf.matmul(self.A, X)
            X = (X + mirror(X)) / 2
            need(np.array_equal(X, mirror(X)), "A_pq commutes with the mirror map")
            As[p, q] = X
        self.As = As
        self.abs = {u: abs(X) * cf.UP for u, X in As.items()}
        self.sup = sum(self.abs[p, q] * 2.0 ** -(p + q) for p, q in ORDERS) * cf.UP  # bounds the entries of |A(T, R)|, |k| <= N
        self.M0 = self.M
        self.M = arb(max(1 / self.tau_m, float((self.w @ self.sup).max())) * cf.UP * cf.UP)

    def bound(self, u):
        """upper bound for |A(T, R) u|, for all T, R"""
        r = cf.times_A(self.A, self.absA, self.w, self.N, self.tau_m, u)
        m, rad = cf.doubles([u[k] for k in range(-self.N, self.N + 1) if k])
        for p, q in ORDERS[1:]:
            X, n = self.As[p, q], self.As[p, q].shape[0]
            x = cf.matmul(X, m[:, None])[:, 0]
            r += arb(float((self.w * (abs(x) * cf.UP + self.abs[p, q] @ (rad + 2.0**-53 * (2 * n + 16) * 2 * abs(m)))).sum() * cf.UP * cf.UP + cf.TINY)) / 2 ** (p + q)
        return up(r)

    def defect(self):
        """upper bounds for |(I - A(T, R) D(T, R)) e_c|/w_c for the columns c = tau, s, 2..J and all T, R: the coefficients of T^p R^q, p + q <= 4, and the Taylor remainder of D"""
        n, tau_m = self.A.shape[0], self.tau_m
        weights, parts = self.mid.weights, {}
        for p in range(5):
            for q in range(5 - p):
                X, E = 0, 0
                for i, j in ORDERS:
                    D = self.D.get((p - i, q - j))
                    if D is not None:
                        X = X + cf.matmul(self.As[i, j], D.M)
                        E = E + self.abs[i, j] @ (D.R + 2.0**-53 * (2 * n + 60) * 2 * abs(D.M))
                if p == q == 0:
                    X[0, 0] -= 1
                    X[1, 1] -= 1
                    j = np.arange(2, self.N + 1)
                    X[self.N - 1 + j, j] -= 1
                    E = E + 2.0**-50
                high = self.D[p, q].high / tau_m if (p, q) in self.D else 0
                parts[p, q] = (self.w @ (abs(X) * (1 + 2.0**-49) + E) + high) * cf.UP / weights * 2.0 ** -(p + q)
        rest = 0  # the Taylor remainder is a cubic form in (T, R); for |T|, |R| <= 1/2 it is at most 2|c(1/2, 0)| + 2|c(0, 1/2)| + |c(1/2, 1/2)| + |c(1/2, -1/2)|
        for uT, uR, factor in ((half, arb(0), 2), (arb(0), half, 2), (half, half, 1), (half, -half, 1)):
            C = Columns(self.at(unit, unit, uT, uR, 3), 3, self.N, self.J)
            rest = rest + factor * ((self.w @ (self.sup @ (abs(C.M) + C.R)) + C.high / tau_m) * cf.UP / weights)
        parts["rest"] = rest
        self.parts = {u: float(v.max()) for u, v in parts.items()}
        return (sum(parts.values()) + cf.TINY) * cf.UP

    def contraction(self, factor=1.5):
        """(ii)-(iv): the criterion (3.9) with a radius E"""
        P = self.box = self.at(unit, unit)
        z = P.z.c[0]
        self.sums = [(up(z.norm(i, 1)), up(z.norm(i, 0))) for i in range(3)]
        (O, V), S, r1, r2 = self.sums[0], up(abs(P.s.c[0])), up(P.r1.c[0]), up(P.r2.c[0])
        columns = self.defect()
        # (3.15), columns |j| > J: entries with |k| <= N occur only for |k - j| > J - N; they are bounded with M, the others with 1/tau_m
        A, B = P.symbols()
        rest = largest([total(abs(x[i].c[0][l]) for x in (A, B) for l in range(-x[i].c[0].L, x[i].c[0].L + 1) if abs(l) > self.J - self.N) for i in (0, 1)])
        entries = largest([2 * (ETA * O + r1 * S * V) + 3 * S * (O * O + 2 * O * V + r2 * S * V * V), 2 * r1 * S * (O + V) + 3 * S * (O * O + r2 * S * (2 * O * V + V * V))])
        far = up((abs(P.tau.c[0] - self.tau_m) + (1 + entries) / (self.J + 1)) / self.tau_m + self.M * rest / (self.J + 1))
        Z0 = largest([far, arb(float(columns.max() * cf.UP))])
        size = lambda f: sum(v for u, v in self.parts.items() if u != "rest" and f(*u))
        self.info = dict(n=self.n, N=self.N, M=float(self.M), M0=float(self.M0), far=float(far), mid=self.parts[0, 0], T=size(lambda p, q: p > q), R=size(lambda p, q: q >= p > 0 or q > p), rest=self.parts["rest"])
        need(Z0 < 1, "Z_0 < 1 " + str(self.info))
        Y0 = self.residual()
        E = up(arb(factor) * Y0 / (1 - Z0))
        Z = up(Z0 + self.M * Increments(self, P, E).derivative())
        self.info.update(E=float(E), Z=float(Z), Z0=float(Z0), nodes=float(self.nodes), T6=float(self.T6), R6=float(self.R6))
        need(Z < 1 and Y0 + Z * E < E, "contraction " + str(self.info))
        need(P.tau.c[0] - E / W_TAU > 0, "tau > 0")
        self.E, self.Z = E, Z

    def tangent(self, first):
        """(v)-(vii): the signs of s (the Hopf point in the first cell), omega < pi, and the number self.rho, called varrho in (S19)"""
        E, P = self.E, self.box
        v = self.at(unit, unit, 1, 0, 1)
        need(self.par[1] > 0, "alpha increases in the cell")
        need(P.kappa.c[0] * (P.tau.c[0] + arb(0, 1) * E / W_TAU) < arb.pi(), "omega < pi")
        h_T = LEB1 * LEB0 * self.nodes + ERR1 * self.T6 + LEB1 * ERR0 * self.R6  # bounds the derivative of A H(xbar(T, R)) with respect to T (with a fixed A)
        self.rho = up((h_T + self.M * Increments(self, P, E).tangent(v)) / (1 - self.Z))  # (S19)
        if first:
            need(v.s.c[1] + arb(0, 1) * self.rho / W_S > 0, "s increases " + str(self.info))
            error = []  # (vii): at the Hopf point the solution is the same for all rho, so the largest error at the nodes times the sum of the |l_i| suffices
            for R in NODES:
                x = self.at(-half, arb(R))
                z, z2 = x.z.c[0], ETA * acb(2, -1) / 5
                exact = {2: z2, -2: z2.conjugate()}
                error.append(W_TAU * abs(x.tau.c[0] - 1) + W_S * abs(x.s.c[0]) + total(abs(k) * abs(z[k] - exact.get(k, 0)) for k in range(-self.n, self.n + 1) if abs(k) > 1))
            need(LEB0 * largest(error) < E, "Hopf point")
        else:
            need(P.s.c[0] - E / W_S > 0, "s > 0")

    def excess(self, T, R):
        """(viii): encloses (P' - 4)/rho, see (S16), (S17), for the orbits that belong to the box T x R"""
        E, rho, d, n = self.E, self.rho, self.par[1], self.n
        x = self.at(T, R, 1, 0, 1)
        pm = arb(0, 1)
        tau, dtau = x.tau.c[0] + pm * E / W_TAU, x.tau.c[1] + pm * rho / W_TAU
        s, ds = x.s.c[0] + pm * E / W_S, x.s.c[1] + pm * rho / W_S
        alpha = x.kappa.c[0]
        omega, domega = alpha * tau, d * tau + alpha * dtau
        g, dg = arb.pi() / 2 - omega, -domega  # the angle varpi = pi/2 - omega
        S, dS, R2, dR2 = arb(1) * g.sinc(), psi(g) * dg, arb(0), arb(0)  # the terms with k = 1
        for k in range(2, n + 1):
            z, dz = x.z.c[0][k] + ball(E / (2 * k)), x.z.c[1][k] + ball(rho / (2 * k))
            a, da = z.real**2 + z.imag**2, 2 * (z.real * dz.real + z.imag * dz.imag)
            if k % 2:
                sign, y = (-1) ** ((k - 1) // 2), k * g
                S += sign * a * k * y.sinc()
                dS += sign * (da * k * y.sinc() + a * k * k * psi(y) * dg)
            else:
                sign, y = -((-1) ** (k // 2)), k * g
                R2 += sign * a * y.cos()
                dR2 += sign * (da * y.cos() - a * k * y.sin() * dg)
        e0, e1 = (E / 2) ** 2, E * rho / 2  # the modes k > n
        S, dS = S + pm * e0, dS + pm * (e1 + arb("0.44") * abs(dg) * e0)
        R2, dR2 = (R2 + pm * e0) / ETA**2, (dR2 + pm * (e1 + abs(dg) * e0)) / ETA**2
        need(S > 0, "S > 0")
        h, dh = s * R2 / S, ((ds * R2 + s * dR2) * S - s * R2 * dS) / S**2
        return 2 * (arb.pi() * alpha * dh / d + 2 * omega * h) / omega**2

    def compare(self, depth=7):
        """(viii): (P' - 4)/rho > 0 on the whole cell; boxes on which the enclosure is not positive are divided"""
        boxes, low, count = [(arb(0), arb(0), 0, 0)], [], 0
        while boxes:
            T, R, i, j = boxes.pop()
            count += 1
            try:
                value = self.excess(T + arb(0, 1) / 2 ** (i + 1), R + arb(0, 1) / 2 ** (j + 1))
                ok = value > 0
            except ArithmeticError:
                ok = False
            if ok:
                low.append(float(value.lower()))
                continue
            need(i + j < depth, "(P' - 4)/rho > 0 " + str(self.info))
            if i <= j + 1:
                boxes += [(T + sign * arb(1) / 2 ** (i + 2), R, i + 1, j) for sign in (-1, 1)]
            else:
                boxes += [(T, R + sign * arb(1) / 2 ** (j + 2), i, j + 1) for sign in (-1, 1)]
        self.info.update(low=min(low), boxes=count)


def size(x, rho):
    """(1 + the sum of the off-diagonal entries of a column) / tau, in floating point"""
    tau, s, z = sf.full(x)
    k = np.arange(-(len(x) // 2), len(x) // 2 + 1)
    O, V, s, e = abs(z[k % 2 != 0]).sum(), abs(z[k % 2 == 0]).sum(), abs(s), sf.ETA
    return (1 + 2 * (e * O + rho / e * s * V) + 3 * s * (O * O + 2 * O * V + rho / e**2 * s * V * V)) / tau.real


def start(rs, a0):
    """floating point only: solutions for the numbers rho in rs at alpha = a0"""
    now, par = [sf.hopf() for r in rs], np.pi / 2
    if a0 == 0:
        return now, par
    k = int((a0 - par) / 0.05) + 1
    grid = [np.pi / 2 + (a0 - np.pi / 2) * i / k for i in range(k)] + [a0]
    for old, new in zip(grid, grid[1:]):
        now = [sf.follow(x, old, new, r) for x, r in zip(now, rs)]
    n = int(1.5 * max(len(x) // 2 for x in now)) + 4
    return [sf.newton(sf.resize(x, n), a0, r) for x, r in zip(now, rs)], a0


def block(r0, r1, a0, a1, log=None):
    """Covers [r0, r1] x [a0, a1] with cells; the block may end at a smaller value of alpha.  Returns the results of the cells and this value.

    The choices made here (steps, numbers of modes) are proposals without influence on the validity of the checks in Cell."""
    rs = [r0 + (r1 - r0) * i / DEG for i in range(DEG + 1)]
    tolerance = lambda a: max(1e-15, 10 ** (-10 - 1.25 * (a - 1.57)))
    now, par = start(rs, a0)
    pa, first, step = arb.pi() / 2 if a0 == 0 else arb(par), a0 == 0, 0.06 if a0 == 0 else min(0.1, 0.6 * math.exp(-0.7 * (a0 - 2)))
    n = max(8, int(1.06 * max(sf.modes(x, tolerance(par)) for x in now)) + 2)
    r_ball = ((arb(r0) + arb(r1)) / 2, arb(r1) - arb(r0))
    cells, tries, before = [], 0, None
    while True:
        new = par + step
        if new >= a1 - 1e-9:
            new = a1
        rows = [now]  # the centre at the 6 x 6 nodes: Newton's method, starting from an extrapolation in alpha
        for i in range(1, DEG + 1):
            h, prev = (new - par) / DEG, rows[-2] if i > 1 else before
            q = h / before_step if i == 1 and before else 1
            if prev:
                guess = [sf.resize(x, n) + q * (sf.resize(x, n) - sf.resize(y, n)) for x, y in zip(rows[-1], prev)]
            else:
                guess = [sf.resize(x, n) + h * sf.slope(sf.resize(x, n), par, r) for x, r in zip(now, rs)]
            rows.append([sf.newton(x, par + (new - par) * i / DEG, r) for x, r in zip(guess, rs)])
        ends = rows[-1]
        m = max(sf.modes(x, tolerance(new)) for x in ends)
        if m > n - 1:
            n = int(1.1 * m) + 3
            continue
        top = max(n, len(now[0]) // 2)
        N = int(max(1.1 * top, max(size(x, r) for x, r in zip(ends, rs)) / 0.55 - top / 2, 12))
        cell = Cell(((pa + arb(new)) / 2, arb(new) - pa), r_ball, rows, N, seed=len(cells))
        try:
            cell.contraction()
            cell.tangent(first)
            cell.compare()
            ok = True
        except ArithmeticError as error:
            ok, why = False, str(error)
        q = cell.info
        if ok:
            q.update(path=[par, new])
            cells.append(q)
            before, before_step = rows[-2], (new - par) / DEG
            now, par, pa, first = ends, new, arb(new), False
            n = max(8, int(1.06 * m) + 2)
            if log:
                log(q)
            part_T, part_R = q["T"] + q["rest"] / 2, q["R"] + q["rest"] / 2
            if new == a1 or part_R > 0.2:
                return cells, tries, new
            step *= min(1.5, max(0.5, (0.18 / part_T) ** 0.33), 2.0 if q["low"] > 0.3 else 0.9)
        else:
            tries += 1
            step *= 0.6
            if log:
                log("failed: " + why)
            if tries > 12 + len(cells) // 2 or step < 1e-5 or (not cells and tries > 3):
                raise ArithmeticError("no success at %r after %d cells: %s" % (par, len(cells), why))


def job(arg):
    t0 = time.time()
    try:
        cells, tries, reached = block(*arg)
    except (ArithmeticError, np.linalg.LinAlgError) as error:
        return dict(ok=False, block=arg, why=str(error)[:400], seconds=round(time.time() - t0, 1))
    top = lambda key: max(cell[key] for cell in cells)
    out = dict(ok=True, block=[*arg[:3], reached], cells=len(cells), tries=tries, **{key: top(key) for key in ("Z", "E", "M", "N", "n", "boxes")}, low=min(cell["low"] for cell in cells))
    return dict(out, seconds=round(time.time() - t0, 1), path=[cell["path"][0] for cell in cells] + [cells[-1]["path"][1]])


def covered(done, region):
    """True if the rectangles in done (rho_0, rho_1, a_0, a_1) cover the region; all comparisons are between double-precision numbers and exact"""
    r0, r1, a0, a1 = region
    ends = sorted({r for box in done for r in box[:2] if r0 <= r <= r1} | {r0, r1})
    for u, v in zip(ends, ends[1:]):  # every box covers [u, v] completely or has at most an end point in common with it
        reached = a0
        for box in sorted((box for box in done if box[0] <= u and box[1] >= v), key=lambda box: box[2]):
            if box[2] <= reached:
                reached = max(reached, box[3])
        if reached < a1:
            return False
    return True


def main(workers, out):
    t0, good, bad, jobs = time.time(), [], [], []
    for module in (cf, sf, sys.modules["__main__"]):
        print("sha256 %s  %s" % (hashlib.sha256(open(module.__file__, "rb").read()).hexdigest(), module.__file__.split("/")[-1]))
    for r0, r1, a1, w in REGIONS:
        k = round((r1 - r0) / w)
        ends = [r0 + (r1 - r0) * i / k for i in range(k)] + [r1]
        jobs += [(u, v, 0.0, a1) for u, v in zip(ends, ends[1:])]
    with ProcessPoolExecutor(workers) as pool, open(out, "w") as file:
        running = {pool.submit(job, arg): arg for arg in jobs}
        while running:
            for future in wait(running, return_when=FIRST_COMPLETED)[0]:
                (u, v, b0, b1), r = running.pop(future), future.result()
                file.write(json.dumps(r) + "\n")
                file.flush()
                if r["ok"]:
                    good.append(r)
                    b0 = r["block"][3]
                elif v - u < 1e-5:
                    bad.append(r)
                    continue
                if b0 < b1:  # the rest, with half the width in rho
                    for x, y in ((u, (u + v) / 2), ((u + v) / 2, v)):
                        running[pool.submit(job, (x, y, b0, b1))] = (x, y, b0, b1)
                print("%d blocks verified, %d running or waiting; %s %.0f s, %.0f s" % (len(good), len(running), r["block"] if r["ok"] else r, r["seconds"], time.time() - t0), flush=True)
    for r0, r1, a1, w in REGIONS:
        part = [r for r in good if r0 <= r["block"][0] and r["block"][1] <= r1]
        need(covered([r["block"] for r in part], (r0, r1, 0.0, a1)), "the blocks cover the region %r" % ((r0, r1, a1),))
        top = lambda key: max(r[key] for r in part)
        low = math.floor(min(r["low"] for r in part) * 1000) / 1000  # rounded down
        print("rho in [%g, %g], alpha from pi/2 to %g: %d blocks, %d cells, max Z %.3f, max E %.1e, max M %.0f, max N %d, %.0f s; (P' - 4)/rho >= %.3f" % (r0, r1, a1, len(part), sum(r["cells"] for r in part), top("Z"), top("E"), top("M"), top("N"), sum(r["seconds"] for r in part), low))
    need(not bad, "%d blocks failed, the first one: %s" % (len(bad), bad[:1]))
    print("VERIFIED: %d blocks, %d cells, %.0f s" % (len(good), sum(r["cells"] for r in good), time.time() - t0))


if __name__ == "__main__" and sys.argv[1] == "all":
    main(int(sys.argv[2]), sys.argv[3])
elif __name__ == "__main__":
    t0 = time.time()

    def log(q):
        if isinstance(q, dict):
            q = "%.5f step %.5f n %d N %d M %.0f Z %.3f Z0 %.3f far %.2f mid %.2f T %.3f R %.3f rest %.3f E %.1e nodes %.1e T6 %.1e R6 %.1e low %.3f boxes %d" % (q["path"][1], q["path"][1] - q["path"][0], *[q[k] for k in "n N M Z Z0 far mid T R rest E nodes T6 R6 low boxes".split()])
        print(q[:420], "%.1f s" % (time.time() - t0), flush=True)

    cells, tries, reached = block(*[float(v) for v in sys.argv[1:5]], log=log)
    print("OK up to alpha = %r: %d cells, %d tries, %.1f s" % (reached, len(cells), tries, time.time() - t0))

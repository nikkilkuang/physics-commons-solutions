"""Test (not a step of the proof): a second implementation of the numbers of Sections 3.4 and 3.5 of extension.md, in floating point, compared with certify_family.py.

python3 recompute_curve.py PROCESSES [quick]
The program contributes only its choices for a cell (the 16 elements at the nodes, N, J, tau_m, A_N, E).  Everything else is computed here from the formulas of the text: the product
(1 + y)(1 - c y) y(. - omega) by convolution in 80-bit arithmetic, D_x H by difference quotients of it, fourth derivatives by Cauchy's integral, the majorants q and t and their derivatives by
enumeration of the parities, suprema over the cell on a grid.  The fourth derivatives (rows T4 and R4) are calculated with 400 bits, because 80 bits are not enough for them.  So a number of the program must not be smaller than the number found here (for the margin (3.19): not larger), and both should be close."""
import itertools, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from flint import acb, acb_poly, arb, ctx

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import certify_family as cf

LD, CLD = np.longdouble, np.clongdouble
CELLS = []
old = cf.Cell.tangent


def tangent(self, first):
    old(self, first)
    self.first = first
    CELLS.append(self)


cf.Cell.tangent = tangent
T4 = np.array([LD(-1) / 2, -LD(1) / 6, LD(1) / 6, LD(1) / 2])


def lagrange(t):
    return np.array([np.prod([(t - T4[b]) / (T4[a] - T4[b]) for b in range(4) if b != a]) for a in range(4)])


def lagrange1(t):
    """the derivatives of the four Lagrange polynomials"""
    return np.array(
        [sum(np.prod([(t - T4[b]) / (T4[a] - T4[b]) for b in range(4) if b not in (a, q)]) / (T4[a] - T4[q]) for q in range(4) if q != a) for a in range(4)]
    )


def number(x):
    """the midpoint of a ball in 80-bit arithmetic"""
    first = float(x.mid())
    return LD(first) + LD(float((x - first).mid()))


def residual(tau, s, z, omega, c):
    """the coefficients of tau y' + y(. - omega)(1 + y)(1 - c y), divided by sqrt(s) (odd index) or s (even index)"""
    n = len(z) // 2
    k = np.arange(-n, n + 1)
    root = np.sqrt(CLD(s))
    amp = np.where(k % 2 != 0, root, CLD(s))
    y = amp * z
    one = (k == 0).astype(CLD)
    r = np.convolve(np.exp(-1j * k * CLD(omega)) * y, np.convolve(one + y, one - c * y))
    r[2 * n : 4 * n + 1] += 1j * k * tau * y
    q = np.arange(-3 * n, 3 * n + 1)
    return r / np.where(q % 2 != 0, root, CLD(s))


def fourth(C, T, R, along_T):
    """the fourth derivative of H with respect to T or R at a point of the cell: Cauchy's integral over the circle with the radius 1/2 (24 points) with 400 bits; H as in residual"""
    keep, ctx.prec = ctx.prec, 400
    try:
        n = C.n
        exact = lambda v, i: acb(complex(v)) if i > 1 else acb(float(v))
        branch = lambda v: v.sqrt() if v.real > 0 else acb(0, 1) * (-v).sqrt()  # away from the cut; H does not depend on the branch
        node = [acb(2 * i - 3) / 6 for i in range(4)]

        def lag(t):
            out = []
            for a in range(4):
                v = acb(1)
                for b in range(4):
                    if b != a:
                        v *= (t - node[b]) / (node[a] - node[b])
                out.append(v)
            return out

        X = [[[exact(v, i) for i, v in enumerate(x)] for x in row] for row in C.X]
        fixed = lag(acb(float(R if along_T else T)))
        line = [[sum((fixed[b] * (X[a][b][i] if along_T else X[b][a][i]) for b in range(4)), acb(0)) for i in range(2 * n + 3)] for a in range(4)]
        shift, total = acb_poly([0] * n + [1]), [acb(0)] * (6 * n + 1)
        for j in range(24):
            u = (acb(0, 2) * arb.pi() * j / 24).exp()
            point = acb(float(T if along_T else R)) + u / 2
            L = lag(point)
            tau, s, *z = [sum((L[a] * line[a][i] for a in range(4)), acb(0)) for i in range(2 * n + 3)]
            t, r = (point, acb(float(R))) if along_T else (acb(float(T)), point)
            sigma, c = acb(C.par[0].mid()) + t * acb(C.par[1].mid()), acb(C.c[0].mid()) + r * acb(C.c[1].mid())
            omega = sigma * tau if C.mode == "alpha" else sigma
            s = s if abs(complex(s)) > 1e-40 else acb(1e-40)  # H is a polynomial in s
            factor = [s, branch(s)]
            y = [factor[k % 2] * z[k + n] for k in range(-n, n + 1)]
            Y = acb_poly(y)
            h = acb_poly([(acb(0, -k) * omega).exp() * y[k + n] for k in range(-n, n + 1)]) * (shift + Y) * (shift - c * Y)
            h += shift * shift * acb_poly([acb(0, k) * tau * y[k + n] for k in range(-n, n + 1)])
            weight = 24 * 2**4 / (24 * u**4)
            for i in range(6 * n + 1):
                total[i] += h[i] * weight / factor[(i - 3 * n) % 2]
        assert max(float(v.real.rad()) + float(v.imag.rad()) for v in total) < 1e-30
        return np.array([complex(v) for v in total], dtype=CLD)
    finally:
        ctx.prec = keep


def majorant(s, *pairs):
    """q (two pairs) or t (three pairs): the sum over all parities of the product, times 1, s or s^2"""
    out = 0
    for par in itertools.product((1, 0), repeat=len(pairs)):
        evens = par.count(0)
        weight = (1 if evens == 0 else s) if len(pairs) == 2 else (s if evens <= 1 else s * s)
        out = out + weight * np.prod([p[a] for p, a in zip(pairs, par)])
    return out


def majorant1(s, *pairs):
    """the derivative of majorant with respect to s"""
    out = 0
    for par in itertools.product((1, 0), repeat=len(pairs)):
        evens = par.count(0)
        weight = (0 if evens == 0 else 1) if len(pairs) == 2 else (1 if evens <= 1 else 2 * s)
        out = out + weight * np.prod([p[a] for p, a in zip(pairs, par)])
    return out


def recompute(C):
    """the numbers of the text for the cell C"""
    n, N, J, tm, E = C.n, C.N, C.J, LD(C.tau_m), LD(float(C.E))
    p0, d, cm, e = (number(v) for v in (C.par[0], C.par[1], C.c[0], C.c[1]))
    alpha_mode = C.mode == "alpha"
    nodes = np.array([[[complex(v) if i > 1 else complex(float(v)) for i, v in enumerate(x)] for x in row] for row in C.X], dtype=CLD)
    A = C.A.astype(CLD)
    w = np.concatenate([[16, 8], [abs(k) for k in range(-N, N + 1) if abs(k) >= 2]])
    M = max(1 / tm, (w[:, None] * abs(A)).sum(0).max())
    k = np.arange(-n, n + 1)

    def centre(T, R):
        x = np.einsum("a,b,abi->i", lagrange(T), lagrange(R), nodes)
        return x[0], x[1], x[2:]

    def place(T, R):
        t, s, z = centre(T, R)
        sigma = p0 + T * d
        return t, s, z, sigma * t if alpha_mode else sigma, cm + R * e

    def image(h, minus=None):
        """norm of A h (minus the unit vector of the coordinate `minus`)"""
        L = len(h) // 2
        q = np.arange(-L, L + 1)
        low = np.array([h[i + L] if abs(i) <= L else 0 for i in range(-N, N + 1) if i != 0], dtype=CLD)
        x = A @ low
        y = np.where(abs(q) > N, h / tm, 0)  # |k| times 1/(i k tau_m), without the factor 1/i
        if minus is not None and minus < 2:
            x[minus] -= 1
        elif minus is not None and minus <= N:
            x[2 + [i for i in range(-N, N + 1) if abs(i) >= 2].index(minus)] -= 1
        elif minus is not None:
            y[minus + L] -= 1j * minus
        return (w * abs(x)).sum() + abs(y).sum()

    grid = [LD(v) / 6 for v in (-3, -2, -1, 0, 1, 2, 3)]
    pts = [(T, R) for T in grid for R in grid]
    xs = {P: centre(*P) for P in pts}
    sums = [[max((abs(k[k % 2 == q]) ** i * abs(x[2][k % 2 == q])).sum() for x in xs.values()) for q in (0, 1)] for i in range(3)]  # sums[i][parity]
    S = max(abs(x[1]) for x in xs.values())
    cu, du = max(abs(cm + R * e) for R in grid), max(1 - cm - R * e for R in grid)
    kappa = max(p0 + T * d for T in grid) if alpha_mode else LD(0)
    out = dict(M=M)

    # (i)
    out["nodes"] = max(image(residual(*place(T, R))) for T in T4 for R in T4 if abs(centre(T, R)[1]) > 1e-3)  # s = 0 at the Hopf point
    for name in ("T4", "R4"):
        out[name] = max(image(fourth(C, T, R, name == "T4")) for T in (-0.5, 0, 0.5) for R in (-0.5, 0, 0.5))
    T_4, R_4 = out["T4"], out["R4"]
    out["Y0"] = LD("2.69") * out["nodes"] + LD("0.000515") * (T_4 + LD("1.64") * R_4)

    # (ii) at the centre of the cell
    t, s, z, omega, c = place(LD(0), LD(0))
    L = J + 1
    zz = np.zeros(2 * L + 1, CLD)
    zz[L - n : L + n + 1] = z

    def column(i, x=(t, s, zz), par=p0):
        step = LD(1e-6) * (abs(x[i]) if i < 2 else 1)
        v = []
        for sign in (1, -1):
            y = [x[0], x[1], x[2].copy()]
            if i < 2:
                y[i] = y[i] + sign * step
            else:
                y[2][L + i] += sign * step
            v.append(residual(y[0], y[1], y[2], par * y[0] if alpha_mode else par, c))
        return (v[0] - v[1]) / (2 * step)

    if abs(s) > 1e-3:
        out["mid"] = max(image(column(i), minus=i) / (16, 8, *range(2, J + 1))[i] for i in range(J + 1))

    # (iii)
    def symbols(T, R, j):
        """the sums of |A_l| + |B_l| over |l| > J - N for the columns j, from (3.6)"""
        t, s, z, om, c = place(T, R)
        p = np.exp(-1j * k * om) * z
        part = lambda u, q: np.where(k % 2 == q, u, 0)
        pad = lambda u: np.concatenate([np.zeros(n), u, np.zeros(n)])
        a = (1 - c) * sum((1 if j % 2 and q else s) * pad(part(z, q)) for q in (0, 1))
        b = (1 - c) * sum((1 if j % 2 and q else s) * pad(part(p, q)) for q in (0, 1))
        for q1, q2 in itertools.product((0, 1), repeat=2):
            weight = s if (q1, q2, j % 2).count(0) <= 1 else s * s
            a = a - c * weight * np.convolve(part(z, q1), part(z, q2))
            b = b - 2 * c * weight * np.convolve(part(p, q1), part(z, q2))
        l = np.arange(-2 * n, 2 * n + 1)
        return (abs(a) + abs(b))[abs(l) > J - N].sum()

    O, V = sums[0][1], sums[0][0]
    Sigma = 2 * du * (O + S * V) + 3 * cu * S * (O * O + 2 * O * V + S * V * V)
    rest = max(symbols(T, R, j) for T in grid[::2] for R in grid[::2] for j in (1, 2))
    out["far"] = (max(abs(x[0] - tm) for x in xs.values()) + (1 + Sigma) / (J + 1)) / tm + M / (J + 1) * rest

    # (iv)
    def K(E):
        delta = kappa * E / 16
        pair = lambda i: {1: sums[i][1], 0: sums[i][0]}
        plus = lambda u, **q: {1: u[1] + q["odd"], 0: u[0] + q["even"]}
        z0, p0_, p1 = pair(0), pair(0), pair(1)
        z1 = plus(z0, odd=E / 3, even=E / 2)
        pp = plus(p0_, odd=E / 3 + delta * sums[1][1], even=E / 2 + delta * sums[1][0])
        p1p = plus(p1, odd=E + delta * sums[2][1], even=E + delta * sums[2][0])
        inc = lambda f, new, old: f(S + E / 8, *new) - f(S, *old)
        total2 = sums[2][0] + sums[2][1]
        k_tau = (E + kappa * (E + delta * total2 + du * inc(majorant, (p1p, z1), (p1, z0)) + cu * inc(majorant, (p1p, z1, z1), (p1, z0, z0)))) / 16
        k_s = (du * inc(majorant1, (pp, z1), (p0_, z0)) + cu * inc(majorant1, (pp, z1, z1), (p0_, z0, z0))) / 8
        k_j = []
        for unit, j in (({1: 1, 0: 0}, 3), ({1: 0, 0: 1}, 2)):
            k_j.append(
                E / 16
                + delta * (1 + du * majorant(S, unit, z0) + cu * majorant(S, unit, z0, z0))
                + du * (inc(majorant, (unit, z1), (unit, z0)) + inc(majorant, (pp, unit), (p0_, unit))) / j
                + cu * (inc(majorant, (unit, z1, z1), (unit, z0, z0)) + 2 * inc(majorant, (pp, unit, z1), (p0_, unit, z0))) / j
            )
        return max(k_tau, k_s, *k_j)

    # (vi)
    vs = {P: np.einsum("a,b,abi->i", lagrange1(P[0]), lagrange(P[1]), nodes) for P in pts}
    v_tau, v_s = max(abs(v[0]) for v in vs.values()), max(abs(v[1]) for v in vs.values())
    v_i = [{q: max((abs(k[k % 2 == q]) ** i * abs(v[2:][k % 2 == q])).sum() for v in vs.values()) for q in (0, 1)} for i in (0, 1)]
    tau_sup = max(abs(x[0]) for x in xs.values())

    def KT(E):
        delta = kappa * E / 16
        W = abs(d) * tau_sup + kappa * v_tau if alpha_mode else abs(d)
        dW = abs(d) * E / 16 if alpha_mode else 0
        z0 = p = {q: sums[0][q] for q in (0, 1)}
        z1 = {1: z0[1] + E / 3, 0: z0[0] + E / 2}
        pp = {1: p[1] + E / 3 + delta * sums[1][1], 0: p[0] + E / 2 + delta * sums[1][0]}
        g = {q: v_i[0][q] + W * sums[1][q] for q in (0, 1)}
        gp = {q: g[q] + delta * (v_i[1][q] + W * sums[2][q]) + (W + dW) * E + dW * sums[1][q] for q in (0, 1)}
        inc = lambda f, new, old: f(S + E / 8, *new) - f(S, *old)
        v0 = v_i[0]
        return (
            v_tau * E
            + E / 16 * (v_i[1][0] + v_i[1][1])
            + (gp[0] - g[0] + gp[1] - g[1])
            + du * (inc(majorant, (gp, z1), (g, z0)) + inc(majorant, (pp, v0), (p, v0)) + v_s * inc(majorant1, (pp, z1), (p, z0)))
            + cu * (inc(majorant, (gp, z1, z1), (g, z0, z0)) + 2 * inc(majorant, (pp, v0, z1), (p, v0, z0)) + v_s * inc(majorant1, (pp, z1, z1), (p, z0, z0)))
        )

    out["K, E of the program"] = K(E)
    out["K, E = 0.02"] = K(LD("0.02"))
    out["K_T, E of the program"] = KT(E)
    out["K_T, E = 0.02"] = KT(LD("0.02"))
    Z = LD(C.info["Z"])
    out["rho"] = (LD("0.0371") * T_4 + 33 * out["nodes"] + LD("0.0104") * R_4 + M * out["K_T, E of the program"]) / (1 - Z) / abs(d)
    return out


def end(C, a0):
    """the margin (3.19) in units of x, from the formulas of Section 3.5"""
    E, eta = LD(float(C.E)), LD("0.03")
    p0, d, cm, e = (number(v) for v in (C.par[0], C.par[1], C.c[0], C.c[1]))
    nodes = np.array([[complex(v) if i > 1 else complex(float(v)) for i, v in enumerate(x)] for x in C.X[3]], dtype=CLD)  # T = 1/2
    n = C.n
    k = np.arange(-n, n + 1)
    worst = np.inf
    for R in [LD(v) / 20 for v in range(-10, 11)]:
        x = np.einsum("b,bi->i", lagrange(R), nodes)
        tau, s, z, c = x[0].real, x[1].real, x[2:], cm + R * e
        theta = np.linspace(0, 2 * np.pi, 8001)
        o, v = ((z * (k % 2 == q)) @ np.exp(1j * k[:, None] * theta) for q in (1, 0))
        y = (np.sqrt(s) * o + s * v).real
        i = y.argmax()
        a = (p0 + d / 2) / tau if C.mode == "omega" else p0 + d / 2
        da = a * E / (16 * tau - E) if C.mode == "omega" else 0
        dy = np.sqrt(s + E / 8) * E / 3 + abs(o[i]) * E / (16 * np.sqrt(s - E / 8)) + (s + E / 8) * E / 2 + abs(v[i]) * E / 8
        ell = lambda u: np.log1p(c * u) / c if c > 0 else u
        p = 1 + c
        X = a - ell(1) + ell(np.exp(-p * a)) - eta
        f, f1 = (np.exp(p * X) - 1) / (1 + c * np.exp(p * X)), p * p * np.exp(p * X) / (1 + c * np.exp(p * X)) ** 2
        worst = min(worst, (y[i] - f - dy - LD("1.1") * f1 * da) / f1)
    return worst


def rounding():
    """(3.20) for products that vanish exactly, so that only the error bound remains: the smallest quotient (bound of the program) / (formula of the text)"""
    rng = np.random.default_rng(0)
    N, J = 20, 25
    random = lambda *size: rng.normal(size=size) + 1j * rng.normal(size=size)
    B, Q = random(2 * N, N), random(N, J + 1)
    A, m = np.hstack([B, -B]), np.vstack([Q, Q])  # A m = 0
    T = object.__new__(cf.Columns)
    T.M, T.R, T.high, T.weights, T.N = m, 0 * abs(m), np.zeros(J + 1), np.ones(J + 1), N
    formula = lambda m: 4 * (2 * N + 8) * 2.0**-53 * (abs(A) @ abs(m)).sum(0)
    first = (T.norms(A, abs(A), np.ones(2 * N), 1.0) / formula(m)).min()
    T.R = np.full(m.shape, 1e-3)
    second = (T.norms(A, abs(A), np.ones(2 * N), 1.0) / (abs(A) @ T.R).sum(0)).min()
    u = m[:, 0]
    balls = [cf.acb(v.real, v.imag) for v in np.concatenate([u[:N], [0], u[N:]])]  # the indices -N..-1, 0, 1..N
    third = float(cf.times_A(A, abs(A), np.ones(2 * N), N, 1.0, cf.Seq(N, balls))) / formula(m[:, :1])[0]
    return min(first, second, third)


def one(arg):
    mode, c0, c1, a0, kw = arg
    CELLS.clear()
    cells, last, _, _ = cf.strip(mode, c0, c1, a0, **kw)
    rows = []
    for C in [CELLS[i] for i in sorted({0, len(CELLS) // 2, len(CELLS) - 1})]:
        mine, info = recompute(C), C.info
        program = {q: info[q] for q in ("M", "nodes", "T4", "R4", "Y0", "mid", "far", "rho")}
        V = C.at(cf.unit, cf.unit, 1, 0, 1)
        for name, E in (("E of the program", C.E), ("E = 0.02", arb("0.02"))):
            inc = cf.Increments(C, C.box, E)
            program["K, " + name], program["K_T, " + name] = float(inc.derivative()), float(inc.tangent(V))
        rows.append((mode, c0, float(C.par[0]), {q: float(program[q] / mine[q]) if mine[q] else np.nan for q in mine}))
    # the combinations Z_0, E, Z and the conditions, from the numbers of the program itself
    bad = [
        i
        for i, C in enumerate(CELLS)
        if not (
            C.info["Z0"] >= max(C.info["far"], (C.columns[0] + C.columns[1] + C.columns[2]).max()) * (1 - 1e-12)
            and C.info["Z"] >= (C.info["Z0"] + C.info["M"] * float(cf.Increments(C, C.box, C.E).derivative())) * (1 - 1e-12)
            and C.info["E"] * (1 - C.info["Z"]) > C.info["Y0"]
        )
    ]
    margin = None if kw.get("stop") else (float(end(last, a0)), cf.junction(last, a0))
    return rows, bad, margin


if __name__ == "__main__":
    jobs = [
        ("omega", 0.0, 0.0011, 3.6, dict(stop=4)),
        ("omega", 0.1, 0.104, 3.6, dict(start=1.1, stop=3)),
        ("omega", 0.276, 0.2795, 3.6, dict(start=1.3475)),
        ("omega", 0.338, 0.3394, 3.8, dict(start=1.385)),
        ("alpha", 0.35, 0.3512, 3.8, dict(start=3.72)),
        ("alpha", 0.5, 0.503, 3.7, dict(stop=6)),
        ("alpha", 0.75, 0.753, 4.0, dict(start=3.9)),
        ("alpha", 0.9992, 1.0, 4.8, dict(start=4.6)),
        ("omega", 0.25, 0.250001, 3.6, dict(start=1.3)),  # very narrow strips: here the margin (3.19) has almost no slack
        ("alpha", 0.75, 0.750001, 4.0, dict(start=3.9)),
    ]
    if len(sys.argv) > 2:
        jobs = [jobs[i] for i in (0, 2, 6, 8, 9)]
    with ProcessPoolExecutor(int(sys.argv[1])) as pool:
        answers = list(pool.map(one, jobs))
    wrong = 0
    lo, hi = {}, {}
    for (mode, c0, *_), (rows, bad, margin) in zip(jobs, answers):
        for r in rows:
            print("%-6s c %.4f  path parameter %.4f  " % r[:3] + "  ".join("%s %.3f" % (q, v) for q, v in r[3].items()))
            for q, v in r[3].items():
                if v == v:
                    lo[q], hi[q] = min(lo.get(q, v), v), max(hi.get(q, v), v)
        if bad:
            wrong += 1
            print("   the conditions of (3.9) do not follow from the numbers of the program in the cells", bad)
        if margin:
            bad = margin[1] > margin[0] + 1e-9 or margin[1] < margin[0] - 2e-3
            wrong += bad
            print("   margin (3.19): here %.9f, program %.9f%s" % (*margin, "   <-- wrong" if bad else ""))
    print("(number of the program) / (number computed here), smallest and largest:")
    for q in lo:
        low = lo[q] < (1 - 1e-3 if q in ("nodes", "mid", "M", "rho", "Y0") else 1 - 1e-6)  # difference quotients and residuals near the rounding level
        wrong += low
        print("  %-24s %.5f  %.5f%s" % (q, lo[q], hi[q], "   <-- too small" if low else ""))
    q = rounding()
    wrong += q < 1
    print("  %-24s %.5f%s" % ("(3.20)", q, "   <-- too small" if q < 1 else ""))
    print("numbers on the wrong side:", wrong)
    sys.exit(bool(wrong))

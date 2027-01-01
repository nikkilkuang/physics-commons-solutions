"""Test (not a step of the proof): the bounds (ii), (3.15), (3.16), (3.17) and (3.20) of extension.md.

python3 sample_increments.py [quick]
(3.16) and (3.17) bound the change of D_x H and of the derivative along the path in a ball of radius E.  In the proof E is so small that these terms hardly matter; here they are tested with the
much larger radii E = 0.02 and 0.3, at random points and at extreme points of the ball, with the own evaluation of H of sample_cells.py.  (3.20), the rounding error of the matrix product, is
compared with the product in ball arithmetic."""
import os, sys
import numpy as np
from flint import acb, acb_mat, arb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sample_cells import CELLS, H, cf, lagrange

JOBS = [
    ("omega", 0.1, 0.104, 3.6, dict(start=1.1, stop=2)),
    ("omega", 0.3, 0.3015, 3.8, dict(start=1.3, stop=2)),
    ("alpha", 0.5, 0.503, 3.7, dict(stop=4)),
    ("alpha", 0.75, 0.753, 4.0, dict(start=3.6, stop=1)),
    ("alpha", 0.9992, 1.0, 4.8, dict(start=4.5, stop=1)),
]
if len(sys.argv) > 1:
    JOBS = [JOBS[0], JOBS[3]]
rng = np.random.default_rng(5)
top = {"(ii), d/dT": [], "(ii), d/dR": [], "(3.15)": [], "(3.16), E = .02": [], "(3.16), E = .3": [], "(3.17), E = .02": [], "(3.17), E = .3": [], "(3.20)": []}
for mode, c0, c1, a0, kw in JOBS:
    CELLS.clear()
    cf.strip(mode, c0, c1, a0, **kw)
    C = CELLS[-1]
    n, N, tm = C.n, C.N, C.tau_m
    p0, d, cm, e = float(C.par[0]), float(C.par[1]), float(C.c[0]), float(C.c[1])
    nodes = np.array([[[complex(v) if i > 1 else complex(float(v)) for i, v in enumerate(x)] for x in row] for row in C.X])
    J = C.J + 40
    K = J + 2 * n + 2
    norm1 = lambda h: abs(h).sum() - abs(h[K])

    def pad(z):
        w = np.zeros(2 * J + 1, complex)
        w[J - n : J + n + 1] = z
        return w

    def centre(T, R, dT=False):
        lt = (lagrange(T + 1e-6) - lagrange(T - 1e-6)) / 2e-6 if dT else lagrange(T)
        x = np.einsum("a,b,abi->i", lt, lagrange(R), nodes)
        return [x[0].real, x[1].real, pad(x[2:])]

    def columns(x, sigma, c, js):
        """the columns of D_x H by central differences"""
        fun = lambda t, s, z: H(t, s, z, sigma if mode == "omega" else sigma * t, c, K)
        out = []
        for i, j in [(0, 0), (1, 0)] + [(2, j) for j in js]:
            p, m = [x[0], x[1], x[2].copy()], [x[0], x[1], x[2].copy()]
            h = 1e-5 * (x[i] if i < 2 else 1)
            if i < 2:
                p[i] += h
                m[i] -= h
            else:
                p[2][J + j] += h
                m[2][J + j] -= h
            out.append((fun(*p) - fun(*m)) / (2 * h) / ((16, 8)[i] if i < 2 else abs(j)))
        return out

    def along(x, v, sigma, c):
        h = 1e-5
        fun = lambda t, s, z, q: H(t, s, z, q if mode == "omega" else q * t, c, K)
        return (fun(x[0] + h * v[0], x[1] + h * v[1], x[2] + h * v[2], sigma + h * d) - fun(x[0] - h * v[0], x[1] - h * v[1], x[2] - h * v[2], sigma - h * d)) / (2 * h)

    V = C.at(cf.unit, cf.unit, 1, 0, 1)
    for E in (0.02, 0.3):
        inc = cf.Increments(C, C.box, arb(E))
        K16, K17 = float(inc.derivative()), float(inc.tangent(V))
        q16 = q17 = 0
        for trial in range(24):
            T, R = rng.choice((-0.5, 0.5, 0.1), 2)
            sigma, c = p0 + T * d, cm + R * e
            x, v = centre(T, R), centre(T, R, True)
            u = np.eye(6)[trial % 6] if trial < 18 else rng.dirichlet(np.ones(6))
            sign = rng.choice((-1, 1), 2)
            y = [x[0] + sign[0] * E * u[0] / 16, x[1] + sign[1] * E * u[1] / 8, x[2].copy()]
            if y[1] < 1e-3 or y[0] < 1e-3:
                continue
            for i, j in zip((2, 3, 4, 5), (2, 3, 4, 5)):
                w = E * u[i] / (2 * j) * np.exp(2j * np.pi * rng.uniform())
                y[2][J + j] += w
                y[2][J - j] += np.conj(w)
            js = (2, 3, 4, 5, -2, -3, 8, 9)
            q16 = max(q16, max(norm1(a - b) for a, b in zip(columns(y, sigma, c, js), columns(x, sigma, c, js))) / K16)
            q17 = max(q17, norm1(along(y, v, sigma, c) - along(x, v, sigma, c)) / K17)
        top["(3.16), E = %s" % ("%g" % E)[1:]].append(q16)
        top["(3.17), E = %s" % ("%g" % E)[1:]].append(q17)
    rows = np.arange(-K, K + 1)
    low = (abs(rows) <= N) & (rows != 0)
    # (ii): the derivatives of the columns of A D with respect to T and R
    js = (2, 3, 4, 5, 6, 7, N, N + 1, C.J)
    places = [0, 1] + list(js)
    for name, which, step in (("(ii), d/dT", 1, (1e-4, 0)), ("(ii), d/dR", 2, (0, 1e-4))):
        q = 0
        for T, R in [(a, b) for a in (-0.5, 0.5) for b in (-0.5, 0.5)] + [(0.0, 0.0)]:
            pair = [columns(centre(T + i * step[0], R + i * step[1]), p0 + (T + i * step[0]) * d, cm + (R + i * step[1]) * e, js) for i in (1, -1)]
            for place, a, b in zip(places, *pair):
                g = (a - b) / 2e-4
                value = (C.w * abs(C.A @ g[low])).sum() + abs(g[abs(rows) > N]).sum() / tm
                q = max(q, value / 2 / C.columns[which][place])
        top[name].append(q)
    # (3.15): columns beyond J
    q = 0
    for T, R in ((-0.5, -0.5), (0.5, 0.5), (0.5, -0.5)):
        sigma, c = p0 + T * d, cm + R * e
        for j in (C.J + 1, C.J + 2, C.J + 9, C.J + 40):
            g = columns(centre(T, R), sigma, c, (j,))[2] * j
            a = C.A @ g[low]
            b = np.where(abs(rows) > N, g / np.where(rows == 0, 1, 1j * rows * tm), 0)
            b[K + j] -= 1
            q = max(q, ((C.w * abs(a)).sum() + (abs(rows) * abs(b)).sum()) / j / C.info["far"])
    top["(3.15)"].append(q)
    # (3.20): A_N m in double precision and in ball arithmetic
    A, M = C.A, C.mid.M
    X = cf.matmul(A, M)
    exact = acb_mat(A.shape[0], A.shape[1], [acb(v.real, v.imag) for v in A.ravel()]) * acb_mat(M.shape[0], M.shape[1], [acb(v.real, v.imag) for v in M.ravel()])
    error = np.array([[float(abs(exact[i, j] - acb(X[i, j].real, X[i, j].imag)).upper()) for j in range(M.shape[1])] for i in range(A.shape[0])])
    bound = 2.0**-53 * (2 * A.shape[0] + 16) * 2 * (abs(A) @ abs(M)) + 2.0**-50 * abs(X)
    top["(3.20)"].append((error / np.maximum(bound, 1e-300)).max())
for name, v in top.items():
    print("%-16s (sampled value) / (bound), must be <= 1:  %s" % (name, "  ".join("%.3f" % x for x in v)))
sys.exit(any(x > 1 for v in top.values() for x in v))

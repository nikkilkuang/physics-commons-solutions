"""Test (not a step of the proof): the bounds of Section 3.4 of extension.md at random points, with an own evaluation of H.

python3 sample_cells.py PROCESSES [quick]
For cells in all parts of the table (3.1) the numbers Y_0, Z, E, rho found by certify_family.py are compared with values at random (T, R) and random x in the ball:
  |A H(xbar)| <= Y_0,   |I - A D_x H(x)| <= Z,   |A (dH/dT + D_x H v)| <= (1 - Z) rho,
and the zero itself (limit of x -> x - A H(x)) must lie in the ball, have a derivative within rho of v, and agree with a time integration of x'(t) = -alpha f_c(x(t-1)).
H is NOT taken from (3.3): the function tau y' + y(. - omega)(1 + y)(1 - c y) is evaluated on a grid, transformed by FFT and divided by sqrt(s) or s."""
import os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import certify_family as cf
from compare_tail import orbit

CELLS = []
old = cf.Cell.tangent


def tangent(self, first):
    old(self, first)
    CELLS.append(self)


cf.Cell.tangent = tangent
T4 = np.array([-0.5, -1 / 6, 1 / 6, 0.5])


def lagrange(t):
    return np.array([np.prod([(t - T4[b]) / (T4[a] - T4[b]) for b in range(4) if b != a]) for a in range(4)])


def H(tau, s, z, omega, c, K):
    """the coefficients |k| <= K of tau y' + y(. - omega)(1 + y)(1 - c y), divided by sqrt(s) or s"""
    n = len(z) // 2
    m = 2 * (K + 3 * n) + 8
    k = np.arange(-n, n + 1)
    amp = np.where(k % 2 != 0, np.sqrt(s), s)

    def values(u):
        v = np.zeros(m, complex)
        v[k % m] = amp * u
        return np.fft.ifft(v) * m

    y = values(z)
    r = np.fft.fft(tau * values(1j * k * z) + values(np.exp(-1j * k * omega) * z) * (1 + y) * (1 - c * y)) / m
    q = np.arange(-K, K + 1)
    return r[q % m] / np.where(q % 2 != 0, np.sqrt(s), s)


def one(arg):
    mode, c0, c1, a0, kw, seed = arg
    CELLS.clear()
    cf.strip(mode, c0, c1, a0, **kw)
    rng = np.random.default_rng(seed)
    out = []
    for C in [CELLS[i] for i in sorted({0, len(CELLS) // 2, len(CELLS) - 1})]:
        N, tm, E, Z = C.N, C.tau_m, float(C.E), float(C.Z)
        p0, d, cm, e = float(C.par[0]), float(C.par[1]), float(C.c[0]), float(C.c[1])
        rho, Y0 = C.info["rho"] * abs(d), C.info["Y0"]
        nodes = np.array([[[complex(v) if i > 1 else complex(float(v)) for i, v in enumerate(x)] for x in row] for row in C.X])
        J = N + 2 * C.n
        K = J + 2 * C.n + 2
        rows = np.arange(-K, K + 1)
        low = (abs(rows) <= N) & (rows != 0)

        def apply(h):
            """A h as (tau, s, z_{-K..K})"""
            x = C.A @ h[low]
            z = np.zeros(2 * K + 1, complex)
            hi = abs(rows) > N
            z[hi] = h[hi] / (1j * rows[hi] * tm)
            z[(abs(rows) <= N) & (abs(rows) >= 2)] = x[2:]
            return x[0], x[1], z

        size = lambda t, s, z: 16 * abs(t) + 8 * abs(s) + (abs(np.arange(-(len(z) // 2), len(z) // 2 + 1)) * abs(z)).sum()

        def fun(tau, s, z, sigma, c):
            return H(tau, s, z, sigma if mode == "omega" else sigma * tau, c, K)

        def pad(z):
            w = np.zeros(2 * J + 1, complex)
            w[J - len(z) // 2 : J + len(z) // 2 + 1] = z
            return w

        def zero(T, R):
            """limit of x -> x - A H(x), starting at the centre"""
            t, s, z = centre(T, R)
            for i in range(400):
                dt, ds, dz = apply(fun(t, s, z, p0 + T * d, cm + R * e))
                t, s, z = (t - dt).real, (s - ds).real, z - dz[K - J : K + J + 1]
                if size(dt, ds, dz) < 1e-14:
                    return t, s, z
            return t, s, z

        def centre(T, R, dT=False):
            lt = (lagrange(T + 1e-6) - lagrange(T - 1e-6)) / 2e-6 if dT else lagrange(T)
            x = np.einsum("a,b,abi->i", lt, lagrange(R), nodes)
            return x[0].real, x[1].real, pad(x[2:])

        for trial in range(3):
            T, R = rng.uniform(-0.5, 0.5, 2) if trial else (0.5, -0.5)
            sigma, c = p0 + T * d, cm + R * e
            t, s, z = centre(T, R)
            if s < 1e-3:
                continue  # the division by s loses accuracy
            first = size(*apply(fun(t, s, z, sigma, c))) / Y0
            # a random x in the ball, x - xbar on few coordinates
            u = rng.dirichlet(np.ones(4)) * E
            x = [t + rng.choice((-1, 1)) * u[0] / 16, s + rng.choice((-1, 1)) * u[1] / 8, z.copy()]
            for q in (2, 3):
                j = int(rng.integers(2, 8))
                v = u[q] / (2 * j) * np.exp(2j * np.pi * rng.uniform())
                x[2][J + j] += v
                x[2][J - j] += np.conj(v)
            worst, h = 0, 1e-6
            for i, j in [(0, 0), (1, 0)] + [(2, j) for j in range(-J, J + 1) if abs(j) >= 2]:
                plus, minus = [x[0], x[1], x[2].copy()], [x[0], x[1], x[2].copy()]
                if i < 2:
                    plus[i] += h * s
                    minus[i] -= h * s
                    step, weight = h * s, (16, 8)[i]
                else:
                    plus[2][J + j] += h
                    minus[2][J + j] -= h
                    step, weight = h, abs(j)
                a, b, g = apply((fun(*plus, sigma, c) - fun(*minus, sigma, c)) / (2 * step))
                a, b, g = -a, -b, -g
                if i == 0:
                    a += 1
                elif i == 1:
                    b += 1
                else:
                    g[K + j] += 1
                worst = max(worst, size(a, b, g) / weight)
            vt, vs, vz = centre(T, R, True)
            h = 1e-5
            dH = (fun(x[0] + h * vt, x[1] + h * vs, x[2] + h * vz, sigma + h * d, c) - fun(x[0] - h * vt, x[1] - h * vs, x[2] - h * vz, sigma - h * d, c)) / (2 * h)
            third = size(*apply(dH)) / ((1 - Z) * rho)
            X = zero(T, R)
            fourth = size(X[0] - t, X[1] - s, X[2] - z) / E
            h = 1e-3
            Xp, Xm = zero(T + h, R), zero(T - h, R)
            fifth = size((Xp[0] - Xm[0]) / (2 * h) - vt, (Xp[1] - Xm[1]) / (2 * h) - vs, (Xp[2] - Xm[2]) / (2 * h) - vz) / rho
            omega = sigma if mode == "omega" else sigma * X[0]
            alpha = omega / X[0]
            sixth = np.nan
            if alpha > 2.2:  # time integration converges quickly enough
                f, P = orbit(alpha, c, n=1500, rounds=40)
                theta = 2 * np.pi * np.arange(1024) / 1024
                pc = 1 + c
                ys = (np.exp(pc * f(theta * P / (2 * np.pi))) - 1) / (1 + c * np.exp(pc * f(theta * P / (2 * np.pi))))
                coef = np.fft.fft(ys) / 1024
                turn = coef[1] / abs(coef[1])
                zk = np.array([coef[k] / turn**k / (abs(coef[1]) if k % 2 else abs(coef[1]) ** 2) for k in range(2, 9)])
                sixth = max(abs(2 * np.pi * alpha / P - omega), abs(abs(coef[1]) ** 2 - X[1]), abs(zk - X[2][J + 2 : J + 9]).max())
            out.append((mode, c, alpha, first, worst / Z, third, fourth, fifth, sixth))
    return out


if __name__ == "__main__":
    jobs = [
        ("omega", 0.0, 0.0011, 3.6, dict(stop=6), 1),
        ("omega", 0.01, 0.0115, 3.6, dict(start=0.75, stop=3), 2),
        ("omega", 0.1, 0.104, 3.6, dict(start=1.1, stop=4), 3),
        ("omega", 0.2, 0.204, 3.6, dict(start=1.2, stop=4), 4),
        ("omega", 0.3, 0.3015, 3.8, dict(start=1.3, stop=4), 5),
        ("alpha", 0.35, 0.3512, 3.8, dict(start=3.3, stop=4), 6),
        ("alpha", 0.5, 0.503, 3.7, dict(stop=12), 7),
        ("alpha", 0.6, 0.604, 3.7, dict(start=3.2, stop=4), 8),
        ("alpha", 0.75, 0.753, 4.0, dict(start=3.6, stop=3), 9),
        ("alpha", 0.85, 0.8514, 4.4, dict(start=4.1, stop=3), 10),
        ("alpha", 0.95, 0.9508, 4.8, dict(start=4.5, stop=3), 11),
        ("alpha", 0.9992, 1.0, 4.8, dict(start=4.5, stop=3), 12),
    ]
    if len(sys.argv) > 2:
        jobs = [jobs[i] for i in (0, 2, 7, 11)]
    with ProcessPoolExecutor(int(sys.argv[1])) as pool:
        rows = [r for rs in pool.map(one, jobs) for r in rs]
    print("quotients (value at random points) / (bound of the program), must be <= 1; last column: largest difference to the time integration")
    print("mode       c      alpha   |AH|/Y_0  |I-AD|/Z  (3.10)   |x-xbar|/E  |v-vbar|/rho   difference")
    for r in rows:
        print("%-6s %.5f %8.4f %9.3f %9.3f %9.3f %9.3f %10.3f %14.1e" % r)
    a = np.array([r[3:8] for r in rows])
    print("%d points, largest quotients %s, largest difference %.1e" % (len(rows), np.round(a.max(0), 3), np.nanmax([r[8] for r in rows])))
    sys.exit(bool((a > 1).any()))

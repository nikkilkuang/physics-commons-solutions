"""Test of the cells of Section S5 of slope_bound.md with an independent calculation of the orbit and of P' (not a step of the proof).

python3 sample_near.py PROCESSES BLOCKS.jsonl [NUMBER OF CELLS]        BLOCKS.jsonl: the output of certify_near_one.py
python3 sample_near.py PROCESSES none [NUMBER OF CELLS]                 part (2) for the first cells of the list FIXED

The orbit: x'(t) = -alpha f_c(x(t-1)), x(0) = 0 < x'(0), period L; unknown: the values of x(L theta) at M equidistant points and L; Newton's method, trigonometric interpolation; the derivative
with respect to alpha from the linearised equations.  Nothing of the programs of the proof is used for this.
(0) The blocks are rectangles in [0, 0.05] x [pi/2, 7] without common interior points, and their areas have the right sum.
(1) For three random points (rho, alpha) of every verified block: the value of (P' - 4)/rho is not smaller than the lower bound that the program found for the block.
(2) For NUMBER random cells: the cell is built again and verified, and at random points the enclosure of (P' - 4)/rho (S17) contains the value of the orbit, and tau, s, z_k and their
derivatives with respect to alpha are in the balls of the radii E and varrho around the centre."""

import json, os, sys, time
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


class Orbit:
    def __init__(self, c, alpha, guess=None, M=512):
        self.c, self.M = c, M
        k = self.k = np.fft.fftfreq(M, 1 / M)
        self.F = np.fft.fft(np.eye(M), axis=0)
        kd = np.where(np.arange(M) == M // 2, 0, k)
        self.D = np.fft.ifft(2j * np.pi * kd[:, None] * self.F, axis=0).real
        if guess is None:  # continuation from alpha = 7 (piecewise linear start) down to alpha
            a = 7.0
            th = np.arange(M) / M
            s = th * 4 * a
            x = np.interp(s, [0, a, 2 * a, 3 * a, 4 * a], [0, a - 0.7, 0, -a + 0.7, 0])
            x = np.fft.ifft(np.fft.fft(x) * np.exp(-((k / 14) ** 2))).real
            y = self.newton(x - x[0], 4.0, a, c)
            while a > alpha:
                new = max(alpha, a - 0.25 if a > 2.2 else a - 0.05)
                d = self.slope(*y, a)
                y = self.newton(y[0] + (new - a) * d[0], y[1] + (new - a) * d[1], new, c)
                a = new
            assert a == alpha or alpha == 7.0
        else:
            y = self.newton(*guess, alpha, c)
        self.x, self.L = y
        self.dx, self.dL = self.slope(self.x, self.L, alpha)
        self.alpha = alpha
        self.P, self.dP = alpha * self.L, self.L + alpha * self.dL

    def f(self, x):
        u = np.exp((1 + self.c) * x)
        return (u - 1) / (1 + self.c * u), (1 + self.c) ** 2 * u / (1 + self.c * u) ** 2

    def system(self, x, L, alpha):
        M = self.M
        S = np.fft.ifft(np.exp(-2j * np.pi * self.k / L)[:, None] * self.F, axis=0).real
        f, g = self.f(x)
        fs = S @ f
        res = self.D @ x + L * alpha * fs
        J = np.zeros((M + 1, M + 1))
        J[:M, :M] = self.D + L * alpha * S * g[None, :]
        J[:M, M] = alpha * fs + L * alpha * (self.D @ fs) / L**2
        J[M, 0] = 1
        return res, J, L * fs

    def newton(self, x, L, alpha, c):
        for _ in range(50):
            res, J, _ = self.system(x, L, alpha)
            d = np.linalg.solve(J, -np.append(res, x[0]))
            t = min(1, 1 / np.abs(d).max())
            x, L = x + t * d[:-1], L + t * d[-1]
            if np.abs(d).max() < 1e-11:
                assert np.abs(x).max() > 1e-3, "trivial solution"
                return x, L
        raise RuntimeError("no convergence")

    def slope(self, x, L, alpha):
        _, J, ra = self.system(x, L, alpha)
        d = np.linalg.solve(J, -np.append(ra, 0.0))
        return d[:-1], d[-1]

    def fourier(self, n):
        """tau, s and z_k (1 <= k <= n) of the symmetric form (S14), and their derivatives with respect to alpha"""
        c, M = self.c, self.M
        y, g = self.f(self.x)
        Y, dY = np.sqrt(c) * y, np.sqrt(c) * g * self.dx
        a, da = np.fft.fft(Y)[: n + 1] / M, np.fft.fft(dY)[: n + 1] / M
        k = np.arange(n + 1)
        # shift of theta such that the first coefficient is positive
        phi, dphi = np.angle(a[1]), (da[1] / a[1]).imag
        e = np.exp(-1j * k * phi)
        a, da = a * e, (da - 1j * k * dphi * a) * e
        s, ds = a[1].real ** 2, 2 * a[1].real * da[1].real
        q = np.where(k % 2 == 1, np.sqrt(s), 4 * (1 - c) / np.sqrt(c) * s)
        dq = np.where(k % 2 == 1, ds / (2 * np.sqrt(s)), 4 * (1 - c) / np.sqrt(c) * ds)
        z, dz = a / q, da / q - a * dq / q**2
        P = self.P
        return 2 * np.pi / P, -2 * np.pi * self.dP / P**2, s, ds, z, dz


def c_of(rho):
    return 1 + rho / 2 - np.sqrt(rho + rho * rho / 4)  # (1-c)^2 = rho c


def blocks(arg):
    r, seed = arg
    rng = np.random.default_rng(seed)
    r0, r1, a0, a1 = r["block"]
    a0 = max(a0, np.pi / 2 + 0.02)
    worst = np.inf
    for _ in range(3):
        rho, alpha = max(r0 + (r1 - r0) * rng.random(), 1e-4), a0 + (a1 - a0) * rng.random()
        o = Orbit(c_of(rho), alpha)
        worst = min(worst, (o.dP - 4) / rho - r["low"])
    return worst


def cell(arg):
    """builds one cell again with the function block of the program and compares"""
    job, seed = arg
    from flint import acb, arb
    import certify_near_one as cn

    made, old = [], cn.Cell.compare

    def compare(self, *args):
        old(self, *args)
        made.append(self)

    cn.Cell.compare = compare
    try:
        cn.block(*job)
    except ArithmeticError as error:
        return job, "the program stops: " + str(error)[:100]
    finally:
        cn.Cell.compare = old
    C = made[0]
    rng = np.random.default_rng(seed)
    number = lambda v: complex(float(v.real.mid()), float(v.imag.mid())) if isinstance(v, acb) else float(v.mid())
    am, d, rm, e = (number(v) for v in (C.par[0], C.par[1], C.c[0], C.c[1]))
    out, k = [], np.arange(2, C.n + 1)
    for _ in range(4):
        T, R = rng.uniform(-0.5, 0.5, 2)
        alpha, rho = am + T * d, rm + R * e
        if alpha < np.pi / 2 + 0.01 or rho < 1e-5:
            continue  # here the orbit is too small, or c is too close to 1, for this comparison
        o = Orbit(c_of(rho), alpha)
        box, x = C.excess(arb(T), arb(R)), C.at(arb(T), arb(R), 1, 0, 1)
        tau, dtau, s, ds, z, dz = o.fourier(C.n)
        error = [16 * abs(f * u - number(x.tau.c[i])) + 8 * abs(f * v - number(x.s.c[i])) + 2 * (k * abs(f * w[2:] - np.array([number(x.z.c[i][int(j)]) for j in k]))).sum() for i, f, u, v, w in ((0, 1, tau, s, z), (1, d, dtau, ds, dz))]
        out.append((alpha, rho, (o.dP - 4) / rho, float(box.lower()), float(box.upper()), error[0], float(C.E), error[1], float(C.rho)))
    return job, out


FIXED = [(0.045, 0.05, 1.9, 1.96), (0.045, 0.05, 0.0, 1.62), (0.0, 0.005, 0.0, 1.6), (0.02, 0.025, 2.6, 2.66), (0.0, 0.0025, 3.4, 3.44), (0.045, 0.0475, 4.2, 4.23)]


def areas(R):
    """(0)"""
    B = [[Fraction(v) for v in r["block"]] for r in R]
    start = Fraction(float(np.pi / 2))  # a block that begins at 0 begins at pi/2
    B = [(r0, r1, a0 if a0 else start, a1) for r0, r1, a0, a1 in B]
    inside = all(0 <= r0 < r1 <= Fraction(0.05) and start <= a0 < a1 <= 7 for r0, r1, a0, a1 in B)
    common = sum(u[0] < v[1] and v[0] < u[1] and u[2] < v[3] and v[2] < u[3] for i, u in enumerate(B) for v in B[:i])
    return inside, common, float(sum((r1 - r0) * (a1 - a0) for r0, r1, a0, a1 in B) / (Fraction(0.05) * (7 - start)))


if __name__ == "__main__":
    workers, path, number = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 24
    t0, rng = time.time(), np.random.default_rng(7)
    with ProcessPoolExecutor(workers) as pool:
        if path == "none":
            jobs = [(job, 1000 + i) for i, job in enumerate(FIXED[:number])]
        else:
            R = [r for r in map(json.loads, open(path)) if r["ok"]]
            print("(0) %d blocks, all in the region: %s, pairs with common interior points: %d, part of the area that is covered: %.12f" % (len(R), *areas(R)))
            w = list(pool.map(blocks, [(r, 100 + i) for i, r in enumerate(R)]))
            print("(1) %d blocks, %d points: smallest value of (P' - 4)/rho - (lower bound of the block): %.4f  %s  (%.0f s)" % (len(R), 3 * len(R), min(w), "ok" if min(w) >= 0 else "WRONG", time.time() - t0), flush=True)
            jobs = []
            for j, i in enumerate(rng.integers(len(R), size=number)):
                q = int(rng.integers(R[i]["cells"]))
                r0, r1, a0, _ = R[i]["block"]
                jobs.append(((r0, r1, a0 if q == 0 else R[i]["path"][q], R[i]["path"][q + 1]), 1000 + j))
        bad = points = 0
        margin = [0, 0, 0]
        for job, rows in pool.map(cell, jobs):
            if isinstance(rows, str):
                bad += 1
                print(job, rows, "WRONG")
                continue
            for alpha, rho, value, low, high, err, E, derr, vr in rows:
                noise = 2e-10 * np.exp(1.4 * (alpha - 2)) + 1e-10  # accuracy of the comparison
                if alpha < 1.7:
                    noise = 1e-7
                good = low - 1e-5 <= value <= high + 1e-5 and err <= E + noise and derr <= vr + 100 * noise
                bad += not good
                points += 1
                margin = [max(margin[0], abs(2 * value - low - high) / (high - low)), max(margin[1], err / E), max(margin[2], derr / vr)]
                print("alpha %.5f rho %.6f  (P'-4)/rho %.6f in [%.6f, %.6f]  |x - centre| %.1e, E = %.1e  derivative %.1e, varrho = %.1e  %s" % (alpha, rho, value, low, high, err, E, derr, vr, "" if good else "WRONG"), flush=True)
    print("(2) %d cells, %d points, %d WRONG; largest |value - centre|/radius for (S17): %.3f, error/E: %.3f, error of the derivative/varrho: %.3f; %.0f s" % (len(jobs), points, bad, *margin, time.time() - t0))

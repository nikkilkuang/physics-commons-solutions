"""Computer-assisted proof of Proposition S.1, parts (c) and (d), of slope_bound.md: P'(alpha) > 4 (mode alpha) or L'(alpha) > 0 (mode omega) for moderate alpha.

python3 certify_slope.py all PROCESSES OUT.jsonl           all blocks; the last line of the output is the result
python3 certify_slope.py MODE C0 C1 A0 A1                  one block [C0, C1] x [A0, A1] of (c, alpha), with a line for every cell; A0 = 0 stands for alpha = pi/2

The program uses the unchanged program certify_family.py of extension.md.  Its class Cell proves for one cell of (path parameter, c) the contraction (3.9), the signs of tau and s, the
Hopf point and the sign of the derivative along the path, and supplies the numbers E and rho, which bound the distance of the periodic solution and of its derivative from the centre.
New are omega < pi, the comparison (S2) in the mode alpha (P = 2 pi/tau, so P' - 4 = -2 pi tau'/tau^2 - 4), the comparison (S3) in the mode omega, and the choice of the cells.
(Equation numbers S1, S2, S3: slope_bound.md; 3.x: extension.md.)"""

import json, sys, time
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
import numpy as np
from flint import arb
import certify_family as cf
import family_fourier as ff
from certify_family import need, up, half, unit

# (S1): path parameter, c from, c to, alpha from (0: the Hopf point), alpha to, width of the first blocks
REGIONS = [
    ("omega", 0.06, 0.1, 3.6, 3.75, 0.002),
    ("omega", 0.1, 0.2, 3.6, 3.75, 0.0025),
    ("omega", 0.2, 0.28, 3.6, 3.85, 0.0025),
    ("omega", 0.28, 0.32, 3.8, 4.0, 0.002),
    ("alpha", 0.32, 0.34, 3.8, 4.3, 0.001),
    ("alpha", 0.34, 0.36, 0, 4.3, 0.005),
    ("alpha", 0.36, 0.5, 0, 4.7, 0.005),
    ("alpha", 0.5, 0.6, 0, 4.85, 0.005),
    ("alpha", 0.6, 0.7, 0, 5.1, 0.005),
    ("alpha", 0.7, 0.75, 0, 5.35, 0.005),
    ("alpha", 0.75, 0.8, 0, 5.7, 0.005),
]
PIECES = (12, 3)  # a cell is divided into 12 x 3 boxes for (S2)
SPLIT = 0.6  # proposal: a block is divided at the value of alpha where the contribution of the width in c to Z_0 exceeds this number, or to the errors becomes large


def pieces(k):
    return [-half + arb(2 * i + 1) / (2 * k) + arb(0, 1) / (2 * k) for i in range(k)]


class SlopeCell(cf.Cell):
    def tau_ball(self, T, R):
        """the values of tau at all points of the box T x R, with the error E/16"""
        co, tp, rp = self.coef[0], [arb(1), T, T * T, T * T * T], [arb(1), R, R * R, R * R * R]
        return sum(co[q][p] * tp[p] * rp[q] for p in range(4) for q in range(4)) + arb(0, 1) * self.E / cf.W_TAU

    def tangent(self, first):
        super().tangent(first)  # s > 0 (or the Hopf point and s increasing); mode omega: alpha increases when omega decreases
        E, P, d = self.E, self.box, self.par[1]
        tau = P.tau.c[0] + arb(0, 1) * E / cf.W_TAU
        need((P.omega.c[0] if self.mode == "omega" else P.kappa.c[0] * tau) < arb.pi(), "omega < pi")
        if self.mode == "omega":
            return
        v = self.at(unit, unit, 1, 0, 1)
        h_T = arb("0.0371") * self.T4 + 33 * self.nodes + arb("0.0104") * self.R4
        rho = up((h_T + self.M * cf.Increments(self, P, E).tangent(v)) / (1 - self.Z))  # (3.18), as in Cell.tangent
        co, low = self.coef[0], []
        for T in pieces(PIECES[0]):
            for R in pieces(PIECES[1]):
                tp, rp = [None, arb(1), 2 * T, 3 * T * T], [arb(1), R, R * R, R * R * R]
                slope = sum(co[q][p] * tp[p] * rp[q] for p in (1, 2, 3) for q in range(4)) + arb(0, 1) * rho / cf.W_TAU
                value = -2 * arb.pi() * slope / (d * self.tau_ball(T, R) ** 2) - 4
                need(value > 0, "(S2) P' - 4 = %s, %s" % (value, self.info))
                low.append(float(value.lower()))
        self.info.update(low=min(low), err=float(2 * arb.pi() * rho / cf.W_TAU / (d * P.tau.c[0] ** 2)))

    def alpha(self, T):
        """mode omega: the smallest lower and the largest upper bound of alpha = omega/tau for all c of the block at the end T of the cell"""
        values = [(self.par[0] + T * self.par[1]) / self.tau_ball(T, R) for R in pieces(16)]
        return min(v.lower() for v in values), max(v.upper() for v in values)


def start(mode, cs, a0):
    """floating point only: solutions for the numbers c in cs at alpha = a0 (mode alpha), or at a common omega with alpha < a0 for all of them (mode omega)"""
    now, par = [ff.hopf(c) for c in cs], np.pi / 2
    if a0 == 0:
        return now, par
    a = a0 if mode == "alpha" else a0 - 1e-3
    k = int((a - par) / 0.04) + 1
    grid = [np.pi / 2 + (a - np.pi / 2) * i / k for i in range(k)] + [a]
    for old, new in zip(grid, grid[1:]):
        now = [ff.follow(x, "alpha", old, new, c) for x, c in zip(now, cs)]
    n = int(1.4 * max(len(x) // 2 for x in now)) + 4
    now = [ff.newton(ff.resize(x, n), "alpha", a, c) for x, c in zip(now, cs)]
    if mode == "alpha":
        return now, a
    omegas = [a * x[0].real for x in now]
    w = max(omegas)
    return [ff.newton(ff.resize(ff.follow(x, "omega", o, w, c), n), "omega", w, c) for x, o, c in zip(now, omegas, cs)], w


def block(mode, c0, c1, a0, a1, log=None, T_goal=0.5, Z_goal=0.88, goal=0.3):
    """Covers [c0, c1] x [a0, a1] with cells.  In the mode alpha the block may end at a smaller value of alpha.  Returns the results of the cells and this value.

    The choices made here (steps, numbers of modes) are proposals without influence on the validity of the checks in SlopeCell."""
    cs = [c0 + (c1 - c0) * i / 3 for i in range(4)]
    tol = 1e-8 if mode == "omega" else 1e-11 if a1 <= 4 else 1e-12 if a1 <= 4.8 else 1e-13
    now, par = start(mode, cs, a0)
    pa, first, sign = arb.pi() / 2 if a0 == 0 else arb(par), a0 == 0, -1 if mode == "omega" else 1
    step = 0.03 if first else 0.005 if mode == "alpha" else 8e-4
    n = max(8, int(1.06 * max(ff.modes(x, tol) for x in now)) + 2)
    c_ball = ((arb(c0) + arb(c1)) / 2, arb(c1) - arb(c0))
    cells, tries, before, growth = [], 0, None, 1.5
    while True:
        new = par + sign * step
        if mode == "alpha" and new >= a1 - 1e-9:
            new = a1
        rows = [now]  # the centre at the 4 x 4 nodes: Newton's method, starting from an extrapolation in the path parameter
        for i in range(1, 4):
            h, prev = (new - par) / 3, rows[-2] if i > 1 else before
            q = h / before_step if i == 1 and before else 1
            if prev:
                guess = [ff.resize(x, n) + q * (ff.resize(x, n) - ff.resize(y, n)) for x, y in zip(rows[-1], prev)]
            else:
                guess = [ff.resize(x, n) + h * ff.slope(ff.resize(x, n), mode, par, c) for x, c in zip(now, cs)]
            rows.append([ff.newton(x, mode, par + (new - par) * i / 3, c) for x, c in zip(guess, cs)])
        ends = rows[-1]
        m = max(ff.modes(x, tol) for x in ends)
        if m > n - 1:
            n = int(1.1 * m) + 3
            continue
        top = max(n, len(now[0]) // 2)
        N = int(max(1.1 * top, max(cf.size(x, c) for x, c in zip(ends, cs)) / 0.5 - top / 2, 12))
        cell = SlopeCell(mode, ((pa + arb(new)) / 2, arb(new) - pa), c_ball, rows, N, seed=len(cells))
        try:
            cell.contraction()
            cell.tangent(first)
            ok = True
        except ArithmeticError as error:
            ok, why = False, str(error)
        if ok:
            if mode == "omega" and not cells:
                need(cell.alpha(-half)[1] <= a0, "(S3) the block begins at alpha <= a_0")
            cell.info.update(path=[par, new])
            cells.append(cell.info)
            before, before_step = rows[-2], (new - par) / 3
            now, par, pa, first = ends, new, arb(new), False
            n = max(8, int(1.06 * m) + 2)
            if log:
                log(cell.info)
            accuracy = (cell.info["low"] + cell.info["err"]) / cell.info["err"] if mode == "alpha" else 0
            if mode == "alpha" and (new == a1 or cell.info["R"] > SPLIT or (goal * accuracy < 0.8 and cell.info["R4"] > cell.info["T4"])):
                return cells, tries, new
            if mode == "omega" and min(new / x[0].real for x in ends) >= a1 + 1e-4:
                need(cell.alpha(half)[0] >= a1, "(S3) the block ends at alpha >= a_1")
                return cells, tries, a1
            z, t, r = cell.columns
            factor = min(float(((Z_goal - z - r) / np.maximum(t, 1e-6)).min()), T_goal / max(cell.info["T"], 1e-3))
            if mode == "alpha":
                factor = min(factor, (goal * accuracy) ** 0.2)
            step *= min(growth, max(0.5, factor))
            growth = min(1.5, growth * 1.05)
        else:
            tries += 1
            step, growth = step * 0.6, 1.02
            if log:
                log("failed: " + why)
            if tries > 20 + len(cells) // 2 or step < 1e-6 or (mode == "omega" and not cells and tries > 4):
                raise ArithmeticError("no success at %r after %d cells: %s" % (par, len(cells), why))


def job(arg):
    t0 = time.time()
    try:
        cells, tries, reached = block(*arg)
    except (ArithmeticError, np.linalg.LinAlgError) as error:
        return dict(ok=False, block=arg, why=str(error)[:400], seconds=round(time.time() - t0, 1))
    top = lambda key: max(cell[key] for cell in cells)
    out = dict(ok=True, block=[*arg[:4], reached], cells=len(cells), tries=tries, **{key: top(key) for key in ("Z", "E", "M", "N", "n", "T", "R")})
    if arg[0] == "alpha":
        out.update(low=min(cell["low"] for cell in cells), err=top("err"))
    return dict(out, seconds=round(time.time() - t0, 1), path=[cell["path"][0] for cell in cells] + [cells[-1]["path"][1]])


def covered(done, region):
    """True if the rectangles in done (c0, c1, a0, a1) cover the region; all comparisons are between double-precision numbers and exact"""
    mode, c0, c1, a0, a1 = region
    ends = sorted({c for box in done for c in box[:2] if c0 <= c <= c1} | {c0, c1})
    for u, v in zip(ends, ends[1:]):  # every box covers [u, v] completely or has at most an end point in common with it
        reached = a0
        for box in sorted((box for box in done if box[0] <= u and box[1] >= v), key=lambda box: box[2]):
            if box[2] <= reached:
                reached = max(reached, box[3])
        if reached < a1:
            return False
    return True


def main(workers, out):
    t0, jobs, good, bad = time.time(), [], [], []
    for mode, c0, c1, a0, a1, width in REGIONS:
        k = round((c1 - c0) / width)
        ends = [c0 + (c1 - c0) * i / k for i in range(k)] + [c1]
        jobs += [(mode, u, v, a0, a1) for u, v in zip(ends, ends[1:])]
    with ProcessPoolExecutor(workers) as pool, open(out, "w") as file:
        running = {pool.submit(job, arg): arg for arg in sorted(jobs, key=lambda arg: -arg[2])}
        while running:
            for future in wait(running, return_when=FIRST_COMPLETED)[0]:
                (mode, c0, c1, a0, a1), r = running.pop(future), future.result()
                file.write(json.dumps(r) + "\n")
                file.flush()
                if r["ok"]:
                    good.append(r)
                    a0 = r["block"][4]
                elif c1 - c0 < 1e-5:
                    bad.append(r)
                    continue
                if a0 < a1:  # the rest, with half the width in c
                    for u, v in ((c0, (c0 + c1) / 2), ((c0 + c1) / 2, c1)):
                        running[pool.submit(job, (mode, u, v, a0, a1))] = (mode, u, v, a0, a1)
                print("%d blocks verified, %d running or waiting; %s %.0f s, %.0f s" % (len(good), len(running), r["block"] if r["ok"] else r, r["seconds"], time.time() - t0), flush=True)
    for mode, c0, c1, a0, a1, _ in REGIONS:
        part = [r for r in good if r["block"][0] == mode and c0 <= r["block"][1] and r["block"][2] <= c1]
        need(covered([r["block"][1:] for r in part], (mode, c0, c1, a0, a1)), "the blocks cover the region %r" % ((mode, c0, c1, a0, a1),))
        top = lambda key: max(r[key] for r in part)
        text = "; P' - 4 >= %.4f, error <= %.4f" % (min(r["low"] for r in part), top("err")) if mode == "alpha" else ""
        print("%s, c in [%g, %g], alpha from %s to %g: %d blocks, %d cells, max Z %.3f, max E %.1e, max N %d, %.0f s%s"
              % (mode, c0, c1, a0 or "pi/2", a1, len(part), sum(r["cells"] for r in part), top("Z"), top("E"), top("N"), sum(r["seconds"] for r in part), text))
    need(not bad, "%d blocks failed, the first one: %s" % (len(bad), bad[:1]))
    print("VERIFIED: %d blocks, %d cells, %.0f s" % (len(good), sum(r["cells"] for r in good), time.time() - t0))


if __name__ == "__main__" and sys.argv[1] == "all":
    main(int(sys.argv[2]), sys.argv[3])
elif __name__ == "__main__":
    t0 = time.time()

    def log(q):
        if isinstance(q, dict):
            new = "err %.4f low %.4f" % (q["err"], q["low"]) if "low" in q else ""
            q = "%.5f step %.5f n %d N %d M %.0f Z %.3f mid %.2f T %.2f R %.2f E %.1e nodes %.1e T4 %.1e R4 %.1e %s" % (q["path"][1], q["path"][1] - q["path"][0], *[q[k] for k in "n N M Z mid T R E nodes T4 R4".split()], new)
        print(q[:300], "%.1f s" % (time.time() - t0), flush=True)

    cells, tries, reached = block(sys.argv[1], *[float(v) for v in sys.argv[2:6]], log=log)
    print("OK up to alpha = %r: %d cells, %d tries, %.1f s" % (reached, len(cells), tries, time.time() - t0))

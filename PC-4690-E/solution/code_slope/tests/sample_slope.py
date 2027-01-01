"""Test (not a step of the proof): the results of certify_slope.py against values of P'(alpha) from an independent calculation (time integration, orbit() of compare_tail.py).

python3 sample_slope.py PROCESSES BLOCKS.jsonl [NUMBER]

(0) With exact fractions: the blocks of the output file lie in the ten parts of the table (S1) with new cells, they have no common interior points, and in every part their areas have the right sum.
(1) For NUMBER random blocks of the output file (about half of them in the mode alpha) P'(alpha) is calculated at three random points of the block; it must not be smaller than the lower
bound in the file (mode alpha), and L'(alpha) must be positive (mode omega).
(2) Eight short blocks are calculated again; in every cell the value of P' - 4 from the centre of the cell is compared with the independent value at a random point; the difference must not be
larger than the error bound 2 pi rho/(16 d tau^2) + (the change of tau).
(3) For the same cells the lower bound of P' - 4 that the program obtains from (S2) is calculated again from the values of the centre at the 16 nodes, by other formulas."""

import json, os, sys
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
for folder in ("..", "../../code_extension", "../../code_extension/tests"):
    sys.path.append(os.path.join(HERE, folder))
import certify_slope as cs
from compare_tail import orbit

# the table (S1): mode, c from, c to, alpha from (0: pi/2), a_1
TABLE = """omega 0.06 0.2 3.6 3.75, omega 0.2 0.28 3.6 3.85, omega 0.28 0.32 3.8 4.0, alpha 0.32 0.34 3.8 4.3, alpha 0.34 0.36 0 4.3, alpha 0.36 0.5 0 4.7, alpha 0.5 0.6 0 4.85, alpha 0.6 0.7 0 5.1,
alpha 0.7 0.75 0 5.35, alpha 0.75 0.8 0 5.7"""


def areas(blocks):
    """(0): (number of blocks in one of the parts, number of pairs with common interior points, smallest part of an area that is covered)"""
    inside, common, least = 0, 0, 1.0
    for row in TABLE.split(","):
        mode, *numbers = row.split()
        c0, c1, a0, a1 = (float(v) for v in numbers)
        start = lambda a: a if a else float(np.pi / 2)
        B = [(u0, u1, start(v0), v1) for m, u0, u1, v0, v1 in (r["block"] for r in blocks) if m == mode and c0 <= u0 < u1 <= np.nextafter(c1, 1) and start(a0) <= start(v0) < v1 <= a1]
        inside += len(B)
        common += sum(u[0] < v[1] and v[0] < u[1] and u[2] < v[3] and v[2] < u[3] for i, u in enumerate(B) for v in B[:i])
        F = [[Fraction(x) for x in u] for u in B]
        whole = (max(Fraction(c1), max((u[1] for u in F), default=0)) - Fraction(c0)) * (Fraction(a1) - Fraction(start(a0)))
        least = min(least, float(sum((u[1] - u[0]) * (u[3] - u[2]) for u in F) / whole))
    return inside, common, least


def slope(alpha, c):
    """P(alpha), P'(alpha): central differences of order 4 for the period of the computed orbit"""
    h = 2e-3 if alpha > 1.62 else 2e-4
    rounds = 8 if alpha > 2 else 60 if alpha > 1.7 else 400
    P = [orbit(alpha + j * h, c, n=1500, rounds=rounds)[1] for j in (-2, -1, 1, 2)]
    return orbit(alpha, c, n=1500, rounds=rounds)[1], (P[0] - 8 * P[1] + 8 * P[2] - P[3]) / (12 * h)


def points(r):
    mode, c0, c1, a0, a1 = r["block"]
    a0 = a0 or np.pi / 2
    rnd = np.random.default_rng(int(1e6 * (c0 + 7 * a1)))
    out = []
    for _ in range(3):
        alpha, c = max(1.65, a0 + (a1 - a0) * rnd.random()), c0 + (c1 - c0) * rnd.random()
        if alpha > a1:
            continue
        P, dP = slope(alpha, c)
        out.append((alpha, c, dP - 4, dP / alpha - P / alpha**2))  # the last entry is L'
    return r, out


def cells(arg):
    c0, c1, a0, a1 = arg
    kept = []

    class Cell(cs.SlopeCell):
        def tangent(self, first):
            super().tangent(first)
            kept.append(self)

    old, cs.SlopeCell = cs.SlopeCell, Cell
    try:
        cs.block("alpha", c0, c1, a0, a1)
    finally:
        cs.SlopeCell = old
    rnd, worst = np.random.default_rng(5), []
    for cell in kept[1 :: max(1, len(kept) // 6)]:
        T, R = rnd.random(2) - 0.5
        co = [[float(v.mid()) for v in row] for row in cell.coef[0]]
        tau = sum(co[q][p] * T**p * R**q for p in range(4) for q in range(4))
        dtau = sum(p * co[q][p] * T ** (p - 1) * R**q for p in (1, 2, 3) for q in range(4))
        d = float(cell.par[1].mid())
        alpha, c = float(cell.par[0].mid()) + T * d, float(cell.c[0].mid()) + R * float(cell.c[1].mid())
        here = -2 * np.pi * dtau / (d * tau**2) - 4
        true = slope(alpha, c)[1] - 4
        bound = cell.info["err"] + (here + 4) * 2 * float(cell.E) / 16 / tau
        worst.append((abs(here - true), bound, alpha, c, again(cell) - cell.info["low"]))
    return arg, worst


def again(cell):
    """the lower bound of P' - 4 from (S2) with 12 x 3 boxes, from tau at the nodes: Newton's divided differences instead of the formulas in certify_family.cubic"""
    from flint import arb, fmpq

    def monomials(f):  # coefficients of 1, T, T^2, T^3 for the values f at the nodes
        x = [fmpq(-1, 2), fmpq(-1, 6), fmpq(1, 6), fmpq(1, 2)]
        table, newton = list(f), []
        for k in range(4):
            newton.append(table[0])
            table = [(table[i + 1] - table[i]) / arb(x[i + k + 1] - x[i]) for i in range(len(table) - 1)]
        p = [newton[3]]
        for k in (2, 1, 0):  # p(T) (T - x_k) + newton_k
            p = [newton[k] - arb(x[k]) * p[0]] + [p[i - 1] - arb(x[k]) * p[i] for i in range(1, len(p))] + [p[-1]]
        return p

    rows = [monomials([cell.X[a][b][0] for a in range(4)]) for b in range(4)]  # in T, for each node of R
    co = [monomials([rows[b][p] for b in range(4)]) for p in range(4)]  # co[p][q] belongs to T^p R^q
    d, low = cell.par[1], None
    rho = arb(cell.info["rho"]) * d  # the number rho of (3.18) was divided by d in the output
    for i in range(12):
        for j in range(3):
            T, R = arb(fmpq(2 * i - 11, 24), fmpq(1, 24)), arb(fmpq(j - 1, 3), fmpq(1, 6))
            tau = sum(co[p][q] * T**p * R**q for p in range(4) for q in range(4)) + arb(0, 1) * cell.E / 16
            slope = co[1][0] + co[1][1] * R + co[1][2] * R**2 + co[1][3] * R**3
            slope += 2 * (co[2][0] + co[2][1] * R + co[2][2] * R**2 + co[2][3] * R**3) * T + 3 * (co[3][0] + co[3][1] * R + co[3][2] * R**2 + co[3][3] * R**3) * T**2
            value = float((-(slope + arb(0, 1) * rho / 16) * 2 * arb.pi() / d / tau / tau - 4).lower())
            low = value if low is None else min(low, value)
    return low


if __name__ == "__main__":
    workers, number = int(sys.argv[1]), int(sys.argv[3]) if len(sys.argv) > 3 else 120
    blocks = [r for r in map(json.loads, open(sys.argv[2])) if r["ok"]] if number else []  # number 0: only part (2)
    rnd, good = np.random.default_rng(1), True
    if number:
        inside, common, least = areas(blocks)
        good = inside == len(blocks) and common == 0
        print(
            "(0) %d blocks, %d in the parts of (S1), pairs with common interior points: %d, smallest covered part of an area: %.12f%s"
            % (len(blocks), inside, common, least, "" if good else "  VIOLATED"),
            flush=True,
        )
    with ProcessPoolExecutor(workers) as pool:
        pick = []
        for mode, k in (("alpha", number // 2), ("omega", number - number // 2)):
            part = [r for r in blocks if r["block"][0] == mode]
            pick += [part[i] for i in rnd.permutation(len(part))[:k]]
        room, smallest, count = [], np.inf, 0
        for r, out in pool.map(points, pick):
            for alpha, c, excess, dL in out:
                count += 1
                if r["block"][0] == "alpha":
                    room.append(excess - r["low"])
                    if excess < r["low"]:
                        good = False
                        print("VIOLATED: P' - 4 = %.6f < %.6f at alpha = %.5f, c = %.6f" % (excess, r["low"], alpha, c))
                else:
                    smallest = min(smallest, dL)
                    if not dL > 0:
                        good = False
                        print("VIOLATED: L' = %.6f at alpha = %.5f, c = %.6f" % (dL, alpha, c))
        if number:
            print(
                "(1) %d points in %d blocks; mode alpha: P' - 4 exceeds the bound of the block by at least %.4f (median %.4f); mode omega: smallest L' = %.4f"
                % (count, len(pick), min(room, default=np.nan), np.median(room) if room else np.nan, smallest),
                flush=True,
            )
        tests = [
            (0.34, 0.341, 2.5, 2.7),
            (0.45, 0.451, 3.0, 3.2),
            (0.5, 0.505, 0, 1.8),
            (0.55, 0.551, 3.5, 3.6),
            (0.65, 0.6505, 4.0, 4.05),
            (0.72, 0.7202, 4.5, 4.53),
            (0.78, 0.7802, 5.0, 5.02),
            (0.7998, 0.8, 5.4, 5.415),
        ]
        for arg, worst in pool.map(cells, tests):
            for difference, bound, alpha, c, low in worst:
                flag = difference <= bound + 2e-6  # 2e-6: accuracy of the independent value
                same = abs(low) <= 1e-5  # T ** 2 and T * T are enclosed in slightly different ways
                good &= flag and same
                print(
                    "(2) alpha = %.5f, c = %.6f: |difference| = %.1e, error bound %.1e%s;  (3) difference of the two lower bounds %.1e%s"
                    % (alpha, c, difference, bound, "" if flag else "  VIOLATED", low, "" if same else "  VIOLATED"),
                    flush=True,
                )
    print("ALL TESTS PASSED" if good else "SOME TEST FAILED")

"""3-SAT test of the finite-depth state evolution on actual signed factor graphs."""
import argparse
import csv
from itertools import combinations
from math import asin, pi, sqrt
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
from scipy.special import erf

from message_passing import solve

HERE = Path(__file__).resolve().parent
N_VERTICES = 8192
DENSITIES = (8, 32, 128)
REPLICATES = 12
ROOT_STEPS = 3
INTERVALS = 2
MESH = 2
T = 0.75
B = 3 / 64
BASELINE = 7 / 8


def s(t):
    return (6 * t + 3 * t * t) / 64


def overlap(covariance, total_var_x, total_var_y):
    return 2 / pi * asin(covariance / sqrt(total_var_x * total_var_y))


def predictions():
    total = B + s(1)
    q = brentq(lambda t: overlap(B + s(t), total, total) - t, 0, 0.5)
    a = [0.0]
    for _ in range(ROOT_STEPS):
        a.append(s(overlap(B + a[-1], total, total)))
    delta = (s(T) - s(q)) / INTERVALS
    var_x1 = B + s(q) + delta
    b1_var = s(overlap(var_x1, total, total))
    b1_b0 = a[-1]
    var_x2 = B + delta + b1_var
    total_x2 = var_x2 + s(1) - s(T)
    q12 = overlap(B + delta + b1_b0, total, total_x2)
    last_energy = (B + s(q12)) * sqrt(2 / pi / total_x2)
    return q, {
        "field_sq": B, "field_w": 0.0, "w_sq": s(q), "w_prev_w": a[-2],
        "root_mean_sq": q, "root_energy": (B + a[-1]) * sqrt(2 / pi / total),
        "b1_sq": b1_var, "b1_b0": b1_b0, "last_mean_sq": overlap(var_x2, total_x2, total_x2),
        "soft_energy": last_energy, "rounded_energy": last_energy,
    }


def soft_score(variables, signs, means):
    # Compute the exact conditional expected score under independent rounding.
    values = means[variables] * signs
    unsat = np.prod((1 - values) / 2, axis=1)
    repeated = np.any(np.diff(np.sort(variables, axis=1), axis=1) == 0, axis=1)
    for row in np.flatnonzero(repeated):
        required = {}
        for vertex, sign in zip(variables[row], signs[row], strict=True):
            if vertex in required and required[vertex] != -sign:
                unsat[row] = 0.0
                break
            required[vertex] = -sign
        else:
            unsat[row] = np.prod([(1 + means[i] * spin) / 2 for i, spin in required.items()])
    return 1 - unsat.mean()


def run_graph(n, alpha, rep, q):
    rng = np.random.default_rng(np.random.SeedSequence([271828, n, alpha, rep]))
    shape = (alpha * n, 3)
    variables = rng.integers(n, size=shape, dtype=np.int32)
    signs = 2 * rng.integers(2, size=shape, dtype=np.int8) - 1
    coefficients = {(): BASELINE}
    for degree in (1, 2, 3):
        for subset in combinations(range(3), degree):
            coefficients[subset] = (-1)**(degree + 1) / 8

    def heat_gradient(t, x):
        return erf(x / np.sqrt(2 * (s(1) - s(t))))

    spins, means, trace = solve(n, variables, signs, coefficients, alpha, rng, q=q,
                                gamma=lambda t: 0.0, phi_x=heat_gradient, stop_time=T,
                                root_steps=ROOT_STEPS, intervals=INTERVALS, mesh=MESH, record=True)
    field, w = trace["field"], trace[f"w{ROOT_STEPS}"]
    root, reply = trace["root_mean"], trace["b1"]
    sat = np.any(spins[variables] * signs > 0, axis=1).mean()
    return {
        "field_sq": np.mean(field**2), "field_w": np.mean(field * w), "w_sq": np.mean(w**2),
        "w_prev_w": np.mean(trace[f"w{ROOT_STEPS - 1}"] * w), "root_mean_sq": np.mean(root**2),
        "root_energy": sqrt(alpha) * (soft_score(variables, signs, root) - BASELINE),
        "b1_sq": np.mean(reply**2), "b1_b0": np.mean(reply * w), "last_mean_sq": np.mean(means**2),
        "soft_energy": sqrt(alpha) * (soft_score(variables, signs, means) - BASELINE),
        "rounded_energy": sqrt(alpha) * (sat - BASELINE),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n", type=int, default=N_VERTICES)
    parser.add_argument("--replicates", type=int, default=REPLICATES)
    parser.add_argument("--output", type=Path, default=HERE / "experiment.csv")
    args = parser.parse_args()
    q, predicted = predictions()
    print(f"trial q = {q:.10f}")
    with args.output.open("w", newline="") as out:
        writer = csv.DictWriter(out, ["n", "alpha", "rep", *predicted])
        writer.writeheader()
        for alpha in DENSITIES:
            rows = []
            for rep in range(args.replicates):
                stats = run_graph(args.n, alpha, rep, q)
                rows.append(stats)
                writer.writerow({"n": args.n, "alpha": alpha, "rep": rep, **stats})
            out.flush()
            print(f"alpha {alpha}", flush=True)
            for name, target in predicted.items():
                values = np.array([r[name] for r in rows])
                se = np.std(values, ddof=1) / sqrt(len(values)) if len(values) > 1 else float("nan")
                print(f"  {name:16s} {values.mean(): .7f}   SE {se:.7f}   limit {target:.7f}",
                      flush=True)


if __name__ == "__main__":
    main()

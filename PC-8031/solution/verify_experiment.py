"""Recompute the saved 3-SAT rows using literal products and Gaussian quadrature.

The graph computation and theoretical predictions here do not import the
algorithm or the prediction functions used by experiment.py.
"""
import csv
import re
from itertools import combinations, product
from math import erf, sqrt
from pathlib import Path

import numpy as np
from numba import njit
from scipy.optimize import brentq
from scipy.special import erf as vector_erf
from scipy.special import roots_hermitenorm


def verify_predictions():
    # Recover the mixture from the eight truth-table entries.
    rows = list(product([-1, 1], repeat=3))
    b = np.zeros(4)
    for p in (1, 2, 3):
        for subset in combinations(range(3), p):
            coef = sum(int(max(v) == 1) * np.prod([v[j] for j in subset]) for v in rows) / 8
            b[p] += coef**2
    def variance(t):
        return 2 * b[2] * t + 3 * b[3] * t**2

    nodes, weights = roots_hermitenorm(96)
    weights /= weights.sum()

    def spin(x, thermal_var):
        return vector_erf(x / sqrt(2 * thermal_var))

    def sq(var, thermal_var):
        return np.dot(weights, spin(sqrt(var) * nodes, thermal_var)**2)

    def pair(vx, vy, cross, thermal_x, thermal_y):
        x = sqrt(vx) * nodes
        y = (cross / vx) * x[:, None] + sqrt(max(0, vy - cross**2 / vx)) * nodes[None, :]
        return np.dot(weights * spin(x, thermal_x), spin(y, thermal_y) @ weights)

    def energy(vx, cross, thermal_var):
        x = sqrt(vx) * nodes
        return np.dot(weights, x * spin(x, thermal_var)) * cross / vx

    root = brentq(lambda t: sq(b[1] + variance(t), variance(1) - variance(t)) - t,
                  0.01, 0.49)
    v0 = b[1] + variance(root)
    heat0 = variance(1) - variance(root)
    a = [0]
    for _ in range(3):
        a.append(variance(pair(v0, v0, b[1] + a[-1], heat0, heat0)))
    dt = (variance(0.75) - variance(root)) / 2
    v1, heat1 = v0 + dt, heat0 - dt
    vr = variance(sq(v1, heat1))
    cr = variance(pair(v0, v1, b[1] + a[-2], heat0, heat1))
    v2, heat2 = b[1] + dt + vr, variance(1) - variance(0.75)
    last_cross = b[1] + variance(pair(v1, v2, b[1] + dt + cr, heat1, heat2))
    last_energy = energy(v2, last_cross, heat2)
    predictions = {
        "field_sq": b[1], "field_w": 0, "w_sq": variance(root), "w_prev_w": a[-2],
        "root_mean_sq": sq(v0, heat0), "root_energy": energy(v0, b[1] + a[-1], heat0),
        "b1_sq": vr, "b1_b0": cr, "last_mean_sq": sq(v2, heat2),
        "soft_energy": last_energy, "rounded_energy": last_energy,
    }
    return variance(root), dt, (heat0, heat1, heat2), root, predictions


@njit
def literal_reply(variables, signs, keep, cavity_inputs, scale, n):
    raw = np.zeros((len(variables), 3))
    full = np.zeros(n)
    for a in range(len(variables)):
        if keep[a]:
            for j in range(3):
                u, v = (j + 1) % 3, (j + 2) % 3
                product_of_failures = ((1 - signs[a, u] * cavity_inputs[a, u])
                                       * (1 - signs[a, v] * cavity_inputs[a, v]))
                raw[a, j] = scale * signs[a, j] * (product_of_failures - 1)
                full[variables[a, j]] += raw[a, j]
    for a in range(len(variables)):
        for j in range(3):
            raw[a, j] = full[variables[a, j]] - raw[a, j]
    return full, raw


@njit
def means_on_edges(variables, fields, signs, replies, added, scale, heat):
    result = np.zeros((len(variables), 3))
    for a in range(len(variables)):
        for j in range(3):
            i = variables[a, j]
            x = fields[i] - scale * signs[a, j] + replies[a, j] + added[i]
            result[a, j] = erf(x / sqrt(2 * heat))
    return result


@njit
def score(variables, signs, means):
    unsat = 0.0
    for a in range(len(variables)):
        probability = 1.0
        for j in range(3):
            first = True
            for k in range(j):
                if variables[a, j] == variables[a, k]:
                    first = False
                    if signs[a, j] != signs[a, k]:
                        probability = 0.0
            if first:
                probability *= (1 - signs[a, j] * means[variables[a, j]]) * 0.5
        unsat += probability
    return 1 - unsat / len(variables)


def verify_graph(n, alpha, rep, root_variance, delta, heats):
    gen = np.random.default_rng(np.random.SeedSequence([271828, n, alpha, rep]))
    ids = gen.integers(0, n, size=(n * alpha, 3), dtype=np.int32)
    signs = gen.integers(0, 2, size=ids.shape, dtype=np.int8) * 2 - 1
    w = gen.normal(0, sqrt(root_variance), n)
    extra = gen.normal(0, sqrt(delta), n)
    for _ in range(2):
        gen.normal(0, sqrt(delta / 2), size=(2, n))
    uniforms = gen.random(n)
    scale = 1 / (8 * sqrt(alpha))
    keep = (ids[:, 0] != ids[:, 1]) & (ids[:, 1] != ids[:, 2]) & (ids[:, 0] != ids[:, 2])
    h = sum(scale * np.bincount(ids[keep, j], weights=signs[keep, j], minlength=n) for j in range(3))
    edge_w = w[ids]
    zeros = np.zeros(n)
    for _ in range(3):
        means = means_on_edges(ids, h, signs, edge_w, zeros, scale, heats[0])
        prev = w
        w, edge_w = literal_reply(ids, signs, keep, means, scale, n)
    root = vector_erf((h + w) / sqrt(2 * heats[0]))
    step1 = means_on_edges(ids, h, signs, edge_w, extra, scale, heats[1])
    b1, _ = literal_reply(ids, signs, keep, step1, scale, n)
    # The bridge cancels exactly at each endpoint for the heat-equation test.
    last = vector_erf((h + extra + b1) / sqrt(2 * heats[2]))
    spins = np.where(uniforms < (1 + last) / 2, 1.0, -1.0)
    return {
        "field_sq": np.mean(h * h), "field_w": np.mean(h * w), "w_sq": np.mean(w * w),
        "w_prev_w": np.mean(prev * w), "root_mean_sq": np.mean(root * root),
        "root_energy": sqrt(alpha) * (score(ids, signs, root) - 0.875),
        "b1_sq": np.mean(b1 * b1), "b1_b0": np.mean(b1 * w), "last_mean_sq": np.mean(last * last),
        "soft_energy": sqrt(alpha) * (score(ids, signs, last) - 0.875),
        "rounded_energy": sqrt(alpha) * (score(ids, signs, spins) - 0.875),
    }


def verify_scalar_program():
    # A nonzero drift detects mistakes that disappear at gamma=0. Evaluate
    # the same finite program by looping over neighbors for each exclusion.
    from math import tanh
    from message_passing import solve

    ids = np.array([[0, 1], [0, 1], [1, 2], [2, 0], [3, 2], [4, 4], [4, 1]])
    signs = np.array([[1, 1], [1, -1], [-1, 1], [-1, -1], [1, 1], [1, -1], [1, -1]])
    n = 5
    alpha = len(ids) / n
    coeff = {(): 0.75, (0,): 0.25, (1,): -0.25, (0, 1): 0.25}
    q, end = 0.31, 0.72
    k_steps, j_steps, mesh = 2, 3, 3
    # This two-slot predicate has s(t) = t/8. The inverse grid is explicit.
    delta = (end - q) / (8 * j_steps)
    rng = np.random.default_rng(6648)
    spin, mean, _ = solve(n, ids, signs, coeff, alpha, rng, q=q, stop_time=end,
                           root_steps=k_steps, intervals=j_steps, mesh=mesh,
                           gamma=lambda t: 0.4 + t / 4,
                           phi_x=lambda t, x: np.tanh((1 + t) * x))
    rng = np.random.default_rng(6648)
    neighbors = [[] for _ in range(n)]
    for a, (i, j) in enumerate(ids):
        if i != j:
            neighbors[i].append((a, 0))
            neighbors[j].append((a, 1))
    sites = [(i, excluded) for i in range(n) for excluded in [-1, *(a for a, _ in neighbors[i])]]
    field = {(i, exc): sum(signs[a, j] * (1 - 2 * j) for a, j in neighbors[i] if a != exc)
             / (4 * sqrt(alpha)) for i, exc in sites}

    def ask(means):
        return {(i, exc): sum(signs[a, 0] * signs[a, 1] * means[ids[a, 1 - j], a]
                              for a, j in neighbors[i] if a != exc) / (4 * sqrt(alpha))
                for i, exc in sites}

    z = rng.normal(0, sqrt(q / 8), n)
    reply = {(i, exc): z[i] for i, exc in sites}
    for _ in range(k_steps):
        reply = ask({key: tanh((1 + q) * (field[key] + reply[key])) for key in sites})
    state = {key: field[key] + reply[key] for key in sites}
    start = rng.normal(0, sqrt(delta), n)
    drive = {(i, exc): start[i] for i, exc in sites}
    for j in range(j_steps):
        noise = rng.normal(0, sqrt(delta / mesh), size=(mesh, n))
        for ell in range(mesh):
            t = q + (end - q) * (j * mesh + ell) / (j_steps * mesh)
            for i, exc in sites:
                key = i, exc
                drift = (0.4 + t / 4) * tanh((1 + t) * state[key])
                state[key] += (delta * drift / mesh + noise[ell, i] - noise[:, i].mean()
                               + drive[key] / mesh)
        t = q + (end - q) * (j + 1) / j_steps
        means = {key: tanh((1 + t) * state[key]) for key in sites}
        if j + 1 < j_steps:
            next_reply = ask(means)
            drive = {key: next_reply[key] - reply[key] for key in sites}
            reply = next_reply
    reference = np.array([means[i, -1] for i in range(n)])
    np.testing.assert_allclose(mean, reference, rtol=0, atol=2e-13)
    np.testing.assert_equal(spin, np.where(rng.random(n) < (1 + reference) / 2, 1, -1))

    # A purely linear predicate on slot 1 must count every original clause.
    fixed, _, _ = solve(n, ids, signs, {(): 0.5, (1,): 0.5}, alpha, rng)
    actual = np.sum(signs[:, 1] * fixed[ids[:, 1]])
    best = max(sum(signs[a, 1] * v[ids[a, 1]] for a in range(len(ids)))
               for v in product([-1, 1], repeat=n))
    assert actual == best
    print("Separate scalar nonzero-drift recursion and exhaustive pure-linear check passed.")


def main():
    here = Path(__file__).resolve().parent
    root_var, delta, heats, q, pred = verify_predictions()
    with (here / "experiment.csv").open() as f:
        rows = list(csv.DictReader(f))
    log_lines = (here / "experiment.txt").read_text().splitlines()
    printed_q = float(log_lines[0].split("=")[1])
    assert abs(printed_q - q) < 5.1e-11
    alpha = None
    for line in log_lines[1:]:
        values = line.split()
        if values[0] == "alpha":
            alpha = int(values[1])
            continue
        name = values[0]
        observed = np.array([float(r[name]) for r in rows if int(r["alpha"]) == alpha])
        err = observed.std(ddof=1) / sqrt(len(observed))
        for value, expected in [(values[1], observed.mean()), (values[3], err), (values[5], pred[name])]:
            assert abs(float(value) - expected) < 5.1e-8, (name, value, expected)
    columns = ["field_sq", "root_mean_sq", "soft_energy", "rounded_energy"]
    paper = (here / "solution.md").read_text()
    checked_rows = 0
    for line in paper.splitlines():
        if not re.match(r"^\| (8|32|128|Gaussian prediction) \|", line):
            continue
        label, *cells = (part.strip() for part in line.strip("|").split("|"))
        for name, cell in zip(columns, cells, strict=True):
            if label == "Gaussian prediction":
                assert abs(float(cell) - pred[name]) <= 0.5 * 10**(-len(cell.split(".")[1]))
                continue
            match = re.fullmatch(r"(\d+\.\d+)\((\d+)\)", cell)
            value, digits = match.groups()
            unit = 10**(-len(value.split(".")[1]))
            sample = np.array([float(r[name]) for r in rows if r["alpha"] == label])
            assert abs(float(value) - sample.mean()) <= 0.5 * unit, (name, cell, sample.mean())
            assert abs(int(digits) * unit - sample.std(ddof=1) / sqrt(len(sample))) <= 0.5 * unit
        checked_rows += 1
    assert checked_rows == 4
    discrepancy = 0.0
    for r in rows:
        stats = verify_graph(int(r["n"]), int(r["alpha"]), int(r["rep"]), root_var, delta, heats)
        discrepancy = max(discrepancy, max(abs(v - float(r[k])) for k, v in stats.items()))
    assert discrepancy < 1e-9, discrepancy
    print(f"{len(rows)} independent graph recomputations; max absolute discrepancy {discrepancy:.3g}")
    print("All predictions, replicate means and standard errors verified, including the manuscript table.")
    verify_scalar_program()


if __name__ == "__main__":
    main()

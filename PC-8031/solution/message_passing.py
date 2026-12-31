"""Finite local program of §§2, 3 and 5. Slot indices in Fourier keys start at zero.

phi_x(t, x) must vectorize over x. gamma, phi_x and q are offline Parisi
inputs for the theorem. Other smooth trial controls can be run as diagnostics.
"""
import numpy as np
from scipy.optimize import brentq


class ClauseQueries:
    def __init__(self, n, variables, signs, coefficients, alpha):
        self.n = n
        self.scale = 1.0 / np.sqrt(alpha)
        r = variables.shape[1]
        keep = np.all(np.diff(np.sort(variables, axis=1), axis=1) != 0, axis=1)
        self.slots = variables[keep]
        self.signs = signs[keep]
        self.mixed = [(s, value) for s, value in coefficients.items()
                      if len(s) >= 2 and value != 0]
        linear = np.array([coefficients.get((j,), 0.0) for j in range(r)])
        self.field = self.sum_excluding(self.scale * self.signs * linear)

    def at_sites(self, node_values):
        """One node array followed by its value copied to each directed incidence."""
        return np.concatenate((node_values, node_values[self.slots].ravel()))

    def sum_excluding(self, contributions):
        node = np.bincount(self.slots.ravel(), weights=contributions.ravel(),
                           minlength=self.n)
        return np.concatenate((node, (node[self.slots] - contributions).ravel()))

    def query(self, inputs):
        signed = self.signs * inputs[self.n:].reshape(self.slots.shape)
        derivative = np.zeros_like(signed)
        for subset, coefficient in self.mixed:
            for slot in subset:
                term = coefficient * self.signs[:, slot].astype(float)
                for other in subset:
                    if other != slot:
                        term *= signed[:, other]
                derivative[:, slot] += term
        return self.sum_excluding(self.scale * derivative)


def solve(n, variables, signs, coefficients, alpha, rng, *, q=None, gamma=None,
          phi_x=None, stop_time=None, root_steps=1, intervals=1, mesh=1,
          record=False):
    """Return rounded spins, their conditional means, and optional node histories.

    variables and signs are m by r arrays. coefficients maps ordered subsets
    (tuples of distinct slot indices) to real Fourier coefficients, including
    the optional constant. The linear branch uses all original incidences.
    """
    variables = np.asarray(variables)
    signs = np.asarray(signs)
    if variables.ndim != 2 or signs.shape != variables.shape or alpha <= 0:
        raise ValueError("expected a positive density and matching clause arrays")
    r = variables.shape[1]
    weights = np.zeros(r + 1)
    for subset, value in coefficients.items():
        weights[len(subset)] += value * value
    trace = {}

    def record_nodes(name, values):
        if record:
            trace[name] = values[:n].copy()

    if not np.any(weights[2:]):
        linear = np.array([coefficients.get((j,), 0.0) for j in range(r)])
        field = np.bincount(variables.ravel(), weights=(signs * linear).ravel(),
                            minlength=n) / np.sqrt(alpha)
        spins = np.where(field >= 0, 1, -1).astype(np.int8)
        record_nodes("field", field)
        return spins, spins.astype(float), trace

    if (q is None or stop_time is None or not 0 < q < stop_time < 1
            or min(root_steps, intervals, mesh) < 1):
        raise ValueError("the mixed program needs 0 < q < stop_time < 1 and positive step counts")

    def variance(t):
        return sum(p * weights[p] * t**(p - 1) for p in range(2, r + 1))

    graph = ClauseQueries(n, variables, signs, coefficients, alpha)
    field = graph.field
    record_nodes("field", field)
    reply = graph.at_sites(rng.normal(scale=np.sqrt(variance(q)), size=n))
    record_nodes("w0", reply)
    for k in range(1, root_steps + 1):
        reply = graph.query(phi_x(q, field + reply))
        record_nodes(f"w{k}", reply)

    state = field + reply
    if record:
        record_nodes("root_mean", phi_x(q, state[:n]))

    variance_grid = np.linspace(variance(q), variance(stop_time), intervals * mesh + 1)
    time_grid = [q]
    for v in variance_grid[1:-1]:
        time_grid.append(brentq(lambda t: variance(t) - v, q, stop_time))
    time_grid.append(stop_time)
    delta = (variance(stop_time) - variance(q)) / intervals
    substep = delta / mesh
    driver = graph.at_sites(rng.normal(scale=np.sqrt(delta), size=n))
    for j in range(intervals):
        bridge = rng.normal(scale=np.sqrt(substep), size=(mesh, n))
        bridge -= bridge.mean(axis=0)
        for ell in range(mesh):
            time = time_grid[j * mesh + ell]
            drift_factor = substep * gamma(time)
            if drift_factor != 0:
                state = state + drift_factor * phi_x(time, state)
            state = state + graph.at_sites(bridge[ell]) + driver / mesh
        time = time_grid[(j + 1) * mesh]
        mean = phi_x(time, state)
        record_nodes(f"n{j + 1}", mean)
        if j + 1 < intervals:
            next_reply = graph.query(mean)
            record_nodes(f"b{j + 1}", next_reply)
            driver = next_reply - reply
            reply = next_reply

    mean = mean[:n].copy()
    spins = np.where(rng.random(n) < (1 + mean) / 2, 1, -1).astype(np.int8)
    return spins, mean, trace

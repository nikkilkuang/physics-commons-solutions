"""Symbolic identities for the three-factor proof and independent proper-distance shoots.

The shoots are floating-point comparisons. The existence proof is analytic.
"""

from functools import lru_cache
from math import exp, log, pi, sqrt
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import root


def exact_checks():
    d, k = sp.symbols("d k", positive=True)
    ell, v = d + 2, d + 1
    eta, zeta = d / ell, 2 / ell
    V, Y, h, a, r, lam = sp.symbols("V Y h A r lambda", nonzero=True)
    Eb, Ec = sp.symbols("Eb Ec", positive=True)  # the two exponential factors
    P, U = eta * Eb + zeta * Ec, Eb - Ec
    weights = [k, d, 2]
    H = [h * V, h * (1 + zeta * Y), h * (1 - eta * Y)]
    ric = [(k - 1) / a**2, v * Eb / r**2, v * Ec / r**2]
    total = sum(g * z for g, z in zip(weights, H))
    dH = [u - lam - total * z for u, z in zip(ric, H)]
    dh = eta * dH[1] + zeta * dH[2]
    F = (h * r) ** 2

    def zero(expr):
        assert sp.factor(expr) == 0

    zero((dH[0] - V * dh) / h**2 - (r**2 * (ric[0] - lam) - (v * P - lam * r**2) * V) / F)
    zero((dH[1] - dH[2] - Y * dh) / h**2 - (v * U - (v * P - lam * r**2) * Y) / F)
    denominator = ell * v + 2 * k * ell * V + k * (k - 1) * V**2 - ell * eta * zeta * Y**2
    numerator = ell * v * P + r**2 * (k * (k - 1) / a**2 - (k + ell - 1) * lam)
    scal = sum(g * z for g, z in zip(weights, ric))
    zero(
        (total**2 - sum(g * z * z for g, z in zip(weights, H)) - scal + (k + ell - 1) * lam)
        * r**2
        - (F * denominator - numerator)
    )
    # Check the three tangential equations of the singular reference using cot t.
    x = sp.symbols("x", positive=True)
    rates = [-1 / x, x, x]
    curv = [(k - 1) * (1 + x**2) / x**2, v * (1 + x**2), v * (1 + x**2)]
    mean = sum(g * z for g, z in zip(weights, rates))
    for speed, rho in zip(rates, curv):
        zero(-(1 + x**2) * sp.diff(speed, x) - (rho - (k + ell) - mean * speed))
    zero(
        -sum(g * (-(1 + x**2) * sp.diff(z, x) + z**2) for g, z in zip(weights, rates))
        - (k + ell)
    )
    # The base four-frame sectional curvature combination eliminates the Schouten tensor.
    Kbb = v * (1 + x**2) / (d - 1) - x * x
    zero(1 + Kbb - 1 - 1 - 2 * (1 + x**2) / (d - 1))
    energy_s = -2 * eta * zeta * U * Y / P + 2 * eta * zeta * Y * (U / P - Y)
    zero(energy_s + 2 * eta * zeta * Y**2)
    z = sp.symbols("z")
    L = sp.Matrix([[0, 1], [-2 * v, -v]])
    zero(L.charpoly(z).as_expr() - ((z + v / 2) ** 2 + (d + 1) * (7 - d) / 4))
    e = sp.symbols("e")
    collapse = sp.Matrix([[0, 1], [-2 * (e - 1), 1 - 2 * e]])
    zero(collapse.charpoly(z).as_expr() - (z + 1) * (z + 2 * (e - 1)))
    # Unit-curvature Lorentzian fiber, in coordinates regular at its degenerate horizon.
    t, rr = sp.symbols("t R", real=True)
    coords = [t, rr]
    metric = sp.Matrix([[rr**2, 1], [1, 0]])
    inv = metric.inv()

    def conn(k, i, j):
        return sum(
            inv[k, m]
            * (
                sp.diff(metric[m, j], coords[i])
                + sp.diff(metric[m, i], coords[j])
                - sp.diff(metric[i, j], coords[m])
            )
            / 2
            for m in range(2)
        )

    for i in range(2):
        for j in range(2):
            tensor = sum(
                sp.diff(conn(m, i, j), coords[m]) - sp.diff(conn(m, i, m), coords[j])
                for m in range(2)
            )
            tensor += sum(
                conn(m, i, j) * conn(n, m, n) - conn(n, i, m) * conn(m, j, n)
                for m in range(2)
                for n in range(2)
            )
            zero(tensor - metric[i, j])
    print(
        "Exact Hamiltonian, both ratio equations, reference Einstein tensor, Weyl test, cap energy and indicial polynomials passed."
    )


@lru_cache(maxsize=16000)
def center(k, d, collapse, poles, accuracy):
    """Integrate radii and their proper derivatives until total mean curvature zero."""
    dims = np.array([k, d, 2], dtype=float)
    scales = np.array(poles, dtype=float)
    lam = k + d + 2
    live = np.arange(3) != collapse
    unit = min(1.0, min(scales[live]))
    radii = scales / unit
    curvature = dims - 1
    acc = np.zeros(3)
    acc[live] = (curvature[live] / radii[live] ** 2 - lam * unit**2) / (dims[collapse] + 1)
    acc[collapse] = -(lam * unit**2 + dims[live] @ acc[live]) / dims[collapse]
    eps = 1e-5
    z = radii * (1 + eps**2 * acc / 2)
    dz = radii * acc * eps
    z[collapse] = eps * (1 + eps**2 * acc[collapse] / 6)
    dz[collapse] = 1 + eps**2 * acc[collapse] / 2

    def rhs(t, state):
        z, y = state[:3], state[3:]
        vel = y / z
        return np.r_[
            y,
            curvature * (1 - y) * (1 + y) / z
            - y * (dims @ vel - dims * vel)
            - lam * unit**2 * z,
        ]

    def stop(t, state):
        return dims @ (state[3:] / state[:3])

    stop.terminal = True
    stop.direction = -1
    sol = solve_ivp(
        rhs,
        (eps, 3.5 / unit),
        np.r_[z, dz],
        events=stop,
        method="DOP853",
        rtol=accuracy,
        atol=accuracy / 100,
    )
    if not sol.success or not len(sol.y_events[0]):
        raise ArithmeticError("missing center")
    state = sol.y_events[0][0]
    z = state[:3] * unit
    speeds = state[3:] / z
    defect = dims @ (curvature / z**2 + speeds**2) - (sum(dims) - 1) * lam
    assert abs(defect) < 2e-7 * lam**2
    return z, speeds, sol.t_events[0][0] * unit


def shot(k, d, p, initial, accuracy):
    v = d + 1
    ell = d + 2

    def mismatch(params, full=False):
        A, s, delta = exp(params[0]), exp(params[1]), params[2]
        left, hl, tl = center(k, d, 1, (A, 0.0, p), accuracy)
        b = sqrt((d - 1) / v) * s * exp(2 * delta / ell)
        c = s / sqrt(v) * exp(-d * delta / ell)
        right, hr, tr = center(k, d, 0, (0.0, b, c), accuracy)
        dz = np.log(left / right)
        vel = hl + hr
        eq = (dz[0] - dz[2], dz[1] - dz[2], (d * vel[1] + 2 * vel[2]) / ell)
        return (vel[1] - vel[2], A, s, delta, tl, tr) if full else eq

    ans = root(mismatch, initial, tol=3e-10)
    if max(abs(np.array(mismatch(ans.x)))) > 3e-9:
        raise ArithmeticError((k, d, p, ans.message))
    return ans.x, mismatch(ans.x, True)


def close_examples(k, d, accuracy):
    # Solve all four matching conditions, starting from the singular-reference caps.
    from scipy.optimize import brentq

    phase = sqrt((d + 1) * (7 - d)) / 2
    scale = exp(-pi / phase)
    left_log, right_log = log(0.025), log(0.025) - 3.2 * pi / phase
    last = np.zeros(3)
    poles = []
    prior = None
    for logp in np.linspace(left_log, right_log, 28):
        p = exp(logp)
        last, details = shot(k, d, p, last, accuracy)
        residual = details[0]
        if prior is not None and prior[1] * residual < 0:

            def scalar(q):
                return shot(k, d, exp(q), last, accuracy)[1][0]

            q = brentq(scalar, logp, prior[0], xtol=5e-11)
            _, data = shot(k, d, exp(q), last, accuracy)
            poles.append(exp(q))
            print(
                f"  p={exp(q):.11g}, A={data[1]:.10g}, other-end r={data[2]:.10g}, w={data[3]:.8g}, residual={data[0]:.3g}"
            )
        prior = (logp, residual)
    ratios = np.array(poles[1:]) / np.array(poles[:-1])
    print("  consecutive ratios", ratios, "asymptotic", scale)
    assert len(poles) >= 3 and max(abs(ratios / scale - 1)) < 0.10
    return np.array(poles)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--refined", action="store_true")
    args = parser.parse_args()
    exact_checks()
    for k, d in [(1, 2), (2, 3)]:
        print(f"Independent mean-curvature-section shooting k={k}, d={d} (floating point)")
        close_examples(k, d, 1e-12 if args.refined else 1e-11)

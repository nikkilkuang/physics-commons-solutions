"""Test the diagonal endpoint map of (J5) in proper distance.

The closed form on the collapsing-circle family also detects the section at
which the two matching coordinates lose rank. All ODE comparisons are
floating point, independent of the degree argument in the manuscript.
"""

import math
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def cap_data(k, ell, incoming, radius, section, max_step):
    # z is the collapsing radius and b is the surviving one, from either end.
    e, m = (ell, k) if incoming else (k, ell)
    lam = e + m
    eps = 3e-5
    b2 = ((m - 1) / radius - lam * radius) / (e + 1)
    z3 = -(lam + m * b2 / radius) / e
    initial = [eps + z3 * eps**3 / 6, 1 + z3 * eps**2 / 2, radius + b2 * eps**2 / 2, b2 * eps]

    def rhs(t, data):
        z, zp, b, bp = data
        return [
            zp,
            (e - 1) * (1 - zp) * (1 + zp) / z - m * zp * bp / b - lam * z,
            bp,
            (m - 1) * (1 - bp) * (1 + bp) / b - e * zp * bp / z - lam * b,
        ]

    def cut(t, data):
        return data[0 if incoming else 2] - section

    cut.terminal = True
    cut.direction = 1 if incoming else -1
    result = solve_ivp(
        rhs,
        (eps, 2),
        initial,
        method="DOP853",
        events=cut,
        rtol=2e-12,
        atol=3e-14,
        max_step=max_step,
    )
    if not result.success or len(result.t_events[0]) != 1:
        raise ArithmeticError("A perturbed cap did not reach the chosen section")
    z, zp, b, bp = result.y_events[0][0]
    A, Ap, rp = (b, bp, zp) if incoming else (z, zp, bp)
    return np.array([math.log(A), section * Ap / (rp * A)])


def match_columns(k, ell, r, step, increment):
    derivatives = []
    for incoming in (True, False):
        plus, minus = [
            cap_data(k, ell, incoming, 1 + sign * increment, r, step) for sign in (1, -1)
        ]
        column = (plus - minus) / (2 * increment)
        derivatives.append(column if incoming else -column)
    return np.column_stack(derivatives)


def circle_derivation():
    r, s, ell, B = sp.symbols("r s ell B", positive=True)
    F = 1 - r**2 + B * r ** (1 - ell)
    # A=C sqrt(F) and dr/dt=sqrt(F). These are the two independent Einstein rates.
    assert sp.simplify(sp.diff(F, r, 2) / 2 + ell * sp.diff(F, r) / (2 * r) + ell + 1) == 0
    assert sp.simplify((ell - 1) * (1 - F) / r**2 - sp.diff(F, r) / r - (ell + 1)) == 0
    mass = (s**2 - 1) * s ** (ell - 1)
    assert sp.simplify(F.subs({B: mass, r: s}, simultaneous=True)) == 0
    C = -2 / sp.diff(F, r).subs({B: mass, r: s}, simultaneous=True)
    log_variation = sp.factor(
        (sp.diff(C, s) / C + sp.diff(F.subs(B, mass), s) / (2 * F.subs(B, mass))).subs(s, 1)
    )
    determinant = -r * sp.diff(log_variation, r)
    exact = r ** (1 - ell) * ((ell - 1) - (ell + 1) * r**2) / (1 - r**2) ** 2
    assert sp.simplify(determinant - exact) == 0
    assert sp.simplify(log_variation + ell - r ** (1 - ell) / (1 - r**2)) == 0
    print("Exact collapsing-circle determinant and both Einstein rates verified.")


def main():
    circle_derivation()
    for k, ell in [(1, 4), (2, 5), (4, 8)]:
        for r in (0.45, 0.58):
            reference = np.array([math.log1p(-r * r) / 2, -r * r / (1 - r * r)])
            for incoming in (True, False):
                np.testing.assert_allclose(
                    cap_data(k, ell, incoming, 1, r, 0.025), reference, rtol=0, atol=3e-10
                )
            matrices = [
                match_columns(k, ell, r, step, h)
                for step, h in [(0.05, 1e-5), (0.025, 5e-6), (0.0125, 2.5e-6)]
            ]
            # Richardson extrapolation removes the leading finite-difference error.
            coarse = (4 * matrices[1] - matrices[0]) / 3
            fine = (4 * matrices[2] - matrices[1]) / 3
            np.testing.assert_allclose(coarse, fine, rtol=6e-6, atol=3e-7)
            det = np.linalg.det(fine)
            assert abs(det) > 0.2
            if k == 1:
                analytic = np.array(
                    [
                        [1, ell - r ** (1 - ell) / (1 - r * r)],
                        [0, r ** (1 - ell) * ((ell - 1) - (ell + 1) * r * r) / (1 - r * r) ** 2],
                    ]
                )
                np.testing.assert_allclose(fine, analytic, rtol=3e-7, atol=2e-7)
            print(
                f"k={k}, ell={ell}, r={r:.2f}, difference columns {fine.T.tolist()}, "
                f"determinants {np.linalg.det(coarse):.9g}, {det:.9g}"
            )
    r = math.sqrt(3 / 5)
    singular = match_columns(1, 4, r, 0.0125, 2.5e-6)
    assert abs(np.linalg.det(singular)) < 2e-6
    print(f"Singular-section control k=1, ell=4, r=sqrt(3/5): det={np.linalg.det(singular):.3g}")


if __name__ == "__main__":
    main()

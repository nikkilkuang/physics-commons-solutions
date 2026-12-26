"""Exact exterior sign tests on two nonextremal balanced rings of velocity ratio two."""

import argparse
from fractions import Fraction as Q
from itertools import product
from math import comb


def parameters(r):
    """r = sqrt(nu). Return t and u^2 on the physical velocity-ratio-two curve."""
    t = r * (2 - r) / (1 - 2 * r)
    u2 = r**2 / t
    assert 0 < t < 1 and 0 < u2 < 1
    assert t * (1 + u2)**2 == 4 * u2 * (1 + t)**2
    return t, u2


def separated(r, t, u2, w):
    """Return G(z) and the two Durkee level numerators at w = u*z."""
    nu = r**2
    z2 = w**2 / u2
    lz = (1 + t) * w
    l2 = u2 * (1 + t)**2
    alpha = nu * (1 - z2) * (
        -(1 + l2) - nu * (1 - nu) + lz * (2 - 3 * nu) - (1 - l2) * z2
    )
    beta = (1 + l2 + lz * (1 + (1 - nu)**2) - nu * z2 * (2 * l2 + nu * (1 - nu))
            - lz * nu**2 * z2 * (3 - 2 * nu) - nu**2 * z2**2 * (1 - l2 + nu * (1 - nu)))
    gamma = r * (1 - z2) * (l2 - lz * (1 - nu**2) - l2 * nu * z2)
    g = (1 - z2) * (1 + w) * (1 + t * w)
    return g, beta - 4 * gamma - 4 * alpha, alpha + 4 * gamma - 4 * beta


def gram_numerator(r, t, u2, X, Y):
    """PS (1)–(3), with the common factors removed from F and J."""
    nu = r**2
    l2 = u2 * (1 + t)**2

    def f(a, b):
        a2, b2 = a**2 / u2, b**2 / u2
        la, lb = (1 + t) * a, (1 + t) * b
        ga = (1 - a2) * (1 + la + nu * a2)
        gb = (1 - b2) * (1 + lb + nu * b2)
        base = ((1 - nu)**2 - l2) * (1 + nu)
        first = ga * (1 - b2) * (base + lb * (1 - l2 + 2 * nu - 3 * nu**2))
        second = gb * (
            2 * l2 + la * ((1 - nu)**2 + l2) + a2 * base
            + la * a2 * (1 - l2 - 3 * nu**2 + 2 * nu**3)
            - a2**2 * (1 - nu) * nu * (-1 + l2 + nu**2)
        )
        return first + second

    j = (1 - X**2 / u2) * (1 - Y**2 / u2) * r * (1 + t) * (X - Y) * (
        1 + l2 - nu**2 + 2 * nu * (1 + t) * (X + Y)
        - X * Y / u2 * nu * (1 - l2 - nu**2)
    )
    return f(X, Y) + 4 * j - 4 * f(Y, X)


def polynomial(coefficients, w):
    return sum(a * w**i for i, a in enumerate(coefficients))


def bernstein(coefficients, low, high):
    degree = len(coefficients) - 1
    powers = [
        (high - low)**i * sum(comb(j, i) * coefficients[j] * low**(j - i)
                              for j in range(i, degree + 1))
        for i in range(degree + 1)
    ]
    return [sum(Q(comb(j, i), comb(degree, i)) * powers[i] for i in range(j + 1))
            for j in range(degree + 1)]


def main():
    # The cleared bivariate numerator has degree at most four in either variable.
    # Five exact nodes in each direction therefore check its polynomial identity.
    nodes = tuple(Q(i, 2) for i in range(-2, 3))
    for r in (Q(1, 5), Q(4, 15)):
        t, u2 = parameters(r)
        for X, Y in product(nodes, repeat=2):
            gx, bx, _ = separated(r, t, u2, X)
            gy, _, by = separated(r, t, u2, Y)
            assert gram_numerator(r, t, u2, X, Y) == gy * bx + gx * by
    print("Original PS Gram and separated numerators agree as bidegree-(4,4) polynomials on both seeds.")

    r = Q(1, 5)
    t, u2 = parameters(r)
    assert (t, u2) == (Q(3, 5), Q(1, 15))
    angular = (7481, 41768, 183960, 92328, -385281)
    radial = (60089, 131439, 52521, -50049)
    level = Q(13, 16)
    for w in nodes:
        g, bx, by = separated(r, t, u2, w)
        d = (1 - r**2)**2 * g
        assert polynomial(angular, w) == 15625 * (bx - level * d)
        assert (1 + w) * polynomial(radial, w) == -15625 * (by + level * d)

    assert Q(1, 4)**2 < u2 < Q(4, 15)**2
    lower_x = min(bernstein(angular, -Q(4, 15), Q(4, 15)))
    lower_y = min(bernstein(radial, -Q(1), -Q(1, 4)))
    assert (lower_x, lower_y) == (Q(6593521, 5625), Q(565, 2))
    upper_d = (1 - r**2)**2 * (1 + Q(4, 15)) * (1 + t * Q(4, 15))
    assert upper_d < Q(3, 2) and lower_x / (15625 * upper_d) > Q(1, 20)
    print(f"Scaled angular and radial Bernstein minima at t=3/5: {lower_x}, {lower_y}.")
    print("Whole free exterior at t=3/5: Lambda P > 1/20.")

    r = Q(4, 15)
    t, u2 = parameters(r)
    assert (t, u2) == (Q(104, 105), Q(14, 195))
    X, Y = Q(0), -Q(3, 4)
    assert u2 < Y**2 < 1
    gx, bx, _ = separated(r, t, u2, X)
    gy, _, by = separated(r, t, u2, Y)
    nu = r**2
    phase = (bx / gx + by / gy) / (1 - nu)**2
    assert phase == gram_numerator(r, t, u2, X, Y) / ((1 - nu)**2 * gx * gy)
    h = 1 + u2 * (1 + t)**2 - nu**2 + 2 * nu * (1 + t) * Y
    meridional_factor = 2 * h / ((1 - nu)**2 * Y**2 / u2)
    assert phase == -Q(2775073, 40303575) < -Q(1, 20)
    assert phase / meridional_factor == -Q(7539873341, 34570224960)
    print(f"At t=104/105, x=0, uy=-3/4: Lambda P = {phase}, P = {phase / meridional_factor} at unit PS scale.")


def check_cht_and_sturm():
    """Optional independent tests in the original CHT metric and with Sturm sequences."""
    import mpmath as mp
    import sympy as sp
    from check_ring_rod_flux import cht_metric

    w = sp.symbols("w")
    angular = 7481 + 41768*w + 183960*w**2 + 92328*w**3 - 385281*w**4
    radial = 60089 + 131439*w + 52521*w**2 - 50049*w**3
    for p, lo, hi in ((angular - 1172, -sp.Rational(4, 15), sp.Rational(4, 15)),
                      (radial - 282, -1, -sp.Rational(1, 4))):
        poly = sp.Poly(p, w)
        assert poly.count_roots(lo, hi) == 0 and poly.eval(lo) > 0
    print("Independent Sturm lower-bound tests: zero roots on each enclosing interval.")

    mp.mp.dps = 100
    k = mp.matrix([0, 2, -1])
    axial = mp.matrix([0, 1, 2])
    eps = mp.mpf("1e-16")
    for r in (mp.mpf(1)/5, mp.mpf(4)/15):
        t = r * (2 - r) / (1 - 2*r)
        u = r / mp.sqrt(t)
        cht = (u, u*t, 2*u/(1 + u*u), mp.mpf(1))

        def physical(x, y):
            g, meridional, _, _ = cht_metric(x, y, *cht)
            p = (k.T * mp.lu_solve(g, k))[0]
            det = g[0, 0] * (axial.T * g * axial)[0] - (g[0, :] * axial)[0]**2
            return p, meridional*p, det

        if r < mp.mpf(1)/4:
            samples = [physical(x, y) for x in (-1 + eps, 0, 1 - eps)
                       for y in (-1/u + eps, -3/(4*u), -1 - eps)]
            assert all(v > mp.mpf(1)/20 and d < 0 for _, v, d in samples)
            print("CHT nine-point minimum of Lambda P:", mp.nstr(min(v for _, v, _ in samples), 18))
        else:
            p, v, det = physical(0, -3/(4*u))
            error = max(abs(p + mp.mpf(7539873341)/34570224960),
                        abs(v + mp.mpf(2775073)/40303575))
            assert det > 0 and error < mp.mpf("1e-96")
            print("CHT negative-point maximum absolute discrepancy:", mp.nstr(error, 8))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cross-check", action="store_true", help="also run the SymPy and CHT comparisons")
    args = parser.parse_args()
    main()
    if args.cross_check:
        check_cht_and_sturm()

"""Invert physical homogeneous horizon flux densities, and check spherical cover bounds."""

from itertools import combinations

import mpmath as mp
import sympy as sp

from check_nonspherical_inverse import surface_flux
from check_page_area import direct_quadrature


def pairs(values):
    return sum(a * b for a, b in combinations(values, 2))


def exact_identities():
    x, y, delta, beta = sp.symbols("x y delta beta", positive=True)
    fields = [x, y, 1 / (x * y)]
    total = sum(fields)
    curvature = delta**2 + total**2 - 4 * pairs(fields)
    q = [beta * (curvature / f + 2 * (total - 2 * f)) for f in fields]
    volume = 2 * beta * delta
    z = [(total - 2 * f) / delta for f in fields]
    for i in range(3):
        u, w = z[(i + 1) % 3], z[(i + 2) % 3]
        assert sp.factor(q[i] * (u + w) - volume * (1 - u * w)) == 0
    assert sp.factor(curvature - delta**2 * (1 - pairs(z))) == 0
    assert sp.factor(pairs(q) - volume**2 - beta**2 * curvature * (8 + curvature * total)) == 0
    f = sp.symbols("h1 h2 h3", real=True)
    A, degree = sp.symbols("A d", positive=True)
    S, P, R = sum(f), pairs(f), sp.prod(f)
    Q = sp.prod(1 + degree * (v + w) for v, w in combinations(f, 2))
    lhs = 1 + degree * S + degree**2 * (P - A) / 2
    bound = (P - A)**2 * degree**2 + 4 * (R - S * A) * degree - 4 * A
    assert sp.expand(4 * (lhs**2 - Q) - degree**2 * bound) == 0
    assert sp.expand((R - S * A)**2 + A * (P - A)**2 - sp.prod(t*t + A for t in f)) == 0
    # A real counterexample to using just the sign of the area deficit.
    ds = sp.sqrt(3) / 3
    flux = [(-sp.Rational(8, 3) + 2) / (2 * ds)] * 3
    assert sum(flux) < 0 and pairs(flux) == 1


def recover(charges, volume):
    # atan2 picks the unique endpoint-safe inverse of cot on (0, pi).
    angle = [mp.atan2(volume, -q) for q in charges]
    theta = [sum(angle) / 2 - a for a in angle]
    if min(theta) <= 0:
        raise ValueError("angle triangle inequality")
    cot = [mp.cot(t) for t in theta]
    denominators = [cot[(i + 1) % 3] + cot[(i + 2) % 3] for i in range(3)]
    delta = 2 / mp.root(mp.fprod(denominators), 3)
    fields = [delta * value / 2 for value in denominators]
    curvature = delta**2 * (1 - pairs(cot))
    return fields, delta, curvature, angle


def volume_number(charges, volume):
    area2 = volume**2
    radius = mp.sqrt(mp.fprod(q*q + area2 for q in charges))
    return 2 * area2 / (radius + mp.fprod(charges) - area2 * sum(charges))


def homogeneous_checks():
    worst = mp.mpf(0)
    labels = []
    for field_inputs, electric, kind, discrete in [
        (("1", "1"), "2", "sphere", 1),
        (("2", "1"), mp.sqrt(3), "sphere", 5),
        ((".97", "1.21"), "2.1", "sphere", 7),
        (("1", "1"), 1 / mp.sqrt(3), "hyperbolic", (1, -2)),
        (("1", "1"), "1.6", "hyperbolic", (3, -4)),
        ((".84", "1.13"), ".53", "hyperbolic", (5, -6)),
        ((".8", "1.1"), None, "Nil", 2),
    ]:
        fields = list(map(mp.mpf, field_inputs))
        fields.append(1 / mp.fprod(fields))
        k0 = sum(fields)**2 - 4 * pairs(fields)
        delta = mp.sqrt(-k0) if electric is None else mp.mpf(electric)
        k = 0 if electric is None else delta**2 + k0
        if kind == "sphere":
            assert k > 0
            U = [1 + 4 / (k * f) for f in fields]
            spin = 1 / (sum(U) - 2)
            scalar_params = [3 * spin * u - 1 - 2 * spin for u in U]
            covered, charge_vector, _, _ = direct_quadrature(spin, spin, scalar_params, 36)
            charges = [q / discrete for q in charge_vector]
            volume = covered / discrete
            target = mp.mpf(discrete)
        else:
            if kind == "Nil":
                base_area, e = mp.mpf("2.73"), mp.mpf(discrete)
            else:
                e, chi = map(mp.mpf, discrete)
                assert k < 0
                base_area = 2 * mp.pi * chi / k
                target = 4 * e / chi**2
            length = delta * base_area / e
            charges, _ = surface_flux(fields, delta, k, base_area, length)
            volume = length * base_area / (2 * mp.pi**2)
        observed, electric_out, curvature_out, angle = recover(charges, volume)
        errors = [abs(a - b) / (1 + abs(b)) for a, b in zip(observed, fields)]
        errors.extend([abs(electric_out - delta) / (1 + delta), abs(curvature_out - k) / (1 + abs(k))])
        if kind == "Nil":
            errors.append(abs(sum(angle) - 2 * mp.pi))
        else:
            assert (sum(angle) > 2 * mp.pi) == (kind == "sphere")
            errors.append(abs(volume_number(charges, volume) / target - 1))
        labels.append((kind, len([q for q in charges if q < 0])))
        worst = max(worst, *errors)
    return worst, labels


def cover_sequence(charges, volume):
    A = volume**2
    S, P = sum(charges), pairs(charges)
    lower = volume_number(charges, volume)
    start = max(1, int(mp.ceil(lower)))
    if start > 1:
        test = start - 1
        F = (P - A)**2 * test**2 + 4 * (mp.fprod(charges) - S * A) * test - 4 * A
        assert F < 0
    worst = mp.mpf(0)
    for d in (start, start + 1, start + 12):
        p12, p13, p23 = [1 + d * (u + w) for u, w in combinations(charges, 2)]
        D = mp.sqrt(p12 * p13 * p23)
        U = [D / p23, D / p13, D / p12]
        total_spin = (d*d * (P - A) + 2 * (1 + d * S)) / D
        ratio = (total_spin + mp.sqrt(total_spin**2 - 4)) / 2
        c = 1 / (sum(U) - total_spin)
        a, b = c * ratio, c / ratio
        scalar_params = [3*c * u - 1 - a - b for u in U]
        assert 0 < a < 1 and 0 < b < 1 and min(U) > ratio
        covered_volume, flux, _, _ = direct_quadrature(a, b, scalar_params, 60)
        worst = max(worst, abs(covered_volume / d - volume),
                    *(abs(q / d - h) for q, h in zip(flux, charges)))
    return lower, worst


if __name__ == "__main__":
    mp.mp.dps = 78
    exact_identities()
    maximum, signs = homogeneous_checks()
    assert maximum < mp.mpf("1e-52")
    print("Exact flux-angle, signed curvature, cover polynomial and discriminant identities passed.")
    print("Independent field/degree recovery on seven cuts, maximum scaled discrepancy", mp.nstr(maximum, 9))
    print("Type and number of negative intrinsic charges in each test", signs)
    for h, volume in [(("1","1","1"), "1.5"), (("-.1",".7",".8"), ".57")]:
        lower, error = cover_sequence(list(map(mp.mpf, h)), mp.mpf(volume))
        assert error < mp.mpf("1e-30")
        print("Spherical cover threshold", mp.nstr(lower, 12), "three 5D integral recovery errors bounded by", mp.nstr(error, 9))

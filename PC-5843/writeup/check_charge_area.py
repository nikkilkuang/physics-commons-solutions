"""Charge and area identities on spherical, Nil, and hyperbolic horizon cuts."""

from itertools import combinations

import mpmath as mp
import sympy as sp

from check_nonspherical_inverse import surface_flux
from check_page_area import direct_quadrature


def pairs(entries):
    return sum(a * b for a, b in combinations(entries, 2))


def model_charges(w):
    return [
        x + (x * (y + z) - y * z) / 2
        for x, y, z in (w, (w[1], w[2], w[0]), (w[2], w[0], w[1]))
    ]


def equal_spin_area_squared(w):
    return (1 + sum(w)) * w[0] * w[1] * w[2] - pairs(w) ** 2 / 4


def algebra():
    v = list(sp.symbols("v1 v2 v3", positive=True))
    w = [entry - 1 for entry in v]
    h = model_charges(w)
    ceiling = equal_spin_area_squared(w)
    D = sp.prod(v)
    assert sp.expand(ceiling - pairs(h) - 2 * (1 + sum(h)) + 2 * D) == 0
    assert sp.expand(D - (1 + sum(h)) - pairs(w) / 2 - sp.prod(w)) == 0
    for i, vi in enumerate(v):
        u, z = v[(i + 1) % 3], v[(i + 2) % 3]
        at_axis = ceiling - D * (vi + 1 / vi - 2)
        assert sp.factor(at_axis + (u * z + 1 - vi * (u + z)) ** 2 / 4) == 0
    # This relation rules out V_i=1 even if the charges themselves vary in a limit.
    assert sp.factor(ceiling.subs(v[0], 1) + (v[1] - 1) ** 2 * (v[2] - 1) ** 2 / 4) == 0

    x, y, curv, beta = sp.symbols("x y K beta", nonzero=True)
    scalars = [x, y, 1 / (x * y)]
    total = sum(scalars)
    delta2 = curv - total**2 + 4 * pairs(scalars)
    weights = [4 / (curv * value) for value in scalars]
    assert sp.factor(equal_spin_area_squared(weights) - 64 * delta2 / curv**4) == 0
    charges = [beta * (curv / value + 2 * (total - 2 * value)) for value in scalars]
    for hi, ti in zip(charges, model_charges(weights)):
        assert sp.factor(ti - 4 * hi / (beta * curv**2)) == 0
    nil_area2 = (4 * beta**2 * delta2).subs(curv, 0)
    assert sp.factor(nil_area2 - pairs(charges).subs(curv, 0)) == 0

    t = sp.Symbol("t")
    field = sp.QQ.algebraic_field(sp.sqrt(3))
    assert sp.Poly(t**3 - 2, t, domain=field).is_irreducible
    ref = sp.sqrt(1 + 2 * sp.sqrt(3)) - 1
    assert ref > 1 and equal_spin_area_squared([ref] * 3) > sp.Rational(7, 4)
    assert 2 < sp.Rational(7, 4) ** 3


def nonspherical_geometry():
    # Compute the charges by differentiating the original 5D metric and gauge
    # potentials in a regular patch. The quotient volume uses the fibration.
    worst = mp.mpf(0)
    for first, second, delta_in, e0, chi0 in [
        ("1", "1", "1", "1", "-1"),
        ("1", "1", ".2", ".6", "-.25"),
        ("1.3", ".83", ".79", ".16", "-.23"),
        (".69", "1.15", "1.14", "1.2", "-.75"),
        ("1", "1", None, ".7", "0"),
        ("1.12", ".79", None, ".3", "0"),
    ]:
        scalars = [mp.mpf(first), mp.mpf(second)]
        scalars.append(1 / mp.fprod(scalars))
        e, chi = mp.mpf(e0), mp.mpf(chi0)
        k0 = sum(scalars) ** 2 - 4 * pairs(scalars)
        if delta_in is None:
            curv = mp.mpf(0)
            delta = mp.sqrt(-k0)
            base_area = mp.mpf("4.127")
        else:
            delta = mp.mpf(delta_in)
            curv = delta**2 + k0
            assert curv < 0
            base_area = 2 * mp.pi * chi / curv
        length = delta * base_area / e
        h, _ = surface_flux(scalars, delta, curv, base_area, length)
        direct = (length * base_area / (2 * mp.pi**2)) ** 2
        if curv:
            lam = 4 * e / chi**2
            scaled = [lam * q for q in h]
            Z = mp.fprod(1 + u + v for u, v in combinations(scaled, 2))
            degree_two = (pairs(scaled) + 2 * (1 + sum(scaled) + mp.sqrt(Z))) / lam**2
            wrong_sign = degree_two - 4 * mp.sqrt(Z) / lam**2
            assert abs(wrong_sign - direct) > mp.mpf("1e-6")
        else:
            degree_two = pairs(h)
        worst = max(worst, abs(direct - degree_two) / (1 + abs(direct)))
    return worst


def check_spherical_geometry():
    # Integrate electric fluxes and the volume density on the cover. Include a
    # simulated free degree-five quotient in the measured area normalization.
    worst = mp.mpf(0)
    a = mp.mpf(5) / 17
    b = mp.mpf(8) / 17
    k = [mp.mpf(1) / 20, -mp.mpf(1) / 9]
    k.append(-sum(k))
    for aa, bb, d in [(a, b, 1), (b, a, 5)]:
        normalized_volume, flux, _, _ = direct_quadrature(aa, bb, k, 36)
        h = list(flux)
        Z = mp.fprod(1 + qi + qj for qi, qj in combinations(h, 2))
        X = mp.sqrt(Z * aa / bb)
        area2 = (normalized_volume / d) ** 2
        equation = d**2 * area2 - (pairs(h) + 2 * (1 + sum(h)) - X - Z / X)
        worst = max(worst, abs(equation))
        assert area2 < pairs(h) / d**2
    return worst


if __name__ == "__main__":
    algebra()
    print("Exact model area, all three endpoint squares, Nil and negative-curvature formulas, cubic field test passed.")
    mp.mp.dps = 70
    error_homogeneous = nonspherical_geometry()
    error_sphere = check_spherical_geometry()
    assert error_homogeneous < mp.mpf("1e-55") and error_sphere < mp.mpf("1e-33")
    print("Six homogeneous 5D flux checks, maximum scaled area-square error", mp.nstr(error_homogeneous, 9))
    print("Two direct angular integrations, maximum covered area-square error", mp.nstr(error_sphere, 9))

"""Exact zonal calculation in toric logarithmic coordinates, independent of the complex-wave test."""

from fractions import Fraction

import numpy as np
import sympy as sp
from sympy.polys.matrices import DomainMatrix


charge_symbol = sp.Symbol("e")
polynomial = sp.Poly(691924509375*charge_symbol**4+64294134784825*charge_symbol**2
                     -5159326816432, charge_symbol, domain=sp.QQ)
field = sp.QQ.alg_field_from_poly(polynomial, "e", root_index=1)
a, e = field.one/5, field.unit


def hessian(d, h, spin=a):
    """Highest polar coefficient of two log-coordinate derivatives of x^d eta^h."""
    m = d-spin*h
    return np.array([[d*d, d*m], [d*m, m*(m-spin)]], dtype=object)


def adjugate(A):
    return np.array([[A[1, 1], -A[0, 1]], [-A[1, 0], A[0, 0]]], dtype=object)


def product(A, B):
    """Matrix product in the amplitude series modulo its third power."""
    return [sum((A[i] @ B[k-i] for i in range(k+1)), A[0]*0) for k in range(3)]


def determinant_series(A):
    return [sum(A[i][0, 0]*A[k-i][1, 1]-A[i][0, 1]*A[k-i][1, 0]
                for i in range(k+1)) for k in range(3)]


def scalar_times_matrix(s, A):
    return [sum((A[k-i]*s[i] for i in range(k+1)), A[0]*0) for k in range(3)]


def full_rows(n, j, first, second, *, domain=field, spin=a, centered=None):
    """Metric and first two Maxwell rows for the normalized highest polar monomials."""
    identity = np.array([[domain.one, domain.zero], [domain.zero, domain.one]], dtype=object)
    if centered is None:
        centered = [e/6, domain.zero, -e/6]

    def scalar_hessian(coeffs, radial_weight):
        return [hessian(radial_weight+k*n, k*j, spin)*coeffs[k] for k in range(3)]

    def gradient(coeffs, radial_weight):
        ans = []
        for k, coeff in enumerate(coeffs):
            d = radial_weight+k*n
            ans.append(np.array([[coeff*d], [coeff*(d-spin*k*j)]], dtype=object))
        return ans

    metric = scalar_hessian([domain.one, first[0], second[0]], 1)
    volume = determinant_series(metric)
    reciprocal = [domain.one/volume[0], -volume[1]/volume[0]**2,
                  volume[1]**2/volume[0]**3-volume[2]/volume[0]**2]
    inverse = scalar_times_matrix(reciprocal, [adjugate(A) for A in metric])
    log_volume = [domain.zero, volume[1]/volume[0],
                  volume[2]/volume[0]-(volume[1]/volume[0])**2/2]
    rho = [A*(-domain.one/2) for A in scalar_hessian(log_volume, 0)]
    # The unnormalized determinant also carries x^2 eta^2.
    rho[0][1, 1] += spin*(1-spin)
    ricci = product(inverse, rho)
    scalar = [2*A.trace() for A in ricci]
    dd_scalar = product(inverse, scalar_hessian(scalar, -1))
    w = [A.trace()/2-8*b/3 for A, b in zip(dd_scalar, determinant_series(ricci))]
    lap_w = product(inverse, scalar_hessian(w, -2))
    coupling = product(ricci, dd_scalar)
    grad = gradient(scalar, -1)
    # The usual matrix product has a different output size in these two contractions.
    raised = [sum((inverse[i] @ grad[k-i] for i in range(k+1)), grad[0]*0)
              for k in range(3)]
    grad_squared = [sum((grad[i].T @ raised[k-i])[0, 0] for i in range(k+1))
                    for k in range(3)]
    minimal = [(A+B).trace()+g/2 for A, B, g in zip(lap_w, coupling, grad_squared)]

    def species(coeffs):
        return [coeffs[1], coeffs[2], -coeffs[1]-coeffs[2]]

    tensors = []
    determinants = []
    raw_maxwell = []
    for c, p, t in zip(centered, species(first), species(second)):
        magnetic = scalar_hessian([domain.zero, p, t], 0)
        magnetic[0][1, 1] = -spin*c
        N = product(inverse, magnetic)
        det_N = determinant_series(N)
        traces = [A.trace() for A in N]
        lap = product(inverse, scalar_hessian(traces, -1))
        ricci_field = product(ricci, N)
        wedge = [sum(ricci[i].trace()*traces[k-i] for i in range(k+1))
                 -ricci_field[k].trace() for k in range(3)]
        raw_maxwell.append([lap[k].trace()-2*wedge[k]/3+4*det_N[k] for k in range(3)])
        determinants.append(det_N)
        half = [value/2 for value in traces]
        T = scalar_times_matrix(half, [A-identity*s for A, s in zip(N, half)])
        tensors.append([A-identity*(d/6) for A, d in zip(T, det_N)])

    total = [sum((tensor[k] for tensor in tensors), identity*0) for k in range(3)]
    density = scalar_times_matrix(volume, product(total, inverse))
    twice_differentiated = []
    for k in range(3):
        coeff = domain.zero
        for i in range(2):
            for h in range(2):
                powers = hessian(-1+k*n, 2-i-h+k*j, spin)
                coeff += powers[i, h]*density[k][i, h]
        twice_differentiated.append(coeff)
    stress = [sum(reciprocal[i]*twice_differentiated[k-i] for i in range(k+1))
              for k in range(3)]
    rows = []
    for k in range(3):
        shift = 4*sum(d[k] for d in determinants)/3
        rows.append([-2*minimal[k]+48*stress[k],
                     raw_maxwell[0][k]-shift, raw_maxwell[1][k]-shift])
    return rows


def solve(matrix, target):
    size = len(target)
    A = DomainMatrix(matrix, (size, size), field)
    rhs = DomainMatrix([[v] for v in target], (size, 1), field)
    return [row[0] for row in (A.inv()*rhs).to_list()]


def enclosure(value, elo, ehi):
    lo = hi = Fraction(0)
    for coefficient in value.to_list():
        ends = [lo*elo, lo*ehi, hi*elo, hi*ehi]
        shift = Fraction(int(coefficient.numerator), int(coefficient.denominator))
        lo, hi = min(ends)+shift, max(ends)+shift
    return lo, hi


def prove_coefficients():
    assert polynomial.is_irreducible
    n, j = 33, 71
    zero = [field.zero]*3
    basis = [[field.one if i == h else field.zero for i in range(3)] for h in range(3)]
    columns = [full_rows(n, j, vector, zero)[1] for vector in basis]
    first_order = list(map(list, zip(*columns)))
    pair = solve([row[1:] for row in first_order[1:]], [-row[0] for row in first_order[1:]])
    seed = [field.one, *pair]
    base, linear, source = full_rows(n, j, seed, zero)
    assert base == zero and linear == zero and source != zero
    columns = [full_rows(2*n, 2*j, vector, zero)[1] for vector in basis]
    second = solve(list(map(list, zip(*columns))), [-v for v in source])
    assert full_rows(n, j, seed, second) == [zero, zero, zero]

    elo, ehi = Fraction(1, 4), Fraction(3, 10)
    for _ in range(230):
        mid = (elo+ehi)/2
        if 691924509375*mid**4+64294134784825*mid**2 < 5159326816432:
            elo = mid
        else:
            ehi = mid
    values = [*second, -second[1]-second[2]]
    intervals = [enclosure(v, elo, ehi) for v in values]
    assert all(Fraction(0) <= hi-lo < Fraction(1, 10**45) for lo, hi in intervals)
    displayed = ["-80.402444673848306", "219.30390194638834",
                 "7.59366748278255", "-226.89756942917089"]
    for s, (lo, hi) in zip(displayed, intervals):
        assert max(abs(Fraction(s)-lo), abs(Fraction(s)-hi)) < Fraction(1, 10**14)
    print("In the quartic charge field the background, seed and all three corrected order-66 rows vanish exactly.")
    return intervals

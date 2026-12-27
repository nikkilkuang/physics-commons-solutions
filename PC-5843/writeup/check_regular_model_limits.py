"""Check the regular parameter boundary and observable rank used for smooth families."""

from itertools import combinations

import mpmath as mp
import sympy as sp

from check_page_area import direct_quadrature


def charges(values):
    w = [t - 1 for t in values]
    return [x + (x * (y + z) - y * z) / 2
            for x, y, z in (w, (w[1], w[2], w[0]), (w[2], w[0], w[1]))]


def area_squared(values, ratio):
    w = [t - 1 for t in values]
    pair = sum(x * y for x, y in combinations(w, 2))
    prod_w = w[0] * w[1] * w[2]
    prod_u = values[0] * values[1] * values[2]
    return (1 + sum(w)) * prod_w - pair**2 / 4 - prod_u * (ratio + 1 / ratio - 2)


def exact():
    u = list(sp.symbols("u1 u2 u3", positive=True))
    s = sp.symbols("s", positive=True)
    flux = charges(u)
    area = area_squared(u, s)
    assert sp.factor(sp.Matrix(flux).jacobian(u).det() - sp.prod(u)) == 0
    det = sp.Matrix([*flux, area]).jacobian([*u, s]).det()
    assert sp.factor(det + sp.prod(u)**2 * (1 - s**-2)) == 0
    v = u[0]
    minimal = sp.Matrix([charges([v]*3)[0], area_squared([v]*3, s)]).jacobian([v, s]).det()
    assert sp.factor(minimal + v**4 * (1 - s**-2)) == 0
    assert sp.factor(area.diff(s, 2).subs(s, 1) + 2 * sp.prod(u)) == 0
    for i in range(3):
        j, k = (i + 1) % 3, (i + 2) % 3
        endpoint = area.subs(s, u[i])
        square = (u[j]*u[k] + 1 - u[i]*(u[j]+u[k]))**2
        assert sp.factor(4*endpoint + square) == 0


def physical_output(parameters):
    u, ratio = parameters[:3], parameters[3]
    c = 1 / (sum(u) - ratio - 1 / ratio)
    a, b = c * ratio, c / ratio
    shifted = [3 * c * ui - 1 - a - b for ui in u]
    assert 0 < b <= a < 1 and min(u) > ratio
    volume, flux, _, _ = direct_quadrature(a, b, shifted, 24)
    assert volume > 0
    return mp.matrix([*flux, volume**2])


def finite_difference():
    mp.mp.dps = 65
    parameters = list(map(mp.mpf, ("1.53", "1.61", "1.55", "1.11")))
    columns = []
    h = mp.mpf("1e-11")
    for index in range(4):
        plus, minus = parameters.copy(), parameters.copy()
        plus[index] += h
        minus[index] -= h
        columns.append((physical_output(plus) - physical_output(minus)) / (2*h))
    jacobian = mp.matrix([[columns[j][i] for j in range(4)] for i in range(4)])
    target = -mp.fprod(parameters[:3])**2 * (1 - 1/parameters[3]**2)
    relative = abs(mp.det(jacobian) / target - 1)
    assert relative < mp.mpf("1e-18")
    return relative


if __name__ == "__main__":
    exact()
    print("The STU and minimal Jacobians, equal-spin fold and all scalar-boundary squares agree exactly.")
    print("Independent 5D flux/volume finite-difference determinant, relative discrepancy", mp.nstr(finite_difference(), 9))

"""Symbolic radial operator and positive quadratic form for Hopf-neutral modes.

A dictionary maps i to the coefficient of x**(s+i) for a perturbation,
or of x**i for a background. All identities are polynomial identities.
"""
from collections import defaultdict

import sympy as sp


s, C, D, L = sp.symbols("s C D L")
q = 1-C
half = sp.Rational(1, 2)
one = {0: sp.S.One}


def add(*terms):
    result = defaultdict(int)
    for term in terms:
        for power, value in term.items():
            result[power] += value
    return result


def scale(term, factor):
    return {power: factor*value for power, value in term.items()}


def product(left, right):
    result = defaultdict(int)
    for i, a in left.items():
        for j, b in right.items():
            result[i+j] += a*b
    return result


def derivative(term, exponent=s):
    return {i-1: (exponent+i)*value for i, value in term.items()}


def complex_planes(term, exponent=s, angular=L):
    """The two diagonal components of dd^c in the background unitary frame."""
    vertical, horizontal = defaultdict(int), defaultdict(int)
    for power, value in term.items():
        n = exponent+power
        vertical[power-1] += C*n**2*value
        vertical[power] += D*n*(n+1)*value
        horizontal[power-1] += (C*n-angular)*value
        horizontal[power] += D*n*value
    return vertical, horizontal


def laplacian(term):
    return add(*complex_planes(term))


def contraction(first, second):
    return add(*(product(a, b) for a, b in zip(first, second)))


def curvature_linearization():
    radial_norm = {1: C, 2: D}
    a = {0: -3*D/2}
    b = {0: -3*D/2, -1: q}
    ricci = (a, b)
    scalar = {0: -6*D, -1: 2*q}
    W = {0: -6*D**2, -1: 3*D*q}
    scalar_planes = complex_planes(scalar, 0, 0)
    W_planes = complex_planes(W, 0, 0)
    metric_change = complex_planes(one)
    log_det_planes = complex_planes(add(*metric_change))
    ricci_change = tuple(add(scale(log, -half), scale(product(eigen, h), -1))
                         for log, eigen, h in zip(log_det_planes, ricci, metric_change))
    scalar_change = scale(add(*ricci_change), 2)
    W_change = add(scale(laplacian(scalar_change), half),
                   scale(contraction(scalar_planes, metric_change), -half),
                   scale(contraction((b, a), ricci_change), -sp.Rational(8, 3)))

    # Contracted Bianchi identity: Ric : Hess(R) + |dR|^2/2.
    inverse_metric_terms = tuple(add(change, scale(product(eigen, h), -1))
                                 for change, eigen, h in zip(ricci_change, ricci, metric_change))
    scalar_gradient = product(radial_norm, derivative(scalar, 0))
    divergence_change = add(contraction(ricci, complex_planes(scalar_change)),
                            contraction(scalar_planes, inverse_metric_terms),
                            product(scalar_gradient, derivative(scalar_change)),
                            scale(product(product(scalar_gradient, derivative(scalar, 0)),
                                          metric_change[0]), -half))
    physical = add(laplacian(W_change), scale(contraction(W_planes, metric_change), -1),
                   divergence_change)
    return [sp.expand(-2*physical[k-4]/D**k) for k in range(5)]


def radial_quadratic_form(powers):
    # x * (-2 delta P) = [Q H(Q p'')]'' for L=0.
    # The canceled expressions for b(Q p'')' and w(Q p'') avoid rational
    # functions of x. Q=x(C+Dx)^2. The test uses p=x^s with arbitrary s.
    Q = {1: C**2, 2: 2*C*D, 3: D**2}
    p2 = derivative(derivative(one))
    p3 = derivative(p2)
    u = product(Q, p2)
    bu_prime = scale(add(product({1: C, 2: 3*D}, p2),
                         product({2: C, 3: D}, p3)), 4*(C+2)/3)
    wu = scale(p2, 4*C*(C+2)/3)
    top = derivative(derivative(product({3: 1}, derivative(derivative(u)))))
    reduced = add(top, scale(derivative(bu_prime), -1), wu)
    actual = derivative(derivative(product(Q, reduced)))
    for k, poly in enumerate(powers):
        assert sp.expand(actual[k-3]-D**k*poly.subs(L, 0)) == 0


def angular_quadratic_form(powers):
    # Coefficient of |d_t^i v|^2 in row k. For rows 0,1,2 use
    # v=exp((k-2)t/2)*p. In row 3 keep p and weight exp(t).
    table = [
        [L**2*(L-2)**2, 2*C*L*(4*C**2+5*C*L+2*C+6*L**2-8*L)/3,
         2*C**2*L*(10*C+9*L+2)/3, 4*C**3*L],
        [L*(C**2+4*C*L+8*C+48*L**2-64*L)/48,
         L*(11*C**2+40*C*L+16*C+48*L**2-64*L)/12,
         C*L*(19*C+36*L+8)/3, 12*C**2*L],
        [0, 2*L*(9*L+2-2*C)/3, 2*L*(16*C+9*L+2)/3, 12*C*L],
        [0, 0, 8*L, 4*L],
    ]
    for k, row in enumerate(table):
        squared = -(s-1+sp.Rational(k, 2))**2 if k < 3 else -s*(s+1)
        from_energy = sum(value*squared**i for i, value in enumerate(row))
        assert sp.expand(powers[k]-powers[k].subs(L, 0)-from_energy) == 0
    assert powers[4].has(L) is False
    angular_excess = sp.expand(8*L*table[1][1]-(4*C*L/3)**2)
    positive_C, positive_L = sp.symbols("positive_C positive_L")
    expanded = sp.Poly(angular_excess.subs({C: 1+positive_C, L: 2+positive_L}),
                       positive_C, positive_L)
    assert all(coefficient > 0 for coefficient in expanded.coeffs())


def endpoints(powers):
    assert sp.factor(powers[4]-s**2*(s+2)**2*(s+1)**2*(s-1)*(s+3)) == 0
    assert sp.factor(powers[0].subs(s, 1)-L**2*(L-2)**2) == 0
    assert all(sp.factor(powers[k].subs(s, 1-k)) == 0 for k in range(1, 5))
    assert all(sp.factor(poly.subs({s: 1, L: 2})) == 0 for poly in powers)
    assert sp.factor(powers[0].subs(L, 2).diff(s, 2).subs(s, 1)) != 0
    v = C*s**2
    h = C*s-L
    d = v+h
    r = -(C*(s-1)*s-L)*d-2*q*h
    iz = -2*q*C*((2*s-1)*r+2*q*v)
    assert sp.factor((iz+8*q**2*C*s*v).subs(L, C*s*(s+1))) == 0
    assert sp.factor(iz.subs({s: 1, L: 2})) == 0
    assert sp.factor(iz.subs(L, 2).diff(s).subs(s, 1)-12*C**2*(C-1)) == 0
    # Scalar detectability tests against adverse singular modes and gauge.
    assert sp.factor(powers[0].subs({s: 0, L: 6, C: 2})) == -384
    eta, a, eps = sp.symbols("eta a eps")
    delta = 1-a-3*eps*eta
    angle = (1-eta**2)*(a+eps*eta)
    W_hor = 3*D/delta*(1+angle*(delta.diff(eta)/delta)**2)
    assert sp.factor(W_hor.diff(eps).subs(eps, 0)-9*D*eta/(1-a)**2) == 0
    print("Both endpoint polynomials, the obstruction at infinity and the physical "
          "dipole response and pure gauge mode agree exactly.")


if __name__ == "__main__":
    polys = curvature_linearization()
    radial_quadratic_form(polys)
    angular_quadratic_form(polys)
    endpoints(polys)
    print("All five radial polynomials match the positive energy decomposition "
          "identically in exponent, angular eigenvalue, radius scale and squashing.")

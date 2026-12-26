"""Independent checks of the axial Weyl criterion and its AdS continuation."""

from itertools import combinations, combinations_with_replacement, product

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.special import roots_legendre


Q = sp.Rational
r, c, u, v = sp.symbols("r c u v", real=True)
t, phi = sp.symbols("t phi", real=True)


def exact_zero(value):
    assert sp.simplify(sp.factor(value)) == 0, value


def metric_functions(radius, polar_sin_squared, spin, mass):
    p = polar_sin_squared
    width = 1 - spin**2*p
    sigma = radius**2 + spin**2*(1-p)/width
    total = radius**2 + spin**2
    delta = total*(1+radius**2) - 2*mass*radius
    common = width**2*sigma
    time_time = (-delta+p*spin**2*(1+radius**2)**2)/common
    time_phi_divided = spin*(delta-total*(1+radius**2))/common
    phi_phi_divided = (total**2-p*spin**2*delta)/common
    return time_time, time_phi_divided, phi_phi_divided, sigma/delta, sigma/width


def polar_metric(spin, mass):
    p = 1-c*c
    tt, mixed, axial, rr, angular = metric_functions(r, p, spin, mass)
    g = sp.diag(tt, rr, angular/p, axial*p)
    g[0, 3] = g[3, 0] = mixed*p
    return g.applyfunc(sp.cancel), (t, r, c, phi)


def cartesian_axis_jet(spin, mass):
    # u=sin(theta)cos(phi), v=sin(theta)sin(phi). Keep every derivative
    # of total transverse order <=2, including the metric cross terms.
    p = sp.symbols("p", real=True)
    tt, mixed, axial, rr, angular = metric_functions(r, p, spin, mass)

    def zeroth(value):
        return sp.factor(value.subs(p, 0))

    def first(value):
        return sp.factor(sp.diff(value, p).subs(p, 0))

    def radial_taylor(value):
        return zeroth(value) + (u*u+v*v)*first(value)

    coefficient = first(angular/(1-p) - axial)
    g = sp.diag(radial_taylor(tt), radial_taylor(rr),
                radial_taylor(axial) + coefficient*u*u,
                radial_taylor(axial) + coefficient*v*v)
    g[2, 3] = g[3, 2] = coefficient*u*v
    g[0, 2] = g[2, 0] = -zeroth(mixed)*v
    g[0, 3] = g[3, 0] = zeroth(mixed)*u
    return g, (t, r, u, v)


def curvature_at(g, coordinates, point, cosmological_constant=-3):
    """Contract the four-metric curvature directly, as exact two-form matrices."""
    dimension = range(4)
    pairs = list(combinations(dimension, 2))
    metric = g.subs(point)
    inverse = metric.inv()
    first = {}
    second = {}
    for i, j in combinations_with_replacement(dimension, 2):
        component = g[i, j]
        for k, coordinate in enumerate(coordinates):
            derivative = component.diff(coordinate)
            first[i, j, k] = first[j, i, k] = derivative.subs(point)
            for l in range(k, 4):
                value = derivative.diff(coordinates[l]).subs(point)
                for a, b in {(i, j), (j, i)}:
                    second[a, b, k, l] = second[a, b, l, k] = value

    gamma = {}
    for i, j, k in product(dimension, repeat=3):
        gamma[i, j, k] = (first[i, j, k]+first[i, k, j]-first[j, k, i])/2

    def gram(i, j, k, l):
        return sum(gamma[a, i, j]*inverse[a, b]*gamma[b, k, l]
                   for a, b in product(dimension, repeat=2))

    riemann = sp.zeros(6)
    for A, (i, j) in enumerate(pairs):
        for B, (k, l) in enumerate(pairs):
            riemann[A, B] = (
                (second[i, l, j, k]+second[j, k, i, l]
                 -second[i, k, j, l]-second[j, l, i, k])/2
                + gram(i, l, j, k)-gram(i, k, j, l)
            )
    assert riemann == riemann.T

    def section(i, j, k, l):
        if i == j or k == l:
            return 0
        ordered = (1 if i < j else -1)*(1 if k < l else -1)
        return ordered*riemann[pairs.index(tuple(sorted((i, j)))),
                               pairs.index(tuple(sorted((k, l))))]

    def field_on_pairs(matrix):
        return sp.Matrix([[
            matrix[i, k]*matrix[j, l] - matrix[i, l]*matrix[j, k]
            for k, l in pairs] for i, j in pairs])

    ricci = sp.Matrix(4, 4, lambda j, l: sum(
        inverse[i, k]*section(i, j, k, l) for i, k in product(dimension, repeat=2)))
    assert (ricci-cosmological_constant*metric).applyfunc(sp.simplify) == sp.zeros(4)
    weyl = riemann - sp.Rational(cosmological_constant,3)*field_on_pairs(metric)
    dual_pairing = field_on_pairs(inverse)
    orientation = sp.Matrix([[sp.LeviCivita(i, j, k, l) for k, l in pairs]
                             for i, j in pairs])
    star = sp.sqrt(-metric.det())*orientation*dual_pairing
    assert (star*star+sp.eye(6)).applyfunc(sp.simplify) == sp.zeros(6)
    raised = dual_pairing*weyl*dual_pairing
    even = 4*(raised.T*weyl).trace()
    odd = 4*(raised.T*star*weyl).trace()
    endomorphism = weyl*dual_pairing
    cubic = 8*(endomorphism**3).trace()
    normalized_fifth = (endomorphism**5).trace()/60
    return tuple(map(sp.factor,(even,odd,cubic,normalized_fifth)))


def exact_metric_tests():
    mass = Q(5, 6)
    for spin, radius, latitude in ((Q(2, 5), 2, Q(1, 3)),
                                   (1, 3, Q(3, 5)), (Q(3, 2), 3, Q(4, 5))):
        g, coords = polar_metric(spin, mass)
        even, odd, cubic, fifth = curvature_at(g, coords, {r: radius, c: latitude})
        width = 1-spin**2*(1-latitude**2)
        sigma = radius**2+spin**2*latitude**2/width
        exact_zero(even**2+odd**2-48**2*mass**4/sigma**6)
        field = mass/(radius+sp.I*spin*latitude/sp.sqrt(width))**3
        exact_zero(cubic-96*sp.re(field**3))
        exact_zero(fifth-sp.re(field**5))
        print("Polar-band Ricci and Weyl magnitude, a and D:", spin, width)

    spin = Q(1, 2)
    g, coords = cartesian_axis_jet(spin, mass)
    for radius in (Q(7, 4), Q(5, 2)):
        even, odd, cubic, fifth = curvature_at(g, coords, {r: radius, u: 0, v: 0})
        field = mass/(radius+sp.I*spin)**3
        predicted = 48*field**2
        exact_zero(even-sp.re(predicted))
        exact_zero(odd**2-sp.im(predicted)**2)
        exact_zero(cubic-96*sp.re(field**3))
        exact_zero(2*(even/48)*(cubic/96)-fifth-sp.re(field)*abs(field)**4)
        dragging = 2*mass*spin*r/(r*r+spin*spin)**2
        exact_zero(sp.sqrt(even**2+odd**2)-even
                   -24*dragging.diff(r).subs(r, radius)**2)
    print("PASS exact four-dimensional Ricci, both Weyl contractions on the regular axis, and the optical integrand")
    print("PASS signed cubic Weyl invariant from independent four-dimensional curvatures")
    print("PASS normalized fifth contraction and orientation-independent signed electric eigenvalue")


def affine_tests():
    spin, mass, lam = sp.symbols("a M lambda", real=True)
    radius = sp.symbols("radius", positive=True)
    h = radius**2+spin**2
    field = mass/(radius+sp.I*spin)**3
    lapse_squared = 1-lam*radius**2-2*mass*radius/h
    dragging = 2*mass*spin*radius/h**2
    exact_zero(-(lapse_squared.diff(radius, 2)+2*lam)/4
               +sp.I*dragging.diff(radius)/2-field)
    quadratic = 48*field**2
    exact_zero(6*quadratic*quadratic.diff(radius, 2)-7*quadratic.diff(radius)**2)
    epsilon = sp.symbols("epsilon", real=True)
    distorted = field*sp.exp(sp.I*epsilon*radius)
    exact_zero((3*distorted*distorted.diff(radius, 2)-4*distorted.diff(radius)**2)
               /distorted**2-epsilon**2-6*sp.I*epsilon/(radius+sp.I*spin))

    rho = sp.symbols("rho", positive=True)
    c3, c5 = sp.symbols("c3 c5", real=True)
    n = 1+rho**2/4+c3*rho**3+c5*rho**5
    affine = 1/rho-rho/4-c3*rho**2/2-c5*rho**4/4
    exact_zero(affine.diff(rho)+n/rho**2)
    exact_zero(sp.series((n/rho)**2-affine**2-1-3*c3/affine, rho, 0, 3).removeO())
    polar_root, chosen_spin = Q(3, 4), Q(1, 2)
    chosen_mass = (polar_root**2+chosen_spin**2)*(1+polar_root**2)/(2*polar_root)
    delta = h*(1+radius**2)-2*mass*radius
    substitutions = {spin: chosen_spin, mass: chosen_mass}
    exact_zero(delta.subs(substitutions).subs(radius, polar_root))
    assert delta.diff(radius).subs(substitutions).subs(radius, polar_root)>0
    measured = sp.expand_complex(quadratic.subs(substitutions).subs(radius, sp.sqrt(3)/2))
    exact_zero(sp.im(measured))
    assert sp.re(measured)<0
    print("Pure magnetic Kerr axis point, horizon radius, rotation, mass, I:",
          polar_root, chosen_spin, chosen_mass, measured)
    print("PASS affine ODE, analytic phase perturbation and missing fourth-order round-end coefficient")


def moment_test():
    """Compare phase-unwrapped quadrature with exact exponential primitives."""
    a, b, spin, mass = 1.0, 3.0, 0.7, 1.2
    nodes, gauss_weights = roots_legendre(192)
    radius = (a+b)/2+(b-a)*nodes/2
    weights = gauss_weights/2
    centered = radius-(a+b)/2
    constant = 48**(-1/6)*mass**(-1/3)
    mp.mp.dps = 65
    ma, mb, ms, mm = map(mp.mpf, ("1", "3", "0.7", "1.2"))
    midpoint = (ma+mb)/2
    variance = (mb-ma)**2/12
    mc = mp.mpf(48)**(-mp.mpf(1)/6)*mm**(-mp.mpf(1)/3)
    for phase_rate in (0.0, 0.25, -0.5):
        I = 48*mass**2/(radius+1j*spin)**6 * np.exp(2j*phase_rate*radius)
        Y = abs(I)**(-1/6) * np.exp(-1j*np.unwrap(np.angle(I))/6)
        mean = weights@Y
        alpha = (weights@(centered*Y))/(weights@(centered**2))
        residual = weights@abs(Y-mean-alpha*centered)**2
        # The residual definition stays accurate even if the answer is zero.
        power_mean = mc**2*((mb**3-ma**3)/(3*(mb-ma))+ms**2)
        k = -1j*mp.mpf(str(phase_rate))/3

        def integral(n):
            if k == 0:
                return (mb**(n+1)-ma**(n+1))/(n+1)
            boundary = (mb**n*mp.exp(k*mb)-ma**n*mp.exp(k*ma))/k
            return boundary if n == 0 else boundary-n*integral(n-1)/k

        normalized = [integral(n)/(mb-ma) for n in range(3)]
        y0 = mc*(normalized[1]+1j*ms*normalized[0])
        y1 = mc*(normalized[2]+1j*ms*normalized[1])-midpoint*y0
        expected = power_mean-abs(y0)**2-abs(y1)**2/variance
        assert abs(residual-float(expected))<2e-14
        if phase_rate == 0:
            assert residual<1e-27
            assert abs(abs(alpha)-constant)<1e-14
            assert abs(1/(np.sqrt(48)*abs(alpha)**3)-mass)<3e-13
            assert abs(abs(np.imag(np.conj(alpha)*mean))/abs(alpha)**2-spin)<3e-13
        print(f"Curvature moment error at phase rate {phase_rate:g}: {residual:.12g}")
    print("PASS root continuation across the principal phase cut and independent moment primitives")


if __name__ == "__main__":
    affine_tests()
    exact_metric_tests()
    moment_test()

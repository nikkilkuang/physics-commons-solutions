"""Quadratic growth on the Kähler end and the physical-potential obstruction."""
from itertools import product

import mpmath as mp
import sympy as sp


def complex_hyperbolic_curvature():
    # Orthonormal radial and SU(2) frame for the reconstructed GR base,
    # A=1 for vacuum and 0<A<1 for the black hole, u=tanh radial distance.
    u, a = sp.symbols("u A", positive=True)
    brackets = sp.MutableDenseNDimArray.zeros(4, 4, 4)
    def add(i, j, k, val):
        brackets[i, j, k] = val
        brackets[j, i, k] = -val
    for i, dlog in enumerate([1/u, 1/u, 1/u+u], start=1):
        add(0, i, i, -dlog)
    add(1, 2, 3, 2/u)
    add(2, 3, 1, 2*a*(1-u**2)/u)
    add(3, 1, 2, 2*a*(1-u**2)/u)
    connection = sp.MutableDenseNDimArray.zeros(4, 4, 4)
    for i, j, k in product(range(4), repeat=3):
        connection[i, j, k] = sp.factor((brackets[i, j, k]-brackets[j, k, i]+brackets[k, i, j])/2)
    assert [connection[i, 0, i] for i in range(3)] == [0, 1/u, 1/u]
    assert sp.factor(connection[3, 0, 3] - (u+1/u)) == 0
    identity = sp.eye(4)
    complex_structure = sp.zeros(4)
    complex_structure[3, 0], complex_structure[0, 3] = 1, -1
    complex_structure[2, 1], complex_structure[1, 2] = -1, 1
    for i, j, k, d in product(range(4), repeat=4):
        curvature = sum(connection[j, k, l]*connection[i, l, d] -
                        connection[i, k, l]*connection[j, l, d] -
                        brackets[i, j, l]*connection[l, k, d] for l in range(4))
        if i == 0:
            curvature += (1-u**2)*sp.diff(connection[j, k, d], u)
        if j == 0:
            curvature -= (1-u**2)*sp.diff(connection[i, k, d], u)
        riemann_ch = -(identity[j, k]*identity[i, d] - identity[i, k]*identity[j, d] +
                       complex_structure[k, j]*complex_structure[d, i] -
                       complex_structure[k, i]*complex_structure[d, j] +
                       2*complex_structure[i, j]*complex_structure[d, k])
        extra = 0
        if all(index in (1, 2) for index in (i, j, k, d)):
            extra = 4*(a-1)*(1-u**2)/u**2*(identity[j, k]*identity[i, d] -
                                             identity[i, k]*identity[j, d])
        assert sp.factor(curvature-riemann_ch-extra) == 0, (i, j, k, d)
    print("All 256 orthonormal Riemann entries agree. The black-hole correction "
          "is 4*(A-1)/sinh(s)^2 on the horizontal two-plane; all three "
          "tangential Hessian eigenvalues of s are positive.")


def geodesic_identity():
    w, theta = sp.symbols("w theta", real=True)
    a, d = sp.symbols("a d", positive=True)
    angle_w = 2*sp.sqrt(a*d)/(d+w**2)
    def along(curve_function):
        return sp.factor((1-w**2)*(curve_function.diff(w) +
                                   angle_w*curve_function.diff(theta)))
    # w=tanh(affine arclength), d=sinh(s0)^2. Angular momentum potential rho*cos(theta).
    radius_sq = (d+w**2)/(1-w**2)
    potential = radius_sq*sp.cos(theta)/4
    derivative = along(potential)
    residual = sp.factor(along(along(derivative))-4*derivative)
    curvature_term = 2*sp.sqrt(a)*d**sp.Rational(3, 2)*(a-1)*sp.sin(theta)/radius_sq**2
    assert sp.simplify(residual-curvature_term) == 0
    print("The third derivative of the axial moment minus four times its "
          "first derivative equals the independently contracted curvature error.")


def direct_integrals():
    mp.mp.dps = 75
    largest = mp.mpf(0)
    for a, s0, theta0 in [(mp.mpf("0.3"), mp.mpf("1.8"), mp.mpf("1.1")),
                          (mp.mpf("0.8"), mp.mpf("2.2"), mp.mpf("0.6")),
                          (mp.mpf("1.0"), mp.mpf("2.5"), mp.mpf("1.4"))]:
        d = mp.sinh(s0)**2
        def theta(w):
            return theta0+2*mp.sqrt(a)*mp.atan(w/mp.sqrt(d))
        def mu(arc):
            return (mp.cosh(s0)**2*mp.cosh(arc)**2-1)*mp.cos(theta(mp.tanh(arc)))/4
        def error(w):
            return 2*mp.sqrt(a)*d**mp.mpf("1.5")*(a-1)*mp.sin(theta(w))*(1-w*w)**2/(d+w*w)**2
        for arc in map(mp.mpf, ["-2", "-0.4", "0", "0.9", "1.7"]):
            difference = mp.diff(mu, arc, 3)-4*mp.diff(mu, arc, 1)-error(mp.tanh(arc))
            largest = max(largest, abs(difference))
        integral = mp.quad(lambda w: error(w)/(1+abs(w))**2, [-1, 0, 1])
        plus = (1+d)*mp.cos(theta(1))/8
        minus = -(1+d)*mp.cos(theta(-1))/8
        largest = max(largest, abs(mp.diff(mu, 0)-(plus+minus-integral/4)))
        for sign, limit in [(1, plus), (-1, minus)]:
            arc = sign*mp.mpf(90)
            test = mp.exp(-2*abs(arc))*mp.diff(mu, arc)
            largest = max(largest, abs(test-limit))
    assert largest < mp.mpf("1e-65")
    print("Three exact base geodesics, 15 third derivatives, 3 full-line "
          "Green integrals and 6 growing tails: maximum absolute discrepancy",
          mp.nstr(largest, 12))


def potential_and_indices():
    x, alpha, slope = sp.symbols("x alpha slope", positive=True)
    q = x*(1+slope*x)
    f = x/(alpha+x)
    # The mixed Lie derivative of the metric for M=f'(x) partial_psi.
    mixed = sp.factor(q*f.diff(x, 2))
    assert sp.factor(mixed + 2*alpha*q/(alpha+x)**3) == 0
    # At a complex-linear gradient zero the signs occur in pairs.
    counts = {}
    for n, m in product(range(-4, 5), repeat=2):
        hessian = sp.diag(n, n, m, m)
        negative = sum(1 for value in hessian.diagonal() if value < 0)
        assert negative in [0, 2, 4]
        counts[negative] = counts.get(negative, 0)+1
    y = sp.symbols("y", real=True)
    double_end = y*(1-y)
    level = sp.Rational(3, 16)
    assert sp.solve(double_end-level, y) == [sp.Rational(1, 4), sp.Rational(3, 4)]
    assert double_end.diff(y, 2) == -2
    print("Physical bounded lapse has a nonzero mixed Killing residual. "
          "Paired-index counts", counts, "; cylinder control has index one "
          "and joins two sublevels.")


if __name__ == "__main__":
    complex_hyperbolic_curvature()
    geodesic_identity()
    direct_integrals()
    potential_and_indices()

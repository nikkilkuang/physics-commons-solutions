"""Signed moment-level volumes and the electric-collar test of section 155."""

from itertools import combinations
from math import gcd

import mpmath as mp
import sympy as sp


def exterior_derivative(form, coordinates):
    return sp.Matrix([
        [sp.diff(form[j], coordinates[i]) - sp.diff(form[i], coordinates[j])
         for j in range(4)]
        for i in range(4)
    ])


def pfaffian(matrix):
    return matrix[0, 1]*matrix[2, 3] - matrix[0, 2]*matrix[1, 3] + matrix[0, 3]*matrix[1, 2]


def arbitrary_connection():
    # Local free chart, with the fourth coordinate along the circle. Allow
    # dependence on both transverse labels and on the moment.
    t, x, y, angle = sp.symbols("t x y angle", real=True)
    coords = [t, x, y, angle]
    coeffs = [sp.Function(name)(t, x, y) for name in ("A", "B", "C")]
    theta = sp.Matrix([*coeffs, 1])
    curvature = exterior_derivative(theta, coords)
    j = exterior_derivative(t*theta, coords)
    assert j.row(3) == sp.Matrix([[-1, 0, 0, 0]])
    assert pfaffian(curvature) == 0
    assert sp.expand(pfaffian(j) - t*curvature[1, 2]) == 0
    print("An arbitrary connection in three base variables passes contraction and four-form tests.")


def weighted_sphere():
    # The normalized primitive on the sphere can be varied by a basic form.
    s, p, q, v = sp.symbols("s p q v", positive=True)
    weight = p*s + q*(1-s)
    defect = sp.Function("D")(s, v)
    a = s/weight + q*defect
    b = (1-s)/weight - p*defect
    assert sp.cancel(p*a+q*b) == 1
    density = b*sp.diff(a, s) - a*sp.diff(b, s)
    assert sp.cancel(density - sp.diff(a, s)/q) == 0
    unperturbed = sp.cancel(density.subs(defect, 0).doit())
    assert sp.cancel(unperturbed - 1/weight**2) == 0
    # A topological check where the signed density changes sign on a level.
    t = sp.symbols("t", positive=True)
    folded = s + 8*t*s*(1-s)/(1+t)**2
    folded_density = sp.diff(folded, s)
    assert folded_density.subs({t: 1, s: sp.Rational(7, 8)}) == -sp.Rational(1, 2)
    assert sp.cancel(sp.integrate(folded_density, (s, 0, 1)) - 1) == 0
    # Integrate the usual axial metric connection, a different connection
    # from the normalized primitive. Its Euler density is pq/(p²s+q²(1-s))².
    largest = mp.mpf(0)
    pairs = 0
    for first in range(1, 11):
        for second in range(1, 11):
            if gcd(first, second) != 1:
                continue
            def metric_density(z):
                denominator = first**2*z + second**2*(1-z)
                return first*second/denominator**2
            computed = mp.quad(metric_density, [0, mp.mpf(".5"), 1])
            largest = max(largest, abs(computed - mp.mpf(1)/(first*second)))
            pairs += 1
    assert largest < mp.mpf("1e-60")
    print("Positive coprime weight pairs checked:", pairs, "maximum Euler integral discrepancy:",
          mp.nstr(largest, 8))
    print("An exact two-form with a regular moment has local signed density -1/2 and mean 1 in the smooth test.")



def conjugated_rotation():
    # A smooth one-circle perturbation with a prescribed exact symplectic
    # identification. Follow the second phase at fixed target latitude.
    radius, s, phi, psi = sp.symbols("R s phi psi", real=True)
    angle = phi-psi
    target = s + s**2*(1-s)**2*sp.cos(2*angle)/(1+radius)
    change = -target.diff(phi)/target.diff(s)
    assert sp.cancel(target.diff(phi) + change*target.diff(s)) == 0
    assert sp.simplify(target.diff(phi)+target.diff(psi)) == 0
    # The pulled-back standard primitive is R(target*dphi+(1-target)*dpsi).
    # Its Lie derivative by the transported generator vanishes because each
    # angle derivative of that generator is constant and it preserves target.
    assert sp.simplify(sp.limit(change, radius, sp.oo)) == 0
    conjugated_error = mp.mpf(0)
    for R in (mp.mpf(".1"), mp.mpf(2), mp.mpf(30)):
        for initial in (mp.mpf(".2"), mp.mpf(".7")):
            for step in (mp.mpf(".3"), mp.mpf(2), 2*mp.pi):
                def latitude(x, u):
                    return x + x**2*(1-x)**2*mp.cos(2*u)/(1+R)
                mark = latitude(initial, 0)
                x = mp.findroot(lambda z: latitude(z, step)-mark, initial)
                assert 0 < x < 1
                conjugated_error = max(conjugated_error, abs(latitude(x, step)-mark))
                if step == 2*mp.pi:
                    conjugated_error = max(conjugated_error, abs(x-initial))
    assert conjugated_error < mp.mpf("1e-65")
    print("Transported second rotation preserves the primitive and closes. Numerical error:",
          mp.nstr(conjugated_error, 8))


def physical_volume(radius, angle, charges, epsilon):
    # Original spacetime metric in (t,R,theta,psi,phi), with AdS radius 1
    # and sigma3=dphi+cos(theta)dpsi. Evaluate its own five-dimensional
    # determinant. No Kahler-base volume or moment formula enters here.
    first = sum(charges)
    second = sum(a*b for a, b in combinations(charges, 2))
    third = mp.fprod(charges)
    r2 = radius**2
    f = (1+first/r2+second/r2**2+third/r2**3)**(-mp.mpf(1)/3)
    radial = 1+first+r2
    w = -epsilon*(r2+first+second/(2*r2))/2
    h = 1+first/r2+(second+third)/r2**2+(third*(1+first)-second**2/4)/r2**3
    matrix = mp.matrix(5, 5)
    matrix[0, 0] = f**2
    matrix[1, 1] = -1/(f*radial)
    matrix[2, 2] = -r2/(4*f)
    matrix[3, 3] = -r2*mp.sin(angle)**2/(4*f)
    sigma = mp.matrix([0, 0, 0, mp.cos(angle), 1])
    time = mp.matrix([1, 0, 0, 0, 0])
    matrix += f**2*w*(time*sigma.T+sigma*time.T) - r2*f**2*h*sigma*sigma.T/4
    assert third*(1+first)-second**2/4 > 0 and h > 0
    return f*mp.sqrt(mp.det(matrix))


def five_dimensional_check():
    # Factor the angular integration only after independently checking the
    # sin(theta) law at a second angle at every radial node.
    nodes, weights = mp.gauss_quadrature(18, "legendre")
    total_error = mp.mpf(0)
    for parameters, epsilon, lower, upper in [
        ([1, 1, 1], 1, mp.mpf(1)/3, mp.mpf(5)/4),
        ([1, 2, 3], -1, mp.mpf(1)/5, mp.mpf(3)/2),
    ]:
        charges = list(map(mp.mpf, parameters))
        integral = mp.mpf(0)
        for node, quadrature_weight in zip(nodes, weights):
            radius = (upper+lower+(upper-lower)*node)/2
            density = physical_volume(radius, mp.pi/2, charges, epsilon)
            oblique_angle = (1+radius)/3
            oblique = physical_volume(radius, oblique_angle, charges, epsilon)
            assert abs(oblique - density*mp.sin(oblique_angle)) < mp.mpf("1e-62")
            integral += quadrature_weight*density
        # Integral of sin(theta) and the two original angular periods.
        integral *= (upper-lower)/2 * 2 * (2*mp.pi) * (4*mp.pi)
        low_moment = lower**2/2
        high_moment = upper**2/2
        expected = 2*mp.pi**2*(high_moment**2-low_moment**2)
        total_error = max(total_error, abs(integral-expected))
    assert total_error < mp.mpf("1e-60")
    print("Two regular five-dimensional black-hole shell integrations. Maximum absolute discrepancy:",
          mp.nstr(total_error, 9))


if __name__ == "__main__":
    mp.mp.dps = 75
    arbitrary_connection()
    weighted_sphere()
    conjugated_rotation()
    five_dimensional_check()

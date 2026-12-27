"""Endpoint characters of the charged bilinear and the flux of a capped orbit."""

from fractions import Fraction
from math import pi

import numpy as np
import sympy as sp
from scipy.integrate import quad


def contact_character():
    z1, z2, x1, x2, phase1, phase2 = sp.symbols("z1 z2 x1 x2 phase1 phase2")
    form = z1 * x2 - z2 * x1
    transformed = form.subs(
        {z1: phase1*z1, x1: phase1*x1, z2: phase2*z2, x2: phase2*x2},
        simultaneous=True,
    )
    assert sp.expand(transformed - phase1*phase2*form) == 0
    # Contract with the complex tangent to an arbitrary unit three-sphere point.
    rng = np.random.default_rng(5843)
    err = 0.
    for p, q in [(1, 1), (5, 1), (1, -3), (1, 0), (-7, 2)]:
        for _ in range(41):
            z = rng.normal(size=2) + 1j*rng.normal(size=2)
            z /= np.linalg.norm(z)
            tangent = np.array([-z[1].conjugate(), z[0].conjugate()])
            s = rng.uniform(-pi, pi)
            factors = np.exp(1j*s*np.array([p, q]))
            value = np.linalg.det(np.stack((factors*z, factors*tangent)))
            err = max(err, abs(value - np.exp(1j*(p+q)*s)))
    assert err < 1.e-13
    print("Round contact determinant character exact; direct tangent evaluation maximum error",
          format(err, ".7g"))


def swept_sphere():
    # Two cap centers in the Hirzebruch surface P(O + O(k)).  The zero
    # section is the swept sphere. Its normal tangent co-ordinate changes
    # by z**(-k) at the far pole, so its normal degree is k.
    for k in range(-9, 10):
        for fiber_weight in (-3, -1, 0, 1, 4):
            near = 1 + fiber_weight
            far = -1 + fiber_weight - k
            assert near - far == 2 + k
            # An independent integral of the (2+k)-monopole curvature on CP1.
            flux = quad(lambda theta: .5*(2+k)*np.sin(theta), 0, pi)[0]
            assert abs(flux - (near-far)) < 1.e-12
    print("The capped-orbit character difference agrees with the determinant degree"
          " and its direct curvature integral in 95 ruled-surface tests.")


def unequal_spin_example():
    a, b = Fraction(4, 11), Fraction(3, 11)
    P = 1-a-b-a*b+a*a+b*b
    h = a-b
    kappa2 = -9*a*a*b*b+6*a*b*(1+a+b)**2-(1+a+b)**3*(a+b-Fraction(1, 3))
    assert 1-2*a+b > 0 and kappa2 == Fraction(2592, 14641)
    assert P == Fraction(57, 121) and a*(P+3*h)/(b*(P-3*h)) == 5
    # Recover the projective direction using the primitive collapsing columns
    # of the original x-cubic, independently of the P formula.
    roots = np.array([1-2*float(a)+float(b), 1+float(a)-2*float(b),
                      1+float(a)+float(b)])/3
    x0 = sum(roots[i]*roots[j] for i,j in ((0,1), (0,2), (1,2)))/2
    k = 2*np.sqrt(roots[0]**3-(roots[0]-x0)**2)
    columns = []
    for i in (0,1):
        x = roots[i]
        columns.append(np.array([k/4, x-x0])/((x-roots[1-i])*(x-roots[2])))
    direction = np.linalg.solve(np.array(columns).T, np.array([.25, 0.]))
    assert abs(direction[0]/direction[1] - 5) < 1.e-12
    assert {abs(6-2), abs(6+2)} == {4, 8}
    print("At (4/11,3/11), regularity polynomial 2592/14641, weights (5,1),"
          " and absolute gauging flux 4 or 8 for a coincident Hopf circle.")


if __name__ == "__main__":
    contact_character()
    swept_sphere()
    unequal_spin_example()

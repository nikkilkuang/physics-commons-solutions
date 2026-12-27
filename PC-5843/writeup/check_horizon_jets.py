"""Nonlinear near-horizon induction: angular resonances, dilation and gauges."""
import sympy as sp

from check_linearized_base import C, L, s, curvature_linearization


def resonances():
    cone = curvature_linearization()[0]
    n = sp.symbols("n", integer=True, positive=True)
    general = sp.Poly(sp.expand(cone.subs(s, n+1)), C)
    assert sp.factor(general.nth(0)-L**2*(L-2)**2) == 0
    assert sp.factor(general.nth(1).subs(L, 2)+32*n**2/3) == 0
    assert sp.factor(cone.subs({L: 6, s: 2})-96*(C-1)*(C-6)) == 0
    assert sp.factor(cone.subs({L: 2, s: 1})) == 0
    monopole = C**3*n**2*(n-1)**2*(n+1)**2*(3*C*n**2-4*C-8)/3
    assert sp.factor(cone.subs({L: 0, s: n+1})-monopole) == 0
    # Directly evaluate (72) on the exceptional quadratic inner mode in the
    # alternate moment-coordinate radial gauge. The full background still
    # couples this mode to larger radii through the D-dependent terms.
    from check_linearized_geometry import moment_gauge
    x = sp.symbols("x", positive=True)
    assert moment_gauge(sp.Integer(6), sp.S.Zero, 6, x**2, x) == 0
    full = moment_gauge(sp.Integer(6), sp.Integer(1), 6, x**2, x)
    assert full != 0
    print("The exceptional set is algebraic at each (n,j); the C=6 quadrupole "
          "is an exact kernel of the cone equation, and its monomial fails the "
          "full positive-scale equation.")


def weighted_gauge():
    v, r, y, scale = sp.symbols("v r y a", real=True, nonzero=True)
    coords = (v, r, y)
    # A stationary near-horizon metric block with a nonconstant cross-section.
    g = sp.Matrix([[-r*r*(2+y*y), 1, r*(1+y)], [1, 0, 0],
                   [r*(1+y), 0, 3+y*y]])
    derivative = sp.diag(1/scale, scale, 1)
    assert sp.simplify(derivative.T*g.subs(r, scale*r)*derivative-g) == sp.zeros(3)
    for n in (1, 2, 5):
        field = sp.Matrix([r**(n-1)*sp.sin(y), r**(n+1)*(1+y*y), r**n*(1-y)])
        assert sp.simplify(derivative.inv()*field.subs(r, scale*r)-scale**n*field) == sp.zeros(3, 1)
        jac = field.jacobian(coords)
        lie = sum((field[i]*g.diff(c) for i, c in enumerate(coords)), sp.zeros(3))+jac.T*g+g*jac
        assert sp.simplify(derivative.T*lie.subs(r, scale*r)*derivative-scale**n*lie) == sp.zeros(3)
        if n == 1:
            assert field[0].subs(r, 0) != 0 and field[1].subs(r, 0) == 0
        if n >= 3:
            assert field.subs(r, 0) == sp.zeros(3, 1) and jac.subs(r, 0) == sp.zeros(3)
    # General biaxial reference, including negative scale: the logarithmic
    # angular shift and singular time shift give a regular ingoing metric.
    f, U, X = sp.symbols("f U X", positive=True)
    axial = U/f-X*X
    block = sp.Matrix([[-f*f, 0, -f*X], [0, 1/(f*U), 0], [-f*X, 0, axial]])
    jac = sp.Matrix([[1, -sp.sqrt(axial)/(f*U), 0], [0, 1, 0],
                     [0, -X/(U*sp.sqrt(axial)), 1]])
    transformed = sp.simplify(jac.T*block*jac)
    assert sp.simplify(transformed-sp.Matrix([[-f*f, 1/sp.sqrt(axial), -f*X],
                                               [1/sp.sqrt(axial), 0, 0], [-f*X, 0, axial]])) == sp.zeros(3)
    print("Weighted gauge vectors at orders 1,2,5 produce exactly the required "
          "metric orders, including a time shift at order one. The ingoing "
          "reference block and its affine radial coordinate are exact.")


if __name__ == "__main__":
    resonances()
    weighted_gauge()

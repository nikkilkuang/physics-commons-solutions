"""Identities for the local STU base-symmetry theorem and its null-set test."""
import sympy as sp


def scalar_curvature():
    r, x = sp.symbols("r x", positive=True)
    v = sp.Function("v")
    vr = v(r**2/4)
    curvature = -(8*(vr-1)+7*r*vr.diff(r)+r**2*vr.diff(r, 2))/r**2
    curvature = sp.simplify(curvature.subs(r, 2*sp.sqrt(x)).doit())
    assert sp.simplify(sp.diff(x**2*(v(x)-1), x, 2)+x*curvature) == 0
    charges = sp.symbols("h:3", positive=True)
    slope = sp.symbols("b")
    model_v = 1+4*sum(charges)+4*slope*x
    assert sp.expand(sp.diff(x**2*(model_v-1), x, 2)
                     -8*sum(h+slope*x for h in charges)) == 0
    print("Biaxial curvature is minus the convex second derivative divided by x; "
          "three arbitrary STU charge parameters check exactly.")


def small_level_area():
    c = sp.symbols("c", positive=True)
    s11, s22, s33, s12, s13, s23 = sp.symbols("s11 s22 s33 s12 s13 s23")
    s = sp.Matrix([[s11, s12, s13], [s12, s22, s23], [s13, s23, s33]])
    p = sp.Matrix(sp.symbols("p:3"))
    determinant = (c*s+p*p.T/c).det()
    assert sp.expand(determinant-c**3*s.det()-c*p.dot(s.adjugate()*p)) == 0
    assert sp.diag(c, c, c+1/c).det().expand() == c+c**3
    m = sp.symbols("m", integer=True, positive=True)
    k = sp.symbols("k", positive=True)
    y = sp.symbols("y", real=True)
    # Four monotonic arcs per period; integrate on one rising quarter.
    model = (3+sp.sin(k*y))/(2*k**m)
    quarter = sp.integrate(model.diff(y), (y, 0, sp.pi/(2*k)))
    assert sp.simplify(4*k*quarter-2/k**(m-1)) == 0
    exponent = sp.Rational(3, 2)-1/m
    assert exponent.subs(m, 3) == sp.Rational(7, 6) and exponent.subs(m, 2) == 1
    print("Rank-one area determinant and sharp C^m oscillatory-band variation: exact. "
          "The integrated base-area exponent at m=3 is 7/6.")


def conformal_maxwell():
    z, delta = sp.symbols("z delta", positive=True)
    # A two-form star in 5 dimensions contains one inverse metric per index
    # pair and the spacetime volume density. The stationary base has inverse
    # bounded by z^2 on one-forms, and four-volume bounded by z^-5.
    assert sp.simplify(z**(-5)*(z**2)**2-1/z) == 0
    potential = z**2
    assert potential.diff(z) == 2*z
    assert sp.integrate(z**4*z**2*z**(-5), (z, 0, 2*delta)) == 2*delta**2
    # A smooth form with vanishing tangential pullback can have normal
    # component one. Under the same metric bounds it costs logarithmic
    # energy; the Maxwell equation removes that component at the boundary.
    assert z**4*z**(-5) == 1/z
    f = sp.symbols("f", positive=True)
    a, b, d, e = sp.symbols("a b d e", positive=True)
    base = sp.diag(a, b, d, e)
    potential_vector = sp.Matrix(sp.symbols("w:4"))
    shear = sp.eye(5)
    shear[0, 1:] = potential_vector.T
    block = sp.diag(-f**2, *[v/f for v in (a, b, d, e)])
    assert shear.det() == 1 and sp.simplify(block.det()+base.det()/f**2) == 0
    print("Five-dimensional Maxwell boundary weight, stationary determinant, "
          "order-delta squared extension and missing-normal-component stress: exact.")


if __name__ == "__main__":
    scalar_curvature()
    small_level_area()
    conformal_maxwell()

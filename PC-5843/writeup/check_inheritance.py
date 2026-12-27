"""Algebra and counterchecks for the common-completion argument in Section 12."""
import sympy as sp


def square(covector):
    return covector*covector.T


def simplify_matrix(matrix):
    return matrix.applyfunc(sp.factor)


def stationary_square():
    f = sp.symbols("f", positive=True)
    p = sp.Matrix(sp.symbols("p:4"))
    v = sp.Matrix(sp.symbols("v:4"))
    p_new = p+f**2*v
    s = sp.diag(*sp.symbols("s:4"))
    difference = square(p_new)-square(p)
    s_new = s-difference/f**2
    assert simplify_matrix(f*s_new+square(p_new)/f-f*s-square(p)/f) == sp.zeros(4)
    L = p+p_new
    e = sp.Matrix([1/L[0], 0, 0, 0])
    inverse = 2*difference*e-(e.T*difference*e)[0]*L
    assert simplify_matrix(inverse-f**2*v) == sp.zeros(4, 1)
    # Same leading square with the opposite coorientation: averaging the
    # sign-flipped outer form would not give the required time-potential bound.
    assert square(-p) == square(p) and -p-p != sp.zeros(4, 1)
    # A shear is smooth and invertible irrespective of the limiting value
    # of the potential difference, including in a regular horizon chart.
    shear = sp.eye(5)
    shear[0, 1:] = v.T
    assert shear.det() == 1
    print("Stationary square, smooth left inverse, opposite-sign test and horizon shear: exact.")


def horizon_duality():
    f, W, t = sp.symbols("f W t", positive=True)
    # Coordinates (f,y1,y2,y3), m_f Euclidean at this level point.
    inv = sp.diag(f*W, 1/f, 1/f, 1/f)
    measure = 1/sp.sqrt(inv.det())
    for sign in (-1, 1):
        z = sp.zeros(4)
        z[2, 3] = t
        z[0, 1] = sign*t/(sp.sqrt(W)*f)
        z -= z.T
        energy = -sp.trace(inv*z*inv*z)*measure/2
        wedge_square = 2*z[0, 1]*z[2, 3]
        assert sp.simplify(energy-2*t**2/(sp.sqrt(W)*f)) == 0
        assert sp.simplify(energy-sign*wedge_square) == 0
    # An averaged metric differs from the metric of the averaged connection:
    # for one Fourier mode the normalized variance is exactly one half.
    phase = sp.symbols("phase", real=True)
    average_square = sp.integrate(sp.cos(phase)**2, (phase, 0, 2*sp.pi))/(2*sp.pi)
    assert average_square == sp.Rational(1, 2)
    print("Both definite-duality energy densities and the time-potential variance: exact.")


def orbit_and_scales():
    x, c, f = sp.symbols("x c f", positive=True)
    p1, p2, p3 = sp.symbols("p1 p2 p3", real=True)
    p = sp.Matrix([p1, p2, p3])
    H = sp.diag(x, x, c**2)
    s = (H-square(p)/f)/f
    v = sp.Matrix([-p2, p1, 0])
    assert sp.factor((v.T*s*v)[0]*f-x*v.dot(v)) == 0
    assert (H*sp.eye(3)[:, 0])[0] == x  # p1=p2=0 permits the first axis
    a, b, eta = sp.symbols("a b eta", real=True)
    d2 = 1-(a+b)/2-3*(a-b)*eta/2
    assert sp.simplify(d2.subs(eta, 1)-(1-2*a+b)) == 0
    assert sp.simplify(d2.subs(eta, -1)-(1+a-2*b)) == 0
    scale, rho, level, value = sp.symbols("s rho level d2", nonzero=True)
    lapse = 12*rho/(3*scale*rho+value)
    graph = level*value/(12-3*scale*level)
    assert sp.factor(lapse.subs(rho, graph)-level) == 0
    assert sp.simplify((1+scale*rho).subs(rho, -value/(3*scale))-(1-value/3)) == 0
    print("Increasing repeated orbit eigenvalue obstruction and real-scale lapse graphs: exact.")


if __name__ == "__main__":
    stationary_square()
    horizon_duality()
    orbit_and_scales()

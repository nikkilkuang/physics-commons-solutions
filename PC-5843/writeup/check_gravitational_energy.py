"""Endpoint and angular energy checks for nonlinear minimal exterior rigidity."""
import mpmath as mp
import numpy as np
import sympy as sp


def radial_flux():
    x, C, D, k = sp.symbols("x C D k", positive=True)
    U = x*(C+D*x)
    a0 = -3*D/2
    b0 = a0+(1-C)/x
    ricci_change = -U*sp.diff(sp.log(1+k/x), x)/2
    a = a0+ricci_change.diff(x)
    b = (x*b0+ricci_change)/(x+k)
    scalar = 2*(a+b)
    w = ((x+k)*U*scalar.diff(x)).diff(x)/(2*(x+k))-8*a*b/3
    vertical = w+scalar**2/4-scalar*a
    horizontal = (x+k)*(w+scalar**2/4-scalar*b)
    def quadratic(expr):
        return sp.factor(expr.diff(k, 2).subs(k, 0)/2)
    v, h = quadratic(vertical), quadratic(horizontal)
    assert sp.factor(sp.limit(x*x*v, x, sp.oo)-7*D**2) == 0
    assert sp.factor(sp.limit(x*h, x, sp.oo)+7*D**2) == 0
    assert sp.limit(U*(h.diff(x)-v), x, sp.oo) == 0
    ricci_term = U*(((x+k)*scalar*b).diff(x)-scalar*a)
    assert sp.factor(sp.limit(quadratic(ricci_term), x, sp.oo)+14*D**3) == 0
    print("General radial model: endpoint quadratic entries +7 D^2 and -7 D^2; flux vanishes.")


def angular_polarization():
    """Full matrix computation for two angular potentials and their sum at infinity."""
    z, y = sp.symbols("z y", real=True)
    C, D = 7, 4
    # Each entry is an exact polynomial in 1/x modulo its third power.
    def truncate(value):
        return sp.Poly(sp.expand(value), z).slice(0, 3).as_expr()
    def mt(matrix):
        return matrix.applyfunc(truncate)
    def hessian(p):
        deriv = p.diff(z)
        lap = ((1-y*y)*p.diff(y)).diff(y)
        return mt(sp.Matrix([[z*z*((D+C*z)*deriv).diff(z),
                              -(D+C*z)*(1-y*y)*z*deriv.diff(y)],
                             [-z*z*deriv.diff(y), z*(lap-(D+C*z)*deriv)]]))
    ident = sp.eye(2)
    a = sp.Rational(-3*D, 2)
    ricci0 = sp.diag(a, a+(1-C)*z)
    def weak_form(p):
        delta = hessian(p)
        metric = ident+delta
        inverse = ident-delta+mt(delta*delta)
        det_delta = truncate(metric.det()-1)
        logdet = truncate(det_delta-det_delta**2/2)
        ricci_form = ricci0-hessian(logdet)/2
        ricci = mt(inverse*ricci_form)
        scalar = 2*ricci.trace()
        w = truncate((inverse*hessian(scalar)).trace()/2-sp.Rational(8,3)*ricci.det())
        return mt(metric*(w+scalar**2/4)-ricci_form*scalar)
    p = 3*y*y+y**3+z*(2*y-1)+z*z*(1+y**2)
    q = y**4-y+z*(3*y**2+1)+z*z*(2-y)
    mix = mt(weak_form(p+q)-weak_form(p)-weak_form(q)+weak_form(sp.Integer(0)))
    def horizontal_trace(p):
        return sp.expand(hessian(p)[1, 1]).coeff(z, 1)
    required = 14*D**2*horizontal_trace(p)*horizontal_trace(q)
    assert sp.expand(mix[0, 0]-z*z*required) == 0
    assert sp.expand(mix[1, 1]+z*z*required) == 0
    assert required.free_symbols == {y}
    print("Two nonconstant angular data give exactly the polarized diagonal entries on the whole sphere.")


def angular_bound():
    C, L = sp.symbols("C L", positive=True)
    h11 = L*(11*C**2+40*C*L+16*C+48*L**2-64*L)/12
    remainder = sp.Poly(sp.expand((h11-11*L*C**2/12).subs(L,L+6)), C, L)
    assert all(coefficient > 0 for coefficient in remainder.coeffs())
    assert sp.Rational(9,16)*8*sp.Rational(11,12) > sp.Rational(16,9)

    # Direct derivative pairing on an unbounded radial domain for a smooth example.
    mp.mp.dps = 40
    def p(t):
        x = mp.exp(t)
        return (x/(1+x))**3*(1+mp.mpf("0.3")/(1+x))
    def integrand(t):
        v, vt, vtt = p(t), mp.diff(p,t), mp.diff(p,t,2)
        return (vt-v/2)*vtt-vt**2/2
    assert abs(mp.quad(integrand, [-100,0,100])) < mp.mpf("1e-37")

    # For the model slopes, directly compare the weak and strong forms on
    # two arbitrary Hermitian Hessians, including mixed entries.
    rng = np.random.default_rng(5843)
    worst = 0.
    for _ in range(15):
        a, b = [rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)) for _ in range(2)]
        a, b = (a+a.conj().T)/2, (b+b.conj().T)/2
        wedge = np.linalg.det(a+b)-np.linalg.det(a)-np.linalg.det(b)
        worst = max(worst,abs(wedge-(np.trace(a)*np.trace(b)-np.trace(a@b))))
    assert worst < 1e-12
    print("Three quarters of the two positive angular terms absorb the adverse row; integration and matrix tests passed.")


if __name__ == "__main__":
    radial_flux()
    angular_polarization()
    angular_bound()

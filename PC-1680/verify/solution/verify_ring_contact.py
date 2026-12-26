"""Exact first-contact tests for arbitrary coprime 0 < p < q."""
import sympy as sp

import verify_ring_frame as frame
import verify_ring_scalar as separated


def thin_start_at_fixed_ratio():
    s = separated
    u, z = s.u, s.z
    w, radius = sp.symbols("w radius")
    # sqrt(t)=u*w. The physical ratio is w*(1+u^2)/(1+u^2*w^2).
    v = u*w
    ratio = w*(1+u**2)/(1+v**2)
    parameters = {s.lam: u*(1+v**2), s.n: u**2*v**2, s.root_n: u*v}
    angular, radial = s.angular_numerators(z, -1, ratio)
    angular = sp.cancel(angular.subs(parameters))
    assert angular.subs(u, 0) == 1

    radial = sp.cancel(radial.subs(parameters).subs(z, -radius/u))
    numerator, denominator = sp.fraction(radial)
    assert sp.factor(denominator-(1+u**2*w**2)**2) == 0
    poly = sp.Poly(-numerator, radius)
    quotient = poly.exquo(sp.Poly(1-radius, radius))
    assert quotient.degree() == 3
    limit = quotient.as_expr().subs(u, 0)
    assert sp.factor(limit-w**2*(1-radius)**2*(1+radius)) == 0
    print("PASS  fixed-ratio thin seed: angular numerator tends to 1, cancelled radial numerator to d^2*(1-s)^2*(1+s)")


def positive_initial_seed(full):
    u,t,x,j = frame.coords
    f = full.exquo(sp.Poly(1-u,frame.coords))
    polynomial = sp.Poly(4**5*f.as_expr().subs(t,sp.Rational(1,4)),u,x,j)
    net = frame.bernstein(polynomial,((0,1),(-1,1),(0,1)))
    assert net.shape == (9,5,4)
    assert sum(value == 0 for value in net.flat) == 27
    assert all(value >= 0 for value in net.flat) and max(net.flat)>0
    print("Initial timelike span for all weights: 153 positive Bernstein coefficients, 27 zero")


def large_ratio_contact(full):
    u, t, x, j = frame.coords
    cubic = frame.threshold_polynomial
    j0 = t*(2*t+1)/(2*(1+t))

    def in_cubic_field(value):
        numerator, denominator = sp.fraction(sp.factor(value))
        return sp.factor(sp.rem(numerator*sp.invert(denominator, cubic, t), cubic, t))

    def derivative(*directions):
        poly = full
        for variable in directions:
            poly = poly.diff(variable)
        return in_cubic_field(poly.eval(u, 0).eval(x, 0).as_expr().subs(j, j0))

    # Holding -u*y fixed, the metric polynomials are invariant under (u,x)->(-u,-x).
    s = separated
    reverse = {s.z: -s.z, s.lam: -s.lam, s.root_n: -s.root_n}
    for poly, sign in zip((*s.polys(s.z), s.G(s.z)), (1, 1, -1, 1)):
        assert sp.expand(poly.xreplace(reverse)-sign*poly) == 0

    assert all(derivative(*directions) == 0 for directions in ((), (u,), (x,), (j,), (x,j)))
    ft, fxx, fjj = derivative(t), derivative(x, x), derivative(j, j)
    assert sp.simplify(ft-(-2*t**2+t-1)) == 0
    assert sp.simplify(fxx-(14*t**2+3*t-12)/2) == 0
    assert sp.simplify(fjj-2*(t+1)) == 0
    reduced = in_cubic_field(derivative(u,u)-derivative(u,x)**2/fxx-derivative(u,j)**2/fjj)
    assert sp.expand(136*reduced-(628-25*t-618*t**2)) == 0
    coefficient = in_cubic_field(-t*reduced/(2*(1+t)**2*ft))
    assert sp.expand(1972*coefficient-(8100+115*t-9268*t**2)) == 0
    lo, hi = sp.Rational(9,10), sp.S.One
    for _ in range(120):
        mid = (lo+hi)/2
        if cubic.subs(t, mid) < 0:
            lo = mid
        else:
            hi = mid
    assert sp.Rational("0.03092751019225027") < coefficient.subs(t, hi)
    assert coefficient.subs(t, lo) < sp.Rational("0.03092751019225029")
    print("PASS  even large-ratio contact expansion: d^-2 coefficient in (0.03092751019225027, 0.03092751019225029)")


def radial_minimum():
    s = separated
    u,v,z = s.u,s.v,s.z
    p,c = sp.symbols("p c")
    # t=v^2, a=-p. Synchronization fixes b=q; the polynomial proof allows real b.
    b = p*v*(1+u**2)/(u*(1+v**2))
    par = {s.lam:u*(1+v**2),s.n:u**2*v**2,s.root_n:u*v}
    _,numerator = s.angular_numerators(z,-p,b)
    denominator = (1-s.n)**2*s.G(z)
    scale = u**2*(1+v**2)**2
    poly = sp.Poly(sp.cancel(scale*(numerator-c*denominator).subs(par)),z)
    quotient,remainder = sp.div(poly,sp.Poly(1+u*z,z))
    assert remainder.is_zero and quotient.degree()==3
    reduced_denominator = sp.cancel(denominator.subs(par)/(1+u*z))
    assert sp.factor(reduced_denominator-(1-u**2*v**2)**2*(1-z**2)*(1+u*v**2*z))==0
    axial_value = -scale*(1-u**2*v**2)**2*(1-u)**2*(1-u*v**2)**2*b**2/(1-u)
    assert sp.factor(quotient.eval(-1)-axial_value)==0
    print("Every synchronized V_y-c has a cubic numerator after horizon cancellation and a genuine ring-axis pole")


def angular_minimum():
    s = separated
    u, v, z = s.u, s.v, s.z
    p, level = sp.symbols("p level")
    t = v**2
    ratio = v*(1+u**2)/(u*(1+t))
    assert sp.factor(ratio-1-(v-u)*(1-u*v)/(u*(1+t))) == 0
    angular, _ = s.angular_numerators(z, -p, p*ratio)
    substitutions = {s.lam: u*(1+t), s.n: u**2*t, s.root_n: u*v}
    numerator = (angular-level*(1-s.n)**2*s.G(z)).subs(substitutions)
    assert sp.degree(numerator, z) <= 4
    outside = -p**2*(1-u**2)*(u**2-t)**2*(1-u**2*t)**2*(1-u**2*t**2)/(u**4*(1+t)**2)
    left = p**2*(1-u)**2*(1-u**2*t)**2*(1-u*t)**2
    assert sp.factor(numerator.subs(z, -1/u)-outside) == 0
    assert sp.factor(numerator.subs(z, -1)-left) == 0
    print("Every synchronized angular level has a root outside (-1,1); each global minimum is unique and quadratic")


def isotropic_width():
    h,a = sp.symbols("h a",positive=True)
    z1,z2 = sp.symbols("z1 z2",real=True)
    m11,m12 = sp.symbols("m11 m12", real=True)
    # In normal coordinates P_0 starts with z^T M z and tr M=2 a^2 in vacuum.
    quadratic = m11*z1**2+2*m12*z1*z2+(2*a**2-m11)*z2**2
    moments = {z1**2:h/(2*a),z2**2:h/(2*a),z1*z2:0}
    potential = sp.expand(quadratic).subs(moments)
    kinetic = (a**2*(z1**2+z2**2)).subs(moments)
    assert sp.simplify(kinetic+potential-4*a*h+2*a*h)==0
    print("Equal Gaussian widths give scaled action -2 a h, including one flat direction")


if __name__ == "__main__":
    thin_start_at_fixed_ratio()
    full = frame.metric_polynomial()
    positive_initial_seed(full)
    large_ratio_contact(full)
    radial_minimum()
    angular_minimum()
    isotropic_width()

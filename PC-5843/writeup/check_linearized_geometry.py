"""Independent moment-coordinate geometry and compactness stress tests."""
from fractions import Fraction

import mpmath as mp
import sympy as sp

from check_linearized_base import C as symbol_C, D as symbol_D, L as symbol_L
from check_linearized_base import curvature_linearization, s as symbol_s


def moment_gauge(C, D, L, radial, x):
    """Vary the Kähler metric in moment coordinates, where its complex structure varies.

    The transverse area is H times the sphere area. Both the horizontal Ricci
    formula and the scalar Laplacian below follow from this metric's volume.
    The dot quantities are the coefficients of the angular harmonic.
    """
    U = x*(C+D*x)
    dot_U = U**2*radial.diff(x, 2)
    dot_H = -L*radial
    log_volume_speed = sp.cancel(dot_H/x+dot_U/U)
    connection = 2*C+3*D*x  # U d_x log(x U)
    dot_connection = sp.cancel(dot_U*connection/U+U*log_volume_speed.diff(x))
    a = -connection.diff(x)/2
    b = (1-connection/2)/x
    dot_a = -dot_connection.diff(x)/2
    dot_b = sp.cancel(-(dot_connection+connection*dot_H.diff(x)-L*log_volume_speed)/(2*x)
                      - b*dot_H/x)
    R = 2*(a+b)
    dot_R = sp.cancel(2*(dot_a+dot_b))

    def plane_variations(background, variation):
        vertical = ((dot_U*background.diff(x)+U*variation.diff(x)).diff(x))
        horizontal = ((dot_U*background.diff(x)+U*variation.diff(x)
                       +U*background.diff(x)*dot_H.diff(x)-L*variation)/x
                      -U*background.diff(x)*dot_H/x**2)
        return sp.cancel(vertical), sp.cancel(horizontal)

    def divergence_laplacian(background, variation):
        flux = (dot_H*U+x*dot_U)*background.diff(x)+x*U*variation.diff(x)
        return sp.cancel((flux.diff(x)-L*variation)/x
                         -dot_H*(x*U*background.diff(x)).diff(x)/x**2)

    W = sp.cancel((x*U*R.diff(x)).diff(x)/(2*x)-8*a*b/3)
    dot_W = sp.cancel(divergence_laplacian(R, dot_R)/2-8*(dot_a*b+a*dot_b)/3)
    dot_vertical, dot_horizontal = plane_variations(R, dot_R)
    delta_P = (divergence_laplacian(W, dot_W)
               +dot_a*(U*R.diff(x)).diff(x)+dot_b*U*R.diff(x)/x
               +a*dot_vertical+b*dot_horizontal
               +dot_U*R.diff(x)**2/2+U*R.diff(x)*dot_R.diff(x))
    return sp.factor(-2*delta_P)


def compare_geometries():
    x, y, phi = sp.symbols("x y phi", real=True)
    harmonic = (1-y**2)*sp.cos(2*phi)
    eigen = ((1-y**2)*harmonic.diff(y)).diff(y)+harmonic.diff(phi, 2)/(1-y**2)
    assert sp.trigsimp(eigen+6*harmonic) == 0
    polys = curvature_linearization()
    monomials = {0: 3, 1: -2, 3: 1, 5: -1, 8: sp.Rational(1, 6)}
    radial = sum(value*x**power for power, value in monomials.items())
    cases = [(sp.Rational(5, 4), 4, 2), (2, 1, 6), (37, sp.Rational(3, 5), 6),
             (41, sp.Rational(7, 3), 12)]
    for C, D, L in cases:
        actual = moment_gauge(sp.sympify(C), sp.sympify(D), L, radial, x)
        model = {symbol_C: C, symbol_D: D, symbol_L: L}
        wanted = sum(value*D**k*x**(n+k-4)*poly.subs(model).subs(symbol_s, n)
                     for n, value in monomials.items() for k, poly in enumerate(polys))
        assert sp.cancel(actual-wanted) == 0
    print("Independent moment-coordinate Ricci, Laplacian and divergence variations "
          "give the identical operator at four parameter sets, for all x. "
          "The triaxial quadrupole has angular eigenvalue 6.")


def sharp_distance():
    mp.mp.dps = 65
    A, b = mp.mpf(2), mp.mpf(3)
    for n in (4, 6, 8):
        c = mp.mpf(10)**(-n)
        x0 = c*A
        root = A/b
        prediction = (mp.pi-2*mp.asin(mp.sqrt(b*x0/A)))/mp.sqrt(b*c)
        # Integrate the original inequality, using x=root-u^2 at the
        # square-root endpoint. The integrand is regular at u=0.
        actual = mp.quad(lambda u: 2/mp.sqrt(b*c*(root-u*u)), [0, mp.sqrt(root-x0)])
        assert abs(actual/prediction-1) < mp.mpf("1e-55")
        middle = prediction/3
        profile = lambda z: root*mp.sin(mp.asin(mp.sqrt(x0/root))+mp.sqrt(b*c)*z/2)**2
        assert abs(mp.diff(profile, middle)**2-c*profile(middle)*(A-b*profile(middle))) < mp.mpf("1e-55")
    # The angular energy correction has one negative coefficient at these
    # parameters. Positivity there genuinely needs the cross-weight bound.
    C, L = Fraction(37), Fraction(6)
    bad_coefficient = 2*L*(9*L+2-2*C)/3
    protect = L*(11*C*C+40*C*L+16*C+48*L*L-64*L)/12
    assert bad_coefficient == -72 and 8*L*protect > (4*C*L/3)**2
    print("Independent endpoint quadrature agrees with the sharp level distance "
          "at c=1e-4,1e-6,1e-8 within 1e-55. The adverse energy coefficient at "
          "C=37,L=6 equals -72; the cross-weight estimate absorbs it.")


if __name__ == "__main__":
    compare_geometries()
    sharp_distance()

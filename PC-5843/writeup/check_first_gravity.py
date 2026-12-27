"""First-order gravitational multipoles, ingoing smoothness and joint spectra."""
from fractions import Fraction

import mpmath as mp
import sympy as sp

from check_homogeneous_sizes import grav_polynomial, gravity_modes


C, L, K = sp.symbols("C L K", real=True)


def condition(size, angular):
    return 8*size**2+(16-12*angular)*size+3*(angular-2)**2


def time_curvature():
    q, trace, h = 1-C, 6*C-L, 2*C-L
    scalar = -h*(4*C+2-L)
    w = (-L*scalar-2*C*q*(2*C+L))/2 + sp.Rational(4,3)*C*q*trace
    a_v = w+q*scalar+4*C*q**2+C*q*trace
    a_h = w+h*q**2+q*(C-L)*trace
    a_m = q*(4*C+2-L)
    pi = condition(C,L)
    assert sp.factor(grav_polynomial(C,1,L)-L**2*pi) == 0
    assert sp.factor(a_v-L*pi/6) == 0
    beta, gamma = -C*a_m/24, (-C*a_m/24+a_h/48)/L
    assert sp.factor(beta-L*gamma+a_h/48) == 0
    assert sp.factor(beta/(2*C)+a_m/48) == 0
    b = (C-1)/12
    orbit = b*(C+3)/4
    f_change = -scalar/(2*q)
    pole = b**2/orbit*(4*C-3*f_change-6*beta/(b*C))
    assert sp.factor(pole-pi/(6*(C+3))) == 0
    assert beta.subs({C:6,L:6}) == 25
    assert gamma.subs({C:6,L:6}) == sp.Rational(175,48)
    print("Both weight-zero curvature and ingoing smoothness give the same quadratic.")
    print("C=6 metric quadrupole time primitive coefficients: 25, 175/48.")


def all_sizes():
    size_polynomial = condition(C,K)
    rational_roots = []
    for m in range(2,8):
        remainder = sp.Poly(sp.rem(grav_polynomial(C,m*m,L),size_polynomial,C),C)
        a, b = remainder.all_coeffs()
        resultant = sp.Poly(sp.resultant(a,b,L),K)
        assert resultant.degree() == 12
        roots = sorted(resultant.ground_roots())
        assert roots == ([-2,2] if m in [2,3] else [])
        rational_roots.append(roots)
    assert sp.expand(4*(2*C**2-(6*L+2)*C+3*L**2)-condition(C,2*L+2)) == 0
    assert gravity_modes(Fraction(6)) == [(1,2)]
    assert 13*14 == 2*9*10+2 and (3*(13*14)**2-8) % 7 == 6
    # A uniform bound from the two conjugate sizes reduces every remaining
    # gravity test to order at most five.
    assert 3*9*sp.Rational(5,6)**2 > 2*(5+sp.Rational(4,6)+sp.Rational(2,36))
    assert 81*12**2 < 36*(3*12**2-8)
    assert sp.Poly(condition(C,12),C).count_roots(1,3) == 1
    u,v = 27,19
    for _ in range(12):
        j,k = (u-1)//2,(v-1)//2
        assert u*u-2*v*v == 7 and u%2 == v%2 == 1
        assert j*(j+1)==2*k*(k+1)+2 and (3*(j*(j+1))**2-8)%7 == 6
        u,v = 99*u+140*v,70*u+99*v
    print("Resultant rational roots by order 2 to 7:", rational_roots)
    print("Joint gravity/matter resonance checked at angular degrees 13 and 9.")
    print("The norm-one multiplier 99+70 sqrt(2) preserves the nonsquare condition for the joint family.")
    # Independent finite search with the unshifted cone expression, using
    # polynomial remainders rather than floating zero thresholds.
    from check_charged_modes import cone_polynomial
    for j in [3,4,7,13]:
        ell = j*(j+1)
        f = condition(C,ell)
        assert sp.Poly(f,C).is_irreducible
        for m in range(1,8):
            k = sp.symbols("k")
            rem = sp.Poly(sp.rem(3*cone_polynomial(m+1,C,0,k),f,C),C)
            common = sp.Poly(sp.gcd_list(rem.all_coeffs()),k)
            roots = set(common.ground_roots())
            assert {r for r in roots if r>0} == ({ell} if m==1 else set())


def mixed_primitive():
    """Check all Hermitian entries in the original complex coordinates off-axis."""
    size, j = 6, 2
    z,w = sp.symbols("z:2"),sp.symbols("w:2")
    point = dict(zip(z+w,(1,2,2,1)))
    t = sum(a*b for a,b in zip(z,w))
    x = t**size
    harmonic = (z[0]*w[1]/t)**j
    def hess(expr):
        return sp.Matrix(2,2,lambda i,k:sp.diff(expr,z[i],w[k]).subs(point))
    def dz(expr):
        return sp.Matrix([expr.diff(v).subs(point) for v in z])
    def dw(expr):
        return sp.Matrix([expr.diff(v).subs(point) for v in w])
    g, h = hess(x/size),hess(x**2*harmonic)
    inverse = g.inv()
    ric = -(size-1)*hess(sp.log(t))
    ric_end = inverse*ric
    trace = (inverse*h).trace()/(x*harmonic).subs(point)*x*harmonic
    d_ric = -hess(trace)/2
    d_end = inverse*(d_ric-h*ric_end)
    r0 = 2*(1-size)/x
    r1 = 2*d_end.trace()/harmonic.subs(point)*harmonic
    w1 = ((inverse*hess(r1)-inverse*h*inverse*hess(r0)).trace()/2
          -sp.Rational(8,3)*(ric_end.adjugate()*d_end).trace())
    raw = ((w1+(r0*r1/2).subs(point))*g+(r0**2/4).subs(point)*h
           -r1.subs(point)*ric-r0.subs(point)*d_ric)
    beta,gamma = 25,sp.Rational(175,48)
    primitive = (beta*(harmonic.subs(point)*hess(sp.log(t))+
                       (dz(harmonic)*dw(sp.log(t)).T+
                        dz(sp.log(t))*dw(harmonic).T)/2)+gamma*hess(harmonic))
    assert raw[0,1] != 0 and raw[1,0] != 0
    assert raw+48*primitive == sp.zeros(2)
    print("The original complex-coordinate Ricci and time-primitive matrices agree off-axis, including both mixed entries.")


def direct_ingoing():
    """Use the nonlinear Hermitian determinant of a zonal potential at its pole."""
    mp.mp.dps = 55
    for j, size in [(2, mp.mpf(6)), (3, 8+mp.sqrt(106)/2),
                    (13, (542+mp.sqrt(3*182**2-8))/4), (5, mp.mpf("3.7"))]:
        ell = j*(j+1)
        b = (size-1)/12
        w0 = 3*b*b
        orbit = b*(size+3)/4
        time_shear = -b*mp.sqrt(orbit)/size
        angle_shear = -w0/(b*size*mp.sqrt(orbit))
        beta = -size*(1-size)*(4*size+2-ell)/24
        x = mp.mpf("0.41")
        t = x**(1/size)
        def raw_metric(eps):
            def potential(a, d):
                radial = (a+d)**size
                return radial/size + eps*radial**2*mp.legendre(j,(a-d)/(a+d))
            def plane_entries(a,d):
                g1 = mp.diff(potential,(a,d),(1,0))+a*mp.diff(potential,(a,d),(2,0))
                g2 = mp.diff(potential,(a,d),(0,1))+d*mp.diff(potential,(a,d),(0,2))
                mixed = mp.diff(potential,(a,d),(1,1))
                return g1,g2,mixed
            def volume(a,d):
                g1,g2,mix = plane_entries(a,d)
                return mp.log(g1*g2-a*d*mix*mix)
            g1,g2,_ = plane_entries(t,0)
            scalar = -((mp.diff(volume,(t,0),(1,0))+t*mp.diff(volume,(t,0),(2,0)))/g1
                       +mp.diff(volume,(t,0),(0,1))/g2)
            lapse = -24/scalar
            g_vertical_ratio = g1/(size*t**(size-1))
            return (g_vertical_ratio*(1/size+size*angle_shear**2)/(x*lapse)
                    -lapse**2*(time_shear/x**2+(w0/x+eps*beta)*angle_shear/x)**2)
        observed = x*mp.diff(raw_metric,0)
        exact = condition(size,ell)/(6*(size+3))
        assert abs(observed-exact) < mp.mpf("1e-43")
        if j == 5:
            assert abs(observed) > 1
    print("Full nonlinear Ricci and ingoing radial metric derivative agree at four cases, including an off-root control.")


if __name__ == "__main__":
    time_curvature()
    all_sizes()
    mixed_primitive()
    direct_ingoing()

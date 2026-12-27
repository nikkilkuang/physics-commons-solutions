"""Charged scalar indicial spectrum, horizon drift, and a Dolbeault stress test."""
import sympy as sp


def cone_polynomial(s, C, m, L):
    q = 1-C
    vertical = lambda n: C*n**2-m**2/C
    horizontal = lambda n: C*n-L
    trace = lambda n: vertical(n)+horizontal(n)
    da = -vertical(s-1)*trace(s)/2
    db = -horizontal(s-1)*trace(s)/2-q*horizontal(s)
    dr = 2*(da+db)
    dw = ((trace(s-2)*dr-2*q*C*(vertical(s)-horizontal(s)))/2
          -sp.Rational(8, 3)*q*da)
    return -2*(trace(s-3)*dw+q*(-C*(s-2)-L)*dr
               +2*q*C*(da-db+q*horizontal(s)-q*vertical(s)))


def interlacing():
    C, m, L, g, e, u, y, t, T = sp.symbols("C m L g e u y t T")
    cone = cone_polynomial(1+y, C, m, L)
    even = sp.Poly(cone, y)
    assert all(i % 2 == 0 for (i,), _ in even.terms())
    poly = sum(value*T**(i//2) for (i,), value in even.terms())
    poly = sp.cancel((poly/C**4).subs({L: C*(e-g*g), m: C*g}).subs(C, 1/(1-u)))
    assert sp.Poly(poly, T).LC() == 1
    h = e-g*g
    sign_at_inner = (h-g)*(h+g)*(h-3*g+2*u-2)*(h+3*g+2*u-2)
    sign_at_middle = (3*e-2*u*h)**2-(2*u*g)**2
    assert sp.factor(poly.subs(T, g*g)-sign_at_inner) == 0
    assert sp.factor(poly.subs(T, e+1)-sign_at_middle) == 0
    as_root = poly.subs(e, t*(t+1))
    sign_left = 4*u*(t*t-g*g)*((3*u-4)*(t+1)**2-3*u*g*g)/3
    sign_right = 4*u*((t+1)**2-g*g)*((3*u-4)*t*t-3*u*g*g)/3
    assert sp.factor(as_root.subs(T, t*t)-sign_left) == 0
    assert sp.factor(as_root.subs(T, (t+1)**2)-sign_right) == 0
    highest = sp.cancel(as_root.subs(t, g)/((T-g*g)*(T-(g-1)**2)))
    assert sp.Poly(highest, T).degree() == 2 and sp.Poly(highest, T).LC() == 1
    at_zero = (g**4+6*g**3+(13-8*u/3)*g**2+(12-20*u/3)*g+4-8*u/3)
    assert sp.factor(highest.subs(T, 0)-at_zero) == 0
    # At C=2, m=j=2 the horizontal root (g-1)^2 is exactly zero.
    assert sp.factor(as_root.subs({t: 1, g: 1, u: sp.Rational(1, 2), T: 0})) == 0
    print("Quartic symmetry, four exact interlacing values, the highest-weight "
          "quadratic and a zero squared root all pass identically.")


def independent_complex_geometry():
    """Calculate the PDE directly from unprojected 2-by-2 Hermitian matrices."""
    z1, z2, w1, w2 = coordinates = sp.symbols("z1 z2 w1 w2", positive=True)
    z, w = (z1, z2), (w1, w2)
    point = dict(zip(coordinates, (1, 2, 1, 2)))
    radius_sq = z1*w1+z2*w2
    cases = [(2, 2, 1, 3), (3, 2, 2, 1), (4, sp.Rational(3, 2), sp.Rational(1, 2), 2),
             (5, 3, 1, -1), (7, sp.Rational(1, 2), sp.Rational(1, 2), 2)]

    def hessian(expr):
        return sp.Matrix(2, 2, lambda i, j: sp.diff(expr, z[i], w[j]).subs(point))

    def gradient(expr, variables):
        return sp.Matrix([sp.diff(expr, v).subs(point) for v in variables])

    for C, j, m, s in cases:
        C, j, m, s = map(sp.sympify, (C, j, m, s))
        L = j*(j+1)-m**2
        Y = z1**(j+m)*w2**(j-m)/radius_sq**j

        def mode(n):
            return radius_sq**(C*n)*Y

        G = hessian(radius_sq**C/C)
        assert G.det() == (C*radius_sq**(2*C-2)).subs(point)
        inv = G.inv()
        ric = -inv*hessian(sp.log(C*radius_sq**(2*C-2)))/2
        R = 2*(1-C)/radius_sq**C
        assert 2*ric.trace() == R.subs(point)
        H = inv*hessian(mode(s))
        lap_u = H.trace()/mode(s-1).subs(point)*mode(s-1)
        dot_ric = -inv*hessian(lap_u)/2-H*ric
        dot_R = 2*dot_ric.trace()/mode(s-2).subs(point)*mode(s-2)
        planar_R = inv*hessian(R)
        dot_planar_R = inv*hessian(dot_R)-H*planar_R
        product_change = (ric.adjugate()*dot_ric).trace()
        dot_W_at = dot_planar_R.trace()/2-sp.Rational(8, 3)*product_change
        dot_W = dot_W_at/mode(s-3).subs(point)*mode(s-3)
        r_z, r_w = gradient(R, z), gradient(R, w)
        grad_change = ((gradient(dot_R, w).T*inv*r_z
                        +r_w.T*inv*gradient(dot_R, z)-r_w.T*H*inv*r_z)[0])/2
        dot_P = ((inv*hessian(dot_W)).trace()
                 +(dot_ric*planar_R+ric*dot_planar_R).trace()+grad_change)
        assert sp.simplify((-2*dot_P)/mode(s-4).subs(point)-cone_polynomial(s, C, m, L)) == 0
    print("Independent fixed complex-coordinate calculation of the full cone "
          "curvature variation agrees at five angular weights and powers.")


def horizon_and_dolbeault():
    x, C, ell = sp.symbols("x C ell", positive=True)
    mu = (C-1)*ell**2/12
    U = x*(C+4*x/ell**2)
    f = x/(mu+x)
    X = f*(2*x+6*mu+3*mu**2/x)/ell
    norm = sp.factor(U/f-X**2)
    alpha_sq = sp.factor(sp.limit(x**2*X**2/(U**2*norm), x, 0))
    assert sp.factor(alpha_sq-3*(C-1)/(C**2*(C+3))) == 0
    z1, z2, w1, w2 = sp.symbols("z1 z2 w1 w2")
    density = (z1*w1+z2*w2)**2
    A = sp.Matrix([-w2/density, w1/density])
    assert sp.factor(A[1].diff(w1)-A[0].diff(w2)) == 0
    assert sp.factor((sp.Matrix([w1, w2]).T*A)[0]) == 0
    # The component of Lie_{bar E} on a dbar z index includes +A.
    for value in A:
        assert sp.factor(w1*value.diff(w1)+w2*value.diff(w2)+value) == 0
    t = sp.symbols("t", real=True)
    co, si, ii = sp.cos(t), sp.sin(t), sp.I
    volume = sp.Matrix([[-si, ii*co, 0], [co, 0, ii*si], [1, ii*co*si, -ii*co*si]]).det()
    assert sp.trigsimp(volume+2*si*co) == 0
    assert sp.integrate(sp.trigsimp(volume), (t, 0, sp.pi/2))*(2*sp.pi)**2 == -4*sp.pi**2
    print("Ingoing frequency squared is 3(C-1)/(C^2(C+3)). A closed radial-gauge "
          "Dolbeault form with nonzero sphere period -4 pi^2 passes the homogeneity test.")


if __name__ == "__main__":
    interlacing()
    independent_complex_geometry()
    horizon_and_dolbeault()

"""The homogeneous linearization of the master equation in affine moment variables."""
import sympy as sp

z, a, d, m, k, lam = sp.symbols("z a d m k lam")
G = (1 - z**2) * (a + d * z)


def indicial(p, degree, angular=G):
    """Return I_degree p. All differentiations here are in the projective angle z."""
    def prime(f):
        return sp.diff(f, z).expand()

    def laplace(n, f):
        return (n * (n + 1) * f + prime(angular * prime(f))).expand()

    curvature = -1 - prime(prime(angular)) / 2
    background_lambda = prime(angular * prime(curvature))
    radial = degree * (degree - 1) * p
    mixed = (degree - 1) * angular * prime(p)
    tangential = angular**2 * prime(prime(p))
    h = ((degree + 1) * radial + prime(mixed)).expand()
    j = ((degree + 2) * mixed + prime(tangential)).expand()
    scalar = (degree * h + prime(j)).expand()
    V = curvature * radial - prime(curvature) * mixed
    W = curvature * mixed - prime(curvature) * tangential
    delta_lambda = (laplace(degree - 2, scalar) / 2
                    + (degree - 1) * V + prime(W)
                    - sp.Rational(4, 3) * curvature * (degree - 1) * h).expand()
    Y = (2 * background_lambda * radial - prime(background_lambda) * mixed
         - curvature * (degree - 1) * h + angular * prime(curvature) * prime(h))
    Z = (2 * background_lambda * mixed - prime(background_lambda) * tangential
         - curvature * (degree - 1) * j
         + angular * prime(curvature) * (h + prime(j))
         + 2 * curvature * W + curvature * angular * prime(scalar))
    return (laplace(degree - 3, delta_lambda) + (degree - 2) * Y + prime(Z)).expand()


def eigenvalue(degree, eigen, parameter):
    """Equal-parameter indicial eigenvalue on P_l, eigen=l(l+1)."""
    n = degree - 1
    v = 1 + 2 * parameter
    x = n**2 - parameter * eigen
    return (3*x**4 + 12*parameter*x**3 + (12*parameter**2 - 10*v*n**2)*x**2
            + 4*v*(2 - 3*parameter)*n**2*x + v*n**2*(3*v*n**2 - 4)) / sp.Integer(6)


def check_reference_family():
    r, w, alpha, beta, scale = sp.symbols("r w alpha beta scale", nonzero=True)
    y1,y2 = (r-w)/alpha,(r+w)/beta
    moment = sp.Matrix([y1,y2])
    affine = sp.Matrix([r,w])
    T = moment.jacobian(affine)
    radial = sp.Matrix([1,0])
    one = sp.ones(2,1)
    param = sp.Matrix([alpha,beta])
    logs = (sp.diag(1/y1,1/y2)-one*one.T/(y1+y2)
            +param*param.T/(alpha*y1+beta*y2))/2
    H = T.T*logs*T - scale/(1+scale*r)*radial*radial.T
    angle = w/r
    v, b = sp.Matrix([1,angle]), sp.Matrix([0,1])
    angular = (1-angle**2)*(alpha+beta+(alpha-beta)*angle)/2
    V = r*(1+scale*r)
    U = V*v*v.T+r*angular*b*b.T
    assert (H*U-sp.eye(2)).applyfunc(sp.factor) == sp.zeros(2)

    # Evaluate the curvature and flux with arbitrary cubic G in (r,z).
    V = r*(1+scale*r)
    K = -1-sp.diff(G,z,2)/2
    Tz = sp.diff(G*sp.diff(K,z),z)
    R = 2*K/r-6*scale
    radial_ric = -3*scale/2
    angular_ric = radial_ric+K/r
    lap = sp.diff(r*V*sp.diff(R,r),r)/r+sp.diff(G*sp.diff(R,z),z)/r
    L = lap/2 - sp.Rational(8,3)*radial_ric*angular_ric
    jr = V*(sp.diff(L,r)+radial_ric*sp.diff(R,r))
    jz = G*(sp.diff(L,z)+angular_ric*sp.diff(R,z))
    assert sp.factor(L-(Tz/r**2+3*scale*K/r-6*scale**2)) == 0
    assert sp.factor(jr+2*(1+scale*r)*Tz/r**2) == 0
    assert sp.factor(jz+2*G*sp.diff(K,z)/r**2) == 0
    assert sp.factor((sp.diff(r*jr,r)+sp.diff(jz,z))/r) == 0


def check_equal_identity():
    H = (m-1) * (m*(m+1) - k*lam)
    J = (m-1)*(m+2) + k*(2-lam)
    S = m*H - k*lam*J
    K = k-1

    def v(n):
        return n*(n+1) - k*lam

    delta_lambda = (v(m-2)*S/2 + K*(m-1)*v(m-1)
                    - sp.Rational(4, 3)*K*(m-1)*H)
    result = (v(m-3)*delta_lambda - (m-2)*K*(m-1)*H
              - k*lam*(-K*(m-1)*J + 2*K**2*(m-1) + K*S))
    assert sp.expand(result - eigenvalue(m, lam, k)) == 0


def check_cubic_leading():
    constant = indicial(sp.S.One, m)
    direction = indicial(z, m)
    assert sp.degree(constant, z) == 2 and sp.degree(direction, z) == 4
    assert sp.expand(constant.coeff(z, 2) - 12*d**2*m*(m-2)*(m-1)**2) == 0
    assert sp.expand(direction.coeff(z, 4) + 360*d**3*(m-1)**2) == 0
    assert constant.subs(m, 2) == 0 or sp.expand(constant.subs(m, 2)) == 0
    ell = sp.symbols("ell", integer=True, positive=True)
    leading = (ell*(ell-1)*(ell+4)*(ell+3)*(ell+5)
               * ((ell+3)*(ell+2)*(ell+4)/2 + 3 - 3*(ell+3)))
    assert sp.factor(leading - sp.rf(ell-1, 8)/2) == 0
    for degree, ell in [(2, 2), (4, 3), (5, 4), (7, 5)]:
        value = indicial(z**ell, degree, (1-z*z)*(sp.Rational(1,2)+z/8))
        assert sp.degree(value, z) == ell + 4
        assert value.coeff(z, ell+4) == sp.rf(ell-1, 8)/(2*sp.Integer(8)**4)


def check_radial_ode():
    t, c, b, n, e = sp.symbols("t c b n e", nonzero=True)
    D = lambda f: t * sp.diff(f, t)

    def bracket(F):
        d2 = D(D(F))
        return (F**2 * (12 + 4*F + 9*(D(D(d2)) - d2))
                - 4*D(F)**2*(D(F)-3) + 12*F*(D(F)-F-2)*d2)
    assert sp.factor(bracket(c+b*t) - 4*c**2*(3+c)) == 0
    coeff = sp.diff(bracket(c+e*t**n), e).subs(e,0)/t**n
    assert sp.factor(coeff - 3*c**2*(n**2-1)*(3*n**2-4-8/c)) == 0


if __name__ == "__main__":
    check_reference_family()
    print("General comparison Hessian and nonlinear reference flux verified.")
    check_cubic_leading()
    print("Unequal parameters: leading coefficients and degree-two radial kernel verified.")
    check_equal_identity()
    for deg, ell in [(2,1), (2,2), (3,3), (4,2), (6,5)]:
        angular = k*(1-z**2)
        p = sp.legendre(ell,z)
        assert sp.expand(indicial(p, deg, angular) - eigenvalue(deg, ell*(ell+1), k)*p) == 0
    print("Equal parameters: Legendre eigenvalue identity verified.")
    for deg in (2,3):
        print(f"degree {deg} eigenvalues:")
        for ell in range(deg+1):
            print(f"  l={ell}  {sp.factor(eigenvalue(deg,ell*(ell+1),k))}")
    check_radial_ode()
    print("Radial Euler equation: affine solution and indicial polynomial verified.")

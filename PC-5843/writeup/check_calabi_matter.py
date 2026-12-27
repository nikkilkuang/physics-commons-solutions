"""Radial and angular compatibility for a Calabi STU horizon collar."""

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def curvature_and_flux():
    x, y = sp.symbols("x y", positive=True)
    A, B, c = sp.symbols("A B c")
    S = sp.Function("S")(x)
    F = x**2*S
    G = (1-y**2)*(A+B*y)
    vertical = -sp.diff(F.diff(x)/x, x)/2
    horizontal = (-G.diff(y, 2)-F.diff(x)/x)/(2*x)
    R = 2*(vertical+horizontal)

    def div(radial, angular):
        return ((F*radial).diff(x)+(G*angular).diff(y))/x

    def lap(field):
        return div(field.diff(x), field.diff(y))

    mean_phi = -R/12
    mean_theta = (vertical-horizontal)/6
    traceless = -c/(2*x)
    projected = -lap(traceless)-2*mean_phi*traceless+2*mean_theta*traceless
    assert sp.simplify(projected-c*S.diff(x, 2)/6) == 0
    trace_source = lap(R)/2-sp.Rational(8, 3)*vertical*horizontal
    gravity = 2*x**3*(lap(trace_source)+div(vertical*R.diff(x), horizontal*R.diff(y)))
    assert sp.simplify(gravity.diff(y, 2)+48*B**2*x**2*S.diff(x, 2)) == 0
    leading = sp.diff(gravity, S.diff(x, 6))
    assert sp.factor(leading) == -x**6*S**2
    # Pair the reference matter stress with an arbitrary radial test.
    test = sp.Function("test")(x)
    U = x*S
    integrand = (-(U*test.diff(x)).diff(x)+U*test.diff(x)/x)/x
    primitive = -U*test.diff(x)/x
    assert sp.simplify(integrand-primitive.diff(x)) == 0
    print("Exact projected Maxwell residual c*S''/6, quadratic angular "
          "coefficient -24*B^2*x^2*S'', and sixth Euler coefficient -S^2.")


def angular_infinity():
    y, m, B = sp.symbols("y m B", positive=True)
    A, P = sp.symbols("A P")
    G = (1-y**2)*(A+B*y)
    C = (1-G.diff(y, 2))/3

    def L(field):
        return -(G*field.diff(y)).diff(y)

    u = y**m
    maxwell = sp.expand(L(L(u))+2*P*L(u)+(P**2+P*C)*u)
    principal = sp.expand(sp.powdenest(maxwell/u, force=True)).coeff(y, 2)
    assert sp.factor(principal) == B**2*m*(m+1)*(m+2)*(m+3)
    gravity = P**2*u+P*(u-2*L(u))-3*L(L(u))
    # Eliminating L^2 is precisely what loses a power at angular infinity.
    residual = sp.expand(sp.powdenest((gravity+3*maxwell)/u, force=True))
    assert residual.coeff(y, 2) == 0
    assert sp.factor(residual.coeff(y)) == 2*B*P*(2*m**2+4*m+3)
    print("The neutral Maxwell indicial polynomial and the lower degree "
          "of the combined gravitational equation agree symbolically.")


def circle_at_the_cut():
    y, k, ell, A, B, slope = sp.symbols("y k ell A B slope")
    H = k+ell*y
    G = (1-y**2)*(A+B*y)
    norm = H**2+ell**2*G
    assert sp.Poly(norm-slope*H, y).nth(3) == -ell**2*B
    assert sp.expand(norm.subs(ell, 0)-k*H.subs(ell, 0)) == 0
    # A varying, nonlinear torus coordinate change and conformal rescaling
    # conceal the constant generator in its coordinate components. Its two
    # harmonic period evaluations still recover the primitive group marking.
    u, z, c = sp.symbols("u z c")
    F = sp.Matrix([u+c*sp.sin(z), z])
    jacobian = F.jacobian([u, z])
    direction = jacobian.inv()*sp.Matrix([7, -4])
    invariant = 4*F[0]+7*F[1]
    conformal = sp.exp(c*sp.cos(invariant))
    metric = conformal*(jacobian.T*jacobian)
    density_inverse = sp.simplify(conformal*metric.inv())
    for i in range(2):
        vector = density_inverse*jacobian.row(i).T
        assert sp.simplify(vector[0].diff(u)+vector[1].diff(z)) == 0
    assert sp.simplify(jacobian*direction) == sp.Matrix([7,-4])
    assert sp.simplify((sp.Matrix([invariant]).jacobian([u,z])*direction)[0]) == 0
    print("The cubic fiber test and harmonic period evaluations in a "
          "nonlinear angular marking agree exactly.")


def numerical_curvature():
    # Independent arbitrary-precision differentiations of the metric
    # divergence operators, with a nonpolynomial radial metric.
    import mpmath as mp

    with mp.workdps(45):
        A, B = mp.mpf(13)/34, -mp.mpf(3)/34
        def S(x):
            return 1+mp.mpf(3)/7*x+x**2*mp.exp(x)/5
        def F(x):
            return x**2*S(x)
        def G(y):
            return (1-y**2)*(A+B*y)
        def vertical(x):
            return -mp.diff(lambda z: mp.diff(F, z)/z, x)/2
        def horizontal(x, y):
            return (-mp.diff(G, y, 2)-mp.diff(F, x)/x)/(2*x)
        def scalar(x, y):
            return 2*(vertical(x)+horizontal(x, y))
        def divergence(radial, angular, x, y):
            return (mp.diff(lambda z: F(z)*radial(z, y), x)
                    +mp.diff(lambda z: G(z)*angular(x, z), y))/x
        def lap(field, x, y):
            return divergence(lambda z, u: mp.diff(lambda w: field(w, u), z),
                              lambda z, u: mp.diff(lambda w: field(z, w), u), x, y)
        def trace(x, y):
            return lap(scalar, x, y)/2-mp.mpf(8)/3*vertical(x)*horizontal(x, y)
        def equation(x, y):
            rv = lambda z, u: vertical(z)*mp.diff(lambda w: scalar(w, u), z)
            rh = lambda z, u: horizontal(z, u)*mp.diff(lambda w: scalar(z, w), u)
            return 2*x**3*(lap(trace, x, y)+divergence(rv, rh, x, y))
        errors = []
        for x in [mp.mpf(1)/4, mp.mpf(3)/5]:
            half = mp.mpf(1)/2
            measured = 2*(equation(x, half)+equation(x, -half)-2*equation(x, 0))
            expected = -24*B**2*x**2*mp.diff(S, x, 2)
            errors.append(abs(measured-expected))
            assert abs(expected)>mp.mpf("0.005")
        assert max(errors)<mp.mpf("1e-38")
        print(f"Independent angular quadratic-coefficient error {float(max(errors)):.3g}.")


def forced_system(tolerance):
    # Continue a neutral Maxwell solution on the real ray beyond all roots.
    # No horizon or complex continuation condition is imposed on its Cauchy data.
    a, b = 5/17, 8/17
    A, B = (a+b)/2, (a-b)/2
    n = 2
    P = -n*n
    c = np.array([-3, 1, 2])/100
    proj = np.eye(3)-np.ones((3, 3))/3
    def matrix(y):
        return ((1+2*A+6*B*y)/3)*np.eye(3)-4*proj@np.diag(c)
    force = -c*n*(n-1)/3

    def second(y, field, Lfield):
        return force-2*P*Lfield-(P**2*np.eye(3)+P*matrix(y))@field

    def rhs(t, state):
        y = np.exp(t)
        G = (1-y*y)*(A+B*y)
        derivative = B-2*A*y-3*B*y*y
        u, Du, w, Dw = state.reshape(4, 3)
        A1, A2 = 1-y*derivative/G, -y*y/G
        return np.r_[Du, A1*Du+A2*w, Dw, A1*Dw+A2*second(y, u, w)]

    initial = np.array([[1, -2, 1], [0, 1, -1], [-1, 0, 1], [1, -1, 0]])/4
    targets = np.array([1e3, 1e5, 1e7])
    sol = solve_ivp(rhs, (np.log(8), np.log(targets[-1])), initial.ravel(),
                    method="DOP853", atol=tolerance/10, rtol=tolerance, t_eval=np.log(targets))
    assert sol.success
    result = []
    for y, state in zip(targets, sol.y.T):
        u, _, w, _ = state.reshape(4, 3)
        grav = -c@((P**2+P)*u-2*P*w-3*second(y, u, w))/6
        result.append(grav/y**2)
    return np.array(result)


if __name__ == "__main__":
    curvature_and_flux()
    angular_infinity()
    circle_at_the_cut()
    numerical_curvature()
    coarse, fine = forced_system(2e-10), forced_system(2e-12)
    assert np.max(np.abs(coarse-fine)) < 1e-11
    assert np.all(np.abs(fine[1:]) < .02*np.abs(fine[:-1]))
    print("Forced Maxwell ray, gravitational matter row divided by eta^2: "
          +", ".join(f"{v:.9g}" for v in fine))

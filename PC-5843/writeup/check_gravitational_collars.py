"""Resonances, a horizon curvature observable, and nonlinear minimal collars."""
from itertools import product

import mpmath as mp
import sympy as sp

from check_charged_modes import cone_polynomial
from check_homogeneous_sizes import grav_polynomial


C, N, L = sp.symbols("C N L", real=True)
cubic = C**3 - 10*C**2 + 22*C - 6


def angular_labels():
    p = sp.expand(grav_polynomial(C, N, L))
    assert sp.factor(p.subs(C, 0)) == 3*L**2*(L-2)**2
    assert sp.factor(p.subs(C, -2) - 3*(L+2*N)**2*(L+2*N-2)**2) == 0
    assert sp.factor(p.diff(C).subs(C, 0) + 4*L**2*N*(3*L-4)) == 0
    r, t = sp.symbols("r t", positive=True)
    u = r/(3+2*t)
    ratio = (1+2*u)*(1+2*u/(1+2*t))
    assert sp.factor(ratio.diff(t)).is_negative
    assert sp.factor(p.coeff(C, 4)) == N*(N-1)**2*(3*N-4)

    assert sp.factor(p.subs({N: 4, L: 6}) - 288*(C-1)*cubic) == 0
    assert sp.Poly(cubic, C).is_irreducible
    coefficients = sp.Poly(sp.rem(p, cubic, C), C).all_coeffs()
    a, b, c = coefficients
    resultant = sp.gcd(sp.resultant(a, b, L), sp.resultant(a, c, L))
    assert sp.factor(resultant - 48*N**4*(N-4)*(N-1)**4) == 0
    assert sp.gcd_list([f.subs(N, 1) for f in coefficients]) == L**2
    assert sp.gcd_list([f.subs(N, 4) for f in coefficients]) == L-6
    print("Cubic test: only (order, positive angular degree) = (2, 2).")
    print("Its two physical sizes lie in (2.71800,2.71801) and (6.96505,6.96506).")
    for lo in (271800, 696505):
        x = sp.Rational(lo, 100000)
        assert sp.Poly(cubic, C).count_roots(x, x+sp.Rational(1, 100000)) == 1


def dense_quartics():
    x = sp.Poly(C, C, modulus=13)
    f = sp.Poly(grav_polynomial(C, 25, 110), C, modulus=13).monic()
    assert f.as_expr() == C**4+6*C**3-5*C**2-6*C+6
    residue = (x**169-x) % f
    assert residue.as_expr() == 3*C**3-3*C**2+5*C-2 and f.gcd(residue).is_one
    # Separately enumerate all monic factors of degrees one and two.
    for degree in (1, 2):
        for coefficients in product(range(13), repeat=degree):
            divisor = sp.Poly.from_list([1, *coefficients], C, modulus=13)
            assert not (f % divisor).is_zero
    rho, t, h = sp.symbols("rho t h", positive=True)
    size = rho**2+h*t
    limit = sp.expand(h**4 * grav_polynomial(size, h**-2, rho*(rho+h)/h**2)/3)
    scale = rho**2*(rho**2+2)
    assert sp.factor(limit.subs(h, 0) - ((rho-t)**2-3*scale)*((rho-t)**2-scale/3)) == 0
    print("Modulo 13 the quartic has no linear or quadratic factor; limiting four roots verified.")
    mp.mp.dps = 60
    for n in (5, 18, 57, 200, 1006):
        j = 2*n
        angular = j*(j+1)
        polynomial = sp.Poly(grav_polynomial(C, n*n, angular), C)
        (left, right), multiplicity = polynomial.intervals(eps=sp.Rational(1, 10**15))[-1]
        assert multiplicity == 1 and left > 4
        # Independently evaluate the unshifted curvature equation in (80).
        def unshifted(size):
            return cone_polynomial(n+1, size, 0, angular)
        left_mp = mp.mpf(str(left.p))/int(left.q)
        right_mp = mp.mpf(str(right.p))/int(right.q)
        assert unshifted(left_mp)*unshifted(right_mp) < 0
        root = mp.findroot(unshifted, (left_mp, right_mp), verify=False)
        assert left_mp < root < right_mp
        print(f"order {n}, degree {j}, largest C = {float(root):.10f}, "
              f"n(C-4) = {float(n*(root-4)):.7f}")


def vertical_ricci():
    """Use a real zonal perturbation in direct complex coordinates at its pole."""
    mp.mp.dps = 55
    size = mp.findroot(lambda c: c**3-10*c**2+22*c-6, 7)
    n, j = 2, 2
    radial = mp.mpf("0.79")
    def potential(t, b, eps):
        x = (t+b)**size
        y = mp.legendre(j, (t-b)/(t+b))
        return x/size + eps*x**(n+1)*y
    def entries(t, eps):
        vertical = mp.diff(lambda v: potential(v, 0, eps), t)
        vertical += t*mp.diff(lambda v: potential(v, 0, eps), t, 2)
        horizontal = mp.diff(lambda b: potential(t, b, eps), 0)
        return vertical, horizontal
    def eigenvalue(eps):
        def log_volume(t):
            v, h = entries(t, eps)
            return mp.log(v*h)
        numerator = mp.diff(log_volume, radial) + radial*mp.diff(log_volume, radial, 2)
        return -numerator/(2*entries(radial, eps)[0])
    expected = -size*n*n*(size*(n+1)*(n+2)-j*(j+1))/2
    x = radial**size
    error = abs(mp.diff(eigenvalue, 0)/x**(n-1) - expected)
    assert error < mp.mpf("1e-48")
    print("The vertical Ricci derivative from the Hermitian determinant agrees within 1e-48.")


def highest_gravity_source(n, j):
    """Compute the highest angular projection of the quadratic curvature source.

    Treat z and conjugate w independently and evaluate at z=(1,0), w=(1,1).
    A highest harmonic is Y=(z1*w2/(z.w))**j. At amplitude order k every
    scalar in this calculation is a known radial power times Y**k.
    """
    def jets(s, k):
        power = C*s-j*k
        weight = j*k
        hessian = sp.Matrix([[power*(power+weight), weight*(power+weight)],
                             [power*(power-1), power*(weight+1)]])
        dz = sp.Matrix([power+weight, power])
        dw = sp.Matrix([power, weight])
        return hessian, dz, dw

    def simplify(matrix):
        return matrix.applyfunc(sp.factor)

    def multiply(a, b):
        # Matrix-valued coefficient series, through amplitude order two.
        return [simplify(sum((a[i]*b[k-i] for i in range(k+1)),
                             sp.zeros(a[0].rows, b[0].cols))) for k in range(3)]

    def hist_hessian(values, shift):
        return [v*jets(n*k+shift, k)[0] for k, v in enumerate(values)]

    g0 = jets(1, 0)[0]/C
    g1 = jets(n+1, 1)[0]
    u = g0.inv()*g1
    inverse = [simplify(a*g0.inv()) for a in (sp.eye(2), -u, u*u)]
    log_coefficients = [0, sp.factor(u.trace()), sp.factor(-(u*u).trace()/2)]
    volume_hessian = hist_hessian(log_coefficients, 0)
    volume_hessian[0] = 2*(C-1)*sp.Matrix([[0, 0], [-1, 1]])
    ricci = multiply(inverse, [-v/2 for v in volume_hessian])
    scalar = [sp.factor(2*v.trace()) for v in ricci]
    scalar_hessian = multiply(inverse, hist_hessian(scalar, -1))
    ricci_squared = multiply(ricci, ricci)
    determinant = [sp.factor((sum(ricci[i].trace()*ricci[k-i].trace()
                                  for i in range(k+1))-ricci_squared[k].trace())/2)
                   for k in range(3)]
    w = [sp.factor(m.trace()/2-8*d/3) for m, d in zip(scalar_hessian, determinant)]
    lap_w = multiply(inverse, hist_hessian(w, -2))
    contraction = multiply(ricci, scalar_hessian)
    dz = [v*jets(n*k-1, k)[1] for k, v in enumerate(scalar)]
    dw = [v*jets(n*k-1, k)[2].T for k, v in enumerate(scalar)]
    gradient = multiply(multiply(dw, inverse), dz)
    equation = [sp.factor(a.trace()+b.trace()+g[0]/2)
                for a, b, g in zip(lap_w, contraction, gradient)]
    assert equation[0] == 0
    assert sp.factor(6*equation[1]+grav_polynomial(C, n*n, j*(j+1))) == 0
    return equation[2]


def second_order():
    n = j = 2
    source = highest_gravity_source(n, j)
    linear_at_four = -grav_polynomial(C, (2*n)**2, (2*j)*(2*j+1))/6
    def residue(expr):
        a, b = sp.fraction(sp.cancel(expr))
        return sp.factor(sp.rem(a*sp.invert(b, cubic, C), cubic, C))
    correction = residue(-source/linear_at_four)
    assert residue(source+linear_at_four*correction) == 0
    assert sp.expand(800630950*correction-9*(8096118*C**2+159676127*C-122207250)) == 0
    print("Quadratic source at the cubic sizes:", residue(source))
    print("Coefficient of the order-four, degree-four potential:", correction)
    return residue(source), correction


def finite_metric_test(source, correction):
    """Evaluate the full curvature equation at finite amplitudes in other coordinates.

    z=(exp(u),exp(u)*v), w=(exp(U)*V,exp(U)). Set p=u+U, q=v+V.
    The Hermitian Hessian becomes the ordinary p,q Hessian. Homogeneity lets
    us take the required exact finite jets by ordinary numerical differentiation
    in the amplitude variable at each independent finite evaluation point.
    """
    mp.mp.dps = 75
    size = mp.findroot(lambda c: c**3-10*c*c+22*c-6, 7)
    expected = sp.lambdify(C, source, "mpmath")(size)
    coefficient = sp.lambdify(C, correction, "mpmath")(size)
    n = j = 2
    b, c = size*n, size*n-j

    def monomial(beta, gamma):
        return mp.matrix([[beta**2, beta*gamma], [beta*gamma, gamma*(gamma-1)]])

    def equation(at, k):
        def metric(u):
            return (monomial(size, size)/size
                    + u*monomial(size+b, size+c) + k*u**2*monomial(size+2*b, size+2*c))

        def jets(terms, beta, gamma, u):
            shift = u-at
            v = mp.polyval(terms[::-1], shift)
            first = mp.polyval([a*i for i, a in enumerate(terms) if i][::-1], shift)
            second = mp.polyval([a*i*(i-1) for i, a in enumerate(terms) if i>1][::-1], shift)
            euler = u*first
            euler2 = u*u*second+euler
            cross = beta*gamma*v + (beta*c+gamma*b)*euler + b*c*euler2
            hess = mp.matrix([[beta*beta*v+2*beta*b*euler+b*b*euler2, cross],
                              [cross, gamma*(gamma-1)*v+(2*gamma-1)*c*euler+c*c*euler2]])
            return mp.matrix([beta*v+b*euler, gamma*v+c*euler]), hess

        logdet = mp.taylor(lambda u: mp.log(-mp.det(metric(u))), at, 6)
        def ricci(u):
            volume = jets(logdet, 0, 0, u)[1]
            volume[1, 1] -= 2*size-2
            return -metric(u)**-1*volume/2
        def trace(a):
            return a[0, 0]+a[1, 1]
        def determinant(a):
            return a[0, 0]*a[1, 1]-a[0, 1]*a[1, 0]
        scalar = mp.taylor(lambda u: 2*trace(ricci(u)), at, 4)
        def scalar_hessian(u):
            return metric(u)**-1*jets(scalar, -size, -size, u)[1]
        w = mp.taylor(lambda u: trace(scalar_hessian(u))/2-8*determinant(ricci(u))/3, at, 2)
        inverse = metric(at)**-1
        gradient = jets(scalar, -size, -size, at)[0]
        return (trace(inverse*jets(w, -2*size, -2*size, at)[1]+ricci(at)*scalar_hessian(at))
                + (gradient.T*inverse*gradient)[0]/2)

    eps = mp.mpf("1e-18")
    for k, target in [(0, expected), (coefficient, 0)]:
        observed = (equation(eps, k)+equation(-eps, k)-2*equation(0, k))/(2*eps**2)
        assert abs(observed-target) < mp.mpf("1e-16")
    print("Independent finite-metric test: source and corrected residual agree within 1e-16.")


if __name__ == "__main__":
    angular_labels()
    dense_quartics()
    vertical_ricci()
    finite_metric_test(*second_order())

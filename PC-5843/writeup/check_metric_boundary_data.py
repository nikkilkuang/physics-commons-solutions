"""Checks for STU matter reconstruction from the boundary metric, section 107."""

import itertools

import mpmath as mp
import sympy as sp


def check_scalar_coefficients():
    z = sp.symbols("z")
    u, v, w, h, lap = sp.symbols("u v w h lap")
    phi = u*z**2 + v*z**4 + w*z**6
    exp_phi = sum(phi**i / sp.factorial(i) for i in range(5))
    exp_minus_phi = sum((-phi)**i / sp.factorial(i) for i in range(5))
    # The species-linear term disappears when the three logarithms sum to zero.
    nonlin = sp.expand(exp_minus_phi + phi - 1)
    assert nonlin.coeff(z, 4) == u**2 / 2
    assert nonlin.coeff(z, 6) == u*v - u**3 / 6
    assert nonlin.coeff(z, 8) == u*w + v**2/2 - u**2*v/2 + u**4/24
    assert sp.expand(exp_phi - exp_minus_phi - 2*phi).coeff(z, 6) == u**3/3
    normal = z**2*sp.diff(phi, z, 2) - 3*z*sp.diff(phi, z) + 4*phi
    source = sp.expand(normal + z**3*h*sp.diff(phi, z) + z**4*lap)
    assert source.coeff(z, 4) == 4*v + 2*h*u + lap
    assert source.coeff(z, 6).coeff(w) == 16
    mean_sq = sp.symbols("mean_sq")
    sol_v = (2*(u**2 - mean_sq) - 2*h*u - lap)/4
    cubic = sp.expand(nonlin.coeff(z, 6).subs(v, sol_v))
    assert cubic == u**3/3 - mean_sq*u/2 - h*u**2/2 - lap*u/4
    # Traceless orthonormal species plane and the extremal cubic.
    a, b = sp.symbols("a b", real=True)
    n = sp.Matrix([sp.sqrt(sp.Rational(2, 3))*a,
                   -a/sp.sqrt(6) + b/sp.sqrt(2), -a/sp.sqrt(6) - b/sp.sqrt(2)])
    assert sp.expand(n.dot(n)) == a*a + b*b
    assert sp.simplify(sum(t**3 for t in n) - (a**3 - 3*a*b*b)/sp.sqrt(6)) == 0
    # Obstruction to a wrong sign in the coefficient at order six of phi.
    c1, c2 = sp.symbols("c1 c2")
    centered = sp.Matrix([c1, c2, -c1-c2])
    perp = sp.ones(3, 1).cross(centered)
    product = sp.prod(centered[i]-centered[j] for i, j in [(1, 0), (2, 0), (2, 1)])
    assert sp.factor(perp.dot(centered.applyfunc(lambda e: e**2)) - product) == 0


def check_einstein_coefficients():
    # Direct five-dimensional contractions in null FG boundary coordinates.
    z = sp.symbols("z", positive=True)
    g0 = sp.Matrix([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    g = sp.diag(1, g0)/z**2
    g_inv = g.inv()
    j = sp.Matrix(sp.symbols("j0:4"))
    F = sp.zeros(5)
    F[0, 1:] = 2*z*j.T
    F[1:, 0] = -2*z*j
    # Arbitrary tangential field starts at order two.
    for i, k in itertools.combinations(range(1, 5), 2):
        F[i, k] = z**2 * (2*i-k)
        F[k, i] = -F[i, k]
    ff = F*g_inv*F.T
    f_squared = sp.trace(g_inv*ff)
    assert sp.expand(f_squared).coeff(z, 6) == sp.expand(8*(j.T*g0*j)[0])
    stress = ff - g*f_squared/6
    leading = stress[1:, 1:].applyfunc(lambda e: sp.expand(e).coeff(z, 4))
    gram = 4*j*j.T - sp.Rational(4, 3)*(j.T*g0*j)[0]*g0
    assert (leading-gram).applyfunc(sp.expand) == sp.zeros(4)
    assert sp.simplify(sp.expand(stress[0, 0]).coeff(z, 4)
                       - sp.Rational(8, 3)*(j.T*g0*j)[0]) == 0
    U, c, t, p1, p2, p3 = sp.symbols("U c t p1 p2 p3", nonzero=True)
    w = sp.Matrix([U, p1, p2, p3])
    k = sp.Matrix([0, 1, 0, 0])
    recovered = w + t*k/U
    residual = t*g0 + w*w.T + c**2*k*k.T - recovered*recovered.T
    assert residual[0, :].applyfunc(sp.factor) == sp.zeros(1, 4)
    expected = t**2 * (c**2 - t*(t+(w.T*g0*w)[0])/U**2)
    assert sp.factor(residual[1:, 1:].det() - expected) == 0


def check_eighth_metric_coefficient():
    # Work before projection on the species plane. O is the remaining
    # reflection after agreement of the three scalar coefficients at infinity.
    eta = sp.Matrix([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    one = sp.ones(3, 1)
    u = sp.Matrix([3, 1, -4])
    m = one.cross(u)
    O = sp.eye(3) - 2*m*m.T/m.dot(m)
    k = sp.Matrix([0, 1, 0, 0])
    j = one*sp.Matrix([[2, 6, -3, 1]]) + u*sp.Matrix([[1, -2, 3, 5]]) + m*k.T/7
    assert O*u == u and O*one == one and O*m == -m
    # A common angular Maxwell operator, including the divergence of dj,
    # has arbitrary values at the point and transforms by the same O.
    linear = sp.Matrix(3, 4, lambda i, a: (3*i-7*a+i*a**2)/sp.Integer(9))
    z = sp.symbols("z", positive=True)
    def coefficient(currents, angular):
        result = sp.zeros(4)
        for i in range(3):
            field = currents.row(i).T
            b = u[i]*field + angular.row(i).T
            normal = 2*z*field + 4*z**3*b
            # Radial Maxwell divergence at order z from the angular
            # and metric terms is -8*z*angular, by this normalization.
            derivative = ((1-2*z**2*u[i])*normal/z).diff(z)
            assert derivative.applyfunc(lambda a: sp.expand(a).coeff(z, 1)) == 8*angular.row(i).T
            raw = z**2*(1-2*z**2*u[i])*normal*normal.T
            result += raw.applyfunc(lambda a: sp.expand(a).coeff(z, 6))
        return result - sp.trace(eta*result)*eta/4
    measured = coefficient(O*j, O*linear) - coefficient(j, linear)
    gram = (O*j).T*sp.diag(*u)*(O*j) - j.T*sp.diag(*u)*j
    assert measured == 8*(gram-sp.trace(eta*gram)*eta/4)
    assert gram.rank() == 2 and measured != sp.zeros(4)
    # The unweighted angular Maxwell contractions at this order are
    # unchanged because the reflection is constant and orthogonal.
    assert (O*linear).T*(O*j) == linear.T*j


def check_charge_potentials():
    # Evaluate the *unprojected* Appendix B physical potentials before
    # projecting the numerical curvatures on the orthogonal species direction.
    # x=L(eta)/z^2 is an arbitrary smooth change of conformal representative.
    mp.mp.dps = 90
    a, b = mp.mpf(1)/8, mp.mpf(1)/6
    z_eval = mp.mpf("1e-13")
    worst = mp.mpf(0)
    cases = 0
    for charges in [(1, 2, -3), (-3, 1, 2), (1, 1, -2), (-1, -1, 2)]:
        K = [mp.mpf(s)/40 for s in charges]
        c = [s/12 for s in K]
        normal = [c[2]-c[1], c[0]-c[2], c[1]-c[0]]
        normal = [s/mp.norm(normal) for s in normal]
        # Main-text near-horizon definition uses zeta_I = 1 in unit AdS radius.
        C1 = sum(K[i]*K[j] for i in range(3) for j in range(i))/3
        C2 = mp.fprod(K)
        for eta in map(mp.mpf, ["-0.7", "0.1", "0.6"]):
            L = (2 + mp.sin(eta))/3
            delta = (a+b+(a-b)*eta)/2
            kappa2 = (-9*a*a*b*b + 6*a*b*(1+a+b)**2
                      - (1+a+b)**3*(a+b-mp.mpf(1)/3) + 4*C2/3
                      - 2*C1*(a*a+b*b-a*b+C1/2-1))
            assert kappa2 > 0 and min(K) > 3*(a+b)/2+abs(a-b)/2-1
            def potentials(z):
                x = L/z**2
                h_inv = [1 + ((1+a+b)/3 - delta + s/3)/(4*x) for s in K]
                f = mp.fprod(h_inv)**(-mp.mpf(1)/3)
                omega_s = (2*x + (1-delta)/2 -
                           (6*delta-a*a-b*b+a*b-2*(a+b)-1-C1)/(48*x))
                omega_phi = (a-b)*(1-delta/(4*x))*(1-eta**2)/4
                output = []
                for i in range(3):
                    t_i = 1/h_inv[i]
                    other = [j for j in range(3) if i!=j]
                    magnetic_phi = -sum(
                        (mp.mpf(3)/4*(a-b)*(1-eta**2)
                         + (1-(a+b)/2+K[j])*eta)/6 for j in other)
                    output.append((mp.log(t_i/f), t_i,
                                   t_i*omega_s-2*x,
                                   t_i*(omega_s*eta+omega_phi)-2*x*eta+magnetic_phi))
                return output
            P = potentials(z_eval)
            for i in range(3):
                worst = max(worst, abs(P[i][0]/z_eval**2 + c[i]/L))
            coefficient = sum(normal[i]*c[i]**2 for i in range(3))/L**2
            for idx, k_comp in enumerate((0, -2*L, -2*L*eta), start=1):
                value = sum(normal[i]*mp.diff(lambda z: potentials(z)[i][idx], z_eval)
                            for i in range(3))/(2*z_eval)
                worst = max(worst, abs(value + coefficient*k_comp))
            cases += 1
    assert worst < mp.mpf("1e-24"), worst
    return cases, worst


def check_nonzero_rank_branch():
    # Construct nonconstant-angle *pointwise* stress data in an inertial
    # boundary frame. The global step is necessary to exclude this branch.
    mp.mp.dps = 80
    g = mp.diag([-1, 1, 1, 1])
    k = mp.matrix([-1, 1, 0, 0])
    extreme = mp.mpf(0)
    count = 0
    for U, c, m in itertools.product((1, 3, 5), (-2, 1), (1, 4)):
        w = mp.matrix([U+1, -1, m, mp.mpf(1)/3])
        norm_w = (w.T*g*w)[0]
        t = (mp.sqrt(norm_w**2+4*c**2*U**2) - norm_w)/2
        assert t > 0
        p = w + t*k/U
        root = mp.sqrt(t)
        B = mp.matrix([0, 0, root, 0]) - k*root*w[2]/U
        q = mp.matrix([0, 0, 0, root]) - k*root*w[3]/U
        residual = p*p.T+q*q.T+B*B.T-w*w.T-c**2*k*k.T-t*g
        extreme = max(extreme, max(abs(e) for e in residual))
        assert abs((q.T*g*q)[0]-t) < mp.mpf("1e-66")
        count += 1
    assert extreme < mp.mpf("1e-66")
    return count, extreme


if __name__ == "__main__":
    check_scalar_coefficients()
    check_einstein_coefficients()
    check_eighth_metric_coefficient()
    print("Exact BF scalar, five-dimensional Maxwell stress, null-frame determinant,"
          " cubic, Vandermonde and next-order Einstein-Maxwell reflection tests passed.")
    count, err = check_charge_potentials()
    print(f"{count} direct KLR potential and scalar tests; maximum coefficient error {mp.nstr(err, 6)}.")
    count, err = check_nonzero_rank_branch()
    print(f"{count} pointwise positive-rank alternatives; maximum inertial Einstein residual {mp.nstr(err, 6)}.")

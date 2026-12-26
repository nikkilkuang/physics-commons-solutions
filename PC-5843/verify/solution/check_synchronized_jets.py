"""Checks for the STU scale, Gaussian-null cut freedom, and magnetic frequency."""

import mpmath as mp
import sympy as sp


def sublevel_volume():
    a, b, k, l, eta, D, s = sp.symbols("a b k l eta D s", nonzero=True)
    charges = (k, l, -k-l)
    d2 = 1-(a+b)/2-3*(a-b)*eta/2
    factors = [d2+value for value in charges]
    c1 = -sum(value**2 for value in charges)/6
    pairs = sum(factors[i]*factors[j] for i in range(3) for j in range(i))
    assert sp.expand(pairs-3*(d2**2+c1)) == 0
    det = sp.Matrix([[(1-eta)/a, (1+eta)/b], [-1/a, 1/b]]).det()
    assert sp.factor(det-2/(a*b)) == 0
    angular = (2*sp.pi)**2 * det
    integrated = sp.integrate(sp.expand(pairs), (eta, -1, 1))/(3*D)**3
    slope = 16*sp.pi**2*s*((1-(a+b)/2)**2+3*(a-b)**2/4+c1)/(9*a*b*D**3)
    assert sp.factor(s*angular*integrated-slope) == 0

    # Differentiate the original cubed level equation before using its root
    # at zero. The open model branch has a nonzero derivative in Q.
    c, q = sp.symbols("c q")
    equation = (3*D*q)**3-sp.prod(F+3*s*c*q for F in factors)
    dq = -equation.diff(c).subs(c, 0)/equation.diff(q).subs(c, 0)
    assert sp.factor(q*dq-s*pairs/(3*D)**3) == 0

    # The radial gauge contributes an exact cancellation between the volume
    # density and the moving face; an angular gauge contributes a divergence.
    r, n, kappa = sp.symbols("r n kappa", positive=True)
    delta, mass = sp.Function("delta")(eta), sp.Function("mass")(eta)
    velocity, tang = sp.Function("v")(eta), sp.Function("t")(eta)
    density_variation = (n+2)*velocity*mass+sp.diff(tang*mass, eta)
    lapse_variation = velocity*delta+tang*delta.diff(eta)
    integrand = delta**(-n-2)*(density_variation/(n+2)-mass*lapse_variation/delta)
    exact = sp.diff(delta**(-n-2)*mass*tang, eta)/(n+2)
    assert sp.simplify(integrand-exact) == 0
    print("Sublevel density, moving-face gauge cancellation, and the explicit "
          "angular integral (86d) agree as symbolic identities.")


def independent_lapse_slope():
    # Directly invert the positive lapse for each latitude and compare the
    # two small-level volumes. The tested derivative is in the lapse level.
    mp.mp.dps = 65
    a, b = mp.mpf(5)/17, mp.mpf(8)/17
    charges = (mp.mpf(1)/80, -mp.mpf(1)/100, -mp.mpf(1)/400)
    c1 = -sum(x*x for x in charges)/6
    D = mp.mpf(4)
    angular = 8*mp.pi**2/(a*b)
    h = mp.mpf("1e-11")
    for scale in (mp.mpf(4), -mp.mpf(3)):
        def volume_density(c, y):
            factors = [1-(a+b)/2-3*(a-b)*y/2+q for q in charges]
            def lapse_residual(Q):
                product = mp.fprod(v+3*scale*c*Q for v in factors)
                return 3*D*Q/product**(mp.mpf(1)/3)-1
            Q = mp.findroot(lapse_residual, (mp.mpf(".02"), mp.mpf(".1")))
            return Q**2/2
        estimate = angular*mp.quad(lambda y: (volume_density(h, y)
                                   -volume_density(-h, y))/(2*h), [-1, 1])
        exact = 16*mp.pi**2*scale*((1-(a+b)/2)**2
                                   +3*(a-b)**2/4+c1)/(9*a*b*D**3)
        relative = abs(estimate/exact-1)
        assert relative < mp.mpf("1e-20")
        print("Direct lapse-level quadrature, scale", int(scale), "slope",
              mp.nstr(estimate, 17), "relative difference", mp.nstr(relative, 4))


def gaussian_null_cut():
    v, r, y, z = coords = sp.symbols("v r y z", real=True)
    metric = sp.Matrix([[-r**2*(2+z*z), 1, r*(1+y), r*(2-z)],
                        [1, 0, 0, 0],
                        [r*(1+y), 0, 2+y*y, y*z],
                        [r*(2-z), 0, y*z, 3+z*z]])
    gamma = metric[2:, 2:]
    beta = sp.Matrix([1+y, 2-z])
    cut = y*y*z+2*z
    grad = gamma.inv()*sp.Matrix([cut.diff(y), cut.diff(z)])
    tang = -grad
    speed = -beta.dot(tang)/2
    null_normal = sp.Matrix([-tang.dot(gamma*tang)/2, 1, *tang])
    at_cut = metric.subs(r, 0)
    assert sp.factor(null_normal.dot(at_cut*null_normal)) == 0
    assert (at_cut*null_normal)[0] == 1
    for axis in (2, 3):
        tangent = sp.eye(4)[:, axis]+cut.diff(coords[axis])*sp.eye(4)[:, 0]
        assert sp.factor(tangent.dot(at_cut*null_normal)) == 0
    # Independent second term of the finite change obtained from the
    # transverse geodesic equation rather than the linear gauge equation.
    inverse_row = at_cut.inv()[1, :]
    gamma_r = sp.Matrix(4, 4, lambda i, j:
        sum(inverse_row[h]*(metric[j, h].diff(coords[i])+metric[i, h].diff(coords[j])
                          -metric[i, j].diff(coords[h])).subs(r, 0)/2 for h in range(4)))
    assert sp.factor(null_normal.dot(gamma_r*null_normal)+2*speed) == 0
    field = sp.Matrix([cut, r*r*speed, *list(r*tang)])
    jac = field.jacobian(coords)
    lie = sum((field[i]*metric.diff(x) for i, x in enumerate(coords)),
              sp.zeros(4))+jac.T*metric+metric*jac
    assert all(sp.factor(value) == 0 for value in lie[1, :])
    # The only order-n kernel left by the three radial metric rows.
    for n in (1, 2, 3, 7):
        aa, bb, cc, dd, ay, az = sp.symbols("a b c d a_y a_z")
        spatial = sp.Matrix([cc, dd])
        rows = [(n-1)*aa, *list(n*gamma*spatial+sp.Matrix([ay, az])
                +(n-1)*beta*aa), (n+1)*bb+n*beta.dot(spatial)]
        matrix = sp.Matrix(rows).jacobian([aa, bb, cc, dd]).subs({y: 1, z: -2})
        assert matrix.rank() == (3 if n == 1 else 4)
    print("The finite cut has the required null normal and second radial "
          "coefficient. The higher-order Gaussian-null residual is zero.")


def magnetic_frequency():
    t = sp.symbols("t", real=True)
    x = sp.exp(t)
    W = sp.diag(1+2*x, 3+x)
    K = sp.Matrix([[x-2, 3], [3, 2*x+1]])
    A = W.inv()*K
    assert (A.T*W-W*A).applyfunc(sp.simplify).is_zero_matrix
    u, v = sp.symbols("u v")
    b = sp.Matrix([u, v])
    bdot = A*b
    norm2 = b.dot(W*b)
    N = b.dot(W*bdot)/norm2
    residual = bdot-N*b
    predicted = (2*residual.dot(W*residual)+b.dot(W*A.diff(t)*b)
                 +residual.dot(W.diff(t)*b))/norm2
    actual = N.diff(t)+N.diff(u)*bdot[0]+N.diff(v)*bdot[1]
    assert sp.factor(actual-predicted) == 0
    print("The varying-inner-product frequency formula used in (98) holds "
          "identically in the two-mode stress test.")


if __name__ == "__main__":
    sublevel_volume()
    independent_lapse_slope()
    gaussian_null_cut()
    magnetic_frequency()

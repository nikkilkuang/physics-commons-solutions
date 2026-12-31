"""Exact checks of the covariance convention, the resolvent and scale constants."""

import sympy as sp


def require_zero(matrix):
    assert all(sp.factor(entry) == 0 for entry in matrix)


def symplectic_form(k):
    return sp.BlockMatrix([[sp.zeros(k), sp.eye(k)], [-sp.eye(k), sp.zeros(k)]]).as_explicit()


def family_covariance():
    # Two spectator modes, in q-target, p-target, q-spectators, p-spectators order.
    lam = sp.symbols("lambda", positive=True)
    theta, theta_ref, a1, a2, a1_ref, a2_ref = sp.symbols(
        "theta theta_ref a1 a2 a1_ref a2_ref", real=True
    )
    # Independent columns are Q, X1, X2, xi, e1, e2, f1, f2.
    transform = sp.Matrix([
        [1, 0, 0, 0, 0, 0, 0, 0],
        [theta, a1, a2, 1, 0, 0, 0, 0],
        [0, 1, 0, 0, 1, 0, 0, 0],
        [0, 0, 1, 0, 0, 1, 0, 0],
        [0, 0, 0, 0, 0, 0, 1, 0],
        [0, 0, 0, 0, 0, 0, 0, 1],
    ])
    cold = 1 / (4 * lam)
    cov = transform * sp.diag(lam, lam, lam, cold, cold, cold, lam, lam) * transform.T
    test_row = sp.Matrix([[-theta_ref, 1, -a1_ref, -a2_ref, 0, 0]])
    expected_variance = cold * (1 + a1_ref**2 + a2_ref**2) + lam * (
        (theta - theta_ref)**2 + (a1 - a1_ref)**2 + (a2 - a2_ref)**2
    )
    assert sp.expand((test_row * cov * test_row.T)[0] - expected_variance) == 0
    assert sp.expand(sp.trace(cov) - lam * (5 + theta**2 + a1**2 + a2**2) - 3*cold) == 0
    assert 40**2 > 8**2 * 17
    assert sp.Rational(7, 8) * sp.Rational(2, 3) == sp.Rational(7, 12)


def joint_precision():
    theta = sp.symbols("theta", real=True)
    lam = sp.symbols("lambda", positive=True)
    z = sp.Matrix([[2, 1], [1, 3]])
    t = sp.Matrix([[1, 3], [3, -1]])
    assert z * t != t * z
    seed = sp.BlockMatrix([[z, z*t], [t*z, t*z*t + z.inv()/4]]).as_explicit()
    omega = symplectic_form(2)
    require_zero(seed * omega * seed - omega/4)

    eye = sp.eye(2)
    u = eye.col_join(theta * eye)
    j = sp.zeros(2).col_join(eye)
    d = lam*u*u.T + j*j.T/(4*lam) + seed
    g = eye/lam + z.inv()
    c = (theta*eye-t)*g.inv()*(theta*eye-t) + g/4
    direct_schur = d[2:, 2:] - d[2:, :2]*d[:2, :2].inv()*d[:2, 2:]
    require_zero(direct_schur - c)
    alpha = theta*eye - t + sp.I*g/2
    require_zero(alpha*g.inv()*alpha.H - c)
    # Exact rational lambda keeps the symbolic inverse compact; theta remains free.
    alpha_inv = alpha.subs(lam, sp.Rational(7, 3)).inv()
    c_inv = c.subs(lam, sp.Rational(7, 3)).inv()
    require_zero(c_inv - sp.I*(alpha_inv - alpha_inv.H))


def constants_and_recursion():
    nu = sp.symbols("nu", positive=True)
    # nu+2 degrees of freedom avoids a conditional symbolic integral.
    shape = (nu+2)/2
    reciprocal_mean = sp.gamma(shape-1) / (2*sp.gamma(shape))
    assert sp.simplify(sp.expand_func(reciprocal_mean) - 1/nu) == 0
    b, delta = sp.symbols("b delta", positive=True)
    assert sp.expand(delta**2 + b**2 - 2*b*delta - (delta-b)**2) == 0

    log_lam, log_k = sp.symbols("log_lambda log_K", real=True)
    log_u = log_lam - 14*log_k
    for epoch in range(16):
        expected = log_lam/2**epoch - 14*log_k*(2 - sp.Rational(1, 2**epoch))
        assert sp.expand(log_u - expected) == 0
        log_u = log_u/2 - 14*log_k

    for n in [6, 7, 8, 17, 100]:
        d = n-1
        m = d//2
        assert 3*m >= n
        for r in range(1, m+1):
            assert sp.Rational(r, d-r-1) <= 2
        for budget in [0, 1, n, 10*n, n**3]:
            k_bound = 100*(budget+n+1)**2
            fail = sp.Rational(2+budget*d+2*budget**2+2*budget, k_bound**2)
            assert fail < sp.Rational(1, 100)
            # e < 3 makes these purely rational checks.
            assert sp.Rational(1, 100) + sp.Rational(3*(budget+1)**2, k_bound**4) < sp.Rational(1, 20)
            assert sp.Rational(12*budget, k_bound**6) + sp.Rational(4, k_bound**7) < 1


if __name__ == "__main__":
    family_covariance()
    print("Exact family energy and distinguishing quadrature: passed")
    joint_precision()
    print("Exact noncommuting two-mode Schur and resolvent identities: passed")
    constants_and_recursion()
    print("Exact moment, scalar inequalities and width recursion: passed")

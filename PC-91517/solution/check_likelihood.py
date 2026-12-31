"""High-precision likelihood check on an epoch crossed by an entangled batch."""

import mpmath as mp


def stack(top, bottom):
    return mp.matrix(top.tolist() + bottom.tolist())


def blocks(top_left, top_right, bottom_left, bottom_right):
    return mp.matrix(
        [left + right for left, right in zip(top_left.tolist(), top_right.tolist())]
        + [left + right for left, right in zip(bottom_left.tolist(), bottom_right.tolist())]
    )


def length_squared(x):
    return (x.T*x)[0]


def log_density(y, mean, covariance):
    # Direct Cholesky evaluation of the full observation law, including determinant.
    factor = mp.cholesky(covariance)
    standardized = mp.lu_solve(factor, y-mean)
    return -sum(mp.log(factor[i, i]) for i in range(len(y))) - length_squared(standardized)/2


def check_boundary_crossing():
    n, budget = 9, 7
    d, k = n-1, 5
    m = d//2
    assert k > m and budget//m == 1 and budget-k < m
    big_k = mp.mpf(100)*(budget+n+1)**2
    lam = mp.mpf(10)**180
    theta = mp.mpf(1)/3
    a = mp.matrix([mp.mpf(j-3)/13 for j in range(d)])
    h0 = big_k**(-14)
    w1 = big_k**(-10)*mp.sqrt(h0/lam)

    # A joint seed whose poles miss theta by only (2,...,6)*h0.
    eye = mp.eye(k)
    direction = mp.matrix([i+1 for i in range(k)])
    rotation = eye - 2*direction*direction.T/length_squared(direction)
    distances = mp.diag([(i+2)*h0 for i in range(k)])
    tmat = theta*eye - rotation*distances*rotation.T
    gmat = 2*rotation*distances*rotation.T
    zmat = (gmat-eye/lam)**-1
    seed = blocks(zmat, zmat*tmat, tmat*zmat, tmat*zmat*tmat + (zmat**-1)/4)
    injection = stack(mp.zeros(k), eye)
    x_old = mp.matrix(k, d)
    for i in range(k):
        for j in range(d):
            x_old[i, j] = mp.sqrt(lam)*((i+1)*(j+3) % 9 - 4)/6

    def covariance(value):
        u = stack(eye, value*eye)
        return lam*u*u.T + injection*injection.T/(4*lam) + seed

    residual = mp.matrix([mp.mpf((i*3) % 7 - 2)/5 for i in range(2*k)])
    y_old = injection*x_old*a + mp.cholesky(covariance(theta))*residual
    # The first batch crosses the start of epoch 1. Its entire likelihood stays old.
    x_recent = mp.sqrt(lam)*mp.matrix([[1, 2, 0, 0, 1, -1, 0, 1], [2, 0, 1, -1, 0, 0, 2, 1]])
    q_recent = mp.sqrt(lam)*mp.matrix([1, -2])
    v = -x_recent.T*mp.lu_solve(x_recent*x_recent.T, q_recent)
    p_recent = theta*q_recent + x_recent*a + mp.matrix([1, -1])/(2*mp.sqrt(lam))
    assert mp.norm(x_recent*v + q_recent)/mp.sqrt(lam) < mp.mpf("1e-350")

    def path_terms(shift):
        shifted_a = a+shift*v
        mean_old = injection*x_old*shifted_a
        old = log_density(y_old, mean_old, covariance(theta+shift))
        prior = -((theta+shift)**2 + d*length_squared(shifted_a))/2
        recent = -2*lam*length_squared(p_recent - (theta+shift)*q_recent - x_recent*shifted_a)
        return old+prior+recent, recent

    baseline, recent0 = path_terms(0)
    changes = []
    for multiple in [-1, -mp.mpf('0.4'), mp.mpf('0.7'), 1]:
        total, recent = path_terms(multiple*w1)
        changes.append(abs(total-baseline))
        assert abs(recent-recent0) < mp.mpf('1e-220')
    assert 0 < max(changes) < 1
    # A shift on the unattenuated square-root scale makes the same calculation
    # numerically resolvable without the tiny polynomial safety factor.
    larger, same_recent = path_terms(mp.sqrt(h0/lam))
    assert abs(same_recent-recent0) < mp.mpf('1e-220')
    assert abs(larger-baseline) > mp.mpf('1e-4')
    print("Direct full log likelihood on 5 old and 2 recent copies")
    print("Maximum absolute change at tested comparison widths:", mp.nstr(max(changes), 9))
    print("Log change on the unattenuated square-root scale:", mp.nstr(larger-baseline, 9))


def check_epoch_scale():
    for n in [8, 16, 32]:
        b = n**3
        budget = n*b//12
        m = (n-1)//2
        epoch = budget//m
        big_k = 100*(budget+n+1)**2
        log_lam = mp.exp(b) - mp.log(100*(n+1))
        log_u = log_lam - 14*mp.log(big_k)
        for _ in range(epoch):
            log_u = log_u/2 - 14*mp.log(big_k)
        closed = log_lam*mp.power(2, -epoch) - 14*mp.log(big_k)*(2-mp.power(2, -epoch))
        assert mp.almosteq(closed, log_u)
        assert log_u > mp.log(20)
        print(f"n={n}, B={b}, last epoch={epoch}, log(log(lambda*h))={mp.nstr(mp.log(log_u), 9)}")


if __name__ == "__main__":
    with mp.workdps(440):
        check_boundary_crossing()
    with mp.workdps(70):
        check_epoch_scale()

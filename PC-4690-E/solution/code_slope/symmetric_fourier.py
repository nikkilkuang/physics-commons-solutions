"""Floating-point solver for the Fourier equations of the family f_c near c = 1, in the symmetric form.  NOT rigorous: it only proposes centres.

Y = sqrt(c) f_c(X) satisfies tau Y'(theta) = -Y(theta - omega) (1 + m Y - Y^2) with m = (1 - c)/sqrt(c); rho = m^2 is the parameter.  With the fixed number ETA
    Y(theta) = sqrt(s) sum_{k odd} z_k e^{ik theta} + (m/ETA) s sum_{k even} z_k e^{ik theta},   z_{+-1} = 1, z_0 = 0,   p_k = e^{-ik omega} z_k,   omega = alpha tau,
    H_k = i k tau z_k + p_k + sum_{j+l=k} c_jl p_j z_l - sum_{j+l+m=k} d_jlm p_j z_l z_m,
    c_jl = ETA if j, l are odd, otherwise r1 s;   d_jlm = s if at most one index is even, otherwise r2 s^2;   r1 = rho/ETA, r2 = rho/ETA^2.
A point is the complex vector [tau, s, z_{-n}, ..., z_{-2}, z_2, ..., z_n]."""

import numpy as np
from family_fourier import cut, full, modes, resize, symmetrise

ETA = 1 / 4
C = np.convolve


def solve_data(x, al, rho):
    """H, D_x H and dH/dalpha for 0 < |k| <= n"""
    tau, s, z = full(x)
    n = len(x) // 2
    ks = np.arange(-n, n + 1)
    odd = ks % 2 != 0
    e = np.exp(-1j * ks * al * tau)
    p = e * z
    o, v = np.where(odd, z, 0), np.where(odd, 0, z)
    r1, r2 = rho / ETA, rho / ETA**2
    rs, rss = r1 * s, r2 * s * s

    def sums(p):  # the quadratic and the cubic sum and their derivatives with respect to s
        a, b = np.where(odd, p, 0), np.where(odd, 0, p)
        oo, ov, vv = C(o, o), C(o, v), C(v, v)
        q1 = C(a, v) + C(b, o) + C(b, v)
        c1, c2 = C(a, oo) + C(b, oo) + 2 * C(a, ov), C(a, vv) + 2 * C(b, ov) + C(b, vv)
        return [cut(t, n) for t in (ETA * C(a, o) + rs * q1, s * c1 + rss * c2, r1 * q1, c1 + 2 * r2 * s * c2)]

    q, r, qs, rs_ = sums(p)
    H = 1j * ks * tau * z + p + q - r
    p1 = -1j * ks * p
    q1, r1_ = sums(p1)[:2]
    Hom = p1 + q1 - r1_
    a, b = np.where(odd, p, 0), np.where(odd, 0, p)
    k, j = ks[:, None], ks[None, :]
    l = k - j

    def T(u):
        L = len(u) // 2
        return np.where(abs(l) <= L, u[np.clip(l, -L, L) + L], 0)

    oo, ov, vv, ao, av, bo, bv = C(o, o), C(o, v), C(v, v), C(a, o), C(a, v), C(b, o), C(b, v)
    A1, B1 = T(ETA * o + rs * v) - T(s * (oo + 2 * ov) + rss * vv), T(ETA * a + rs * b) - 2 * T(s * (ao + av + bo) + rss * bv)  # columns j odd
    A2, B2 = rs * T(z) - T(s * oo + rss * (2 * ov + vv)), rs * T(p) - 2 * T(s * ao + rss * (av + bo + bv))  # columns j even
    D = np.where(j % 2 != 0, e[None, :] * A1 + B1, e[None, :] * A2 + B2)
    D[ks + n, ks + n] += 1j * ks * tau + e
    r0 = ks != 0
    M = np.column_stack([1j * ks * z + al * Hom, qs - rs_, D[:, abs(ks) >= 2]])[r0]
    return H[r0], M, (tau * Hom)[r0]


def newton(x, al, rho, tol=1e-13, steps=40):
    last = np.inf
    for _ in range(steps):
        H, M, _ = solve_data(x, al, rho)
        dx = np.linalg.solve(M, H)
        size = abs(dx).sum() / abs(x).sum()
        x = symmetrise(x - dx)
        if size < tol * max(1, np.linalg.norm(M, 1) * 1e-2) or (size < 1e-9 and size > 0.3 * last):  # converged up to rounding
            return x
        last = size
    raise ArithmeticError("Newton: no convergence")


def slope(x, al, rho):
    H, M, Ha = solve_data(x, al, rho)
    return symmetrise(-np.linalg.solve(M, Ha))


def hopf():
    return np.array([1, 0, ETA * (2 + 1j) / 5, ETA * (2 - 1j) / 5], complex)  # the solution at alpha = omega = pi/2, for every rho


def follow(x, old, new, rho, tol=1e-8, margin=1.3):
    """the solution at `new` from the solution x at `old`, with enough modes: |k| |z_k| <= tol for |k| > n"""
    n = max(8, int(margin * modes(x, tol)) + 4)
    y = newton(resize(x + (new - old) * slope(x, old, rho), n), new, rho)
    return newton(resize(y, max(6, modes(y, tol))), new, rho)


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    for rho in (0, 0.01, 0.05):
        x, par = hopf(), np.pi / 2
        for i in range(60):
            x = follow(x, par, par + 0.03, rho)
            par += 0.03
        v = symmetrise(rng.normal(size=len(x)) + 1j * rng.normal(size=len(x)))
        H, M, Ha = solve_data(x, par, rho)
        h = 1e-6
        t1 = abs((solve_data(x + h * v, par, rho)[0] - solve_data(x - h * v, par, rho)[0]) / (2 * h) - M @ v).max()
        t2 = abs((solve_data(x, par + h, rho)[0] - solve_data(x, par - h, rho)[0]) / (2 * h) - Ha).max()
        print("rho %.3f n %d alpha %.5f P %.8f s %.5f  tests of the derivatives %.1e %.1e" % (rho, len(x) // 2, par, 2 * np.pi / x[0].real, x[1].real, t1, t2))

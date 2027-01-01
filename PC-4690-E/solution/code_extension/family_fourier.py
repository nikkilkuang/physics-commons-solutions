"""Floating-point solver for the Fourier equations of the family f_c.  NOT rigorous: it only proposes centres.

y(theta) = f_c(X(theta/omega)) = sqrt(s) sum_{k odd} z_k e^{ik theta} + s sum_{k even} z_k e^{ik theta},  z_{+-1} = 1, z_0 = 0,  p_k = e^{-ik omega} z_k,
H_k = i k tau z_k + p_k + (1-c) sum_{j+l=k} c_jl p_j z_l - c sum_{j+l+m=k} d_jlm p_j z_l z_m.
A point is the complex vector [tau, s, z_{-n}, ..., z_{-2}, z_2, ..., z_n].  The path parameter `par` is omega (mode 'omega') or alpha (mode 'alpha', omega = alpha tau).
"""

import numpy as np

C = np.convolve


def full(x):
    n = len(x) // 2
    z = np.zeros(2 * n + 1, complex)
    z[: n - 1] = x[2 : n + 1]
    z[n + 2 :] = x[n + 1 :]
    z[n - 1] = z[n + 1] = 1
    return x[0], x[1], z


def cut(v, n):
    L = len(v) // 2
    w = np.zeros(2 * n + 1, complex)
    q = min(n, L)
    w[n - q : n + q + 1] = v[L - q : L + q + 1]
    return w


def solve_data(x, mode, par, c):
    """H, D_x H, dH/dpar and dH/dc for 0 < |k| <= n"""
    tau, s, z = full(x)
    n = len(x) // 2
    ks = np.arange(-n, n + 1)
    omega, kappa = (par, 0) if mode == "omega" else (par * tau, par)
    odd = ks % 2 != 0
    e = np.exp(-1j * ks * omega)
    p = e * z
    o, v = np.where(odd, z, 0), np.where(odd, 0, z)

    def QC(p):  # the quadratic and the cubic sums and their derivatives with respect to s
        a, b = np.where(odd, p, 0), np.where(odd, 0, p)
        oo, ov, vv = C(o, o), C(o, v), C(v, v)
        q1 = C(a, v) + C(b, o) + C(b, v)
        c1, c2 = C(a, oo) + C(b, oo) + 2 * C(a, ov), C(a, vv) + 2 * C(b, ov) + C(b, vv)
        return [cut(t, n) for t in (C(a, o) + s * q1, s * c1 + s * s * c2, q1, c1 + 2 * s * c2)]

    q, r, qs, rs = QC(p)
    H = 1j * ks * tau * z + p + (1 - c) * q - c * r
    p1 = -1j * ks * p
    q1, r1 = QC(p1)[:2]
    Hom = p1 + (1 - c) * q1 - c * r1
    a, b = np.where(odd, p, 0), np.where(odd, 0, p)
    k, j = ks[:, None], ks[None, :]
    l = k - j

    def T(u):
        L = len(u) // 2
        return np.where(abs(l) <= L, u[np.clip(l, -L, L) + L], 0)

    oo, ov, vv, ao, av, bo, bv = C(o, o), C(o, v), C(v, v), C(a, o), C(a, v), C(b, o), C(b, v)
    A1, B1 = (1 - c) * T(o + s * v) - c * T(s * (oo + 2 * ov) + s * s * vv), (1 - c) * T(a + s * b) - 2 * c * T(
        s * (ao + av + bo) + s * s * bv
    )  # columns j odd
    A2, B2 = (1 - c) * s * T(z) - c * T(s * oo + s * s * (2 * ov + vv)), (1 - c) * s * T(p) - 2 * c * T(
        s * ao + s * s * (av + bo + bv)
    )  # columns j even
    D = np.where(j % 2 != 0, e[None, :] * A1 + B1, e[None, :] * A2 + B2)
    D[ks + n, ks + n] += 1j * ks * tau + e
    r0 = ks != 0
    M = np.column_stack([1j * ks * z + kappa * Hom, (1 - c) * qs - c * rs, D[:, abs(ks) >= 2]])[r0]
    return H[r0], M, (Hom if mode == "omega" else tau * Hom)[r0], (-q - r)[r0]


def symmetrise(x):
    y = x.copy()
    y[:2] = x[:2].real
    y[2:] = (x[2:] + x[2:][::-1].conj()) / 2
    return y


def newton(x, mode, par, c, tol=1e-13, steps=40):
    for _ in range(steps):
        H, M, _, _ = solve_data(x, mode, par, c)
        dx = np.linalg.solve(M, H)
        x = symmetrise(x - dx)
        if abs(dx).sum() < tol * abs(x).sum() * max(1, np.linalg.norm(M, 1) * 1e-2):
            return x
    raise ArithmeticError("Newton: no convergence")


def resize(x, n):
    tau, s, z = full(x)
    w = cut(z, n)
    return np.concatenate([[tau, s], w[abs(np.arange(-n, n + 1)) >= 2]])


def slope(x, mode, par, c):
    H, M, Hp, Hc = solve_data(x, mode, par, c)
    return symmetrise(-np.linalg.solve(M, Hp))


def modes(x, tol):  # the number of modes with |k| |z_k| > tol
    z = full(x)[2]
    n = len(x) // 2
    return int(abs(np.where(abs(z) * abs(np.arange(-n, n + 1)) > tol)[0] - n).max())


def hopf(c):
    return np.array([1, 0, (1 - c) * (2 + 1j) / 5, (1 - c) * (2 - 1j) / 5], complex)  # the solution at alpha = omega = pi/2


def follow(x, mode, old, new, c, tol=1e-8, margin=1.3):
    """the solution at `new` from the solution x at `old`, with enough modes: |k| |z_k| <= tol for |k| > n"""
    v = slope(x, mode, old, c)
    n = max(8, int(margin * modes(x, tol)) + 4)
    y = newton(resize(x + (new - old) * v, n), mode, new, c)
    m = max(6, modes(y, tol))
    return newton(resize(y, m), mode, new, c)


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    for mode in ("omega", "alpha"):
        for c in (0, 0.1, 0.5, 1.0):
            if mode == "omega" and c > 0.3:
                continue
            x = hopf(c)
            par = np.pi / 2
            steps = 60
            for i in range(steps):
                new = par + (-0.01 if mode == "omega" else 0.03)
                x = follow(x, mode, par, new, c)
                par = new
            v = symmetrise(rng.normal(size=len(x)) + 1j * rng.normal(size=len(x)))
            H, M, Hp, Hc = solve_data(x, mode, par, c)
            h = 1e-6
            t1 = abs((solve_data(x + h * v, mode, par, c)[0] - solve_data(x - h * v, mode, par, c)[0]) / (2 * h) - M @ v).max()
            t2 = abs((solve_data(x, mode, par + h, c)[0] - solve_data(x, mode, par - h, c)[0]) / (2 * h) - Hp).max()
            t3 = abs((solve_data(x, mode, par, c + h)[0] - solve_data(x, mode, par, c - h)[0]) / (2 * h) - Hc).max()
            w = slope(x, mode, par, c)
            om = par if mode == "omega" else par * x[0].real
            al = om / x[0].real
            print(
                "%s c %.2f  n %d  alpha %.6f omega %.6f  P %.6f  s %.5f  dtau/dpar %.5f   tests of the derivatives %.1e %.1e %.1e"
                % (mode, c, len(x) // 2, al, om, 2 * np.pi / x[0].real, x[1].real, w[0].real, t1, t2, t3)
            )

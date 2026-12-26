"""Theorem 4, item 4 (Section 11.3): the flow (6.2) itself, d_t U = theta_k[U], in exact Kerr, from a cut that crosses the horizon, so
that theta_k has both signs on it, and from the two sections r = r_+ + d (theta_k > 0) and r = r_+ - d (theta_k < 0) of the same cone.
Expected: all three converge to the section r = r_+, at the rate given by the principal eigenvalue lambda_1 of -L.
The step is linearly implicit, (1/dt - L) (U_new - U) = theta_k[U], in spherical harmonics.
Steps of 0.5 M^2 up to t = 10 M^2, then of 2 M^2.
usage: check_flow.py lmax ntheta nphi amplitude d        (7 10 18 0.5 0.2, about 1 min)
"""

import sys, time
from pipeline import *

t0 = time.time()
lmax, n, m = map(int, sys.argv[1:4])
amp, dr = map(float, sys.argv[4:6])
M, a = 1.0, 0.6
g = kerr(M, a)
rp, Om, kap = kerr_data(M, a)
xi = jnp.array([1.0, 0, 0, Om])


def wig(y, c):
    x, yy, z = jnp.sin(y[0]) * jnp.cos(y[1]), jnp.sin(y[0]) * jnp.sin(y[1]), jnp.cos(y[0])
    return c[0] * x + c[1] * yy + c[2] * z + c[3] * x * yy + c[4] * (z * z - x * x)


c1, c2 = jnp.array([0.6, -0.3, 0.4, 0.3, -0.4]), jnp.array([0.3, 0.5, -0.3, -0.2, 0.3])
XC = lambda y: jnp.array([amp * wig(y, c1), rp + 0.9 * dr * wig(y, c2), y[0], y[1]])
Y, W = sphere_grid(n, m)
C = Cone(lambda X, p: g(X), lambda y, p: XC(y), sphere_basis(lmax), Y, W, lambda P: xi, lambda P: jnp.array([0.0, -1.0, 0, 0]), nstep=2)


def radius(c):
    """r and dr/du on the section with coefficients c"""

    def one(q):
        J = rk6(C.fjet, q[1], c @ q[0], C.n)
        return J[1], J[1 + C.D]

    return jax.lax.map(one, (C.B, C.J0), batch_size=64)


radius = jax.jit(radius)
proj = jnp.linalg.solve(C.B.T @ (W[:, None] * C.B), C.B.T * W)


def section_at(r):
    """coefficients of the section r = const of N_C (Newton in u on each generator)"""
    c = jnp.zeros(C.B.shape[1])
    for _ in range(12):
        x, dx = radius(c)
        c = c - proj @ ((x - r) / dx)
    return c


DT = 2.0


def flow(c, tmax):
    out, t = [], 0.0
    while True:
        tk, tl, sq, LB = C._asm(c, C.J0)
        w = W * sq
        out.append((t, float(tk.min()), float(tk.max()), c))
        if t >= tmax - 1e-9:
            return c, out, w, LB
        G, A, R = C.B.T @ (w[:, None] * C.B), C.B.T @ (w[:, None] * LB), C.B.T @ (w * tk)
        dt = 0.5 if t < 10 else DT
        c = c + jnp.linalg.solve(G / dt - A, R)
        t += dt


r0, _ = radius(jnp.zeros(C.B.shape[1]))
print("Kerr a = %.1f M, r_+ = %.4f; lmax = %d, grid %dx%d" % (a, rp, lmax, n, m), flush=True)
print("cut C: r - r_+ between %.3f and %.3f" % (float(r0.min()) - rp, float(r0.max()) - rp))
end = {}
for name, c in (("C", jnp.zeros(C.B.shape[1])), ("W2: r = r_+ + d", section_at(rp + dr)), ("W1: r = r_+ - d", section_at(rp - dr))):
    r, _ = radius(c)
    c, out, w, LB = flow(c, 50.0)
    k = len(out) - 1
    U = {round(o[0]): C.B @ o[3] for o in out}
    rate = np.log(float(jnp.abs(U[20] - U[30]).max() / jnp.abs(U[30] - U[40]).max())) / 10
    x, _ = radius(c)
    end[name] = C.B @ c
    print(
        "from %-16s r - r_+ in [%6.3f,%6.3f]: theta_k in [%.4f, %.4f] at t = 0, [%.1e, %.1e] at t = %.0f; rate of approach %.5f; max|r - r_+| at the end %.1e"
        % (
            name + ",",
            float(r.min()) - rp,
            float(r.max()) - rp,
            out[0][1],
            out[0][2],
            out[k][1],
            out[k][2],
            out[k][0],
            rate,
            float(jnp.abs(x - rp).max()),
        ),
        flush=True,
    )
G, A = C.B.T @ (w[:, None] * C.B), C.B.T @ (w[:, None] * LB)
lam = np.linalg.eigvals(np.linalg.solve(np.array(G), -np.array(A)))
lam1 = float(np.real(lam[np.argmin(np.real(lam))]))
print(
    "principal eigenvalue of -L on T: lambda_1 = %.5f; for the discrete flow this gives the rate ln(1 + dt lambda_1)/dt = %.5f"
    % (lam1, np.log(1 + DT * lam1) / DT)
)
v = list(end.values())
print("largest difference of the three limits: %.1e   [%.0fs]" % (max(float(jnp.abs(p - v[0]).max()) for p in v[1:]), time.time() - t0))

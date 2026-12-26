"""Theorem 3, item 2, end to end (Section 11.3): the cone solver in exact Kerr.  The cut C is NOT on the horizon; N_C meets the
horizon in some cut T.  Expected: T(C) lies at r=r_+, V_T k = xi/kappa, area(T)=4 pi (r_+^2+a^2).
usage: check_cone_kerr.py lmax ntheta nphi amplitude offset        (14 18 32 0.5 0.15, about 1 min)
"""

import sys, time
from pipeline import *

t0 = time.time()
lmax, n, m = map(int, sys.argv[1:4])
amp, off = map(float, sys.argv[4:6])
M, a = 1.0, 0.6
g = kerr(M, a)
rp, Om, kap = kerr_data(M, a)
xi = jnp.array([1.0, 0, 0, Om])


def wig(y, c):
    x, yy, z = jnp.sin(y[0]) * jnp.cos(y[1]), jnp.sin(y[0]) * jnp.sin(y[1]), jnp.cos(y[0])
    return c[0] * x + c[1] * yy + c[2] * z + c[3] * x * yy + c[4] * (z * z - x * x)


c1, c2 = jnp.array([0.6, -0.3, 0.4, 0.3, -0.4]), jnp.array([0.3, 0.5, -0.3, -0.2, 0.3])
XC = lambda y: jnp.array([amp * wig(y, c1), rp + off * (1 + 0.4 * wig(y, c2)), y[0], y[1]])
Y, W = sphere_grid(n, m)
C = Cone(lambda X, p: g(X), lambda y, p: XC(y), sphere_basis(lmax), Y, W, lambda P: xi, lambda P: jnp.array([0.0, -1.0, 0, 0]))
s = C.solve()
d = C.geom_T()
A = 4 * np.pi * (rp**2 + a**2)
Vk = s["V"][:, None] * d["k"] * kap
print("lmax=%d grid %dx%d amp=%.2f offset=%.2f: Newton residuals %s" % (lmax, n, m, amp, off, " ".join("%.0e" % h for h in s["hist"])))
print(
    "   u on T: %.3f..%.3f   v on T: %.3f..%.3f   V_T: %.3f..%.3f"
    % (s["U"].min(), s["U"].max(), d["x"][:, 0].min(), d["x"][:, 0].max(), s["V"].min(), s["V"].max())
)
print(
    "   max|r_T - r_+| = %.1e   max|kappa V k - xi| = %.1e   area/A_H - 1 = %.1e   [%.0fs]"
    % (jnp.abs(d["x"][:, 1] - rp).max(), jnp.abs(Vk - xi).max(), s["area"] / A - 1, time.time() - t0)
)

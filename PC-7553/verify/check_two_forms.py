"""Proposition 1 and Theorem 1 with two unrelated entropy forms: HWZ's functional (2.4), and the form (2.3) built from the entropy current of
Hollands-Kovacs-Reall (2205.15341).  D dimensions, 16 pi L = R + a1 Riem^2 + a2 Ric^2 + a3 R^2 (Section 11.2).
Background: Gaussian null metric whose functions depend on (u v, x) only (Killing horizon u=0, xi/kappa = v d_v), periodic in x, no other symmetry,
not a solution of any field equation.  Perturbation: random, keeps the Gaussian null form, periodic in x.  Bent cut v = psi(x).
With lam = a1, k1 = a2 + 4 a1, k2 = a3 - a1:
  s^v = 1 + k1 (-2 R_uv + th thb) + 2 k2 R + 2 lam R[mu],
  s^A = k1 (2 D_B K^AB - D^A th - mu^AB d_v be_B) - 4 lam (D_B K^AB - D^A th)
(HKR's formulas for these terms in the conventions of solution.md: r = -u, beta -> -beta, Kbar -> -Kbar).
Prints zeroth-order values and first variations of both integrals over the cut, and controls in which one term is dropped.
usage: check_two_forms.py D n        (n grid points per torus direction; D=4: n=10, 14, about 1 min each)"""

import sys, time, numpy as np

from geom import *

D, n = int(sys.argv[1]), int(sys.argv[2])
p = D - 2
rng = np.random.default_rng(11)
t0 = time.time()
a1, a2, a3 = 0.21, -0.17, 0.13
c0 = 1 / (16 * jnp.pi)
Lag = make_lag(c0=c0, a1=c0 * a1, a2=c0 * a2, a3=c0 * a3)
lam, k1, k2 = a1, a2 + 4 * a1, a3 - a1
nm = 4
amp = 0.06
wx = jnp.array(rng.integers(-1, 2, (nm, p)).astype(float))
wv, wu, w0 = [jnp.array(rng.uniform(-1, 1, nm)) for _ in range(3)]
ph = jnp.array(rng.uniform(0, 6, nm))
q_ = lambda s: jnp.array(rng.uniform(-1, 1, s))
C = [q_((nm, p, p)), q_((nm, p)), q_(nm)]
C2 = [q_((nm, p, p)), q_((nm, p)), q_(nm)]
sy = lambda M: M + M.T


def metric(eps):
    def g(X):
        v, u, x = X[0], X[1], X[2:]
        S0 = jnp.sin(wx @ x + w0 * u * v + ph)
        S = jnp.sin(wx @ x + wv * v + wu * u + ph)
        mu = jnp.eye(p) + amp * sy(jnp.tensordot(S0, C[0], 1)) + eps * sy(jnp.tensordot(S, C2[0], 1))
        be = S0 @ C[1] * 0.5 + eps * (S @ C2[1])
        al = S0 @ C[2] + eps * (S @ C2[2])
        top = jnp.array([[-u * u * al, -1.0], [-1.0, 0.0]])
        off = jnp.stack([-u * be, 0 * be])
        return jnp.block([[top, off], [off.T, mu]])

    return g


psi = lambda x: 1.1 + 0.25 * jnp.sin(x[0]) * jnp.cos(x[1]) + 0.1 * jnp.cos(x[-1] + x[0])
X_ = lambda h: jnp.concatenate([jnp.array([h[0], 0.0]), h[1:]])


def current(eps, h, mask=(1.0, 1.0, 1.0)):
    """vector density (J^v,J^A) of (2.3) on H; h=(v,x)"""
    g = metric(eps)
    mu = lambda y: g(X_(y))[2:, 2:]
    K = lambda y: 0.5 * jax.jacfwd(mu)(y)[..., 0]
    Kb = lambda y: 0.5 * jax.jacfwd(lambda u: g(X_(y).at[1].set(u))[2:, 2:])(0.0)
    be = lambda y: -jax.jacfwd(lambda u: g(X_(y).at[1].set(u))[0, 2:])(0.0)

    def Gam(y):
        d = jax.jacfwd(mu)(y)[..., 1:]
        return 0.5 * jnp.einsum("ad,dbc->abc", jnp.linalg.inv(mu(y)), d + d.transpose(0, 2, 1) - d.transpose(2, 0, 1))

    def Rmu(y):
        G = Gam(y)
        dG = jax.jacfwd(Gam)(y)[..., 1:]
        Rc = jnp.einsum("abca->bc", dG) - jnp.einsum("abac->bc", dG) + jnp.einsum("aad,dbc->bc", G, G) - jnp.einsum("acd,dba->bc", G, G)
        return jnp.sum(jnp.linalg.inv(mu(y)) * Rc)

    sq = lambda y: jnp.sqrt(jnp.linalg.det(mu(y)))

    def sv(y):
        m = jnp.linalg.inv(mu(y))
        Rc = ricci(g, X_(y))
        R = jnp.sum(jnp.linalg.inv(g(X_(y))) * Rc)
        return 1 + k1 * (-2 * Rc[0, 1] + mask[1] * jnp.sum(m * K(y)) * jnp.sum(m * Kb(y))) + 2 * k2 * R + 2 * lam * Rmu(y)

    def sA(y):
        m = jnp.linalg.inv(mu(y))
        G = Gam(y)
        k = K(y)
        dK = jax.jacfwd(K)(y)[..., 1:] - jnp.einsum("dca,db->abc", G, k) - jnp.einsum("dcb,ad->abc", G, k)  # D_c K_ab
        div, dth = jnp.einsum("bc,abc->a", m, dK), jnp.einsum("bc,bca->a", m, dK)
        return m @ ((2 * k1 - 4 * lam) * div - (k1 - 4 * lam) * dth - mask[0] * k1 * jax.jacfwd(be)(y)[:, 0])

    th = lambda y: (jax.jacfwd(lambda z: sq(z) * sv(z))(y)[0] + mask[2] * jnp.trace(jax.jacfwd(lambda z: sq(z) * sA(z))(y)[:, 1:])) / sq(y)
    return jnp.concatenate([jnp.array([sq(h) * (sv(h) - h[0] * th(h))]), mask[2] * sq(h) * sA(h)]) / 4


def dens_HKR(eps, x, mask=(1.0, 1.0, 1.0)):
    J = current(eps, jnp.concatenate([jnp.array([psi(x)]), x]), mask)
    return J[0] - J[1:] @ jax.grad(psi)(x)


def dens_HWZ(eps, x):
    g = metric(eps)

    def kl(y):
        P = jnp.concatenate([jnp.array([psi(y), 0.0]), y])
        G = g(P)
        s, ds = psi(y), jax.grad(psi)(y)
        up = jnp.linalg.solve(G[2:, 2:], ds)
        return s * jnp.eye(D)[0], jnp.concatenate([jnp.array([0.5 * ds @ up, 1.0]), up]) / s

    return F_density(Lag, g, lambda y: jnp.concatenate([jnp.array([psi(y), 0.0]), y]), x, kl)


ax = jnp.arange(n) * 2 * jnp.pi / n
grid = jnp.stack(jnp.meshgrid(*[ax] * p, indexing="ij"), -1).reshape(-1, p)
W = (2 * np.pi / n) ** p


def integ(f):
    F = jax.jit(jax.vmap(lambda x: jax.jvp(lambda e: f(e, x), (0.0,), (1.0,))))
    B = 49
    r = [F(grid[i : i + B]) for i in range(0, len(grid), B)]
    return [float(sum(jnp.sum(a[j]) for a in r)) * W for j in (0, 1)]


A0, A1 = integ(dens_HWZ)
print("D=%d n=%d  HWZ functional (2.4):    S0 = %.12f   dS/deps = %.12f   [%.0fs]" % (D, n, A0, A1, time.time() - t0), flush=True)
B0, B1 = integ(dens_HKR)
print(
    "           form (2.3) from HKR:     S0 = %.12f   dS/deps = %.12f   [%.0fs]   differences %+.1e  %+.1e"
    % (B0, B1, time.time() - t0, B0 - A0, B1 - A1),
    flush=True,
)
for nme, mask in (
    ("without d_v beta in s^A", (0.0, 1.0, 1.0)),
    ("without th thb in s^v", (1.0, 0.0, 1.0)),
    ("without s^A", (1.0, 1.0, 0.0)),
):
    if D > 4:
        break
    c = integ(lambda e, x: dens_HKR(e, x, mask))
    print("  control %-26s dS/deps = %.12f  (off by %+.4f)  [%.0fs]" % (nme, c[1], c[1] - A1, time.time() - t0), flush=True)

"""Checks on a wiggly, non-axisymmetric cut C of the Kerr horizon (rotation makes omega_A nonzero).
usage: python3 check_kerr_equilibrium.py {local|critical|hwz}
 local    : L^dag V = theta_l and the formula for d(theta_k) along l, pointwise, with failing controls
 critical : d/de F[C displaced by e*b*l ; V] = 0 at the Killing generator; F[C,V'] independent of V'
 hwz      : d/de F[gbar+e*h ; C] = (2pi/kappa) int_C (delta Q[xi] - xi.theta(gbar,h)) for a random h
The Lagrangian has quadratic and cubic curvature terms, so Kerr is NOT a solution (off-shell test)."""

import sys, time, numpy as np
from geom import *

t0 = time.time()
part = sys.argv[1]
M, a = 1.0, 0.6
g = kerr(M, a)
rp, Om, kap = kerr_data(M, a)
xi = jnp.array([1.0, 0.0, 0.0, Om])
seedl = jnp.array([0.0, -1.0, 0.0, 0.0])


def harm(y, c):
    x, yy, z = jnp.sin(y[0]) * jnp.cos(y[1]), jnp.sin(y[0]) * jnp.sin(y[1]), jnp.cos(y[0])
    return c[0] * x + c[1] * yy + c[2] * z + c[3] * x * yy + c[4] * (z * z - x * x) + c[5] * x * z + c[6] * yy * z * z


cpsi = jnp.array([0.35, -0.2, 0.3, 0.25, -0.3, 0.2, 0.15])
cb = jnp.array([-0.3, 0.4, 0.2, -0.35, 0.3, 0.25, -0.4])
cV = jnp.array([0.5, 0.1, -0.4, 0.3, 0.2, -0.3, 0.2])
c0 = jnp.zeros(7)
psi = lambda y: harm(y, cpsi)
bfn = lambda y: 1.0 + harm(y, cb)
X0 = lambda y: jnp.array([psi(y), rp, y[0], y[1]])


def frame(gg, X, c):
    """null normals with khat = exp(harm(c)) * xi/kappa on the Killing horizon"""

    def kf(y):
        k, l = null_normals(gg, X, y, xi, seedl)
        s = jnp.exp(harm(y, c)) / kap * (xi @ g(X0(y)) @ seedl) / (k @ gg(X(y)) @ seedl)
        return k * s, l / s

    return kf


k0 = frame(g, X0, c0)
Xe = lambda e: (lambda y: X0(y) + e * bfn(y) * k0(y)[1])


def grid(n, m):
    x, w = np.polynomial.legendre.leggauss(n)
    th = np.arccos(x)
    ph = 2 * np.pi * np.arange(m) / m
    return (jnp.array([[t, p] for t in th for p in ph]), jnp.array([wi / np.sin(t) * 2 * np.pi / m for t, wi in zip(th, w) for p in ph]))


Lag = make_lag(a1=0.03, a2=-0.05, a3=0.02, b1=0.04)

if part == "local":

    def terms(y):
        q = lambda z: induced(g, X0, z)
        qi = jnp.linalg.inv(q(y))
        sq = lambda z: jnp.sqrt(jnp.linalg.det(q(z)))
        div = lambda W: jnp.trace(jax.jacfwd(lambda z: sq(z) * jnp.linalg.inv(q(z)) @ W(z))(y)) / sq(y)
        om = omega(g, X0, y, k0)
        divom = div(lambda z: omega(g, X0, z, k0))
        lapb = div(jax.grad(bfn))
        k, l = k0(y)
        G = einstein(g, X0(y))
        Rq = jnp.einsum("ac,abcd,bd->", qi, riemann_low(q, y), qi)
        thl = jnp.einsum("AB,AB->", qi, second_form(g, X0, y, l))
        thk = jnp.einsum("AB,AB->", qi, second_form(g, X0, y, k))
        pot = -0.5 * Rq + om @ qi @ om + k @ G @ l - thk * thl
        db = jax.grad(bfn)(y)

        def th(e):
            X = Xe(e)
            return jnp.einsum("AB,AB->", jnp.linalg.inv(induced(g, X, y)), second_form(g, X, y, frame(g, X, c0)(y)[0]))

        dth = jax.jacfwd(th)(0.0)
        return dict(
            thk=thk,
            thl=thl,
            clock=pot + divom - thl,
            clock_ctrl=pot - divom - thl,
            Lb=lapb - 2 * om @ qi @ db + bfn(y) * (pot - divom) - dth,
            Lb_ctrl=lapb + 2 * om @ qi @ db + bfn(y) * (pot + divom) - dth,
            size=dth,
        )

    pts = jnp.array(np.random.default_rng(1).uniform([0.3, 0.0], [2.8, 6.2], (40, 2)))
    r = {k: np.array(v) for k, v in jax.jit(jax.vmap(terms))(pts).items()}
    mx = lambda k: np.abs(r[k]).max()
    print("local: max|theta_k| on C                     = %.1e" % mx("thk"))
    print("local: theta_l range on C                    = %.3f .. %.3f" % (r["thl"].min(), r["thl"].max()))
    print("local: max|L^dag V - theta_l|                = %.1e   control (L instead of L^dag): %.3f" % (mx("clock"), mx("clock_ctrl")))
    print(
        "local: max|L b - d(theta_k)/de|              = %.1e   control (L^dag instead of L): %.3f   size of L b: %.3f"
        % (mx("Lb"), mx("Lb_ctrl"), mx("size"))
    )

if part == "critical":
    Y, W = grid(int(sys.argv[2]), int(sys.argv[3]))

    def Fint(e, c):
        X = Xe(e)
        kf = frame(g, X, c)
        return jnp.sum(W * jax.lax.map(lambda y: F_density(Lag, g, X, y, kf), Y, batch_size=64))

    dF = jax.jit(lambda c: jax.jvp(lambda s: Fint(s, c), (0.0,), (1.0,)))
    F0, d0 = dF(c0)
    FV, dV = dF(cV)
    SW = jnp.sum(W * jax.jit(jax.vmap(lambda y: wald_density(Lag, g, X0, y, k0)))(Y))
    print(
        "critical %dx%d: F[C]=%.12f  F-Wald=%.1e  dF/de at Killing generator=%.1e  control (wrong V')=%.4f"
        % (Y.shape[0] // int(sys.argv[3]), int(sys.argv[3]), F0, F0 - SW, d0, dV)
    )
    print("critical: F[C,V']-F[C,V_K]=%.1e" % (FV - F0))

if part == "hwz":
    Y, W = grid(int(sys.argv[2]), int(sys.argv[3]))
    rng = np.random.default_rng(5)
    C0 = jnp.array(rng.uniform(-1, 1, (4, 4)))
    C1 = jnp.array(rng.uniform(-1, 1, (4, 4)))
    w1 = jnp.array(rng.uniform(-0.8, 0.8, (4, 4, 4)))

    def h(X):  # random smooth symmetric tensor, Cartesian components
        car = lambda Z: jnp.array([Z[0], Z[1] * jnp.sin(Z[2]) * jnp.cos(Z[3]), Z[1] * jnp.sin(Z[2]) * jnp.sin(Z[3]), Z[1] * jnp.cos(Z[2])])
        J = jax.jacfwd(car)(X)
        H = 0.1 * (C0 + C1 * jnp.sin(w1 @ car(X)))
        return J.T @ (H + H.T) @ J

    ge = lambda e: (lambda X: g(X) + e * h(X))

    def lhs(e, c):
        G = ge(e)
        kf = frame(G, X0, c)
        return jnp.sum(W * jax.lax.map(lambda y: F_density(Lag, G, X0, y, kf), Y, batch_size=64))

    import itertools

    eps4 = np.zeros((4,) * 4)
    for p in itertools.permutations(range(4)):
        eps4[p] = np.linalg.det(np.eye(4)[list(p)])
    eps4 = jnp.array(eps4)

    def Qdens(e, y):  # int_C Q[xi] with xi^a fixed; orientation: eps_{k l theta phi}>0
        G = ge(e)
        X = X0(y)
        ev = tangents(X0, y)
        E = E_up(Lag, G, X)
        dE = nabla_E(Lag, G, X)
        xil = lambda Z: G(Z) @ xi
        dxi = jax.jacfwd(xil)(X).T  # dxi[e,f]=d_e xi_f
        T = -jnp.einsum("cdef,ef->cd", E, 0.5 * (dxi - dxi.T)) - 2 * jnp.einsum("cdeff,e->cd", dE, xil(X))
        k, l = k0(y)
        sgn = jnp.sign(jnp.einsum("abcd,a,b,c,d->", eps4, k, l, ev[0], ev[1])) * (-1.0)
        return sgn * jnp.sqrt(-jnp.linalg.det(G(X))) * jnp.einsum("cdmn,cd,m,n->", eps4, T, ev[0], ev[1])

    def xitheta(y):  # -xi.theta on C = + xi_m Theta^m sqrt(q)
        X = X0(y)
        E = E_up(Lag, g, X)
        dE = nabla_E(Lag, g, X)
        Gam = christoffel(g, X)
        H = h(X)
        dH = jax.jacfwd(h)(X) - jnp.einsum("eab,ec->bca", Gam, H) - jnp.einsum("eac,be->bca", Gam, H)
        Th = 2 * (jnp.einsum("mbcd,bcd->m", E, dH) - jnp.einsum("mbcdd,bc->m", dE, H))
        return (g(X) @ xi) @ Th * jnp.sqrt(jnp.linalg.det(induced(g, X0, y)))

    def rhs():
        f = lambda e: jnp.sum(W * jax.lax.map(lambda y: Qdens(e, y), Y, batch_size=64))
        Q0, dQ = jax.jvp(f, (0.0,), (1.0,))
        th = jnp.sum(W * jax.lax.map(xitheta, Y, batch_size=64))
        return 2 * jnp.pi / kap * Q0, 2 * jnp.pi / kap * dQ, 2 * jnp.pi / kap * th

    dL = jax.jit(lambda c: jax.jvp(lambda e: lhs(e, c), (0.0,), (1.0,)))
    F0, d0 = dL(c0)
    _, dV = dL(cV)
    Q0, dQ, th = jax.jit(rhs)()
    print("hwz %sx%s: F[C]=%.10f  (2pi/kappa)Q[xi]=%.10f" % (sys.argv[2], sys.argv[3], F0, Q0))
    print("hwz: dF/de=%.12f   HWZ (2pi/kappa)int(dQ - xi.theta)=%.12f   diff=%.1e" % (d0, dQ + th, d0 - dQ - th))
    print("hwz: controls: omit xi.theta -> diff %.4f ;  wrong generator V' -> dF/de=%.6f" % (d0 - dQ, dV))
print("  [%s done in %.0fs]" % (part, time.time() - t0))

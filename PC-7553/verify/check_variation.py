"""Deformation formulas (5.1), (5.2) on a GENERIC surface (theta_k, theta_l, omega, G_kl all nonzero) of a random metric:
  delta_{b l} theta_k = D^2 b - 2 om.D b + b(-R_q/2+om^2-D.om+G_kl-theta_k theta_l)      (l geodesic, k.l=-1)
  delta_{b k} theta_l = D^2 b + 2 om.D b + b(-R_q/2+om^2+D.om+G_kl-theta_k theta_l)      (k geodesic, k.l=-1)
and controls with the G_kl or theta_k theta_l term removed.
usage: check_variation.py
"""

import numpy as np
from geom import *
import randbh as rb

g = lambda X: rb.metric(X, 1.0)
X0 = lambda y: jnp.array([rb.psi(y), 0.35 + 0.15 * rb.wig(rb.sph(y), rb.cf), y[0], y[1]])
b = lambda y: 1.0 + rb.wig(rb.sph(y), jnp.array([0.2, 0.4, -0.3, 0.3, 0.2, -0.5]))
sk, sl = jnp.array([1.0, 0, 0, 0]), jnp.array([0.0, 1.0, 0, 0])
fr = lambda y: null_normals(g, X0, y, sk, sl)
tr = lambda X, y, n: jnp.einsum("AB,AB->", jnp.linalg.inv(induced(g, X, y)), second_form(g, X, y, n))


def one(y):
    k, l = fr(y)
    G = g(X0(y))
    qi = jnp.linalg.inv(induced(g, X0, y))
    q = lambda z: induced(g, X0, z)
    sq = lambda z: jnp.sqrt(jnp.linalg.det(q(z)))
    div = lambda W: jnp.trace(jax.jacfwd(lambda z: sq(z) * jnp.linalg.inv(q(z)) @ W(z))(y)) / sq(y)
    om = omega(g, X0, y, fr)
    dom = div(lambda z: omega(g, X0, z, fr))
    Rq = jnp.einsum("ac,abcd,bd->", qi, riemann_low(q, y), qi)
    Gkl = k @ einstein(g, X0(y)) @ l
    tk, tl = tr(X0, y, k), tr(X0, y, l)
    db = jax.grad(b)(y)
    B = b(y)

    def var(i):  # i=1: displace along l, vary theta_k ; i=0: along k, vary theta_l
        def th(e):
            X = lambda z: X0(z) + e * b(z) * fr(z)[i]
            n = fr(y)[i]
            ne = n - e * B * jnp.einsum("abc,b,c->a", christoffel(g, X0(y)), n, n)
            m = null_normals(g, X, y, sk, sl)[1 - i]
            return tr(X, y, -m / (m @ g(X(y)) @ ne))

        return jax.jacfwd(th)(0.0)

    base = div(jax.grad(b)) + B * (-0.5 * Rq + om @ qi @ om)
    fk = base - 2 * om @ qi @ db - B * dom
    fl = base + 2 * om @ qi @ db + B * dom
    a, c = var(1), var(0)
    return jnp.array([fk + B * (Gkl - tk * tl) - a, fl + B * (Gkl - tk * tl) - c, fk - B * tk * tl - a, fk + B * Gkl - a, a, Gkl, tk * tl])


r = np.abs(np.array(jax.jit(jax.vmap(one))(jnp.array(np.random.default_rng(3).uniform([0.3, 0], [2.8, 6.2], (40, 2)))))).max(0)
print(
    "max residual: d theta_k along l %.1e ; d theta_l along k %.1e ; controls: without G_kl %.3f, without theta_k theta_l %.3f ; sizes: variation %.2f, G_kl %.2f, theta_k theta_l %.2f"
    % tuple(r)
)

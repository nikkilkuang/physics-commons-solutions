"""Theorem 9(a): the principal part of the linearisation of Theta_GB (9.1) under displacements along l is (q^AB/4 - lam G^AB[q]) D_A D_B,
without any K or Kb.  Tested on a generic surface of a random metric; control: the Jacobson-Myers expansion Theta_JM, for which this is false.
usage: check_gb_symbol.py D            (D=5,6,7; about 20 s each)"""

import sys, numpy as np

from geom import *

D = int(sys.argv[1])
p = D - 2
lam = 0.3
rng = np.random.default_rng(11)
m = 5
kk = jnp.array(rng.uniform(-1, 1, (m, D)))
ph = jnp.array(rng.uniform(0, 6, m))
M = jnp.array(rng.uniform(-1, 1, (m, D, D)))
eta = jnp.diag(jnp.array([-1.0] + [1.0] * (D - 1)))
g = lambda X: eta + 0.06 * (lambda H: H + H.T)(jnp.tensordot(jnp.sin(kk @ X + ph), M, 1))
c = jnp.array(rng.uniform(-1, 1, (2, p, p)))
c3 = jnp.array(rng.uniform(-1, 1, (2, p, p, p)))
X0 = lambda y: jnp.concatenate(
    [
        jnp.array(
            [
                0.3 * (y @ c[0] @ y) + 0.1 * jnp.einsum("abc,a,b,c", c3[0], y, y, y),
                0.4 * (y @ c[1] @ y) + 0.1 * jnp.einsum("abc,a,b,c", c3[1], y, y, y),
            ]
        ),
        y,
    ]
)
s1, s2 = jnp.zeros(D).at[0].set(1.0).at[1].set(1.0), jnp.zeros(D).at[0].set(1.0).at[1].set(-1.0)


def curvs(q, y):
    Q = q(y)
    Qi = jnp.linalg.inv(Q)
    R = riemann_low(q, y)
    Ric = jnp.einsum("AC,ABCD->BD", Qi, R)
    return Q, Qi, Ric, jnp.sum(Qi * Ric)


def Wt(Q, Qi, K):
    KK = jnp.trace(Qi @ K @ Qi @ K)
    th = jnp.trace(Qi @ K)
    return 0.5 * Q * (KK - th * th) - K @ Qi @ K + th * K


y0 = jnp.zeros(p)
l0 = lambda y: null_normals(g, X0, y, s1, s2)[1]


def Th(phi, a):  # Theta dA/sqrt(q0) at y0 of X0 + phi_AB y^A y^B l/2 ; a=1: GB, a=0: JM
    X = lambda y: X0(y) + 0.5 * (y @ phi @ y) * l0(y)
    Q, Qi, Ric, Rq = curvs(lambda z: induced(g, X, z), y0)
    k, l = null_normals(g, X, y0, s1, s2)
    K, Kb = second_form(g, X, y0, k), second_form(g, X, y0, l)
    G = Ric - 0.5 * Rq * Q
    return 0.25 * jnp.trace(Qi @ K) - lam * jnp.trace(Qi @ G @ Qi @ K) - a * lam * jnp.trace(Qi @ Wt(Q, Qi, K) @ Qi @ Kb), (
        Qi / 4 - lam * Qi @ G @ Qi,
        K,
        Kb,
        lam * Qi @ G @ Qi,
    )


Z = jnp.zeros((p, p))
for a, n in ((1.0, "GB"), (0.0, "JM")):
    J = jax.jacfwd(lambda f: Th(0.5 * (f + f.T), a)[0])(Z)
    S = Th(Z, a)[1]
    print(
        "D=%d %s: max|symbol - (q/4 - lam G)| = %.1e   (sizes: |lam G| %.3f, |K| %.2f, |Kb| %.2f)"
        % (D, n, jnp.abs(J - S[0]).max(), jnp.abs(S[3]).max(), jnp.abs(S[1]).max(), jnp.abs(S[2]).max())
    )

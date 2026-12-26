"""Section u=U(x) of a null hypersurface N with affine generator l=d_u: formulas (6.1) and (A.1) of solution.md.
 (6.1)  theta_k[U] = D^2 U - 2 om.dU - 2 Kb^{AB}U_A U_B + (1/2)|dU|^2 thb + theta_k,   all background quantities taken at u=U(x);
 (A.1)  the same without the trace, and for the normal connection; it is stated there for sections of the outgoing hypersurface, i.e. with k and l exchanged:
        K_AB[U] = K_AB + D_A D_B U + 2 U_(A om'_B) - 2 U_(A Kb_B)C U^C + (1/2)|dU|^2 Kb_AB,   om'_A[U] = om'_A - Kb_AB U^B,   om'_A = -k.grad_A l = -om_A.
Tested in Gaussian null coordinates of N={v=0} with random metric functions, D=4,5.  Controls: a quadratic term removed / a factor 2 changed.
usage: check_graph_formula.py        (about 20 s)
"""

from geom import *
import numpy as np


def run(D, seed):
    p = D - 2
    r = np.random.default_rng(seed)
    n = 6
    w = jnp.array(r.uniform(-1.2, 1.2, (n, D)))
    ph = jnp.array(r.uniform(0, 6, n))
    M = jnp.array(r.uniform(-1, 1, (n, p, p)))
    B = jnp.array(r.uniform(-1, 1, (n, p)))
    a = jnp.array(r.uniform(-1, 1, n))
    cu = jnp.array(r.uniform(-1, 1, (4, p)))
    cp = jnp.array(r.uniform(0, 6, 4))
    ca = jnp.array(r.uniform(-0.4, 0.4, 4))
    s = lambda X: jnp.sin(w @ X + ph)
    gam = lambda X: (lambda H: jnp.eye(p) + 0.12 * (H + H.T))(jnp.tensordot(s(X), M, 1))
    bet = lambda X: s(X) @ B
    alp = lambda X: s(X) @ a

    def g(X):  # coordinates (u,v,x)
        v = X[1]
        b = -v * bet(X)
        G = jnp.zeros((D, D)).at[0, 0].set(-v * v * alp(X)).at[0, 1].set(-1.0).at[1, 0].set(-1.0)
        return G.at[0, 2:].set(b).at[2:, 0].set(b).at[2:, 2:].set(gam(X))

    U = lambda y: jnp.sum(ca * jnp.sin(cu @ y + cp))
    X = lambda y: jnp.concatenate([jnp.array([U(y), 0.0]), y])

    def one(y):
        P = X(y)
        l = jnp.zeros(D).at[0].set(1.0)
        k, l2 = null_normals(g, X, y, jnp.zeros(D).at[1].set(1.0), l)
        k = k * (l2[0])
        l2 = l2 / l2[0]
        th = jnp.einsum("AB,AB->", jnp.linalg.inv(induced(g, X, y)), second_form(g, X, y, k))
        q0 = lambda z: gam(jnp.concatenate([jnp.array([U(y), 0.0]), z]))
        qi = jnp.linalg.inv(q0(y))
        dq = jax.jacfwd(q0)(y)
        Gam = 0.5 * jnp.einsum("CD,DAB->CAB", qi, jnp.transpose(dq, (0, 2, 1)) + dq - jnp.transpose(dq, (2, 0, 1)))
        dU = jax.grad(U)(y)
        lap = jnp.einsum("AB,AB->", qi, jax.hessian(U)(y) - jnp.einsum("CAB,C->AB", Gam, dU))
        dg = jax.jacfwd(gam)(P)
        K, Kb, om = 0.5 * dg[..., 1], 0.5 * dg[..., 0], 0.5 * bet(P)
        up = qi @ dU
        q2 = jnp.sum(up * dU)
        full = lap - 2 * om @ up - 2 * up @ Kb @ up + 0.5 * q2 * jnp.sum(qi * Kb) + jnp.sum(qi * K)
        # untraced formula and normal connection, (A.1) with k and l exchanged
        o1 = -om
        sym = lambda a, b: 0.5 * (jnp.outer(a, b) + jnp.outer(b, a))
        hess = jax.hessian(U)(y) - jnp.einsum("CAB,C->AB", Gam, dU)
        KU = K + hess + 2 * sym(dU, o1) - 2 * sym(dU, Kb @ up) + 0.5 * q2 * Kb
        dK = jnp.abs(KU - second_form(g, X, y, k)).max()

        def lk(z):  # (l, k) along the section: omega() then returns -k.grad_A l
            k1, l1 = null_normals(g, X, z, jnp.zeros(D).at[1].set(1.0), l)
            return l1 / l1[0], k1 * l1[0]

        do = jnp.abs(o1 - Kb @ up - omega(g, X, y, lk)).max()
        return th, full - th, full + up @ Kb @ up - th, full - 0.5 * q2 * jnp.sum(qi * Kb) - th, dK, do

    v = np.abs(np.array(jax.jit(jax.vmap(one))(jnp.array(r.uniform(-1, 1, (50, p)))))).max(1)
    print(
        "D=%d: max|formula - direct| = %.1e   size of theta %.2f   controls: Kb coefficient 1 instead of 2: %.1e ; without |dU|^2 thb/2: %.1e   (A.1): second form %.1e, connection %.1e"
        % (D, v[1], v[0], v[2], v[3], v[4], v[5])
    )


run(4, 1)
run(5, 2)

"""Gauss-Bonnet gravity, 16 pi L = R + lam GB: the pointwise identities (B.7) on a generic closed-form surface of a random metric (no field equation),
and the equilibrium identity (B.3) on a non-round, non-axisymmetric cut of the Kerr horizon.
 (B.7), first part:   s_F - s_JM = lam (theta thb - K.Kb)
 (B.7), second part:  Theta_F - Theta_JM = lam { -Dc^A(Dc^B K_AB - Dc_A theta) + (Z_AB - q_AB Z)K^AB - [2 theta K.Kb + thb K.K - 2 K Kb K - theta^2 thb] },
       Dc = D - omega on weight +1,  Z_AB = R_{k(A|l|B)},  Theta_F from the general formula (2.4),  Theta_JM = theta/4 - lam G_AB K^AB
 (B.3)  Kb_AB = (D+om)_(A (D+om)_B) V - Z_AB V   with V k = xi/kappa
usage: check_gb_identity.py {4|5|kerr}        (D=4, D=5, Kerr; less than 1 min each)
"""

import sys, numpy as np
from geom import *

lam = 0.3
c0 = 1 / (16 * jnp.pi)
Lag = make_lag(c0=c0, a1=c0 * lam, a2=-4 * c0 * lam, a3=c0 * lam)
rng = np.random.default_rng(11)


def surf_tools(g, X, fr):
    q = lambda z: induced(g, X, z)
    qi = lambda z: jnp.linalg.inv(q(z))
    sq = lambda z: jnp.sqrt(jnp.linalg.det(q(z)))
    om = lambda z: omega(g, X, z, fr)
    K = lambda z: second_form(g, X, z, fr(z)[0])
    Kb = lambda z: second_form(g, X, z, fr(z)[1])

    def Z(z):
        k, l = fr(z)
        e = tangents(X, z)
        R = riemann_low(g, X(z))
        A = jnp.einsum("abcd,a,Ab,c,Bd->AB", R, k, e, l, e)
        return 0.5 * (A + A.T)

    return q, qi, sq, om, K, Kb, Z


if sys.argv[1] != "kerr":
    D = int(sys.argv[1])
    p = D - 2
    n = 5
    w = jnp.array(rng.uniform(-1, 1, (n, D)))
    ph = jnp.array(rng.uniform(0, 6, n))
    M = jnp.array(rng.uniform(-1, 1, (n, D, D)))
    eta = jnp.diag(jnp.array([-1.0] + [1.0] * (D - 1)))
    g = lambda X: eta + 0.08 * (lambda H: H + H.T)(jnp.tensordot(jnp.sin(w @ X + ph), M, 1))
    c = jnp.array(rng.uniform(-0.3, 0.3, (2, 4)))
    cu = jnp.array(rng.uniform(-1, 1, (4, p)))
    f = lambda y: c @ jnp.sin(cu @ y + jnp.arange(4.0))
    X = lambda y: jnp.concatenate([f(y), y])
    s1, s2 = jnp.zeros(D).at[0].set(1.0).at[1].set(1.0), jnp.zeros(D).at[0].set(1.0).at[1].set(-1.0)
    fr = lambda y: null_normals(g, X, y, s1, s2)
    q, qi, sq, om, K, Kb, Z = surf_tools(g, X, fr)

    def one(y):
        Q, Qi = q(y), qi(y)
        k0, k1, z = K(y), Kb(y), Z(y)
        up = lambda T: Qi @ T @ Qi
        tr = lambda T: jnp.sum(Qi * T)
        th, tb = tr(k0), tr(k1)
        KKb = jnp.sum(up(k0) * k1)
        KK = jnp.sum(up(k0) * k0)
        K3 = jnp.trace(Qi @ k0 @ Qi @ k1 @ Qi @ k0)
        Ri = riemann_low(q, y)
        Ric = jnp.einsum("AC,ABCD->BD", Qi, Ri)
        Rq = tr(Ric)
        G = Ric - 0.5 * Rq * Q
        k, l = fr(y)
        Gm = g(X(y))
        kl, ll = Gm @ k, Gm @ l
        nn = jnp.outer(kl, ll) - jnp.outer(ll, kl)
        E = E_up(Lag, g, X(y))
        s0 = -2 * jnp.pi * jnp.einsum("abcd,ab,cd->", E, nn, nn)
        sJ = 0.25 * (1 + 2 * lam * Rq)

        def XA(t):  # contravariant vector density sqrt(q) X^A
            k, l = fr(t)
            Gm = g(X(t))
            kl, ll = Gm @ k, Gm @ l
            nn = jnp.outer(kl, ll) - jnp.outer(ll, kl)
            eup = qi(t) @ tangents(X, t) @ Gm
            return sq(t) * jnp.einsum("cd,cdea,e,Aa->A", nn, E_up(Lag, g, X(t)), kl, eup)

        eup = Qi @ tangents(X, y) @ Gm
        EK = jnp.einsum("m,mbcd,Ab,Bc,d,AB->", kl, E, eup, eup, ll, k0)
        TF = 4 * jnp.pi * (jnp.trace(jax.jacfwd(XA)(y)) / sq(y) - om(y) @ XA(y) / sq(y) + 2 * EK)
        TJ = 0.25 * th - lam * jnp.sum(up(G) * k0)

        def W(t):  # sqrt(q) (Dc^B K_AB - Dc_A theta), index raised
            Qt, Qit = q(t), qi(t)
            dq = jax.jacfwd(q)(t)
            Gm3 = 0.5 * jnp.einsum("CD,DAB->CAB", Qit, jnp.transpose(dq, (0, 2, 1)) + dq - jnp.transpose(dq, (2, 0, 1)))
            kt = K(t)
            dk = (
                jax.jacfwd(K)(t)
                - jnp.einsum("CAE,CB->ABE", Gm3, kt)
                - jnp.einsum("CBE,AC->ABE", Gm3, kt)
                - jnp.einsum("AB,E->ABE", kt, om(t))
            )
            return sq(t) * Qit @ (jnp.einsum("BE,ABE->A", Qit, dk) - jnp.einsum("BC,BCA->A", Qit, dk))

        divW = jnp.trace(jax.jacfwd(W)(y)) / sq(y) - om(y) @ W(y) / sq(y)
        cub = 2 * th * KKb + tb * KK - 2 * K3 - th * th * tb
        r2 = lam * (-divW + jnp.sum(up(z - Q * tr(z)) * k0) - cub)
        return s0 - sJ - lam * (th * tb - KKb), s0 - sJ, TF - TJ - r2, TF - TJ, TF - TJ - r2 - lam * cub

    v = np.abs(np.array(jax.jit(jax.vmap(one))(jnp.array(rng.uniform(-1, 1, (6, p)))))).max(1)
    print(
        "D=%d: (B.7) first part, residual %.1e (size %.2e)   second part, residual %.1e (size %.2e; control without the cubic terms %.1e)"
        % (D, *v)
    )
else:
    gk = kerr(1.0, 0.6)
    rp, Om, kap = kerr_data(1.0, 0.6)
    xi = jnp.array([1.0, 0, 0, Om])
    X = lambda y: jnp.array(
        [0.3 * jnp.sin(y[0]) * jnp.cos(y[1]) - 0.25 * jnp.cos(y[0]) + 0.2 * jnp.sin(y[0]) ** 2 * jnp.sin(2 * y[1]), rp, y[0], y[1]]
    )
    h = lambda y: jnp.exp(0.3 * jnp.cos(y[0]) * jnp.sin(y[1]))  # arbitrary scaling of k: khat = V k, V = 1/h

    def fr(y):
        k, l = null_normals(gk, X, y, xi, jnp.array([0.0, -1.0, 0, 0]))
        s = (xi @ gk(X(y)) @ l) / (k @ gk(X(y)) @ l) / kap * h(y)
        return k * s, l / s

    q, qi, sq, om, K, Kb, Z = surf_tools(gk, X, fr)
    V = lambda y: 1 / h(y)

    def one(y):
        dq = jax.jacfwd(q)(y)
        Gm3 = 0.5 * jnp.einsum("CD,DAB->CAB", qi(y), jnp.transpose(dq, (0, 2, 1)) + dq - jnp.transpose(dq, (2, 0, 1)))
        o = om(y)
        dV = jax.grad(V)(y)
        do = jax.jacfwd(om)(y) - jnp.einsum("CAB,C->AB", Gm3, o)
        H = jax.hessian(V)(y) - jnp.einsum("CAB,C->AB", Gm3, dV)
        T = H + jnp.outer(o, dV) + jnp.outer(dV, o) + V(y) * (0.5 * (do + do.T) + jnp.outer(o, o) - Z(y))
        return jnp.abs(Kb(y) - T).max(), jnp.abs(Kb(y)).max(), jnp.abs(Kb(y) - T - V(y) * Z(y)).max()

    v = np.array(jax.jit(jax.vmap(one))(jnp.array(rng.uniform([0.3, 0], [2.8, 6.2], (30, 2))))).max(1)
    print("Kerr: (B.3) residual %.1e (size %.2f; control without Z %.2f)" % tuple(v))

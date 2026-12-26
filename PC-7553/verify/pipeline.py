"""Finite-departure solver.  Given ANY metric g and a cut C (y -> X_C(y)):
 1. ray-trace the ingoing null cone N_C, carrying the 2-jet (value, first and second y-derivatives)
    of the congruence with the variational equations (no finite differences);
 2. Newton-solve theta_k = 0 for a section u=U(y): the marginal surface T(C);
 3. solve the adjoint stability ('clock') equation  L^dag V = theta_l  on T(C).
All tensors are evaluated by automatic differentiation of the metric function."""

import math, numpy as np
from geom import *

# Butcher's 7-stage, 6th-order Runge-Kutta method
RK_A = jnp.array(
    [
        [0] * 7,
        [1 / 3] + [0] * 6,
        [0, 2 / 3] + [0] * 5,
        [1 / 12, 1 / 3, -1 / 12] + [0] * 4,
        [-1 / 16, 9 / 8, -3 / 16, -3 / 8] + [0] * 3,
        [0, 9 / 8, -3 / 8, -3 / 4, 1 / 2, 0, 0],
        [9 / 44, -9 / 11, 63 / 44, 18 / 11, 0, -16 / 11, 0],
    ]
)
RK_b = jnp.array([11 / 120, 0, 27 / 40, 27 / 40, -4 / 15, -4 / 15, 11 / 120])


def rk6(f, s, u, n):
    """integrate ds/du=f(s) (s a flat vector) from 0 to u in n steps; stages in a loop to keep the graph small"""
    h = u / n

    def step(s, _):
        def stage(ks, i):
            return ks.at[i].set(f(s + h * (RK_A[i] @ ks))), None

        ks = jax.lax.scan(stage, jnp.zeros((7, s.shape[0])), jnp.arange(7))[0]
        return s + h * (RK_b @ ks), None

    return jax.lax.scan(step, s, None, length=n)[0]


class Cone:
    """g(X,par), XC(y,par): metric and cut; par is an array of parameters (e.g. amplitude, time) that may
    be changed without recompiling."""

    def __init__(s, g, XC, basis, Y, W, seedk, seedl, par=jnp.zeros(1), nstep=6):
        s.g0, s.XC0, s.basis, s.Y, s.W, s.sk, s.sl, s.n = g, XC, basis, Y, W, seedk, seedl, nstep
        s.bind(par)
        s.D = s.XC(Y[0]).shape[0]
        s.B = jax.vmap(basis)(Y)
        s.dB = jax.vmap(jax.jacfwd(basis))(Y)
        s.ddB = jax.vmap(jax.jacfwd(jax.jacfwd(basis)))(Y)

        def jit(f):
            def h(par, *a):
                s.bind(par)
                return f(*a)

            hj = jax.jit(h)

            def call(*a):
                r = hj(s.par0, *a)
                s.bind(s.par0)
                return r

            return call

        s.jit = jit
        s._init = jit(lambda: jax.lax.map(s.initial_jet, Y, batch_size=64))
        s._asm = jit(s.assemble)
        s._geo = jit(s.geometry)
        s._dens = {}
        s.set(par)

    def bind(s, par):
        s.g = lambda X: s.g0(X, par)
        s.XC = lambda y: s.XC0(y, par)

    def set(s, par):
        s.par0 = jnp.asarray(par, dtype=float)
        s.bind(s.par0)
        s.J0 = s._init()
        return s

    # -- 2-jet of the congruence: flat vector holding x,p and their first/second y-derivatives ----
    def pack(s, z, zA, zAB):
        return jnp.concatenate([z, zA.ravel(), zAB.ravel()])

    def unpack(s, J):
        D2 = 2 * s.D
        p = s.Y.shape[1]
        return J[:D2], J[D2 : D2 * (1 + p)].reshape(D2, p), J[D2 * (1 + p) :].reshape(D2, p, p)

    def acc(s, x, p):
        return -jnp.einsum("abc,b,c->a", christoffel(s.g, x), p, p)

    def initial_jet(s, y):
        def z0(t):
            X = s.XC(t)
            return jnp.concatenate([X, null_normals(s.g, s.XC, t, s.sk(X), s.sl(X))[1]])

        return s.pack(z0(y), jax.jacfwd(z0)(y), jax.jacfwd(jax.jacfwd(z0))(y))

    def fjet(s, J):
        """right-hand side of the geodesic equation and its first and second variational equations"""
        z, zA, zAB = s.unpack(J)
        D = s.D
        x, p = z[:D], z[D:]
        xA, pA, xAB, pAB = zA[:D], zA[D:], zAB[:D], zAB[D:]

        def lev1(q):
            G = christoffel(s.g, q)
            return G, G

        def lev2(q):
            dG, G = jax.jacfwd(lev1, has_aux=True)(q)
            return dG, (G, dG)

        ddG, (Gm, dG) = jax.jacfwd(lev2, has_aux=True)(x)  # [a,b,c,d,e], [a,b,c], [a,b,c,d]
        dGp = jnp.einsum("abcd,b->acd", dG, p)
        dGpp = jnp.einsum("acd,c->ad", dGp, p)
        Gp = jnp.einsum("abc,b->ac", Gm, p)
        a0 = -Gp @ p
        a1 = -(dGpp @ xA + 2 * Gp @ pA)
        t = 2 * jnp.einsum("acd,dA,cB->aAB", dGp, xA, pA)
        a2 = -(
            jnp.einsum("abcde,b,c,dA,eB->aAB", ddG, p, p, xA, xA)
            + jnp.einsum("ad,dAB->aAB", dGpp, xAB)
            + t
            + jnp.transpose(t, (0, 2, 1))
            + 2 * jnp.einsum("abc,bA,cB->aAB", Gm, pA, pA)
            + 2 * jnp.einsum("ac,cAB->aAB", Gp, pAB)
        )
        return s.pack(jnp.concatenate([p, a0]), jnp.concatenate([pA, a1]), jnp.concatenate([pAB, a2]))

    # -- section u=U(y): embedding 2-jet and frame -----------------------------------
    def section(s, J, j1, j2):
        D = s.D
        z, zA, zAB = s.unpack(J)
        x, l = z[:D], z[D:]
        acc = s.acc(x, l)
        lA = zA[D:] + jnp.outer(acc, j1)  # derivative of l along the section
        e = zA[:D] + jnp.outer(l, j1)
        XAB = (
            zAB[:D]
            + jnp.einsum("mA,B->mAB", zA[D:], j1)
            + jnp.einsum("mB,A->mAB", zA[D:], j1)
            + jnp.einsum("m,A,B->mAB", acc, j1, j1)
            + jnp.einsum("m,AB->mAB", l, j2)
        )
        G = s.g(x)
        Gam = christoffel(s.g, x)
        q = e.T @ G @ e
        qi = jnp.linalg.inv(q)
        m = s.sk(x)
        m = m - e @ (qi @ (e.T @ G @ m))
        ml = m @ G @ l
        k = -(m - 0.5 * (m @ G @ m) / ml * l) / ml
        acc2 = XAB + jnp.einsum("mab,aA,bB->mAB", Gam, e, e)
        om = (G @ k) @ (lA + jnp.einsum("mab,aA,b->mA", Gam, e, l))  # omega_A = -l.D_A k = k.D_A l
        return dict(
            x=x, l=l, k=k, e=e, G=G, q=q, qi=qi, K=-jnp.einsum("m,mAB->AB", G @ k, acc2), Kb=-jnp.einsum("m,mAB->AB", G @ l, acc2), om=om
        )

    def theta_k(s, J, j1, j2):
        d = s.section(J, j1, j2)
        return jnp.sum(d["qi"] * d["K"])

    def assemble(s, c, J0):
        def one(a):
            B, dB, ddB, J = a
            j0, j1, j2 = c @ B, c @ dB, jnp.einsum("m,mAB->AB", c, ddB)
            J = rk6(s.fjet, J, j0, s.n)
            d = s.section(J, j1, j2)
            d0 = jax.jvp(lambda Q: s.theta_k(Q, j1, j2), (J,), (s.fjet(J),))[1]
            d1, d2 = jax.jacfwd(lambda p, r: s.theta_k(J, p, r), argnums=(0, 1))(j1, j2)
            return (
                jnp.sum(d["qi"] * d["K"]),
                jnp.sum(d["qi"] * d["Kb"]),
                jnp.sqrt(jnp.linalg.det(d["q"])),
                d0 * B + dB @ d1 + jnp.einsum("mAB,AB->m", ddB, d2),
            )

        return jax.lax.map(one, (s.B, s.dB, s.ddB, J0), batch_size=64)

    def solve(s, c0=None, tol=1e-12, itmax=25):
        c = jnp.zeros(s.B.shape[1]) if c0 is None else c0
        hist = []
        for it in range(itmax):
            tk, tl, sq, LB = s._asm(c, s.J0)
            w = s.W * sq
            R = s.B.T @ (w * tk)
            hist.append(float(jnp.max(jnp.abs(R))))
            if hist[-1] < tol or not np.isfinite(hist[-1]) or (it > 3 and hist[-1] > 0.3 * hist[-2] and hist[-1] < 1e-9):
                break
            c = c - jnp.linalg.solve(s.B.T @ (w[:, None] * LB), R)
        # adjoint equation in weak form: int V L[b] = int b theta_l for every basis function b
        d = jnp.linalg.solve((LB.T * w) @ s.B, s.B.T @ (w * tl))
        s.sol = dict(c=c, d=d, U=s.B @ c, V=s.B @ d, theta_k=tk, theta_l=tl, w=w, LB=LB, hist=hist, area=float(jnp.sum(w)))
        return s.sol

    def geometry(s, c, J0):
        """frame, extrinsic data and R_kk, |sigma_k|^2 on the section with coefficients c"""

        def one(a):
            B, dB, ddB, J = a
            J = rk6(s.fjet, J, c @ B, s.n)
            d = s.section(J, c @ dB, jnp.einsum("m,mAB->AB", c, ddB))
            Kup = d["qi"] @ d["K"]
            th = jnp.trace(Kup)
            n = Kup.shape[0]
            d["Rkk"] = d["k"] @ ricci(s.g, d["x"]) @ d["k"]
            d["sig2"] = jnp.trace(Kup @ Kup) - th * th / n
            return d

        return jax.lax.map(one, (s.B, s.dB, s.ddB, J0), batch_size=64)

    def geom_T(s):
        return s._geo(s.sol["c"], s.J0)

    def F_on_T(s, Lag):
        """HWZ functional 2pi int (Q[xihat]-xihat.B_H) on T(C) with khat = V_T k."""
        d = s.geom_T()
        V = s.sol["V"]
        dV = jnp.einsum("m,jmA->jA", s.sol["d"], s.dB)
        if id(Lag) not in s._dens:
            s._dens[id(Lag)] = s.jit(
                lambda d, V, dV: jax.lax.map(lambda a: F_density_frame(Lag, s.g, a[0], a[1], a[2]), (d, V, dV), batch_size=64)
            )
        return float(jnp.sum(s.sol["w"] * s._dens[id(Lag)](d, V, dV)))


def F_density_frame(Lag, g, d, V, dV):
    """HWZ integrand per unit area from frame data d on a surface, generator khat=V k."""
    G, k, l = d["G"], V * d["k"], d["l"] / V
    kl, ll = G @ k, G @ l
    eup = d["qi"] @ d["e"].T @ G
    omc = (d["om"] + dV / V) @ eup
    Kc = V * (eup.T @ d["K"] @ eup)
    n = jnp.outer(kl, ll) - jnp.outer(ll, kl)
    A = n - (jnp.outer(kl, omc) - jnp.outer(omc, kl))
    E = E_up(Lag, g, d["x"])
    dE = nabla_E(Lag, g, d["x"])
    return (
        2
        * jnp.pi
        * (
            -jnp.einsum("cd,cdef,ef->", n, E, A)
            - 2 * jnp.einsum("cd,cdeff,e->", n, dE, kl)
            - 4 * jnp.einsum("m,mbcd,d,bc->", kl, E, ll, Kc)
        )
    )


def sphere_basis(lmax):
    """real spherical harmonics up to degree lmax"""

    def basis(y):
        ct, st = jnp.cos(y[0]), jnp.sin(y[0])
        out = []
        P = {(0, 0): jnp.ones_like(ct) * math.sqrt(1 / (4 * math.pi))}
        for m in range(lmax + 1):
            if m > 0:
                P[(m, m)] = P[(m - 1, m - 1)] * math.sqrt((2 * m + 1) / (2 * m)) * st
            if m + 1 <= lmax:
                P[(m + 1, m)] = math.sqrt(2 * m + 3) * ct * P[(m, m)]
            for l in range(m + 2, lmax + 1):
                P[(l, m)] = math.sqrt((4 * l * l - 1) / (l * l - m * m)) * (
                    ct * P[(l - 1, m)] - math.sqrt(((l - 1) ** 2 - m * m) / (4 * (l - 1) ** 2 - 1)) * P[(l - 2, m)]
                )
        for l in range(lmax + 1):
            for m in range(l + 1):
                if m == 0:
                    out.append(P[(l, 0)])
                else:
                    out += [math.sqrt(2) * P[(l, m)] * jnp.cos(m * y[1]), math.sqrt(2) * P[(l, m)] * jnp.sin(m * y[1])]
        return jnp.stack(out)

    return basis


def sphere_grid(n, m):
    x, w = np.polynomial.legendre.leggauss(n)
    th = np.arccos(x)
    ph = 2 * np.pi * np.arange(m) / m
    return (jnp.array([[t, p] for t in th for p in ph]), jnp.array([wi / np.sin(t) * 2 * np.pi / m for t, wi in zip(th, w) for p in ph]))

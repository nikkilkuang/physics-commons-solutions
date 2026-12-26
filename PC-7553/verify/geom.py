"""Automatic-differentiation differential geometry used by all checks (JAX, float64).

Conventions: signature (-,+,...,+); k outgoing, l ingoing null normals, future directed, k.l=-1;
Riemann R^a_{bcd} = d_c Gamma^a_{db} - ... (R_{abcd} agrees with Wald's R_{abcd}; spheres have R>0).
A 'surface' is a map y -> X(y) from D-2 parameters to spacetime coordinates.
"""

import os

# compile time dominates these scripts: use a low LLVM optimisation level (results are unchanged) and few threads
os.environ.setdefault(
    "XLA_FLAGS", "--xla_backend_optimization_level=0 --xla_llvm_disable_expensive_passes=true --xla_cpu_multi_thread_eigen=false"
)
import jax, jax.numpy as jnp

jax.config.update("jax_enable_x64", True)


# ---------- ambient tensors -------------------------------------------------
def christoffel(g, X):
    dG = jax.jacfwd(g)(X)  # dG[a,b,c] = d_c g_ab
    low = 0.5 * (jnp.transpose(dG, (0, 2, 1)) + dG - jnp.transpose(dG, (2, 0, 1)))
    # low[a,b,c] = 1/2 (d_b g_ac + d_c g_ab - d_a g_bc)
    return jnp.einsum("ad,dbc->abc", jnp.linalg.inv(g(X)), low)


def riemann_low(g, X):
    Gam = christoffel(g, X)
    dGam = jax.jacfwd(lambda x: christoffel(g, x))(X)  # dGam[a,b,c,d] = d_d Gamma^a_bc
    Rup = (
        jnp.transpose(dGam, (0, 2, 3, 1))
        - jnp.transpose(dGam, (0, 2, 1, 3))
        + jnp.einsum("ace,edb->abcd", Gam, Gam)
        - jnp.einsum("ade,ecb->abcd", Gam, Gam)
    )
    return jnp.einsum("ae,ebcd->abcd", g(X), Rup)


def ricci(g, X):
    return jnp.einsum("ac,abcd->bd", jnp.linalg.inv(g(X)), riemann_low(g, X))


def einstein(g, X):
    Rb = ricci(g, X)
    G = g(X)
    return Rb - 0.5 * G * jnp.einsum("ab,ab->", jnp.linalg.inv(G), Rb)


def _riem_proj(E):
    E = 0.5 * (E - jnp.transpose(E, (1, 0, 2, 3)))
    E = 0.5 * (E - jnp.transpose(E, (0, 1, 3, 2)))
    E = 0.5 * (E + jnp.transpose(E, (2, 3, 0, 1)))
    cyc = (E + jnp.transpose(E, (0, 2, 3, 1)) + jnp.transpose(E, (0, 3, 1, 2))) / 3.0
    return E - cyc


def E_up(Lag, g, X):
    """E^{abcd} = dL/dR_{abcd} with Riemann symmetries. Lag(ginv, Rlow) -> scalar."""
    gi = jnp.linalg.inv(g(X))
    return _riem_proj(jax.grad(lambda R: Lag(gi, R))(riemann_low(g, X)))


def nabla_E(Lag, g, X):
    """nabla_f E^{abcd}, index order [a,b,c,d,f]."""
    E = E_up(Lag, g, X)
    Gam = christoffel(g, X)
    dE = jax.jacfwd(lambda x: E_up(Lag, g, x))(X)
    return (
        dE
        + jnp.einsum("aef,ebcd->abcdf", Gam, E)
        + jnp.einsum("bef,aecd->abcdf", Gam, E)
        + jnp.einsum("cef,abed->abcdf", Gam, E)
        + jnp.einsum("def,abce->abcdf", Gam, E)
    )


# ---------- surfaces ---------------------------------------------------------
def tangents(X, y):
    return jax.jacfwd(X)(y).T  # e[A,mu]


def induced(g, X, y):
    e = tangents(X, y)
    return jnp.einsum("Am,mn,Bn->AB", e, g(X(y)), e)


def null_normals(g, X, y, seedk, seedl):
    """Null normals (k,l), k.l=-1. seedk, seedl: vectors near k and l. k is scaled so that
    its normal-plane component along the projected seedk is one."""
    G = g(X(y))
    e = tangents(X, y)
    q = jnp.einsum("Am,mn,Bn->AB", e, G, e)
    qi = jnp.linalg.inv(q)

    def perp(s):
        return s - jnp.einsum("AB,Bn,nm,m,Al->l", qi, e, G, s, e)

    m1, m2 = perp(seedk), perp(seedl)
    a, b, c = m1 @ G @ m1, m1 @ G @ m2, m2 @ G @ m2
    disc = jnp.sqrt(b * b - a * c)
    # k = m1 + t m2 with a + 2 b t + c t^2 = 0, root regular as a->0
    k = m1 + (a / (-b + disc)) * m2
    l = m2 + (c / (-b + disc)) * m1
    return k, l / (-(k @ G @ l))


def second_form(g, X, y, n):
    """K_AB[n] = e_A.nabla_B n = - n_mu (d_A d_B X^mu + Gamma^mu_ab e_A^a e_B^b)."""
    e = tangents(X, y)
    G = g(X(y))
    Gam = christoffel(g, X(y))
    ddX = jax.jacfwd(jax.jacfwd(X))(y)  # [mu,A,B]
    acc = ddX + jnp.einsum("mab,Aa,Bb->mAB", Gam, e, e)
    return -jnp.einsum("m,mn,nAB->AB", n, G, acc)


def omega(g, X, y, kfun):
    """omega_A = - l.nabla_A k, kfun(y) -> (k,l)."""
    k, l = kfun(y)
    e = tangents(X, y)
    G = g(X(y))
    Gam = christoffel(g, X(y))
    dk = jax.jacfwd(lambda z: kfun(z)[0])(y)  # [mu,A]
    nab = dk + jnp.einsum("mab,Aa,b->mA", Gam, e, k)
    return -jnp.einsum("m,mn,nA->A", l, G, nab)


# ---------- HWZ functional for L(Riemann) -------------------------------------
def F_density(Lag, g, X, y, kfun):
    """2 pi x HWZ integrand (Q[xihat]-xihat.B_H), xihat = boost field of the Gaussian null
    coordinates attached to (Sigma, khat); kfun(y) -> (khat, lhat).  Includes sqrt(q)."""
    P = X(y)
    G = g(P)
    k, l = kfun(y)
    e = tangents(X, y)
    q = induced(g, X, y)
    qi = jnp.linalg.inv(q)
    kl, ll = G @ k, G @ l
    om = omega(g, X, y, kfun)
    K = second_form(g, X, y, k)
    eup = jnp.einsum("AB,Bm,mn->An", qi, e, G)  # e^A_n (covector dual to e_A)
    omc = om @ eup
    n = jnp.outer(kl, ll) - jnp.outer(ll, kl)
    A = n - (jnp.outer(kl, omc) - jnp.outer(omc, kl))
    Kc = jnp.einsum("AB,Am,Bn->mn", K, eup, eup)
    E = E_up(Lag, g, P)
    dE = nabla_E(Lag, g, P)
    t1 = -jnp.einsum("cd,cdef,ef->", n, E, A)
    t2 = -2 * jnp.einsum("cd,cdeff,e->", n, dE, kl)
    t3 = -4 * jnp.einsum("m,mbcd,d,bc->", kl, E, ll, Kc)
    return 2 * jnp.pi * (t1 + t2 + t3) * jnp.sqrt(jnp.linalg.det(q))


def wald_density(Lag, g, X, y, kfun):
    """Iyer-Wald local density -2 pi E^{abcd} n_ab n_cd sqrt(q)."""
    P = X(y)
    G = g(P)
    k, l = kfun(y)
    kl, ll = G @ k, G @ l
    n = jnp.outer(kl, ll) - jnp.outer(ll, kl)
    q = induced(g, X, y)
    return -2 * jnp.pi * jnp.einsum("ab,abcd,cd->", n, E_up(Lag, g, P), n) * jnp.sqrt(jnp.linalg.det(q))


# ---------- Lagrangians -------------------------------------------------------
def make_lag(c0=1 / (16 * jnp.pi), a1=0.0, a2=0.0, a3=0.0, b1=0.0):
    """c0 R + a1 Riem^2 + a2 Ric^2 + a3 R^2 + b1 R^{ab}_{cd} R^{cd}_{ef} R^{ef}_{ab}."""

    def L(gi, R):
        Rm = jnp.einsum("ae,bf,efcd->abcd", gi, gi, R)  # R^{ab}_{cd}
        Ric = jnp.einsum("abcb->ac", Rm)
        S = jnp.trace(Ric)  # R^a_c
        return (
            c0 * S
            + a1 * jnp.einsum("abcd,cdab->", Rm, Rm)
            + a2 * jnp.einsum("ab,ba->", Ric, Ric)
            + a3 * S * S
            + b1 * jnp.einsum("abcd,cdef,efab->", Rm, Rm, Rm)
        )

    return L


# ---------- metrics -----------------------------------------------------------
def kerr(M, a):
    def g(X):
        v, r, th, ph = X
        s2 = jnp.sin(th) ** 2
        Sg = r * r + a * a * jnp.cos(th) ** 2
        D = r * r - 2 * M * r + a * a
        z = 0.0 * r
        return jnp.array(
            [
                [-(1 - 2 * M * r / Sg), 1.0 + z, z, -2 * a * M * r * s2 / Sg],
                [1.0 + z, z, z, -a * s2],
                [z, z, Sg, z],
                [-2 * a * M * r * s2 / Sg, -a * s2, z, ((r * r + a * a) ** 2 - D * a * a * s2) * s2 / Sg],
            ]
        )

    return g


def kerr_data(M, a):
    rp = M + jnp.sqrt(M * M - a * a)
    return rp, a / (rp * rp + a * a), (rp - M) / (2 * M * rp)  # r_+, Omega_H, kappa

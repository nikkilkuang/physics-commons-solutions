"""Gauss-Bonnet balance law (9.2), off shell, for a closed surface (torus) in a random metric (Section 11.1).
With F = F_GB of (9.1) and Theta = Theta_GB, the identity integrated over the surface is
  delta_{fk} F - int f Theta (1 - V theta) dA = int f V { E_kk/4 + K.K/4 + lam (A0 + Cub - 2 W.Z) } dA + lam int f W^AB (Kb - Dc Dc V + Z V)_AB dA,
where Dc = D + om, A0 = R_q K.K/2 - 2 Ric.K^2 - R_ABCD K^AC K^BD + theta K.Ric and Cub collects the terms of fourth order in (K, Kb).  On Theta = 0 this is (9.2).
The left side is an automatic derivative of the functional; the right side is computed from the geometry of the undisplaced surface.
usage: check_gb_balance.py D ndep n1,n2,...    (ndep = number of torus directions on which the fields depend, n = points per direction)
       e.g. 5 2 10,14 (1 min);  6 2 10,14 (1 min);  5 3 6,8 (1 min);  5 3 10 (1 min);  5 3 12 (1 min)"""

import sys, itertools, numpy as np

from geom import *

D, nd = int(sys.argv[1]), int(sys.argv[2])
ns = [int(x) for x in sys.argv[3].split(",")]
p = D - 2
lam = 0.3
rng = np.random.default_rng(5)
m = 5
kt = jnp.array(rng.uniform(-1, 1, (m, 2)))
ky = np.zeros((m, p))
ky[:, :nd] = rng.integers(-1, 2, (m, nd))
ky[np.abs(ky).sum(1) == 0, 0] = 1
ky = jnp.array(ky)
ph = jnp.array(rng.uniform(0, 6, m))
M = jnp.array(rng.uniform(-1, 1, (m, D, D)))
eta = jnp.diag(jnp.array([-1.0] + [1.0] * (D - 1)))
g = lambda X: eta + 0.05 * (lambda H: H + H.T)(jnp.tensordot(jnp.sin(kt @ X[:2] + ky @ X[2:] + ph), M, 1))


def per(sd):
    r = np.random.default_rng(sd)
    c = jnp.array(r.uniform(-1, 1, 3))
    w = np.zeros((3, p))
    w[:, :nd] = r.integers(-1, 2, (3, nd))
    w[:, 0] = np.where(np.abs(w).sum(1) == 0, 1, w[:, 0])
    a = jnp.array(r.uniform(0, 6, 3))
    w = jnp.array(w)
    return lambda y: c @ jnp.sin(w @ y + a)


f1, f2, fV, ff, fh = [per(s) for s in range(20, 25)]
X = lambda y: jnp.concatenate([jnp.array([0.25 * f1(y), 0.2 * f2(y)]), y])
V = lambda y: jnp.exp(0.3 * fV(y))
f = lambda y: 1.2 + 0.4 * ff(y)
s1, s2 = jnp.zeros(D).at[0].set(1.0).at[1].set(1.0), jnp.zeros(D).at[0].set(1.0).at[1].set(-1.0)


def fr(y):
    k, l = null_normals(g, X, y, s1, s2)
    h = jnp.exp(0.2 * fh(y))
    return k * h, l / h


def gam3(q, y):
    dq = jax.jacfwd(q)(y)
    return 0.5 * jnp.einsum("CD,DAB->CAB", jnp.linalg.inv(q(y)), jnp.transpose(dq, (0, 2, 1)) + dq - jnp.transpose(dq, (2, 0, 1)))


def curvs(q, y):
    Q = q(y)
    Qi = jnp.linalg.inv(Q)
    R = riemann_low(q, y)
    Ric = jnp.einsum("AC,ABCD->BD", Qi, R)
    return Q, Qi, R, Ric, jnp.sum(Qi * Ric)


def Wt(Q, Qi, K):
    KK = jnp.trace(Qi @ K @ Qi @ K)
    th = jnp.trace(Qi @ K)
    return 0.5 * Q * (KK - th * th) - K @ Qi @ K + th * K


def dens(eps, y, a):  # density of F_JM + a lam int V W.Kb on the displaced surface
    k0 = lambda z: fr(z)[0]
    Xe = lambda z: X(z) + eps * f(z) * k0(z)
    P = X(y)
    ke = k0(y) - eps * f(y) * jnp.einsum("abc,b,c->a", christoffel(g, P), k0(y), k0(y))
    _, l1 = null_normals(g, Xe, y, s1, s2)
    le = l1 / (-(ke @ g(Xe(y)) @ l1))
    Q, Qi, R, Ric, Rq = curvs(lambda z: induced(g, Xe, z), y)
    K = second_form(g, Xe, y, ke)
    Kb = second_form(g, Xe, y, le)
    G = Ric - 0.5 * Rq * Q
    W = Wt(Q, Qi, K)
    return jnp.sqrt(jnp.linalg.det(Q)) * (
        0.25 * (1 + 2 * lam * Rq)
        - V(y) * (0.25 * jnp.sum(Qi * K) - lam * jnp.trace(Qi @ G @ Qi @ K) - a * lam * jnp.trace(Qi @ W @ Qi @ Kb))
    )


def one(y):
    q = lambda z: induced(g, X, z)
    Q, Qi, R3, Ric, Rq = curvs(q, y)
    sq = jnp.sqrt(jnp.linalg.det(Q))
    k, l = fr(y)
    e = tangents(X, y)
    G0 = g(X(y))
    gi = jnp.linalg.inv(G0)
    R = riemann_low(g, X(y))
    K, Kb = second_form(g, X, y, k), second_form(g, X, y, l)
    mm = lambda *T: jnp.linalg.multi_dot([z for t in T for z in (Qi, t)])
    tr = lambda *T: jnp.trace(mm(*T))
    th, tb = tr(K), tr(Kb)
    KK, KKb = tr(K, K), tr(K, Kb)
    Z = jnp.einsum("abcd,a,Ab,c,Bd->AB", R, k, e, l, e)
    Z = 0.5 * (Z + Z.T)
    Rc = jnp.einsum("ac,abcd->bd", gi, R)
    S = jnp.sum(gi * Rc)
    Ru = jnp.einsum("bcde,cf,dg,eh->bfgh", R, gi, gi, gi)
    Ekk = k @ Rc @ k + 2 * lam * (
        S * (k @ Rc @ k)
        - 2 * k @ Rc @ gi @ Rc @ k
        - 2 * jnp.einsum("acbd,a,b,cg,dh,gh->", R, k, k, gi, gi, Rc)
        + jnp.einsum("acde,bcde,a,b->", R, Ru, k, k)
    )
    RKK = jnp.einsum("ABCD,AC,BD->", R3, Qi @ K @ Qi, Qi @ K @ Qi)
    A0 = 0.5 * Rq * KK - 2 * tr(Ric, K, K) - RKK + th * tr(K, Ric)
    Cub = -tb * tr(K, K, K) + th * tb * KK - 1.5 * KK * KKb + 0.5 * th * th * KKb + 3 * tr(K, K, K, Kb) - 2 * th * tr(K, K, Kb)
    om = lambda z: omega(g, X, z, fr)
    G3 = gam3(q, y)
    o = om(y)
    do = jax.jacfwd(om)(y) - jnp.einsum("CAB,C->AB", G3, o)

    def DD(F):
        dF = jax.grad(F)(y)
        H = jax.hessian(F)(y) - jnp.einsum("CAB,C->AB", G3, dF)
        return H + jnp.outer(o, dF) + jnp.outer(dF, o) + F(y) * (0.5 * (do + do.T) + jnp.outer(o, o))

    W = Wt(Q, Qi, K)
    Ec = Kb - DD(V) + Z * V(y)
    fv = f(y) * V(y)
    TJ = 0.25 * th - lam * tr(Ric - 0.5 * Rq * Q, K)
    TI = TJ - lam * tr(W, Kb)
    lhs = jax.jvp(lambda t: dens(t, y, 1.0), (0.0,), (1.0,))[1] - sq * f(y) * TI * (1 - V(y) * th)
    r = [fv * Ekk / 4, fv * KK / 4, lam * fv * A0, lam * fv * Cub, -2 * lam * fv * tr(W, Z), lam * f(y) * tr(W, Ec)]
    return jnp.array(
        [lhs, *[sq * x for x in r], sq * fv * lam * (A0 + th * tr(Ric - 0.5 * Rq * Q, K)), sq * fv * lam * (Cub + th * tr(W, Kb))]
    )


F = jax.jit(jax.vmap(one))
for n in ns:
    t = np.arange(n) * 2 * np.pi / n
    Y = np.array([list(a) + [0.0] * (p - nd) for a in itertools.product(t, repeat=nd)])
    I = sum(np.array(F(jnp.array(b))).sum(0) for b in np.array_split(Y, max(1, len(Y) // 64))) * (2 * np.pi / n) ** nd
    r = I[1:7].sum()
    print(
        "D=%d n=%2d lhs %.10f rhs %.10f diff %+.1e | terms E %.6f shear %.6f A0 %.6f Cub %.6f WZ %.6f WE %.6f | p=3 identities (should vanish in D=5): %.1e %.1e"
        % (D, n, I[0], r, I[0] - r, *I[1:]),
        flush=True,
    )

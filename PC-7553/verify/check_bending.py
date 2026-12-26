"""Proposition 6 and equation (10.11): second-order rate of Gauss-Bonnet entropies under bending of the cut, D=5, 16 pi L = R + lam GB, given background clock.
Three functionals: the Jacobson-Myers form F_JM, the functional (2.4) ("HWZ", with the null vector adapted to the cut), and F_GB of (9.1), whose
bending coefficient must vanish.
Horizon u=0 of g=-2du dv-u^2 al dv^2-2u be_A dv dx^A+mu_AB dx^A dx^B with mu = (1+c u v) delta + eps (s(v)+u t(v)), be = eps b(v), tr s=0,
cuts v=psi(x), V=psi.  F_2 = coefficient of eps^2 of F[g_eps;C_psi,psi k].  Its functional derivative has the form
r = A(psi)+C^{CD}(psi) psi_C psi_D + G^{CD}(psi) psi_CD.  For psi=v0+eta cos(n.x):  d^2F_2/deta^2 per volume = (A'-G^{CD}n_C n_D)/2, and A' for n=0.
G is measured in this way and compared with
 G_JM  = 2 lam d_v( v cof(sig) )  (this is (10.11)),   G_HWZ = -2 lam v d_v( sig^2 - q |sig|^2/4 ),   G_GB = 0,   sig = s'(v)/2,  cof(sig) = sig^2 - q |sig|^2/2.
The metric is not a vacuum solution at second order, so the predicted rate for F_GB is d_v{ v [ |sig|^2 (1/4 - lam kt) + E_kk^(2)/4 ] }, kt = -c/2 (Kb = -kt v q),
E_kk = R_kk + lam H_kk.
usage: check_bending.py        (about 20 s)
"""

import numpy as np, time
from geom import *

t0 = time.time()
rng = np.random.default_rng(5)
sy = lambda M: M + np.swapaxes(M, -1, -2)
tf = lambda M: M - np.trace(M) / 3 * np.eye(3)
s1, s2, t1 = (jnp.array(tf(sy(rng.uniform(-0.5, 0.5, (3, 3))))) for _ in range(3))
b1 = jnp.array(rng.uniform(-1, 1, 3))
v0 = 1.3
c = -0.4
s = lambda v: s1 * jnp.sin(v) + s2 * jnp.cos(1.7 * v)


def metric(eps):
    def g(X):
        v, u = X[0], X[1]
        mu = (1 + c * u * v) * jnp.eye(3) + eps * (s(v) + u * t1 * jnp.cos(v))
        be = eps * b1 * jnp.sin(v + 0.3)
        top = jnp.array([[-u * u * 0.3, -1.0], [-1.0, 0.0]])
        off = jnp.stack([-u * be, 0 * be])
        return jnp.block([[top, off], [off.T, mu]])

    return g


def dens(lam, eps, eta, n, y):
    c0 = 1 / (16 * jnp.pi)
    Lag = make_lag(c0=c0, a1=c0 * lam, a2=-4 * c0 * lam, a3=c0 * lam)
    g = metric(eps)
    psi = lambda z: v0 + eta * jnp.cos(n @ z)
    X = lambda z: jnp.concatenate([jnp.array([psi(z), 0.0]), z])
    fr = lambda z: null_normals(g, X, z, jnp.zeros(5).at[0].set(psi(z)), jnp.zeros(5).at[1].set(1.0))
    FH = F_density(Lag, g, X, y, fr)
    q = lambda z: induced(g, X, z)
    Q = q(y)
    Qi = jnp.linalg.inv(Q)
    Ric = jnp.einsum("AC,ABCD->BD", Qi, riemann_low(q, y))
    Rq = jnp.sum(Qi * Ric)
    K = second_form(g, X, y, fr(y)[0])
    Kb = second_form(g, X, y, fr(y)[1])
    KK = jnp.trace(Qi @ K @ Qi @ K)
    th = jnp.trace(Qi @ K)
    W = 0.5 * Q * (KK - th * th) - K @ Qi @ K + th * K
    P = Qi - 4 * lam * (Qi @ Ric @ Qi - 0.5 * Rq * Qi)
    sq0 = jnp.sqrt(jnp.linalg.det(Q))
    FJ = 0.25 * (1 + 2 * lam * Rq - jnp.sum(P * K)) * sq0
    return jnp.stack([FH, FJ, FJ + lam * jnp.trace(Qi @ W @ Qi @ Kb) * sq0])


def Ekk(lam, eps, v):
    g = metric(eps)
    X = jnp.array([v, 0.0, 0.0, 0.0, 0.0])
    G0 = g(X)
    gi = jnp.linalg.inv(G0)
    R = riemann_low(g, X)
    k = jnp.eye(5)[0]
    Rc = jnp.einsum("ac,abcd->bd", gi, R)
    S = jnp.sum(gi * Rc)
    Ru = jnp.einsum("bcde,cf,dg,eh->bfgh", R, gi, gi, gi)
    return k @ Rc @ k + 2 * lam * (
        S * (k @ Rc @ k)
        - 2 * k @ Rc @ gi @ Rc @ k
        - 2 * jnp.einsum("acbd,a,b,cg,dh,gh->", R, k, k, gi, gi, Rc)
        + jnp.einsum("acde,bcde,a,b->", R, Ru, k, k)
    )


E2 = jax.jit(lambda lam, v: 0.5 * jax.jvp(lambda a: jax.jvp(lambda e: Ekk(lam, e, v), (a,), (1.0,))[1], (0.0,), (1.0,))[1])
st = np.array([1 / 90, -3 / 20, 3 / 2, -49 / 18, 3 / 2, -3 / 20, 1 / 90])
he, hn = 0.04, 0.08
k = np.arange(-3, 4)
ph = 2 * np.pi * np.arange(10) / 10
f = jax.jit(jax.vmap(dens, (None, 0, 0, None, 0)))


def M(lam, n):
    """(1/2) d^2/deps^2 d^2/deta^2 of the phase average"""
    n = np.array(n, float)
    y = np.zeros((10, 3)) if not n.any() else np.outer(ph, n / (n @ n))
    E, H, J = np.meshgrid(he * k, hn * k, np.arange(10), indexing="ij")
    d = np.array(f(lam, jnp.array(E.ravel()), jnp.array(H.ravel()), jnp.array(n), jnp.array(y[J.ravel()]))).reshape(7, 7, 10, 3).mean(2)
    return 0.5 * np.einsum("i,j,ija->a", st, st, d) / he**2 / hn**2


ns = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1)]
sig = lambda v: jax.jvp(s, (v,), (1.0,))[1] / 2
I = np.eye(3)
sq = lambda v: sig(v) @ sig(v)
cof = lambda v: sq(v) - 0.5 * jnp.trace(sq(v)) * I
dv = lambda F: np.array(jax.jvp(lambda v: v * F(v), (v0,), (1.0,))[1])
S2 = np.array(sq(v0))
nn = lambda n: np.array(n, float)
for lam in (0.0, 0.2):
    m = [M(lam, n) for n in ns]
    GJ = 2 * lam * dv(cof)
    GH = -2 * lam * v0 * np.array(jax.jvp(lambda v: sq(v) - 0.25 * jnp.trace(sq(v)) * I, (v0,), (1.0,))[1])
    rate = lambda v: v * (float(jnp.trace(sq(v))) * (0.25 - lam * (-c / 2)) + 0.25 * float(E2(lam, v)))
    h = 1e-3
    rp = (8 * (rate(v0 + h) - rate(v0 - h)) - (rate(v0 + 2 * h) - rate(v0 - 2 * h))) / (12 * h)
    print("lam=%.1f  A' (HWZ, JM, GB) = %.8f %.8f %.8f   predicted for GB %.8f   [%.0fs]" % (lam, *m[0], rp, time.time() - t0))
    for n, q in zip(ns[1:], m[1:]):
        print(
            "   n=%s  G.n.n measured: HWZ %+.8f JM %+.8f GB %+.8f | formula: HWZ %+.8f JM %+.8f GB 0"
            % (n, *(m[0] - 2 * q), nn(n) @ GH @ nn(n), nn(n) @ GJ @ nn(n)),
            flush=True,
        )

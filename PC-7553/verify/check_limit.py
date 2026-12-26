"""Theorem 3, item 3 (Section 11.3): near-stationary limit at finite amplitude, random metric family g_eps, Lagrangian with quadratic and
cubic curvature terms:  S[C;eps] = F[T(C), V_T k] with the form (2.4)  versus  S[C;0] + eps * (HWZ first variation).
Prints the remainder, which must scale as eps^2.
usage: check_limit.py lmax ntheta nphi        (7 11 18, about 3 min)
"""

import sys, time, itertools
from pipeline import *
import randbh as rb

t0 = time.time()
lmax, n, m = map(int, sys.argv[1:4])
Y, W = sphere_grid(n, m)
Lag = make_lag(a1=0.03, a2=-0.05, a3=0.02, b1=0.04)
XC = lambda y, p: jnp.concatenate([jnp.array([rb.psi(y), 0.0]), y])
C = Cone(
    lambda X, p: rb.metric(X, p[0]),
    XC,
    sphere_basis(lmax),
    Y,
    W,
    lambda P: jnp.array([1.0, 0, 0, 0]),
    lambda P: jnp.array([0.0, 1.0, 0, 0]),
    par=[0.0],
)
# ---- HWZ first variation on C from their Q, theta with the fixed background generator xi/kappa = v d_v - u d_u
gbar = lambda X: rb.metric(X, 0.0)
h = lambda X: jax.jvp(lambda e: rb.metric(X, e), (0.0,), (1.0,))[1]
xi = lambda X: jnp.array([X[0], -X[1], 0.0, 0.0])
X0 = lambda y: XC(y, None)
eps4 = np.zeros((4,) * 4)
for p in itertools.permutations(range(4)):
    eps4[p] = np.linalg.det(np.eye(4)[list(p)])
eps4 = jnp.array(eps4)


def Qdens(e, y):
    G = lambda X: rb.metric(X, e)
    X = X0(y)
    ev = tangents(X0, y)
    E = E_up(Lag, G, X)
    dE = nabla_E(Lag, G, X)
    xil = lambda Z: G(Z) @ xi(Z)
    dxi = jax.jacfwd(xil)(X).T
    T = -jnp.einsum("cdef,ef->cd", E, 0.5 * (dxi - dxi.T)) - 2 * jnp.einsum("cdeff,e->cd", dE, xil(X))
    k, l = jnp.array([1.0, 0, 0, 0]), null_normals(gbar, X0, y, jnp.array([1.0, 0, 0, 0]), jnp.array([0.0, 1.0, 0, 0]))[1]
    sgn = -jnp.sign(jnp.einsum("abcd,a,b,c,d->", eps4, k, l, ev[0], ev[1]))
    return sgn * jnp.sqrt(-jnp.linalg.det(G(X))) * jnp.einsum("cdmn,cd,m,n->", eps4, T, ev[0], ev[1])


def hwz(y):
    Q0, dQ = jax.jvp(lambda e: Qdens(e, y), (0.0,), (1.0,))
    X = X0(y)
    E = E_up(Lag, gbar, X)
    dE = nabla_E(Lag, gbar, X)
    Gam = christoffel(gbar, X)
    H = h(X)
    dH = jax.jacfwd(h)(X) - jnp.einsum("eab,ec->bca", Gam, H) - jnp.einsum("eac,be->bca", Gam, H)
    Th = 2 * (jnp.einsum("mbcd,bcd->m", E, dH) - jnp.einsum("mbcdd,bc->m", dE, H))
    return Q0, dQ, (gbar(X) @ xi(X)) @ Th * jnp.sqrt(jnp.linalg.det(induced(gbar, X0, y)))


Q0, dQ, th = (2 * jnp.pi * jnp.sum(W * q) for q in jax.jit(lambda: jax.lax.map(hwz, Y, batch_size=64))())
dS = float(dQ + th)
print("equilibrium: 2pi int Q[xi/kappa] = %.12f ; HWZ first variation = %.12f   [%.0fs]" % (Q0, dS, time.time() - t0), flush=True)
S = {}
for e in (0.0, 0.4, 0.2, 0.1, 0.05, 0.025):
    s = C.set([e]).solve()
    S[e] = C.F_on_T(Lag)
    r = S[e] - S[0.0] - e * dS
    print(
        "eps=%.3f  S=%.12f  S-S0=%+.3e  remainder=%+.4e  remainder/eps^2=%s   u on T %.4f..%.4f [%.0fs]"
        % (e, S[e], S[e] - S[0.0], r, "%+.5f" % (r / e**2) if e else "-", s["U"].min(), s["U"].max(), time.time() - t0),
        flush=True,
    )

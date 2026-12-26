"""Proposition 2 (Section 11.3): V_C solves the clock equation L_C^dag V = theta_l on the cut C itself (theta_k(C) need not
vanish) and S_on[g;C] = F[g;C,V_C k] with the form (2.4).  Random metric family without symmetry (randbh.py), quadratic + cubic Lagrangian.
 (a) frame covariance: the result must not depend on the scaling of (k,l) on C;
 (b) S_on(eps) against the HWZ first variation (printed by check_limit.py: 1.674164978);
 (c) GR: S_on = (1/4) int (1 - V_C theta_k) = (A[C] + int theta_l U_1)/4 with L_C U_1 = -theta_k, and S - S_on = O(theta_k^2).
usage: check_oncut.py lmax ntheta nphi        (7 11 18, about 4 min;  5 9 14, about 3 min)
"""

import sys, time
from pipeline import *
import randbh as rb

t0 = time.time()
lmax, n, m = map(int, sys.argv[1:4])
Y, W = sphere_grid(n, m)
Lag, GR = make_lag(a1=0.03, a2=-0.05, a3=0.02, b1=0.04), make_lag()
XC = lambda y, p: jnp.concatenate([jnp.array([rb.psi(y), 0.0]), y])
scale = lambda P, a: 1 + a * (0.3 * jnp.sin(P[2]) * jnp.cos(P[3]) - 0.25 * jnp.cos(P[2]))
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
C2 = Cone(
    lambda X, p: rb.metric(X, p[0]),
    XC,
    sphere_basis(lmax),
    Y,
    W,
    lambda P: jnp.array([scale(P, 1.0), 0, 0, 0]),
    lambda P: jnp.array([0.0, 1.0, 0, 0]),
    par=[0.0],
)


def on_cut(K, eps):
    """clock equation and functional on C itself (section U=0)"""
    K.set([eps])
    c0 = jnp.zeros(K.B.shape[1])
    tk, tl, sq, LB = K._asm(c0, K.J0)
    w = K.W * sq
    A = K.B.T @ (w[:, None] * LB)
    d = jnp.linalg.solve(A.T, K.B.T @ (w * tl))
    U1 = K.B @ jnp.linalg.solve(A, -K.B.T @ (w * tk))
    V = K.B @ d
    ev = np.linalg.eigvals(np.linalg.solve(np.array(K.B.T @ (w[:, None] * K.B)), -np.array(A)))
    K.sol = dict(c=c0, d=d, U=0 * V, V=V, w=w)
    return dict(
        S=K.F_on_T(Lag),
        GR=float(jnp.sum(w * (1 - V * tk)) / 4),
        GR2=float(jnp.sum(w * (1 + tl * U1)) / 4),
        thmax=float(jnp.abs(tk).max()),
        V=(float(V.min()), float(V.max())),
        lam=ev.real.min(),
        tl=float(tl.max()),
    )


a, b = on_cut(C, 0.2), on_cut(C2, 0.2)
print(
    "(a) eps=0.2: S_on = %.12f and %.12f with a different frame, difference %.1e   [%.0fs]"
    % (a["S"], b["S"], a["S"] - b["S"], time.time() - t0),
    flush=True,
)
E = (0.0, 0.0125, 0.025, 0.05, 0.1, 0.2, 0.4)
S = {}
for e in E:
    r = on_cut(C, e)
    S[e] = r["S"]
    s = C.set([e]).solve()
    area = float(jnp.sum(s["w"])) / 4
    print(
        "eps=%.4f S_on=%.12f | GR: S_on %.10f = %.10f, S=A[T]/4 %.10f, (S-S_on)/eps^2 %s | max|theta_k(C)| %.3f, V_C %.3f..%.3f, principal eigenvalue of -L_C %.3f, max theta_l %.3f [%.0fs]"
        % (
            e,
            r["S"],
            r["GR"],
            r["GR2"],
            area,
            "%.5f" % ((area - r["GR"]) / e**2) if e else "-",
            r["thmax"],
            *r["V"],
            r["lam"],
            r["tl"],
            time.time() - t0,
        ),
        flush=True,
    )
x = np.array(E[1:])
D = np.array([(S[e] - S[0.0]) / e for e in x])
for k in (2, 3, 4, 5, 6):
    p = np.polyfit(x[:k], D[:k], k - 1)[-1]
    print("(b) slope at eps=0 from %d values of S_on: %.9f" % (k, p))

"""one quadratic form for all steps: P from the Lyapunov equation (A-gamma)^* P + P (A-gamma) = -1 of the generator A of the semi-discrete equations, P = R^*R.
Then Re<y,Ay>_P <= gamma |y|_P^2, and by von Neumann's theorem |R S_h R^-1| <= sup_{Re z = gamma h} |R(z)| for every h > 0.  Double precision, no error bounds.
step_generator.py m J gauge gamma h1,h2,..."""
import sys, time
import numpy as np
import scipy.linalg as sl
from stepmap import mode, step_map, poles
m, J, g, gam, hs = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], float(sys.argv[4]), [float(x) for x in sys.argv[5].split(",")]
t0 = time.time()
md = mode(m, J, g)
M0, M1, M2 = md.matrices()
n = md.n
B, i = np.zeros((md.nq, md.nx, md.nq, md.nx), complex), np.arange(md.nx)
for p in range(md.nq):
    for q in range(md.nq):
        B[p, i, q, i] = M0[p, q]
lu = sl.lu_factor(B.reshape(n, n))
A = np.block([[np.zeros((n, n)), np.eye(n)], [-sl.lu_solve(lu, M2), -sl.lu_solve(lu, M1)]]).astype(complex)
A, (s, _) = sl.matrix_balance(A, permute=False, separate=True)
a = (A - gam * np.eye(2 * n)).conj().T
T, Z = sl.schur(a, output="complex")
w = T.diagonal().conj() + gam
w = w[np.argsort(-w.real)]
print(f"m={m} J={J} {g}: N={2 * n}, norm of A {np.linalg.norm(A, 2):.1e}, {int((w.real > gam).sum())} eigenvalues of A with real part above gamma={gam}; largest: " + " ".join(f"({x.real:+.3e},{x.imag:+.3e})" for x in w[:6]) + f" ({time.time() - t0:.0f} s)", flush=True)
if w[0].real >= gam:
    sys.exit("no form with this gamma")
trsyl, = sl.get_lapack_funcs(("trsyl",), (T,))
y, sc, info = trsyl(T, T, -np.eye(2 * n, dtype=complex), tranb="C")
P = Z @ (y * sc) @ Z.conj().T
P = (P + P.conj().T) / 2
res = np.linalg.norm(a @ P + P @ a.conj().T + np.eye(2 * n))
R = sl.cholesky(P)
print(f"m={m} J={J} {g} gamma={gam}: N={2 * n}, largest real part of the spectrum of A {T.diagonal().real.max() + gam:+.3e}, residual of the Lyapunov equation {res:.1e} ({time.time() - t0:.0f} s)", flush=True)
al, rho = poles(5)
x = np.concatenate([[0], np.logspace(-4, 4, 4001)])
rng = np.random.default_rng(0)
for h in hs:
    Q = step_map(md, h) * s / s[:, None]
    V = np.linalg.qr(rng.standard_normal((2 * n, 30)) + 1j * rng.standard_normal((2 * n, 30)))[0]
    for _ in range(20):
        W = R @ (Q @ sl.solve_triangular(R, V))
        V = np.linalg.qr(sl.solve_triangular(R, Q.conj().T @ (R.conj().T @ W), trans="C"))[0]
    v = np.linalg.svd(R @ (Q @ sl.solve_triangular(R, V)), compute_uv=False)[0]
    z = gam * h + 1j * np.concatenate([-x, x])
    b = np.abs((rho / (1 - z[:, None] * al)).sum(1)).max()
    print(f"   h={h}: |R S_h R^-1| >= {v:.8f}; bound from von Neumann's theorem {b:.8f}; exp(gamma h) = {np.exp(gam * h):.8f} ({time.time() - t0:.0f} s)", flush=True)

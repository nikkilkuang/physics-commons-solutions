"""local analysis of a polished design: active constraints, reduced Hessian of the Lagrangian (soft modes).   used by hop2.py;   softmodes.py FILE.json prints the spectrum"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, polish2, jax.numpy as jnp, scipy.linalg as sl


def analyse(P, x, act=1e-7):
    """returns the list (w, V): eigenvalues (log J per squared metric unit) and x-directions of the reduced Hessian on the tangent space of the active constraints"""
    P.setup(x); x = jnp.asarray(x); J, lag, ex = P.f_eval(x); Jr, g, H0, sel, c, C = P.lin(x, lag, float(J)); H0, g, D = polish2.pad(H0, g, P.met(x), lag); lam = None
    _, lam, _, _ = P.qp(H0, g, C, c - jnp.maximum(c, 0.0), D, 1.0); lam = jnp.where(jnp.isfinite(lam), lam, 0.0)
    for _ in range(4):
        Hc = P.hc(x, lag, sel, lam); Hm, _ = polish2.absolute(H0 + Hc, D); d, l2, k, err = P.qp(Hm, g, C, c - jnp.maximum(c, 0.0), D, 1e-2)
        if not bool(jnp.all(jnp.isfinite(l2))): break
        lam = l2
    Hc = P.hc(x, lag, sel, lam); H = np.asarray(H0 + Hc); D = np.asarray(D); C = np.asarray(C); c = np.asarray(c); lam = np.asarray(lam); A = C[lam > 1e-6]
    U, s, Vt = np.linalg.svd(A @ np.linalg.inv(np.linalg.cholesky(D)).T, full_matrices=True); r = int((s > 1e-6 * s[0]).sum()); L = np.linalg.cholesky(D); Z = sl.solve_triangular(L.T, Vt[r:].T, lower=False)
    w, Q = np.linalg.eigh(Z.T @ H @ Z); return dict(w=w, V=(Z @ Q)[:399], active=int((lam > 1e-6).sum()), rank=r, lam=lam, step=float(np.abs(np.asarray(d)[:396]).max()), J=float(J), gid=np.bincount(polish2.GID[lam > 1e-6], minlength=10))


if __name__ == '__main__':
    import coilbase as cb
    f = json.load(open(sys.argv[1])); x = np.r_[np.array(f['coils']).ravel(), np.array(f['currents'])[1:]]; P = polish2.Polisher(); a = analyse(P, x)
    print('J %.6e active constraints %d (L M K cc cs v d4 cur W A: %s) rank %d of 407' % (a['J'], a['active'], a['gid'], a['rank'])); w = a['w']; print('reduced Hessian: %d modes, negative %d, lowest %s' % (len(w), (w < -1e-6).sum(), np.array2string(w[:12], precision=4)))
    for t in (1e-3, 1e-2, 1e-1, 1, 10, 100, 1e3, 1e4, 1e5): print('  eigenvalues below %g: %d' % (t, (w < t).sum()))
    amp = np.sqrt(np.sum((a['V'][:396].reshape(4, 3, 33, -1)[:, :, 1:] ** 2), (1, 2)) / 2 + np.sum(a['V'][:396].reshape(4, 3, 33, -1)[:, :, 0] ** 2, 1)); print('rms displacement (mm) of the 12 softest modes for a rise of log J by 1e-3 (0.1 %):'); print(np.array2string(1e3 * amp[:, :12] * np.sqrt(2e-3 / np.maximum(w[:12], 1e-9)), precision=2, suppress_small=True, max_line_width=160))

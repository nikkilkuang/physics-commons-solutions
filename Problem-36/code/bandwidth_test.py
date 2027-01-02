"""price of the Fourier cap: the best designs are continued with more than 16 modes per coil (not admissible; the other limits stay):  bandwidth_test.py OUT.npz ORDER... """
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, jax, jax.numpy as jnp, lm_engine3 as le, deepstat, time
RHO = jnp.array([50., 20., 80., 2e5, 5e3, 1e-3, 1e3, 1e2]); R, X = deepstat.load('runs/deep_d'); o = np.argsort([r['phi'] for r in R])[:6]; X = np.array([X[i] for i in o]); out = {}
for K in map(int, sys.argv[2:]):
    t = time.time(); E = le.Engine(order=K, ngk=512, nq=192, nphi=24, nth=48, ng=256, M0=5.345, K0=5.24); lam = E.zero_lam(); Y = np.zeros((len(X), 12 * (2 * K + 1) + 3)); c = np.zeros((len(X), 4, 3, 2 * K + 1)); c[..., :33] = X[:, :396].reshape(-1, 4, 3, 33)
    Y[:, :-3] = c.reshape(len(X), -1); Y[:, -3:] = X[:, 396:]; x = jnp.asarray(Y); mu = jnp.full(len(X), 0.1)
    def one(x, mu, rh): s = E.run(E.init_state(x, RHO * rh, lam, mu0=mu), RHO * rh, lam, 100); q = s['cons']; return s['x'], jnp.log(s['J']), jnp.array([jnp.max(jnp.maximum(q[k], 0)) for k in ('L', 'M', 'K', 'cc')]), jnp.minimum(s['mu'], 10.0), s['info']['d4'], s['info']['vmax'] if 'vmax' in s['info'] else 0.0
    go = jax.jit(jax.vmap(one, (0, 0, None)))
    for k in range(12):
        x, J, v, mu, d4, vm = go(x, mu, 1.0 if k < 9 else 3.0)
        if k % 3 == 2: i = int(jnp.argmin(J)); print('order %d it %4d  log J %s  violations L M K cc %s  D4/5000 %s  %.0f s' % (K, 100 * (k + 1), np.round(np.sort(np.asarray(J)), 3), np.round(np.asarray(v)[i], 5), np.round(np.asarray(d4)[i], 2), time.time() - t), flush=True)
    out['x%d' % K], out['J%d' % K] = np.asarray(x), np.asarray(J); np.savez(sys.argv[1], **out)

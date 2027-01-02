"""other parametrisations of the best arrangement: children with strongly warped parameters of the large coils, converged with the coarse engine (calibration of varsearch.py):  warpcal.py OUT.npz N SEED"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, jax, jax.numpy as jnp, lm_engine3 as le, time, gen, varpar
out, n, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); RHO = jnp.array([50., 20., 80., 2e5, 5e3, 1e-3, 1e3, 1e2]); V = varpar.parents(); rng = np.random.default_rng(seed); C = [varpar.child(rng, V) for _ in range(n)]; X = np.array([c[0] for c in C])
E = le.Engine(M0=5.345, K0=5.24, nq=128, nphi=20, nth=40, ng=192, ngk=384); lam = E.zero_lam(); B = 256
go = jax.jit(jax.vmap(lambda x, mu, f: (lambda s: (s['x'], jnp.log(s['J']), jnp.minimum(s['mu'], 10.0)))(E.run(E.init_state(x, RHO * f, lam, mu0=mu), RHO * f, lam, 20)), (0, 0, None))); T = []; XX = []; t = time.time()
for b in range(0, n, B):
    x = jnp.asarray(X[b:b + B]); mu = jnp.full(len(x), 0.3); H = []
    for k in range(20): x, J, mu = go(x, mu, 1.0 if k < 15 else 3.0); H.append(np.asarray(J))
    T.append(np.array(H)); XX.append(np.asarray(x)); print(b, '%.0f s' % (time.time() - t), np.round(np.sort(H[14])[:4], 4), np.round(np.sort(H[-1])[:4], 4), flush=True)
T = np.concatenate(T, 1); np.savez(out, T=T, x=np.concatenate(XX), x0=X, amp=np.array([c[1] for c in C]), par=np.array([c[2] for c in C]))
for k in (0, 1, 2, 3, 5, 7, 9, 14, 19): print(20 * (k + 1), np.round(np.nanpercentile(T[k], [0, 2, 10, 25, 50, 75]), 3))
g = np.argsort(T[-1])[:24]
for i in g: print('amp %.2f parent %d '%(C[i][1], C[i][2]), np.round(T[[0, 1, 2, 3, 5, 9, 14, 19], i], 3))

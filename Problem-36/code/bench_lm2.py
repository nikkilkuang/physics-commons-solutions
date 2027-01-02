import os, sys, time
os.environ.setdefault('CUDA_VISIBLE_DEVICES', '0')
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, jax, jax.numpy as jnp
import coilbase as cb, lm_engine2 as le, starts
B = int(sys.argv[1]); order = int(sys.argv[2]); nq = int(sys.argv[3]); nphi = int(sys.argv[4]); nth = int(sys.argv[5]); nit = int(sys.argv[6])
E = le.Engine(order=order, nq=nq, nphi=nphi, nth=nth)
rng = np.random.default_rng(1)
X = jnp.asarray(np.stack([E.pack(*starts.random_design(rng)) for _ in range(B)]))
rho = jnp.asarray([50., 20., 80., 1e5, 5e3, 1e-3, 1e3, 1e2])
lam = E.zero_lam()
lamB = jax.tree.map(lambda a: jnp.zeros((B,) + a.shape), lam)
init = jax.jit(jax.vmap(E.init_state, in_axes=(0, None, 0)))
run = jax.jit(jax.vmap(lambda s, r, l: E.run(s, r, l, 10), in_axes=(0, None, 0)))
s = init(X, rho, lamB)
s = run(s, rho, lamB); jax.block_until_ready(s['F'])
for rep in range(nit):
    t = time.time()
    s = run(s, rho, lamB); jax.block_until_ready(s['F'])
    dt = time.time() - t
    J = np.asarray(s['J']); F = np.asarray(s['F'])
    o = np.argsort(F)
    print(rep, 'it/s/design-iters: %.0f' % (B * 10 / dt), 'ms/design-iter %.3f' % (dt / B / 10 * 1e3),
          'F best', np.round(F[o[:5]], 3), 'J', J[o[:3]], 'median F %.2f' % np.median(F), 'mu med %.1e' % np.median(np.asarray(s['mu'])), flush=True)
i = o[0]
print({k: np.asarray(v[i]) for k, v in s['info'].items()})
np.savez('/workspace/runs/bench2_last.npz', x=np.asarray(s['x']), F=F, J=J)

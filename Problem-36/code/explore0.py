"""quick landscape sampling: B random starts per setting, nit LM iterations"""
import os, sys, time, json
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, jax, jax.numpy as jnp
import coilbase as cb, lm_engine as le, starts
B = 512; nit = 25
E = le.Engine(order=16, nq=96, nphi=20, nth=48)
rho = jnp.asarray([50., 10., 40., 5e4, 5e3, 1e-3])
lam = E.zero_lam()
lamB = jax.tree.map(lambda a: jnp.zeros((B,) + a.shape), lam)
init = jax.jit(jax.vmap(E.init_state, in_axes=(0, None, 0)))
run = jax.jit(jax.vmap(lambda s, r, l: E.run(s, r, l, 10), in_axes=(0, None, 0)))
settings = json.loads(sys.argv[1]); seed0 = int(sys.argv[2]); tag = sys.argv[3]
for iset, kw in enumerate(settings):
    rng = np.random.default_rng([seed0, iset])
    X = jnp.asarray(np.stack([E.pack(*starts.random_design(rng, **kw)) for _ in range(B)]))
    s = init(X, rho, lamB)
    t = time.time()
    hist = []
    for it in range(nit):
        s = run(s, rho, lamB)
        hist.append(np.asarray(s['F']))
    dt = time.time() - t
    F = np.asarray(s['F']); J = np.asarray(s['J']); o = np.argsort(F)
    q = np.quantile(F, [0.001, .01, .05, .1, .25, .5])
    h = np.array(hist)
    print(kw, '%.0fs' % dt, 'best F', np.round(F[o[:6]], 3), 'expF %.3e' % np.exp(F[o[0]]), 'quantiles', np.round(q, 2))
    # rank correlation of intermediate values
    from scipy.stats import spearmanr
    print('   best-over-iterations', np.round(h.min(1)[[2, 4, 6, 9, 14, 19, nit - 1]], 3), 'spearman', [round(float(spearmanr(h[k], F)[0]), 2) for k in (2, 4, 6, 9, 14)], flush=True)
    np.savez('/workspace/runs/explore0_%s_%d.npz' % (tag, iset), x=np.asarray(s['x']), F=F, J=J, hist=h)

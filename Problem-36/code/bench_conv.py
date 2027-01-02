"""convergence statistics of the LM variants from identical starts (random families / mutations of archive members)"""
import os, sys, time, json
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, jax, jax.numpy as jnp
import coilbase as cb, lm_engine2 as le, starts, evo2
mode, B, nit = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
variants = json.loads(sys.argv[4])
rng = np.random.default_rng(7); X = []
arch = json.load(open('/tmp/snap/archive.json'))
for i in range(B):
    p = starts.draw_params(rng); p['big'] = float(rng.choice([0.0, 0.5, 1.0]))
    if mode == 'random': c, cur = evo2.random_start(rng, str(rng.choice(['MMSS', 'MMMS', 'MMSS'])), p)
    else: (c, cur), _ = evo2.mutate(rng, str(rng.choice(['rigid', 'noise', 'cross', 'reflect'])), arch, p)
    X.append(np.concatenate([c.reshape(-1), cur[1:]]))
X = jnp.asarray(np.array(X))
RHO = jnp.asarray([50., 20., 80., 1e5, 5e3, 1e-3, 1e3, 1e2])
for kw in variants:
    E = le.Engine(**kw); lam = E.zero_lam()
    init = jax.jit(lambda X: jax.lax.map(lambda x: E.init_state(x, RHO, lam), X, batch_size=16)); run = jax.jit(lambda S: jax.lax.map(lambda s: E.run(s, RHO, lam, 10), S, batch_size=16))
    s = init(X); s0 = run(s); jax.block_until_ready(s0['F']); t = time.time(); h = []; tt = []
    for k in range(nit):
        s = run(s); F = np.asarray(s['F']); h.append(np.where(np.isfinite(F), F, 99)); tt.append(time.time() - t)
    h = np.array(h)
    print(kw, 'ms/it %.3f' % (tt[-1] / nit / 10 / B * 1e3))
    for k in (2, 5, 9, 14, 19, 29, 39):
        if k < nit: print('   it %3d t %.0fs  quantiles 0.5%%..50%%: %s' % ((k + 1) * 10, tt[k], np.round(np.quantile(h[k], [.005, .02, .05, .1, .25, .5]), 3)), flush=True)
    np.save('/tmp/conv_%s_%s.npy' % (mode, kw.get('newton', True)), h)

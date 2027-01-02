"""which contacts between coils cost most?  Re-optimises the best design with the spacing limit switched off for some coil pairs only.  usage: pair_price.py RECORD.json(x)"""
import os, sys, json
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false'); sys.path.insert(0, '/workspace/code')
import numpy as np, jax, jax.numpy as jnp, evo5, gen, near_pairs as npx
from evo5 import Pool, le, STAGES, AL0, ALE, CH, RHO
x = np.array(json.load(open(sys.argv[1]))['x']); E = le.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, M0=5.345, K0=5.24); L = gen.lengths(x[None])[0]; o = np.argsort(-L)       # o: big, big, small, small
pairs = [(i, j, g) for g in range(4) for i in range(4) for j in range(i + (g == 0), 4)]; big = set(o[:2].tolist())
kind = lambda p: 'big-big' if p[0] in big and p[1] in big else 'small-small' if not (p[0] in big or p[1] in big) else 'big-small'
cases = {'none': lambda p: False, 'all': lambda p: True, 'small-small': lambda p: kind(p) == 'small-small', 'big-big': lambda p: kind(p) == 'big-big', 'big-small': lambda p: kind(p) == 'big-small', 'all but small-small': lambda p: kind(p) != 'small-small'}
step = evo5.make_step(E); P = Pool(E, len(cases) * 4); n = len(P.X); rng = np.random.default_rng(0); P.clear()
P.load(range(n), [(np.r_[(x[:396] + 0.0005 * (i % 4) * rng.normal(size=396) / np.tile(np.r_[1, np.repeat(np.arange(1, 17), 2)], 12)), x[396:]], dict(tr=[]), 0) for i in range(n)])
off = np.zeros((n, len(pairs), 1))
for a, (k, f) in enumerate(cases.items()):
    for q, p in enumerate(pairs):
        if f(p): off[4 * a:4 * a + 4, q] = 0.0953
off = jnp.asarray(off)
# same loop as Pool.dispatch, but with a pair-wise offset of the spacing limit
def run(s, lam, rho, reval, upd):
    w = lambda m, a, b: jnp.where(m.reshape((-1,) + (1,) * (a.ndim - 1)), b, a); s = dict(s); up = {k: jnp.maximum(lam[k] + s['cons'][k], 0.0) if k in s['cons'] else lam[k] for k in lam}; up['cc'] = jnp.maximum(lam['cc'] + off + s['cons']['cc'] - off, 0.0) - off
    lam = {k: w(upd, lam[k], up[k]) for k in lam}; re = reval | upd; s['F'] = jnp.where(re, jnp.inf, s['F']); s['g'] = w(re, s['g'], jnp.zeros_like(s['g'])); s['H'] = w(re, s['H'], jnp.zeros_like(s['H'])); s['mu'] = jnp.where(re, jnp.minimum(s['mu'], 10.0) * 5, jnp.minimum(s['mu'], 1e6)); s['nu'] = jnp.where(re, 2.0, s['nu'])
    return jax.vmap(lambda s, r, l: E.run(s, r, l, CH))(s, rho, lam), lam
run = jax.jit(run); lam = {k: jnp.zeros((n,) + v.shape) for k, v in E.zero_lam().items()}; lam['cc'] = lam['cc'] - off; s = jax.vmap(lambda x, r, l: E.init_state(x, r, l))(jnp.asarray(P.X), jnp.asarray(np.repeat(RHO[None] * 0.5, n, 0)), lam); s['mu'] = jnp.full(n, 0.5)
for it in range(0, 600, CH):
    f = [m for a, m in STAGES if it >= a][-1]; s, lam = run(s, lam, jnp.asarray(np.repeat(RHO[None] * f, n, 0)), jnp.full(n, it in (40, 110)), jnp.full(n, it >= AL0 and (it - AL0) % ALE == 0))
J = np.log(np.asarray(s['J'])).reshape(-1, 4); q = {k: np.asarray(v) for k, v in s['cons'].items()}
for a, k in enumerate(cases): b = J[a].argmin(); i = 4 * a + b; print('spacing limit off for %-20s log J %.3f   (max excess: length %.4f, msc %.4f, curvature %.3f)  lengths %s currents %s' % (k, J[a, b], q['L'][i], q['M'][i].max(), q['K'][i].max(), np.round(gen.lengths(np.asarray(s['x'])[i][None])[0], 2), np.round(np.asarray(s['x'])[i][396:], 2)))
r = np.asarray(lam['cc'])[:4] * RHO[3] * 3.0                                      # multipliers of the true problem (case 'none'): dF/d(limit) per contact
b = J[0].argmin(); m = r[b].sum(-1); print('multipliers of the spacing limit by pair (1/m):', {('%s %d-%d g%d' % (kind(p), *p)): round(float(v), 2) for p, v in zip(pairs, m) if v > 0.05}, 'sum %.1f' % m.sum())

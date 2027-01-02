"""Staged search in the semi-ghost landscape, version 14: evo13 with the coil-coil limit switched on between small coils (no turn around plasma or machine axis; images included) and off for every pair with a large coil (semi.py).
The value of a design is then a much better estimate of what it can reach at the full limits: the contact of the small coils costs a factor of 2 in every family, the crossings of the large coils cost little.
The coil types are taken from the start design and again at iteration 100.      usage: CUDA_VISIBLE_DEVICES=g python evo14.py OUT SEED HOURS CONFIG.json"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, evo5, evo13, evo6, evo12, fineclass
jax, jnp, CH = evo5.jax, evo5.jnp, evo5.CH
PI, PJ, PG = (np.array([p[k] for p in [(i, j, g) for g in range(4) for i in range(4) for j in range(i + (g == 0), 4)]]) for k in range(3)); NP = len(PI)

FREE = os.environ.get('FREE', '')


def mask(x):
    """1: limit on for this pair of coils"""
    w = np.abs(fineclass.windings_fast(np.asarray(x)[None])[0])
    if FREE == 'plasma': big = w[:, 0] > 0; return np.where(big[PI] & big[PJ], 0.0, 1.0)          # FREE=plasma: only two coils around the plasma may pass through each other
    big = w.sum(1) > 0; return np.where(big[PI] | big[PJ], 0.0, 1.0)


_load, _clear = evo5.Pool.load, evo5.Pool.clear


def clear(self): _clear(self); self.con = np.ones((self.B, NP))
def load(self, slots, items):
    con = self.con; self.con = np.zeros(self.B); _load(self, slots, items); self.con = con
    for i, (x, meta, its) in zip(slots, items): self.con[i] = mask(x) if meta.get('gh') else 1.0


def make_step(E):
    """evo5.make_step with a switch for every pair: con [B, pairs].  Pairs without limit get a large negative shift of their constraint, so that the penalty vanishes there"""
    def step(s, lam, mask, X, reval, upd, rho, rl, clr, lw, con):
        def w(m, a, b): return jnp.where(m.reshape((-1,) + (1,) * (a.ndim - 1)), b, a)
        ini = {k: jnp.zeros_like(lam[k]) - (rl[:, i].reshape((-1,) + (1,) * (lam[k].ndim - 1)) if i >= 0 else 0.0) for k, i in (('L', 0), ('M', 1), ('K', 2), ('cc', 3), ('cs', -1))}
        ini['I'] = rl[:, 4]; ini['lw'] = lw; ini['N'] = jnp.zeros_like(lam['N']) - rl[:, 4:5]; up = {k: jnp.maximum(lam[k] + s['cons'][k], 0.0) if k in s['cons'] else lam[k] for k in lam}
        lam = {k: w(clr, w(mask, w(upd, lam[k], up[k]), ini[k]), jnp.zeros_like(lam[k])) for k in lam}; lam['cc'] = jnp.where(con[:, :, None] > 0, lam['cc'], -5.0)
        s = dict(s); s['x'] = w(mask, s['x'], X); s['J'] = jnp.where(mask, jnp.inf, s['J']); re = mask | reval | upd
        s['F'] = jnp.where(re, jnp.inf, s['F']); s['g'] = w(re, s['g'], jnp.zeros_like(s['g'])); s['H'] = w(re, s['H'], jnp.zeros_like(s['H']))
        s['mu'] = jnp.where(mask, 0.5, jnp.where(re, jnp.minimum(s['mu'], 10.0) * 5, jnp.minimum(s['mu'], 1e6))); s['nu'] = jnp.where(re, 2.0, s['nu'])
        s = jax.vmap(lambda s, r, l: E.run(s, r, l, CH))(s, rho, lam)
        q, i = s['cons'], s['info']; m = lambda z: jnp.maximum(z, 0.0)
        v = (m(q['L']) + 0.7 * jnp.max(m(q['M']), -1) + 0.4 * jnp.max(m(q['K']), (-1, -2)) + 30 * jnp.max(m(q['cc']) * con[:, :, None], (-1, -2))
             + 15 * jnp.max(m(q['cs']), (-1, -2)) + 5 * jnp.max(m(0.13 - i['vmin']), -1) + 5 * jnp.max(m(i['d4'] - 1), -1) + 3 * jnp.max(m(q['N']), -1))
        return s, lam, jnp.log(s['J']) + 2 * v
    return jax.jit(step)


evo5.Pool.clear, evo5.Pool.load, evo5.make_step = clear, load, make_step
if __name__ == '__main__':
    for n, m in list(sys.modules.items()):                                    # names that other versions took over with "from evo5 import *"
        if n.startswith('evo') and n != 'evo5' and getattr(m, 'make_step', None) is not None: m.make_step = make_step
    evo6.Bandit = evo12.Classes; evo6.main()

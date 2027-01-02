"""deep.py with the coil-coil limit switched on only between coils that link neither the plasma nor the machine axis ("small" coils, images included) and off for every pair with a large coil: the "semi-ghost" landscape.
Without any limit the small coils lie on top of each other, and opening this contact costs a factor of 2 in every family; the crossings of the large coils cost little but block the way.  The minima of the semi-ghost landscape therefore
tell better than the ghost minima what a family can reach at the full limits, and they are a lower bound in the same sense: switching the remaining limits on can only raise J.
Semi(...).init(X, off, cc, dcc): off [n, pairs] from masks(X) (-1: no limit for this pair).  The validated file deep.py is not changed (pairlim.py loads its source with an additional distance per pair; here this array is part of the state)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pairlim as pl
D = pl.D; jnp, jax = D.jnp, D.jax; PAIRS = pl.PAIRS


class Semi(D.Deep):
    """state S has two more entries: off [pairs] (additional distance, -1: no limit) and doff (off rises by this amount per accepted iteration up to 0: slow closing of the pairs that were free)"""
    off = 0.0
    def __init__(self, **k): super().__init__(**k); self._ini2 = jax.jit(jax.vmap(self._init2))
    def _init2(self, x, cc, dcc, off, doff): self.off = off; S = self._init(x, cc, dcc); self.off = 0.0; return dict(S, off=off, doff=doff)
    def init(self, X, off, cc=None, dcc=0.0, doff=0.0): X = jnp.asarray(X); f = lambda v: jnp.broadcast_to(jnp.asarray(v, float), (len(X),)); return self._ini2(X, f(self.lim['cc'] if cc is None else cc), f(dcc), jnp.asarray(off, float), f(doff))
    def step(self, S):
        o = jnp.where(S['rej'] == 0, jnp.minimum(S['off'] + S['doff'], 0.0), S['off']); self.off = o; r = super().step({k: v for k, v in S.items() if k not in ('off', 'doff')}); self.off = 0.0; r[0].update(off=o, doff=S['doff']); return r


def types(X):
    """(turns around the plasma, turns around the machine axis) of every coil"""
    import fineclass; return np.abs(np.asarray(fineclass.windings_fast(np.asarray(X))))


def masks(X, keep=None):
    """off for every pair with a large coil; keep: [(i, j, image), ...] pairs whose limit stays on in all designs"""
    if os.environ.get('FREE') == 'plasma': b = types(X).reshape(len(X), 4, -1)[:, :, 0] > 0; return np.array([[-1.0 if b[n, i] and b[n, j] else 0.0 for i, j, g in PAIRS] for n in range(len(X))])          # only two coils around the plasma may pass through each other (used from 16:00 UTC on 1 Jan)
    big = types(X).reshape(len(X), 4, -1).sum(2) > 0; o = np.array([[-1.0 if big[n, i] or big[n, j] else 0.0 for i, j, g in PAIRS] for n in range(len(X))]); return o

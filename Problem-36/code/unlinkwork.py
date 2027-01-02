"""worker of unlink_enum.py (NumPy only; must not import JAX)"""
import os
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_k] = '1'
import numpy as np, gen, roll


def draw(a):
    x, nd, seed = a; rng = np.random.default_rng(seed); c0 = x[:396].reshape(4, 3, 33); ks = [k for k in gen.contacts(c0, 0.45) if k['ang'] > 15]; ks.sort(key=lambda k: k['d']); ks = ks[:26]; S = roll.stretches(c0, 0.13, 0.6); out = []
    if not ks: return np.array([x])
    w = np.exp(-np.array([k['d'] for k in ks]) / 0.15); w /= w.sum(); seen = set()
    for r in range(nd):
        n = int(rng.integers(1, min(6, len(ks)) + 1)); s = tuple(sorted(rng.choice(len(ks), n, replace=False, p=w))); c = c0
        if s in seen: continue
        seen.add(s)
        if S and rng.random() < 0.3: q = S[rng.integers(len(S))]; c = roll.roll(c, q[1], q[2], q[3], np.pi * rng.choice([60, -60, 120, -120, 180]) / 180, 0.1, relative=True)
        for i in s: c = gen.flip(c, ks[i], 0.18 if ks[i]['d'] < 0.11 else 0.3, share=0.5)
        out.append(np.r_[c.ravel(), x[396:]])
    return np.array([x] + out)

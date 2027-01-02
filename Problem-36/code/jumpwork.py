"""worker side of evo7: builds one jump child (separate processes, NumPy only)"""
import os
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_k] = '1'
import numpy as np
import jump, screen
_pool, _bc = {}, {}


def pool(f):
    if f not in _pool:
        if len(_pool) > 1: del _pool[next(iter(_pool))]
        z = np.load(f); _pool[f] = (screen.Candidates(z['C'], z['b']), (z['L0'], z['L1']))
    return _pool[f]


def work(job):
    seed, jc, x, key, p, kind, fscr, flib, mlink, pbeam = job; rng = np.random.default_rng([seed, jc, 11]); Q, lib = pool(flib); bA = None
    if fscr is not None:
        if key not in _bc:
            if len(_bc) > 3000: _bc.clear()
            _bc[key] = screen.bn_cpu(x[:396].reshape(4, 3, 33))
        bA = _bc[key]
    ci, cur, k = jump.jump(rng, x, p, lib, kind, Q if fscr is not None else None, bA, mlink, pbeam)
    return ci, cur, k, ('b_' if k.endswith('b') else 's_' if fscr is not None else 'r_') + k.rstrip('b')


def ping(k): return k


def founders(job):
    """n random starts of all coil types (gen.generic_family); deterministic in (seed, k)"""
    import gen, starts
    seed, k, n = job; rng = np.random.default_rng([seed, k, 23]); out = []
    for _ in range(n):
        fam = gen.generic_family(rng); p = starts.draw_params(rng); p['big'] = float(rng.choice([0.0, 0.5, 1.0])); c, cur = gen.random_start(rng, fam, p); out.append((np.concatenate([c.reshape(-1), cur[1:]]), fam))
    return out

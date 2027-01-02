"""workers of evo11.py: build children and founders (NumPy only, no GPU)"""
import os
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '1')
import numpy as np, gen, roll, starts


def arrange(rng, x, kind):
    """random change of the relative position of the coils of a design"""
    c = np.array(x[:396]).reshape(4, 3, 33).copy()
    if kind == 'rigid':
        for i in rng.permutation(4)[:rng.integers(1, 3)]: c[i] = gen.rigid(rng, c[i], float(rng.choice([0.03, 0.08, 0.15, 0.25])), float(rng.choice([0.05, 0.15, 0.3])))
    if kind == 'noise': a = float(rng.choice([0.01, 0.02, 0.04, 0.07])); c = np.array([gen.noise(rng, ci, a, 9, 1.0) for ci in c])
    if 'roll' in kind:
        for _ in range(int(rng.choice([1, 2, 3], p=[0.5, 0.35, 0.15]))): e = roll.random_roll(rng, c); c = c if e is None else e
    if 'flip' in kind:
        for _ in range(int(rng.choice([1, 2, 3, 4, 6, 8], p=[0.25, 0.25, 0.2, 0.15, 0.1, 0.05]))):
            ks = gen.contacts(c, float(rng.choice([0.1, 0.13, 0.16]))); ks = [k for k in ks if k['ang'] > 15] or ks
            if ks: c = gen.flip(c, ks[rng.integers(len(ks))], float(rng.choice([0.1, 0.18, 0.3, 0.5])), share=float(rng.choice([0.0, 0.5, 1.0])))
    return np.r_[c.ravel(), x[396:]]


def child(a):
    rng, op, x, xd, p = a
    if op.startswith('arr:'): return arrange(rng, x, op[4:])
    ci, cur = gen.mutate(rng, op, x, xd, p); return np.concatenate([ci.reshape(-1), cur[1:]])


def founders(a):
    """n random starts: generic mixtures (share pgen) or the given families"""
    seed, k, n, pgen, fn, fw = a; r = np.random.default_rng([seed, k, 13]); L = []
    for _ in range(n):
        q = starts.draw_params(r); q['big'] = float(r.choice([0.0, 0.5, 1.0])); fam = gen.generic_family(r) if r.random() < pgen else str(fn[r.choice(len(fn), p=fw)])
        try: ci, cur = gen.random_start(r, fam, q)
        except Exception: continue
        x = np.concatenate([ci.reshape(-1), cur[1:]])
        if np.isfinite(x).all(): L.append((x, fam))
    return L

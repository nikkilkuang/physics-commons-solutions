"""linking numbers of all 36 coil pairs (coil i with image g of coil j) for batches of designs, on the GPU (FP32 is enough: the results are integers)"""
import os
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '1')      # 16 cores only: never let BLAS take all visible cores
import numpy as np, jax, jax.numpy as jnp
import coilbase as cb
M = 64
B0 = jnp.asarray(cb.basis(M)[0], jnp.float32)
PAIRS = np.array([(i, j, g) for g in range(4) for i in range(4) for j in range(i + (g == 0), 4)])
T = jnp.asarray(cb.T_GROUP, jnp.float32)


def _link(a, b):
    """a[M,3], b[M,3] closed polygons -> linking number (float)"""
    A = a[:, None]; A1 = jnp.roll(a, -1, 0)[:, None]; C = b[None]; C1 = jnp.roll(b, -1, 0)[None]
    p, q, r, s = C - A, C1 - A, C1 - A1, C - A1; n = lambda z: jnp.sqrt(jnp.sum(z * z, -1)); d = lambda u, v: jnp.sum(u * v, -1)
    P, Q, R, S = n(p), n(q), n(r), n(s); pr = d(p, r); c1 = jnp.cross(p, r)
    t1 = jnp.arctan2(-d(q, c1), P * Q * R + d(p, q) * R + pr * Q + d(q, r) * P); t2 = jnp.arctan2(d(s, c1), P * R * S + pr * S + d(p, s) * R + d(r, s) * P)
    return jnp.sum(t1 + t2) / (2 * np.pi)


@jax.jit
def _all(X):
    def one(x):
        g = jnp.einsum('iak,qk->iqa', x[:396].reshape(4, 3, 33), B0)
        return jax.vmap(lambda i, j, G: _link(g[i], g[j] * T[G]))(PAIRS[:, 0], PAIRS[:, 1], PAIRS[:, 2])
    return jax.lax.map(one, X, batch_size=16)


def links(X):
    """[n,399] -> [n,36] integer linking numbers"""
    X = np.atleast_2d(X); n = len(X); out = []
    for a in range(0, n, 64):
        c = X[a:a + 64]; pad = np.concatenate([c, np.repeat(c[-1:], 64 - len(c), 0)]) if len(c) < 64 else c
        out.append(np.asarray(_all(jnp.asarray(pad, jnp.float32)))[:len(c)])
    return np.round(np.concatenate(out)).astype(int)


def complexity(X):
    """sum of |linking numbers| over all pairs: a cheap invariant of the topology of the 16-coil link"""
    return np.abs(links(X)).sum(1)


if __name__ == '__main__':
    import json, time, sys, topo
    z = np.load(sys.argv[1]); X = z['x'][::max(1, len(z['x']) // 60)][:60]; g = np.einsum('niak,qk->niqa', X[:, :396].reshape(-1, 4, 3, 33), cb.basis(128)[0]); bad = 0
    L = links(X); t = time.time(); links(X); t = time.time() - t
    for k in range(len(X)):
        ex = [round(topo.linking(g[k, i], g[k, j] * cb.T_GROUP[G])) for i, j, G in PAIRS]; bad += list(L[k]) not in (ex, [-v for v in ex])
    print('designs with any disagreement (up to global sign) with the exact polygon formula at 128 nodes: %d of %d; %.2f ms per design' % (bad, len(X), t / len(X) * 1e3)); print('complexity values', np.unique(np.abs(L).sum(1), return_counts=True))

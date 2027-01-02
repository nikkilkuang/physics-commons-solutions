"""half known, half random start designs for semi_stream.py (class "mix:<giants|twins>:<list.npz>"): make(seed, i, mode, file) -> (x [399], description); deterministic.
wide: like giants, but every large loop comes with probability 0.6 from the wider ranges of skeleton.make6 (outboard leg at 1.35 to 3.1 m, inboard leg at 0.03 to 0.95 m, larger tilts, heights and deformations).
giants: the two small loops of a known minimum (moved a little) with two new random large loops (skeleton.large) and a random ratio of their currents;   twins: the two large loops of a known minimum with a new random pair (70 %) or two single random small loops.
list.npz: minima with two large and two small loops (semi_cross.py list).  A minimum is drawn with weight exp(-(value - best)/0.25) (half) or evenly (half).  The currents of the small loops keep their ratio to the sum of the currents of the large ones."""
import os, sys
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '1')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen, skeleton as sk, semi_cross as sc
from semi_hop import rot, rigid
Z = {}


def wide_loop(rng, po, far):
    """large loop of the wider generator (skeleton.make6)"""
    Ro = rng.uniform(1.35, 3.1); pi = po + (np.pi if far else 0.0) + np.radians(40) * rng.normal(); Ri = rng.uniform(0.03, 0.95) if far else rng.uniform(0.05, 0.75); zo, zi = rng.normal(0, 0.45), rng.normal(0, 0.35); A, C = Ro * sk.er(po) + zo * sk.EZ, Ri * sk.er(pi) + zi * sk.EZ; a = (A - C) / 2; t = np.cross(sk.EZ, a); t /= np.linalg.norm(t); b = np.radians(32) * rng.normal(); h = rng.uniform(0.6, 1.7)
    return (A + C) / 2 + np.outer(np.cos(sk.T), a) + np.outer(np.sin(sk.T), h * (np.cos(b) * sk.EZ + np.sin(b) * t)) + sk.wobble(rng, rng.choice([0.03, 0.08, 0.16]), 5), (Ri, 0)


def make(seed, i, mode, f):
    if f not in Z: z = np.load(f); w = np.exp((z['phi'].min() - z['phi']) / 0.25); w = 0.5 * w / w.sum() + 0.5 / len(w); Z[f] = ([sc.split(x) for x in z['x']], z['phi'], w / w.sum())
    S, P, W = Z[f]; rng = np.random.default_rng([seed, i, 96, dict(giants=0, twins=1, wide=2)[mode]])
    while True:
        a = int(rng.choice(len(S), p=W)); c, I, L = S[a]; c, I = c.copy(), I.copy(); D = '%s a%d(%.2f)' % (mode, a, P[a])
        if mode != 'twins':
            far = []
            for k in range(2):
                fa = rng.random() < 0.9; g, d = (wide_loop if mode == 'wide' and rng.random() < 0.6 else sk.large)(rng, rng.uniform(0, np.pi / 2), fa); s = np.clip(L[k] * np.exp(0.06 * rng.normal()) / np.linalg.norm(np.roll(g, -1, 0) - g, axis=1).sum(), 0.7, 1.4); m = g.mean(0); c[k] = gen.fit(m + s * (g - m)); far.append('f%.2f' % d[0] if fa else 'n')
            r = np.exp(rng.uniform(np.log(1 / 3), np.log(3))); I[0], I[1] = r / (1 + r), 1 / (1 + r); A, d = rot(rng.normal(size=3), np.radians(6) * rng.normal()), 0.04 * rng.normal(size=3); p = (c[2][:, 0] + c[3][:, 0]) / 2
            for k in (2, 3): c[k] = rigid(c[k], A, p); c[k][:, 0] += d
            D += '_' + '_'.join(far) + '_r%.2f' % r
        else:
            q = None; pair = rng.random() < 0.7; s0 = rng.choice([-1, 1])
            for k in range(2): g, q_ = sk.small(rng, q if pair and k == 1 else None); s = (s0 * (-1 if rng.random() < 0.85 else 1) if pair else rng.choice([-1, 1])) if k else s0; c[2 + k] = gen.fit(g if s > 0 else g[::-1]); q = q_; I[2 + k] = np.exp(rng.uniform(np.log(0.33), np.log(1.0)))
            D += '_p' if pair else '_s'
        x = sc.refer(c, I); l = gen.lengths(x[None])[0].sum()
        if np.isfinite(x).all() and 20.5 < l < 28.5: return x, 'mix %d:%d %s' % (seed, i, D)


if __name__ == '__main__':
    os.environ['JAX_PLATFORMS'] = 'cpu'; import gather, fineclass, collections, time; f = sys.argv[1]
    for mode in ('giants', 'twins', 'wide'):
        t = time.time(); M = [make(1, i, mode, f) for i in range(300)]; X = np.array([m[0] for m in M]); w = np.asarray(fineclass.windings(X)); o = np.argsort(-gen.lengths(X), 1)[:, :2]; print(mode, '%.1f ms' % ((time.time() - t) / 0.3), collections.Counter(gather.label(X)).most_common(4), 'turns of the large loops around the plasma', collections.Counter(int(v) for k in range(300) for v in w[k][o[k], 0]), 'length', np.round(np.quantile(gen.lengths(X).sum(1), [0, .5, 1]), 1)); [print('  ', m[1], np.round(m[0][396:], 2)) for m in M[:3]]

"""systematic list of the combinations of coil types that can fit into the length limit, and compact random designs for each of them.
type (p, q): p turns around the plasma, q turns around the machine axis (negative: handedness opposite to the target).  Shortest possible length of a type, estimated: 2.9 m per turn (a modular loop close to the plasma; a ring
at the inboard side), 2.72 m for a small loop (mean-square curvature limit).  The older class lists used typical lengths (8.4 m for (1,1)) and left out combinations such as three helical coils and one loop."""
import os, sys, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen, classgen
TY = [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, -1), (1, 2), (1, -2), (1, 3), (2, 0), (2, 1), (2, -1), (2, 2), (2, 3), (3, 0), (3, 1), (3, 2), (4, 0), (4, 1)]
ML = {t: 2.72 if t == (0, 0) else 2.9 * (t[0] + abs(t[1])) for t in TY}
LABELS = [c for c in itertools.combinations_with_replacement(TY, 4) if sum(ML[t] for t in c) <= 24.1 and any(t[0] for t in c)]
name = lambda c: '/'.join('%d,%d' % t for t in sorted(c, reverse=True))


def knot(rng, p, q):
    """compact closed curve of the type (p, q) on a modulated torus around the plasma"""
    t = np.arange(256) * 2 * np.pi / 256; lim = 1.45 * 2.9 * (p + abs(q)) + 1.2
    for _ in range(40):
        u = rng.uniform(0, 2 * np.pi, 8); m = rng.uniform(0, 1, 6); R0 = rng.uniform(0.85, 1.12); a = rng.uniform(0.36, 0.68); b = rng.uniform(0.36, 0.8); th0 = rng.uniform(0, 2 * np.pi) if p else np.pi + 0.6 * rng.normal()
        ph = q * t + u[5] + 0.9 * m[2] * np.sin(t + u[2]) + 0.4 * m[3] * np.sin(2 * t + u[3]); th = gen.GHEL * p * t + th0 + (1.1 if p else 0.8) * m[0] * np.sin(t + u[0]) + 0.45 * m[1] * np.sin(2 * t + u[1]); f = 1 + 0.25 * m[4] * np.sin(t + u[4]); R = R0 + a * f * np.cos(th)
        g = np.stack([R * np.cos(ph), R * np.sin(ph), b * f * np.sin(th)], 1)
        if R.min() > 0.05 and np.linalg.norm(np.roll(g, -1, 0) - g, axis=1).sum() < lim: break
    return gen.fit(g[::int(rng.choice([-1, 1]))] if p == 0 else g)


def make(rng, p, label=None):
    """-> ((c, currents), name of the combination)"""
    for _ in range(60):
        T = label or LABELS[int(rng.integers(len(LABELS)))]; c = np.zeros((4, 3, 33)); cur = np.ones(4)
        for i, t in enumerate(T):
            if t == (0, 0): c[i] = gen.coil_random(rng, str(rng.choice(list('SSSwWa'))), p); cur[i] = rng.uniform(0.4, 1.2)
            else: c[i] = knot(rng, *t); cur[i] = np.exp(0.25 * rng.normal())
        L = gen.lengths(np.r_[c.ravel(), 1, 1, 1][None])[0].sum()
        if L < 29: return gen.finish(rng, c, cur), name(T)
    return gen.finish(rng, c, cur), name(T)


if __name__ == '__main__':
    import starts, time; rng = np.random.default_rng(1); print(len(LABELS), 'combinations'); t = time.time(); n = 200; bad = 0; S = []
    for k in range(n): p = starts.draw_params(rng); p['big'] = 0.0; (c, cur), s = make(rng, p); S.append((s, gen.lengths(np.r_[c.ravel(), 1, 1, 1][None])[0])); T = sorted([classgen.turns(ci) for ci in c], reverse=True); bad += sorted((abs(a), abs(b)) for a, b in T) != sorted((abs(int(a.split(',')[0])), abs(int(a.split(',')[1]))) for a in s.split('/'))
    print('%.1f ms per design, other type than wanted: %d of %d' % (1e3 * (time.time() - t) / n, bad, n)); [print(s, np.round(l, 1), round(l.sum(), 1)) for s, l in S[:12]]

"""random start designs for the search at the deep level: make(seed, i) -> (x [399], description); deterministic.
Half of them: a class of coil types drawn at random (turns around the plasma, turns around the machine axis; classgen.py); the other half: generic mixtures of all coil types (gen.generic_family)."""
import os, sys
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '1')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen, starts, classgen
TYPES = [(0, 0), (0, 1), (1, 0), (1, 1), (1, 2), (0, 2), (2, 1), (2, 0), (2, 2), (1, -1), (1, -2), (3, 0), (3, 1)]; WT = np.array([30, 10, 12, 26, 8, 1.5, 4, 1.5, 1.5, 2.5, 1.5, 0.7, 0.8]); LEN = {(0, 0): 3.0, (0, 1): 4.0, (1, 0): 4.2, (1, 1): 8.4, (1, 2): 12.5, (0, 2): 8, (2, 1): 12, (2, 0): 7.5, (2, 2): 15, (1, -1): 8.4, (1, -2): 12.5, (3, 0): 11, (3, 1): 15}


WILD = float(os.environ.get('WILD', '0'))


TRI = float(os.environ.get('TRI', '0'))


def helical(rng, alpha, short=True):
    """closed helical coil, once around the plasma and once around the machine axis, close to the plasma (7.0-7.8 m): theta = h phi + alpha with random modulations"""
    t = np.arange(256) * 2 * np.pi / 256; u = rng.uniform(0, 2 * np.pi, 8); m = rng.uniform(0, 1, 6); R0 = rng.uniform(0.9, 1.1); a = rng.uniform(0.38, 0.62); b = rng.uniform(0.38, 0.75)
    ph = t + 0.35 * m[2] * np.sin(t + u[2]) + 0.2 * m[3] * np.sin(2 * t + u[3]); th = gen.GHEL * ph + alpha + 0.7 * m[0] * np.sin(t + u[0]) + 0.35 * m[1] * np.sin(2 * t + u[1]); f = 1 + 0.2 * m[4] * np.sin(t + u[4]); R = R0 + a * f * np.cos(th)
    return gen.fit(np.stack([R * np.cos(ph), R * np.sin(ph), b * f * np.sin(th)], 1))


def tri(rng, p):
    """three short helical coils (twelve strands with the images) and a small one: a class that draw_label leaves out as too long"""
    al = np.radians([15, 45, 75]) + np.radians(rng.choice([6.0, 15.0, 60.0])) * rng.normal(size=3) + (np.pi / 4 if rng.random() < 0.3 else 0.0); c = np.zeros((4, 3, 33)); cur = np.ones(4)
    for i in range(3): c[i] = helical(rng, al[i]); cur[i] = np.exp(0.25 * rng.normal())
    ch = str(rng.choice(list('SSSwWa'))); c[3] = gen.coil_random(rng, ch, p); cur[3] = rng.uniform(0.4, 1.2); return gen.finish(rng, c, cur), 'tri hhh' + ch


def draw_label(rng):
    """four coil types with at least one that links the plasma and a plausible total length"""
    while True:
        t = [TYPES[k] for k in rng.choice(len(TYPES), 4, p=WT / WT.sum())]; L = sum(LEN[a] for a in t)
        if sum(a[0] for a in t) >= 1 and L < 27: return ' '.join('%d,%d' % a for a in sorted(t, key=lambda a: -LEN[a]))


def make(seed, i, label=None):
    rng = np.random.default_rng([seed, i, 77])
    for _ in range(50):
        p = starts.draw_params(rng); p['big'] = float(rng.choice([0.0, 0.5, 1.0]))
        if TRI and not label and rng.random() < TRI: r, s = tri(rng, p)
        elif WILD and not label and rng.random() < WILD:                        # coils of any shape: smooth closed curves through random points and freely oriented loops
            while True:
                f = ''.join(rng.choice(list('AaWwJ'), 4, p=[0.34, 0.26, 0.2, 0.1, 0.1]))
                if 'A' in f and sum(dict(A=9.5, a=4.3, W=4.2, w=3.6, J=7.0)[q] for q in f) < 27.5: break
            r = gen.random_start(rng, f, p); s = 'wild ' + f
        elif label or rng.random() < 0.5:
            l = label or draw_label(rng); r = classgen.class_start(rng, l, p)
            if r is None: continue
            s = 'class ' + l
        else: f = gen.generic_family(rng); r = gen.random_start(rng, f, p); s = 'family ' + f
        x = np.concatenate([r[0].reshape(-1), np.asarray(r[1])[1:] / r[1][0]])
        if np.isfinite(x).all(): x[396:] = np.clip(x[396:], 0.5, 1.5); return x, 'founder %d:%d %s' % (seed, i, s)
    raise RuntimeError('no start design')


if __name__ == '__main__':
    import time; t = time.time(); [print(make(1, i)[1], np.round(gen.lengths(make(1, i)[0][None])[0], 1)) for i in range(12)]; print('%.1f ms per design' % (1e3 * (time.time() - t) / 24))

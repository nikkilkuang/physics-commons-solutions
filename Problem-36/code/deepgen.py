"""Changes of converged designs for basin hopping at the deep level (deephop.py).  All designs are written in the frame of one reference design (same order of the coils, same symmetry images, same start
of the parameter), so that sections of coils can be exchanged between them.  Every change is a function of (rng, parents): with the seed and the files of the parents it can be repeated."""
import os, sys
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
N = 256; t = np.arange(N) * 2 * np.pi / N; k = np.arange(1, 17); B0 = np.zeros((N, 33)); B0[:, 0] = 1; B0[:, 1::2] = np.sin(np.outer(t, k)); B0[:, 2::2] = np.cos(np.outer(t, k)); B1 = np.zeros((N, 33)); B1[:, 1::2] = k * np.cos(np.outer(t, k)); B1[:, 2::2] = -k * np.sin(np.outer(t, k))
FIT = B0.T * 2 / N; FIT[0] /= 2          # least-squares projection of a sampled periodic function on the 33 basis functions
wrap = lambda a: (a + np.pi) % (2 * np.pi) - np.pi
KINDS = dict(section=4, coil=1, blend=1.5, bump=2, bumps=1.5, slide=2, noise=0.7, rigid=0.7, warp=1.5, soft=3, cur=0.3, flip=0.5, roll=1, swap=0.1)
AMP = dict(bump=(0.01, 0.3), bumps=(0.01, 0.2), slide=(0.01, 0.3), noise=(0.01, 0.15), rigid=(0.01, 0.15), warp=(0.05, 0.6), soft=(0.01, 0.3))          # range of the displacement in m (warp: radians), log-uniform


def split(x): x = np.asarray(x, float); return x[:396].reshape(4, 3, 33).copy(), np.r_[1.0, x[396:]]
def join(c, cur): cur = np.asarray(cur) / cur[0]; return np.r_[c.ravel(), cur[1:]]
def window(ci, t0, ell):
    """Gaussian window around the parameter t0 with the arc-length width ell"""
    sp = np.sqrt(((ci @ B1.T) ** 2).sum(0)); s = np.r_[0, np.cumsum(sp)[:-1]] * 2 * np.pi / N; L = s[-1] + sp[-1] * 2 * np.pi / N; s0 = np.interp(t0 % (2 * np.pi), np.r_[t, 2 * np.pi], np.r_[s, L]); d = (s - s0 + L / 2) % L - L / 2; return np.exp(-0.5 * (d / ell) ** 2), d
def add(ci, g): return ci + (FIT @ g).T          # g [N,3]
def normal(rng, ci, t0):
    """random unit vector normal to the coil at t0"""
    j = int(round((t0 % (2 * np.pi)) / (2 * np.pi) * N)) % N; v = ci @ B1[j]; v /= np.linalg.norm(v); u = rng.normal(size=3); u -= (u @ v) * v; return u / np.linalg.norm(u)


def bump(rng, c, i, amp, ell, t0=None):
    t0 = rng.uniform(0, 2 * np.pi) if t0 is None else t0; w, d = window(c[i], t0, ell); u = normal(rng, c[i], t0); q = rng.random()
    if q < 0.6: f = w                                                    # simple displacement
    elif q < 0.85: f = w * np.sin(d / ell) * 1.6                         # S-shaped: shifts a feature along the coil
    else: f = w * np.cos(2 * d / ell)
    c[i] = add(c[i], amp * f[:, None] * u); return t0


def warp(ci, a, f):
    """other parametrisation of the same curve: t -> t + sum a_m sin(m t + f_m) / m, projected on order 16"""
    u = t + sum(a[m] * np.sin((m + 1) * t + f[m]) / (m + 1) for m in range(len(a))); q = np.outer(u, k); B = np.zeros((N, 33)); B[:, 0] = 1; B[:, 1::2] = np.sin(q); B[:, 2::2] = np.cos(q); return (FIT @ (ci @ B.T).T).T


def child(rng, x, y=None, kind='bump'):
    """changed copy of the design x (y: donor, used by section, coil, blend); returns the new design and a description.  'soft' only draws the amplitude: the displacement is computed on the GPU"""
    c, cur = split(x); lo, hi = AMP.get(kind, (0.0, 0.0)); amp = float(np.exp(rng.uniform(np.log(lo), np.log(hi)))) if hi else 0.0; info = ''
    L = [6.28 * np.sqrt(((ci @ B1.T) ** 2).sum(0)).mean() for ci in c]; pi = np.array(L) / sum(L); pick = lambda: int(rng.choice(4, p=pi))          # coils are chosen in proportion to their length
    if kind in ('section', 'coil', 'blend'): d, cd = split(y)
    if kind in ('flip', 'roll', 'swap'): import gen; c, cur = gen.mutate(rng, kind, x, None, None); return join(np.array(c, float), np.array(cur, float)), dict(amp=0.0, info='')
    if kind == 'soft': return np.asarray(x, float), dict(amp=round(amp, 4), info='', mu=float(10 ** rng.uniform(-3, 1)))
    if kind == 'bump': i = pick(); ell = float(10 ** rng.uniform(np.log10(0.08), np.log10(0.8))); t0 = bump(rng, c, i, amp, ell); info = 'c%d t%.2f l%.2f' % (i, t0, ell)
    elif kind == 'bumps':
        for _ in range(int(rng.integers(2, 6))): bump(rng, c, pick(), amp * rng.uniform(0.3, 1), float(10 ** rng.uniform(np.log10(0.1), np.log10(0.8))))
    elif kind == 'section':                                                       # a section of a coil (and of its neighbours) is taken from another design
        m = rng.random(4) < 0.25; i = pick(); m[i] = True; ell = float(rng.uniform(0.15, 1.5)); t0 = rng.uniform(0, 2 * np.pi); p0 = c[i] @ B0[int(t0 / (2 * np.pi) * N) % N]; f = float(rng.choice([0.7, 1.0, 1.0, 1.5])); amp = 0.0
        for j in np.where(m)[0]: g = (c[j] @ B0.T).T; q = ((g - p0) ** 2).sum(1).argmin(); w, _ = window(c[j], t[q], ell); e = ((d[j] - c[j]) @ B0.T).T * w[:, None] * f; amp = max(amp, np.abs(e).max()); c[j] = add(c[j], e)
        info = 'c%s t%.2f l%.2f f%.1f' % (''.join(map(str, np.where(m)[0])), t0, ell, f)
    elif kind == 'coil': m = rng.random(4) < 0.35; m[pick()] = True; c[m] = d[m]; cur = np.where(m, cd, cur); info = 'c' + ''.join(map(str, np.where(m)[0])); amp = 0.0
    elif kind == 'blend': f = float(rng.choice([-1.0, -0.5, 0.35, 0.5, 0.65, 1.5, 2.0])); c = c + f * (d - c); cur = cur + f * (cd - cur); info = 'f%.2f' % f; amp = 0.0
    elif kind == 'noise':
        pw = float(rng.choice([1.0, 1.5, 2.0])); m = rng.random(4) < rng.choice([0.4, 1.0]); m[pick()] = True
        for i in np.where(m)[0]: s = np.r_[1.0, np.repeat(1.0 / k ** pw, 2)]; c[i] += 0.5 * amp * s * rng.normal(size=(3, 33))
        info = 'p%.1f' % pw
    elif kind == 'rigid':
        i = pick(); w = rng.normal(size=3); w *= rng.normal() * amp / np.linalg.norm(w) / 0.6; K = np.array([[0, -w[2], w[1]], [w[2], 0, -w[0]], [-w[1], w[0], 0]]); R = np.linalg.inv(np.eye(3) - K / 2) @ (np.eye(3) + K / 2); c0 = c[i][:, 0].copy(); c[i] = R @ c[i]; c[i][:, 0] = c0 + amp * rng.normal(size=3) / 1.7; info = 'c%d' % i
    elif kind == 'slide':                                                         # two neighbouring sections of different coils move together or against each other
        i = pick(); t0 = rng.uniform(0, 2 * np.pi); p0 = c[i] @ B0[int(t0 / (2 * np.pi) * N) % N]; D = np.array([((((c[j] @ B0.T).T - p0) ** 2).sum(1)).min() if j != i else 9.0 for j in range(4)]); j = int(D.argmin()); q = ((((c[j] @ B0.T).T - p0) ** 2).sum(1)).argmin(); ell = float(10 ** rng.uniform(np.log10(0.1), np.log10(1.0))); u = normal(rng, c[i], t0); s = float(rng.choice([1.0, 1.0, -1.0])); w, _ = window(c[i], t0, ell); c[i] = add(c[i], amp * w[:, None] * u); w, _ = window(c[j], t[q], ell); c[j] = add(c[j], s * amp * w[:, None] * u); info = 'c%d%d l%.2f s%.0f' % (i, j, ell, s)
    elif kind == 'warp':
        m = rng.random(4) < 0.3; m[pick()] = True; n = int(rng.integers(1, 5))
        for i in np.where(m)[0]: a = rng.normal(size=n); a *= amp / np.sqrt((a ** 2).sum()); c[i] = warp(c[i], a, rng.uniform(0, 2 * np.pi, n))
        info = 'c%s m%d' % (''.join(map(str, np.where(m)[0])), n)
    if kind == 'cur' or rng.random() < 0.15: cur = cur * np.exp(0.03 * rng.normal(size=4)); cur = np.clip(cur / cur[0], 0.5, 1.5)
    cur = np.clip(cur / cur[0], 0.5, 1.5); return join(c, cur), dict(amp=round(float(amp), 4), info=info)


def dist(x, y):
    """rms and largest distance (m) between corresponding coils of two designs in the same frame, independent of the parametrisation"""
    from scipy.spatial import cKDTree
    c, d = split(x)[0], split(y)[0]; out = []
    for i in range(4): P, Q = (c[i] @ B0.T).T, (d[i] @ B0.T).T; u = seg(P, Q); v = seg(Q, P); out.append((np.sqrt((np.mean(u ** 2) + np.mean(v ** 2)) / 2), max(u.max(), v.max())))
    return np.array(out)


def seg(P, Q):
    """distance of the points P from the closed polygon Q"""
    from scipy.spatial import cKDTree
    _, j = cKDTree(Q).query(P); best = np.full(len(P), np.inf)
    for o in (-1, 0): A, B = Q[(j + o) % len(Q)], Q[(j + o + 1) % len(Q)]; e = B - A; s = np.clip(((P - A) * e).sum(1) / np.maximum((e * e).sum(1), 1e-30), 0, 1); best = np.minimum(best, np.sqrt(((P - A - s[:, None] * e) ** 2).sum(1)))
    return best

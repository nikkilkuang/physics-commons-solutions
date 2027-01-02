"""topological moves: push two coils through each other at a contact ("crossing flip")"""
import numpy as np
import coilbase as cb
N = 128
_B = cb.basis(N); F0, F1 = _B[0], _B[1]
PAIRS = [(i, j, g) for g in range(4) for i in range(4) for j in range(i + (g == 0), 4)]


def contacts(c, dmax=0.125):
    """local minima of the distance between curves: list of dicts"""
    g = np.einsum('iak,qk->iqa', c, F0); v = np.einsum('iak,qk->iqa', c, F1); out = []
    for i, j, G in PAIRS:
        T = cb.T_GROUP[G]; a = g[i]; b = g[j] * T
        d = np.sqrt(((a[:, None] - b[None]) ** 2).sum(-1))
        if d.min() > dmax: continue
        m = np.ones_like(d, bool)
        for s in (-1, 0, 1):
            for r in (-1, 0, 1):
                if s or r: m &= d <= np.roll(np.roll(d, s, 0), r, 1)
        for p, q in zip(*np.where(m & (d < dmax))):
            if i == j and G > 0 and p > q: continue          # same contact seen from the image
            t1 = v[i, p] / np.linalg.norm(v[i, p]); t2 = v[j, q] * T; t2 = t2 / np.linalg.norm(t2)
            e = (a[p] - b[q]) / d[p, q]
            out.append(dict(i=i, j=j, G=G, p=int(p), q=int(q), d=float(d[p, q]), e=e, ang=float(np.degrees(np.arccos(np.clip(abs(t1 @ t2), 0, 1)))),
                            R=float(np.hypot(*a[p][:2])), phi=float(np.degrees(np.arctan2(a[p][1], a[p][0]))), z=float(a[p][2])))
    return out


def bump(t0, w):
    t = np.arange(N) * 2 * np.pi / N
    return np.exp((np.cos(t - t0) - 1) / w ** 2)


def fit(gam):
    n = len(gam); f = np.fft.rfft(gam, axis=0) / n
    c = np.zeros((3, 33)); c[:, 0] = f[0].real
    for k in range(1, 17):
        c[:, 2 * k - 1] = -2 * f[k].imag; c[:, 2 * k] = 2 * f[k].real
    return c


def flip(c, k, w=0.25, gap=0.1, share=0.5):
    """apply the crossing flip of contact k (dict from contacts())"""
    c = c.copy(); i, j, G = k['i'], k['j'], k['G']; T = cb.T_GROUP[G]; s = k['d'] + gap
    ti, tj = 2 * np.pi * k['p'] / N, 2 * np.pi * k['q'] / N
    same = i == j and min(abs(k['p'] - k['q']), N - abs(k['p'] - k['q'])) < 6
    if same: share = 0.5
    di = fit(-share * s * k['e'][None] * bump(ti, w)[:, None])
    c[i] = c[i] + di
    if not same:
        c[j] = c[j] + fit((1 - share) * s * (T * k['e'])[None] * bump(tj, w)[:, None])
    return c

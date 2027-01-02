"""Large ("jump") moves between funnels, NumPy only:
  recreate : k coils of a design (k = 4: all) are replaced by random coils (own generators of gen.py) or by coils of other designs of the own archives
  merge    : two coils are joined at a near approach into one coil that runs through both; the freed coil is created anew
  split    : one coil is divided at a near approach of two of its own arcs; another coil is given up
All coils are written with positive current; the sense of rotation carries the sign (see gen.image)."""
import numpy as np
import gen, starts, screen

NP = 256
_t = np.arange(NP) * 2 * np.pi / NP; _k = np.arange(1, 17)
SB, CB = np.sin(_t[:, None] * _k), np.cos(_t[:, None] * _k)


def poly(ci):
    return ci[:, 0] + SB @ ci[:, 1::2].T + CB @ ci[:, 2::2].T


def resample(P, n=NP, smooth=2):
    """closed polygon -> n points equidistant in arc length, slightly smoothed"""
    d = np.linalg.norm(np.roll(P, -1, 0) - P, axis=1); s = np.r_[0, np.cumsum(d)]; Q = np.vstack([P, P[:1]]); u = np.arange(n) * s[-1] / n
    R = np.stack([np.interp(u, s, Q[:, a]) for a in range(3)], 1)
    for _ in range(smooth): R = 0.5 * R + 0.25 * (np.roll(R, 1, 0) + np.roll(R, -1, 0))
    return R


def arc(P, a, b):
    """points a, a+1, ..., b (cyclic)"""
    n = len(P); m = (b - a) % n
    return P[(a + np.arange(m + 1)) % n]


def merge(rng, c, cur, dmax=0.7, linked=False):
    """join coil i with an image of coil j (linked: only two coils that both link the plasma); returns (new coil, its current, i, j) or None"""
    g = [poly(ci) for ci in c]; cand = []; lk = np.round(gen.linking(np.swapaxes(c @ gen.Q0.T, 1, 2), gen.AXC)) if linked else np.ones(4)
    for i in range(4):
        for j in range(i + 1, 4):
            if not (lk[i] and lk[j]): continue
            for G in range(4):
                h = poly(gen.image(c[j], G)); D = np.sqrt(((g[i][::4, None] - h[None, ::4]) ** 2).sum(-1)); p, q = np.unravel_index(D.argmin(), D.shape); d = D[p, q]
                if d < dmax: cand.append((np.exp(-d / 0.2), i, j, G, 4 * p, 4 * q))
                P, Q = np.where(D < dmax)                                   # a second, arbitrary near pair
                if len(P): r = rng.integers(len(P)); cand.append((0.5 * np.exp(-D[P[r], Q[r]] / 0.2), i, j, G, 4 * int(P[r]), 4 * int(Q[r])))
    if not cand: return None
    w = np.array([z[0] for z in cand]); _, i, j, G, p, q = cand[rng.choice(len(cand), p=w / w.sum())]; h = poly(gen.image(c[j], G))
    Li, Lj = (np.linalg.norm(np.roll(z, -1, 0) - z, axis=1).sum() for z in (g[i], h)); cut = rng.uniform(0.03, 0.25); a, b = max(1, int(cut / Li * NP)), max(1, int(cut / Lj * NP))
    P = np.vstack([arc(g[i], p + a, p - a), arc(h, q + b, q - b)]); w = rng.uniform(0, 1)
    return gen.fit(resample(P)), float(w * cur[i] + (1 - w) * cur[j]), i, j


def split(rng, ci, dmax=0.8):
    """divide a coil at a near approach of two of its arcs; returns two coils or None"""
    g = poly(ci); s = np.linalg.norm(np.roll(g, -1, 0) - g, axis=1); L = s.sum(); S = np.r_[0, np.cumsum(s)][:-1]; h = g[::4]; D = np.sqrt(((h[:, None] - h[None]) ** 2).sum(-1)); A = np.abs(S[::4][:, None] - S[::4][None]); A = np.minimum(A, L - A)
    P, Q = np.where((A > 1.6) & (D < dmax) & (np.arange(len(h))[:, None] < np.arange(len(h))[None]))
    if not len(P): return None
    w = np.exp(-D[P, Q] / 0.15); r = rng.choice(len(P), p=w / w.sum()); p, q = 4 * int(P[r]), 4 * int(Q[r]); a = max(1, int(rng.uniform(0.03, 0.15) / L * NP))
    return gen.fit(resample(arc(g, p + a, q - a))), gen.fit(resample(arc(g, q + a, p - a)))


def surf_dist(P):
    return np.sqrt(((P[:, None] - screen.X[None]) ** 2).sum(-1).min()) if len(P) else 9.0


def graft(rng, ci, rmin=0.2, rmax=0.5, tries=12):
    """add a small loop to a coil: the loop hangs on a bridge of two (nearly) coincident legs of opposite current, so that it acts like a separate small coil that
    carries the current of its host; the admission rules limit the distance between different coils only.  Returns the coil or None"""
    g = poly(ci); L = np.linalg.norm(np.roll(g, -1, 0) - g, axis=1).sum()
    for _ in range(tries):
        a = int(rng.integers(NP)); r = rng.uniform(rmin, rmax); e = rng.uniform(0.75, 1.0); gap = rng.choice([0.0, rng.uniform(0, 0.5)]); v = rng.normal(size=3); v /= np.linalg.norm(v)
        n = rng.normal(size=3); n -= (n @ v) * v; n /= np.linalg.norm(n); cen = g[a] + (gap + r) * v; t = np.arange(48) * 2 * np.pi / 48                       # loop in the plane of v and w, starting at the host side
        w = np.cross(n, v); q = cen - r * np.cos(t)[:, None] * v + e * r * np.sin(t)[:, None] * w
        img = np.concatenate([q * T for T in gen.T4])
        if surf_dist(img) < 0.24: continue
        k = max(1, int(0.05 / L * NP)); P = np.vstack([arc(g, a + k, a - k), q]); c = gen.fit(resample(P)); d = np.linalg.norm(np.roll(poly(c), -1, 0) - poly(c), axis=1).sum()
        return c if d < L + 2 * np.pi * r + 2 * gap + 1.0 else None
    return None


def new_coil(rng, p, lib, cmax):
    """(coil, current): from the library with probability 1/2, otherwise random"""
    if lib is not None and len(lib[0]) and rng.random() < 0.5:
        r = rng.integers(len(lib[0])); ci = lib[0][r].copy(); I = float(lib[1][r])
        if rng.random() < 0.5: ci = gen.rigid(rng, ci, 0.1, 0.2)
        if rng.random() < 0.15: ci[:, 1::2] *= -1
        return ci, float(np.clip(I * np.exp(0.2 * rng.normal()), 0.34, 1.0)) * cmax
    ch = str(rng.choice(list('MSEDRWPH'), p=[0.12, 0.36, 0.05, 0.03, 0.04, 0.28, 0.09, 0.03]))
    return gen.coil_random(rng, ch, p), float(rng.uniform(0.35, 1.0)) * cmax


def jump(rng, xa, p, lib=None, kind=None, scr=None, bA=None, mlink=0.0, pbeam=0.0):
    """returns (c, cur, name of the move).  scr: screen.Candidates (new coils are then chosen by the residual they leave after a linear fit of the
    currents, never similar to a removed coil), bA [4,P]: normal fields of the parent's coils"""
    c = gen.centroid_canon(np.array(xa[:396]).reshape(4, 3, 33)); cur = np.concatenate([[1.0], xa[396:]]); cmax = cur.max(); new = []; lens = gen.lengths(xa[None])[0]
    kind = kind or str(rng.choice(['rec1', 'rec2', 'rec3', 'merge', 'split'], p=[0.4, 0.3, 0.04, 0.14, 0.12])); b = None if bA is None else bA.copy(); D = gen.desc(np.concatenate([c.reshape(-1), cur[1:]]))[0]; gone = []
    if kind == 'graft':                                                        # one or two extra loops on the longest coils
        for i in rng.permutation(np.argsort(-lens)[:2])[:1 + int(rng.random() < 0.3)]:
            m = graft(rng, c[i])
            if m is not None: c[i] = m
    if kind == 'merge':
        m = merge(rng, c, cur, linked=rng.random() < mlink)
        if m is None: kind = 'rec1'
        else:
            ci, I, i, j = m; c[i] = ci; cur[i] = I; new = [j]; gone = [i, j]
            if scr is not None: b[i] = screen.bn_cpu(ci[None])[0]
    if kind == 'split':
        o = rng.permutation(4)
        for i in o[np.argsort(-lens[o] + rng.exponential(2.0, 4))]:
            m = split(rng, c[i])
            if m is not None: break
        if m is None: kind = 'rec2'
        else:
            j = rng.choice([q for q in range(4) if q != i]); c[i], c[j] = m; cur[j] = cur[i]
            if scr is not None: b[[i, j]] = screen.bn_cpu(np.stack(m))
            if rng.random() < 0.4: new = [int(rng.choice([q for q in range(4) if q not in (i, j)]))]; gone = [i] + new     # and one more coil anew
    if kind[:3] == 'rec':
        k = int(kind[3]); lk = np.abs(np.round(gen.linking(np.swapaxes(c @ gen.Q0.T, 1, 2), gen.AXC))) > 0; w = np.where(lk, 0.35, 1.0)      # mostly the coils that do not link the plasma
        new = [int(i) for i in rng.choice(4, k, replace=False, p=w / w.sum())]; gone = new
    if new:
        if scr is None:
            for i in new: c[i], cur[i] = new_coil(rng, p, lib, cmax)
        else:
            S = [i for i in range(4) if i not in new]; l = np.zeros(4); I = None; av = D[gone] if len(new) < 4 else None
            if S: l[S] = screen.links(c[S])
            if len(new) > 1 and rng.random() < pbeam:                      # several new coils chosen together
                C, I, _, q, sg = scr.beam(rng, b[S], l[S], len(new), T=float(rng.choice([0.4, 0.8, 1.6])), avoid=av, LS=float(gen.lengths(np.concatenate([c.reshape(-1), np.ones(3)])[None])[0][S].sum()) if S else 0.0, al=float(rng.choice([0.5, 1.0, 1.5]))); c[new] = C; S = S + new; kind += 'b'; new = []; nn = len(q)
            for i in new:                                                  # rec4: a complete design is built up coil by coil
                ci, I, _, k = scr.choose(rng, b[S], l[S], float(rng.choice([0.4, 0.8, 1.6])) if S else 2.0, av); c[i] = ci; sg = 1.0 if np.array_equal(ci, scr.C[k]) else -1.0; b[i] = sg * scr.b[k]; l[i] = sg * scr.l[k]; S = S + [i]
            if not new: new = S[-nn:]
            if rng.random() < 0.6 or len(new) == 4: cur[S] = I
            else: cur[new] = np.clip(I[-len(new):] / I.max(), 0.34, 1.0) * cmax
    if rng.random() < 0.3 and kind[-1] != 'b': cur = cur * np.exp(0.2 * rng.normal(size=4))
    if not np.isfinite(cur).all() or cur.max() <= 0: cur = np.ones(4)              # no admissible candidate: the linear fit gives no currents
    cur = np.maximum(cur, 1e-3 * cur.max()); o = rng.permutation(4); c, cur = c[o], cur[o]; hi, lo = cur.max(), cur.min()
    if hi > 3 * lo: cur = np.maximum(cur, hi / 2.95)                          # admissible ratio of the currents
    r = [i for i in range(4) if cur[i] * 1.49 >= hi and cur[i] * 0.505 <= cur.min()]           # a reference coil for which all currents lie in [0.5, 1.5]
    if r: i = r[rng.integers(len(r))]; q = [i] + [z for z in range(4) if z != i]; c, cur = c[q], cur[q]
    return c, np.r_[1.0, np.clip(cur[1:] / cur[0], 0.505, 1.495)], kind


if __name__ == '__main__':                                                 # self test: closed curves, field of merged coil close to the sum of its parts
    import sys, json, time
    z = np.load(sys.argv[1]); X = z['x'][:200]; rng = np.random.default_rng(0); p = starts.draw_params(rng); p['big'] = 0.5; lib = (X[:, :396].reshape(-1, 3, 33), np.ones(len(X) * 4)); n = {}; t = time.time()
    for r in range(400):
        c, cur, k = jump(rng, X[rng.integers(len(X))], p, lib); n.setdefault(k, []).append(gen.lengths(np.r_[c.ravel(), cur[1:]][None])[0])
        assert np.isfinite(c).all() and cur[0] == 1 and cur.min() >= 0.5 and cur.max() <= 1.5
    print({k: (len(v), np.round(np.sort(np.array(v), 1).mean(0), 2).tolist()) for k, v in n.items()}, '%.2f ms per move' % ((time.time() - t) / 0.4))
    dA = lambda ci: 0.5 * np.cross(poly(ci), np.roll(poly(ci), -1, 0) - poly(ci)).sum(0); e = []
    for r in range(100):                                                   # the vector area of the merged loop is the sum of the vector areas (up to the removed stretch)
        x = X[rng.integers(len(X))]; c = x[:396].reshape(4, 3, 33); st = rng.bit_generator.state; m = merge(rng, c, np.ones(4))
        if m is None: continue
        ci, _, i, j = m; e.append(min(np.linalg.norm(dA(ci) - dA(c[i]) - dA(gen.image(c[j], G))) for G in range(4)))
    print('merge: median deviation of the vector area from the sum of the parts %.3f m2, 90%% %.3f' % (np.median(e), np.quantile(e, 0.9)))

"""random start designs of a given combination of coil types; type = (turns around the plasma, turns around the machine axis); NumPy only (used by worker processes)"""
import os
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '1')
import numpy as np, gen, starts
gen.TURNS.update(x=(2, 2, 15.9, -1), n=(3, 1, 15.5, -1), L=(3, 0, 13.0, 1))
LET = {(0, 0): ('SWwa', [0.45, 0.2, 0.25, 0.1]), (0, 1): ('QP', [0.75, 0.25]), (0, 2): ('Z', [1.0]), (1, 0): ('MR', [0.7, 0.3]), (1, 1): ('GJ', [0.75, 0.25]), (1, -1): ('g', [1.0]), (1, 2): ('V', [1.0]), (1, -2): ('v', [1.0]),
       (2, 0): ('D', [1.0]), (2, 1): ('Y', [1.0]), (2, -1): ('y', [1.0]), (2, 2): ('X', [1.0]), (2, -2): ('x', [1.0]), (3, 0): ('L', [1.0]), (3, 1): ('N', [1.0]), (3, -1): ('n', [1.0])}
_PH = np.linspace(0, 2 * np.pi, 721); _AX = np.array([starts._axis(p) for p in _PH]); _RA, _ZA = np.hypot(_AX[:, 0], _AX[:, 1]), _AX[:, 2]


def turns(ci):
    """(turns around the plasma, turns around the machine axis) of one coil"""
    g = ci @ gen.F0.T; ph = np.arctan2(g[1], g[0]); q = np.mod(ph, 2 * np.pi); th = np.arctan2(g[2] - np.interp(q, _PH, _ZA), np.hypot(g[0], g[1]) - np.interp(q, _PH, _RA))
    t = lambda a: int(round(np.angle(np.exp(1j * (np.roll(a, -1) - a))).sum() / 2 / np.pi)); return t(th), t(ph)


def reverse(ci): d = ci.copy(); d[:, 1::2] *= -1; return d


def coil(rng, t, p, phi=None):
    """random coil of type t, oriented so that it links the plasma in the positive sense"""
    let, w = LET[t]
    for _ in range(40):
        ch = str(rng.choice(list(let), p=w)); c = gen.coil_random(rng, ch, p, phi)
        if ch == 'L': Q = starts.rot_about(np.array([0, 0, 1.0]), rng.uniform(0, np.pi / 2) if phi is None else phi); c = Q @ c
        a = turns(c)
        if a == t: return c
        if (-a[0], -a[1]) == t: return reverse(c)
        if t[0] == 0 and abs(a[1]) == t[1] and a[0] == 0: return c                                    # coils that do not link the plasma: both senses
    return None


def class_start(rng, label, p, pneg=0.0):
    """label such as '1,1 0,1 0,0 0,0' -> coefficients [4,3,33], currents [4]"""
    ts = [tuple(int(v) for v in s.split(',')) for s in label.split()]; nm = sum(t[1] == 0 and t[0] > 0 for t in ts); im = 0
    slots = (np.arange(nm) + 0.5 + p['jit'] * rng.uniform(-1, 1, nm) + p['off'] * rng.uniform(-1, 1)) * (np.pi / 2) / max(nm, 1); c = np.zeros((4, 3, 33)); cur = np.zeros(4); last = None
    for i, t in enumerate(ts):
        ph = None
        if t[1] == 0 and t[0] > 0: ph = slots[im]; im += 1
        if t == (0, 0) and last == (0, 0) and rng.random() < 0.5:                                       # twin of the previous small coil
            c[i] = gen.rigid(rng, c[i - 1], 0.12, 0.15); c[i, :, 1:] *= rng.uniform(0.75, 1.2); c[i, :, 1::2] *= -1; cur[i] = rng.uniform(0.4, 1.2); last = None; continue
        d = coil(rng, t, p, ph)
        if d is None: return None
        c[i] = d; cur[i] = 1 + p['dcur'] * rng.normal() if t[0] else rng.uniform(0.4, 1.2); last = t
    return gen.finish(rng, c, cur)


def batch(a):
    """n start designs [n,399] of one combination; deterministic in (seed, k)"""
    label, n, seed, k = a; rng = np.random.default_rng([seed, k, 41]); out = []
    for _ in range(4 * n):
        if len(out) == n: break
        q = starts.draw_params(rng); q['big'] = float(rng.choice([0.0, 0.5, 1.0])); r = class_start(rng, label, q)
        if r is None: continue
        x = np.concatenate([r[0].reshape(-1), r[1][1:]])
        if np.isfinite(x).all(): out.append(x)
    return np.array(out)


if __name__ == '__main__':
    import sys, time, fineclass, classtable
    for l in classtable.combos()[::40]:
        t = time.time(); X = batch((l, 8, 1, 0)); print('%-28s n %d  %.0f ms per design, labels ok %d, lengths %s' % (l, len(X), (time.time() - t) / 8 * 1e3, sum(fineclass.label(w) == l for w in fineclass.windings(X)) if len(X) else 0, np.round(gen.lengths(X[:1])[0], 1) if len(X) else ''))

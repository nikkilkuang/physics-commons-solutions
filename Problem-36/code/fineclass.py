"""best F per fine class = multiset over the coils of (link with the plasma, winding about the machine axis): fineclass.py FMAX NMAX true|ghost ARCHIVE...
signs: coils are oriented so that the link is >= 0 (link 0: winding >= 0; the sign of the current of such a coil relative to the giants is not shown)"""
import os
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_k] = '4'
import sys, json, glob, collections, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import gen


def windings(X):
    """X [n,399] -> (link, turns about z) [n,4,2]"""
    c = X[:, :396].reshape(-1, 4, 3, 33); g = np.einsum('niak,qk->niqa', c, gen.F0); ph = np.arctan2(g[..., 1], g[..., 0]); w = np.round(np.angle(np.exp(1j * (np.roll(ph, -1, 2) - ph))).sum(2) / 2 / np.pi).astype(int)
    G = g.reshape(-1, g.shape[2], 3)[:, ::2]; lk = np.round(np.concatenate([gen.linking(G[i:i + 4000], gen.AXC) for i in range(0, len(G), 4000)])).astype(int).reshape(-1, 4); return np.stack([lk, w], 2)


_PH = np.linspace(0, 2 * np.pi, 721); _AX = np.array([gen.starts._axis(p) for p in _PH]); _RA, _ZA = np.hypot(_AX[:, 0], _AX[:, 1]), _AX[:, 2]


def windings_fast(X):
    """the same as windings(), 50 times faster: turns around the plasma = turns of the poloidal angle about the magnetic axis at the toroidal angle of the point"""
    g = np.einsum('niak,qk->niqa', X[:, :396].reshape(-1, 4, 3, 33), gen.F0); ph = np.arctan2(g[..., 1], g[..., 0]); q = np.mod(ph, 2 * np.pi); R = np.hypot(g[..., 0], g[..., 1]); th = np.arctan2(g[..., 2] - np.interp(q, _PH, _ZA), R - np.interp(q, _PH, _RA))
    t = lambda a: np.round(np.angle(np.exp(1j * (np.roll(a, -1, 2) - a))).sum(2) / 2 / np.pi).astype(int); return np.stack([t(th), t(ph)], 2)


def label(W):
    out = []
    for l, t in W:
        s = -1 if l < 0 or (l == 0 and t < 0) else 1; out.append((s * l, s * t))
    out.sort(key=lambda a: (-a[0], -abs(a[1]), a[1])); return ' '.join('%d,%d' % a for a in out)


if __name__ == '__main__':
    fmax, nmax = float(sys.argv[1]), int(sys.argv[2]); B, N = {}, collections.Counter()
    for f in sys.argv[3:]:
        for f in sorted(glob.glob(f)):
            try: z = np.load(f); m = json.loads(str(z['meta'] if 'meta' in z else z['rows']))
            except Exception as e: print('skip', f, e); continue
            F = np.array([a['F'] for a in m]); ok = (F < fmax) & np.isfinite(z['x']).all(1)
            if not ok.any(): continue
            for F_, w in zip(F[ok], windings(z['x'][ok])):
                k = label(w); N[k] += 1
                if k not in B or F_ < B[k][0]: B[k] = (F_, f)
    for k, (F_, f) in sorted(B.items(), key=lambda a: a[1][0])[:nmax]: print('%7.3f  %-28s n %6d  %s' % (F_, k, N[k], f.replace('/workspace/', '')))

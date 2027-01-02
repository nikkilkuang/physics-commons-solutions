"""complete exchange of coils between known minima with two large and two small loops, as start designs for semi_stream.py (class "cross:<list.npz>"): make(i, file) -> (x [399], description) or None at the end of the list; no random numbers.
python semi_cross.py list OUT.npz PHIMAX [pairs|single|large]      minima of this kind below PHIMAX from runs/th_calib/semi1.npz, runs/sm_*/semi.npz, runs/sp_*/semi.npz (different ones: descriptor distance above 0.05 or values more than 0.03 apart)
pairs: the two large loops of minimum a with the two small ones of minimum b, every ordered pair (a, b);   single: one coil of a (large or small) replaced by each of the two coils of the same size of b, every ordered pair;   large: the same for the large coils only (new pairs of large loops with the small loops of a).
Order: lowest sum of the two values first.  Currents: those of the coils in their minimum, in units of the current of its large loops together; the reference coil is the one that fits the range 0.5 to 1.5 best."""
import os, sys, glob
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '1')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen
Z = {}


def split(x):
    """coils sorted: large ones first (longest first), then the small ones; currents relative to the sum of the large ones (with sign of their sense, which is part of the coefficients)"""
    c = x[:396].reshape(4, 3, 33); I = np.r_[1.0, x[396:]]; L = gen.lengths(x[None])[0]; o = np.argsort(-L); return c[o], I[o] / I[o][:2].sum(), L[o]


def refer(c, I):
    """best reference coil first"""
    r = min(range(4), key=lambda k: np.maximum(0.5 - I / I[k], 0).sum() + np.maximum(I / I[k] - 1.5, 0).sum()); o = [r] + [j for j in range(4) if j != r]; return np.r_[c[o].ravel(), np.clip(I[o][1:] / I[r], 0.5, 1.5)]


def make(i, f):
    if f not in Z: z = np.load(f); Z[f] = ([split(x) for x in z['x']], z['phi'], z['jobs'])
    S, P, J = Z[f]
    if i >= len(J): return None
    a, b, k, n = (int(v) for v in J[i]); c, I, _ = S[a]; d, K, _ = S[b]; c, I = c.copy(), I.copy()
    if k < 0: c[2:], I[2:] = d[2:], K[2:]
    else: c[k], I[k] = d[n], K[n]
    return refer(c, I), 'cross %d:0 a%d(%.2f)_b%d(%.2f)_%s' % (i, a, P[a], b, P[b], 'pair' if k < 0 else '%d<%d' % (k, n))


if __name__ == '__main__':
    os.environ['JAX_PLATFORMS'] = 'cpu'; import gather, time, collections; out, pmax, mode = sys.argv[2], float(sys.argv[3]), sys.argv[4]; X, P = [], []
    for f in ['/workspace/runs/th_calib/semi1.npz'] + sorted(glob.glob('/workspace/runs/sm_*/semi.npz')) + sorted(glob.glob('/workspace/runs/sp_*/semi.npz')):
        z = np.load(f); ok = (z['phi'] < pmax) & (z['viol'] < 3e-3) & (np.isin(z['why'], (2, 3)) if 'why' in z.files else True); X.append(z['x'][ok]); P.append(z['phi'][ok])
    X, P = np.concatenate(X), np.concatenate(P); L = np.sort(gen.lengths(X), 1); lab = np.array(gather.label(X)); ok = (L[:, 1] < 5.5) & (L[:, 2] > 5.5) & np.array([a.count('1,1') + a.count('1,0') + a.count('1,2') == 2 and a.endswith('0,0 0,0') for a in lab]); X, P, lab = X[ok], P[ok], lab[ok]; D = gen.desc(X); R = []
    for i in np.argsort(P):
        if all(gen.ddist(D[i], D[r][None]).min() > 0.05 or abs(P[i] - P[r]) > 0.03 for r in R): R.append(i)
    p = P[R]; n = len(R); J = [(a, b, -1, 0) for a in range(n) for b in range(n) if a != b] if mode == 'pairs' else [(a, b, k, m) for a in range(n) for b in range(n) if a != b for k in range(2 if mode == 'large' else 4) for m in ((0, 1) if k < 2 else (2, 3))]
    J = np.array(J); J = J[np.argsort(p[J[:, 0]] + p[J[:, 1]], kind='stable')]; np.savez(out, x=X[R], phi=p, jobs=J); print(n, 'minima', collections.Counter(lab[R]).most_common(4), np.round(p[:12], 3), len(J), 'designs'); t = time.time(); M = [make(i, out) for i in range(0, len(J), max(len(J) // 300, 1))]; print('%.1f ms per design, total length %s' % (1e3 * (time.time() - t) / len(M), np.round(np.quantile(gen.lengths(np.array([m[0] for m in M])).sum(1), [0, 0.1, 0.5, 0.9, 1]), 1))); [print(m[1], np.round(m[0][396:], 2)) for m in M[:6]]

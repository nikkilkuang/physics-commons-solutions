"""links among the small coils (neither around the plasma nor around the machine axis) and their symmetric images: a descent cannot change them while the limit between small coils is on.  small_links.py PHIMAX: for all known minima of the semi-ghost landscape below PHIMAX the kinds of links that occur, with the lowest value of each"""
import os, sys, glob, collections
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '2')
os.environ['JAX_PLATFORMS'] = 'cpu'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen, gather, fineclass
Q = gen.F0[::4]; G = [np.array(d) for d in ([1, 1, 1.0], [-1, -1, 1.0], [1, -1, -1.0], [-1, 1, -1.0])]


def topo(x):
    """sorted description of the links between small coils: 'own' (coil with its own image), 'pair' (two different small coils, images included)"""
    w = np.abs(np.asarray(fineclass.windings_fast(x[None]))[0]).reshape(4, -1).sum(1); s = np.where(w == 0)[0]; c = x[:396].reshape(4, 3, 33); g = {i: Q @ c[i].T for i in s}; o = []
    for a in range(len(s)):
        for b in range(a, len(s)):
            for k, d in enumerate(G):
                if a == b and k == 0: continue
                h = g[s[b]] * d
                if np.sqrt(((g[s[a]].mean(0) - h.mean(0)) ** 2).sum()) > 2.5: continue
                l = int(round(float(gen.linking(g[s[a]][None], h)[0])))
                if l: o.append(('own' if a == b else 'pair') + ('' if abs(l) == 1 else str(abs(l))))
    return '%d small: %s' % (len(s), '+'.join(sorted(o)) or 'no links')


if __name__ == '__main__':
    X, P = [], []
    for f in [os.path.join(os.path.dirname(__file__), '../runs/th_calib/semi1.npz')] + sorted(glob.glob('/workspace/runs/sm_*/semi.npz')):
        z = np.load(f); w = z['why'] if 'why' in z.files else np.full(len(z['phi']), 3); k = (w > 0) & (z['phi'] < float(sys.argv[1])) & (z['viol'] < 3e-3); X.append(z['x'][k]); P.append(z['phi'][k])
    X, P = np.concatenate(X), np.concatenate(P); D = gen.desc(X); R = []
    for i in np.argsort(P):
        if all(gen.ddist(D[i], D[r][None]).min() > 0.05 or abs(P[i] - P[r]) > 0.03 for r in R): R.append(i)
    lab = gather.label(X[R]); C = collections.defaultdict(list)
    for a, i in zip(lab, R): C[(a, topo(X[i]))].append(round(float(P[i]), 3))
    for k, v in sorted(C.items(), key=lambda q: min(q[1])): print('%-20s %-34s %4d minima, lowest %s' % (k[0], k[1], len(v), sorted(v)[:4]))

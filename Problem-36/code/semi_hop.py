"""changed copies of known semi-ghost minima as start designs for semi_stream.py (class "hop:<parents.npz>"): make(seed, i, file) -> (x [399], description); deterministic.
python semi_hop.py parents OUT.npz PHIMAX [balance|other|low|ring]      list of all different minima below PHIMAX (descriptor distance above 0.05 or values more than 0.03 apart) from runs/th_calib/semi1.npz and runs/sm_*/semi.npz
balance: the classes of coil types are drawn with weights exp(-(best value of the class - best value)/0.6), a minimum of the class with exp(-(value - best of the class)/0.3) (half) or evenly (half); other: the same without the class of two giant loops (its minima stay in the file, weight 0: known minima); low: only the classes whose crossings can be closed at a low cost (no rings around the axis; fixed weights); ring: only classes with rings; otherwise value (scale 0.35) and even, half each
One or two of these changes: a coil (or the small coils that lie close together, as a pair) turned about the machine axis, tilted, moved, scaled, mirrored, its sense reversed; a large coil or the small ones drawn again (skeleton.py); coils exchanged with
another minimum; currents exchanged; another coil in the first place."""
import os, sys, glob
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '1')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen, skeleton as sk
B = gen.F0; Z = {}


def rot(axis, a):
    k = axis / np.linalg.norm(axis); K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]]); return np.eye(3) + np.sin(a) * K + (1 - np.cos(a)) * K @ K


def rigid(c, A, p=None):
    """linear map A about the point p (coefficients [3, 33])"""
    q = np.zeros(3) if p is None else p; d = A @ c; d[:, 0] += q - A @ q; return d


def make(seed, i, f):
    if f not in Z: z = np.load(f); w = np.exp((z['phi'].min() - z['phi']) / 0.35); w = 0.5 * w / w.sum() + 0.5 / len(w); Z[f] = (z['x'], z['phi'], z['w'] / z['w'].sum() if 'w' in z.files else w, 'wob' in z.files, 'more' in z.files)
    X, P, W, WOB, MORE = Z[f]; rng = np.random.default_rng([seed, i, 95])
    while True:
        a = int(rng.choice(len(X), p=W)); c = X[a][:396].reshape(4, 3, 33).copy(); I = np.r_[1.0, X[a][396:]]; L = gen.lengths(X[a][None])[0]; big = L > 5.5; D = ['m%d(%.2f)' % (a, P[a])]
        sm = np.where(~big)[0]; pair = len(sm) == 2 and np.linalg.norm(c[sm[0]][:, 0] - c[sm[1]][:, 0]) < 0.45
        for _ in range(int(rng.choice([2, 3, 4], p=[0.4, 0.35, 0.25]) if MORE else rng.choice([1, 2], p=[0.6, 0.4]))):
            k = int(rng.integers(4)); grp = list(sm) if pair and k in sm and rng.random() < 0.75 else [k]; op = str(rng.choice(['turn', 'tilt', 'move', 'scale', 'mirror', 'sense', 'large', 'small', 'swap', 'cur', 'ref'], p=[0.17, 0.1, 0.1, 0.05, 0.08, 0.06, 0.14, 0.12, 0.1, 0.04, 0.04]));
            if WOB and rng.random() < 0.35: op = 'wob'
            p = np.mean([c[j][:, 0] for j in grp], 0)
            if op == 'wob':                                                                                                            # smooth random deformation of one coil or of all four
                a_ = np.exp(rng.uniform(np.log(0.03), np.log(0.25))); al = rng.random() < 0.5
                for j in range(4) if al else [k]: d = np.zeros((3, 33)); m = np.repeat(np.arange(1, 7), 2); d[:, 0] = rng.normal(size=3) * 0.5; d[:, 1:13] = rng.normal(size=(3, 12)) / m ** 1.0; c[j] = c[j] + a_ * d
                op += '%.2f%s' % (a_, 'all' if al else '')
            elif op == 'turn': t = np.radians(rng.choice([-1, 1]) * rng.uniform(8, 60)); [c.__setitem__(j, rigid(c[j], rot(sk.EZ, t))) for j in grp]; op += '%d' % round(np.degrees(t))
            elif op == 'tilt': A = rot(rng.normal(size=3), np.radians(rng.uniform(10, 50))); [c.__setitem__(j, rigid(c[j], A, p)) for j in grp]
            elif op == 'move': d = rng.normal(size=3) * 0.2; [c[j].__setitem__((slice(None), 0), c[j][:, 0] + d) for j in grp]
            elif op == 'scale': s = np.exp(rng.choice([-1, 1]) * rng.uniform(0.08, 0.3)); [c.__setitem__(j, rigid(c[j], s * np.eye(3), p)) for j in grp]
            elif op == 'mirror': A = np.diag([1.0, -1, 1]) if rng.random() < 0.5 else np.diag([1.0, 1, -1]); [c.__setitem__(j, rigid(c[j], A)) for j in grp]; [c[j].__setitem__((slice(None), slice(1, None, 2)), -c[j][:, 1::2]) for j in grp]          # mirrored and run through backwards: the turns around the plasma keep their sense
            elif op == 'sense': [c[j].__setitem__((slice(None), slice(1, None, 2)), -c[j][:, 1::2]) for j in grp]
            elif op == 'large':
                b = np.where(big)[0]
                if not len(b): continue
                k = int(rng.choice(b)); g, d = sk.large(rng, rng.uniform(0, np.pi / 2), rng.random() < 0.85); s = np.clip(L[k] / np.linalg.norm(np.roll(g, -1, 0) - g, axis=1).sum(), 0.75, 1.3); m = g.mean(0); c[k] = gen.fit(m + s * (g - m)); op += 'f%.2f' % d[0] if abs(d[1]) > 90 else 'n'
            elif op == 'small':
                if len(sm) < 2: continue
                q = None; s0 = rng.choice([-1, 1]); pr = rng.random() < 0.65
                for n, j in enumerate(sm[:2]): g, q_ = sk.small(rng, q if pr and n == 1 else None); s = s0 * (-1 if rng.random() < 0.85 else 1) if pr and n == 1 else rng.choice([-1, 1]) if n else s0; c[j] = gen.fit(g if s > 0 else g[::-1]); q = q_
                op += 'p' if pr else 's'
            elif op == 'swap':
                b = int(rng.choice(len(X), p=W)); e = X[b][:396].reshape(4, 3, 33); J = np.r_[1.0, X[b][396:]]; Lb = gen.lengths(X[b][None])[0]; sb = np.where(Lb <= 5.5)[0]
                if len(grp) == 2 and len(sb) >= 2:
                    for j, n in zip(grp, sb[:2]): c[j], I[j] = e[n], J[n]
                else: n = int(np.argmin(np.abs(Lb - L[k]) + 0.5 * rng.random(4))); c[k], I[k] = e[n], J[n]
                op += '%d' % b
            elif op == 'cur': j = rng.permutation(4)[:2]; I[j] = I[j[::-1]]
            elif op == 'ref': o = np.r_[k, [j for j in range(4) if j != k]]; c, I, L, big = c[o], I[o] / I[k], L[o], big[o]; sm = np.where(~big)[0]
            D.append(op)
        if len(D) < 2: continue
        x = np.r_[c.ravel(), np.clip(I[1:] / I[0], 0.5, 1.5)]; l = gen.lengths(x[None])[0].sum()
        if np.isfinite(x).all() and l < 29: return x, 'hop %d:%d %s' % (seed, i, '_'.join(D))


if __name__ == '__main__':
    out, pmax = sys.argv[2], float(sys.argv[3]); X, P = [], []
    for f in sorted(glob.glob('/workspace/' + os.environ['MINIMA'])) if os.environ.get('MINIMA') else ['/workspace/runs/th_calib/semi1.npz'] + sorted(glob.glob('/workspace/runs/sm_*/semi.npz')):          # MINIMA=runs/sp_*/semi.npz: other landscape
        z = np.load(f); ok = (z['phi'] < pmax) & (z['viol'] < 3e-3) & (np.isin(z['why'], (2, 3)) if 'why' in z.files else True); X.append(z['x'][ok]); P.append(z['phi'][ok])
    X, P = np.concatenate(X), np.concatenate(P); D = gen.desc(X); R = []
    for i in np.argsort(P):
        if all(gen.ddist(D[i], D[r][None]).min() > 0.05 or abs(P[i] - P[r]) > 0.03 for r in R): R.append(i)
    e = {}
    if len(sys.argv) > 4:
        import gather; lab = np.array(gather.label(X[R])); p = P[R]; w = np.zeros(len(R)); C = sorted(set(lab), key=lambda a: p[lab == a].min()); g = np.array([np.exp((p.min() - p[lab == a].min()) / 0.6) * (sys.argv[4] != 'other' or a != '1,1 1,1 0,0 0,0') for a in C]); g /= g.sum()
        if sys.argv[4] == 'ring': g = np.array([np.exp((p.min() - p[lab == a].min()) / 0.6) * ('0,1' in a or '0,2' in a) for a in C]); g /= g.sum()
        if sys.argv[4] == 'low': g = np.array([{'1,1 1,1 0,0 0,0': 0.65, '1,1 1,0 0,0 0,0': 0.15, '1,2 0,0 0,0 0,0': 0.12, '1,1 0,0 0,0 0,0': 0.08}.get(a, 0.0) for a in C])
        for a, q in zip(C, g): m = lab == a; v = np.exp((p[m].min() - p[m]) / 0.3); w[m] = q * (0.5 * v / v.sum() + 0.5 / m.sum()); print('%-22s %4d minima, best %.3f, weight %.2f' % (a, m.sum(), p[m].min(), q))
        e = dict(w=w)
    if os.environ.get('MORE'): e['more'] = 1                  # MORE=1: two to four changes instead of one or two
    if os.environ.get('WOB'): e['wob'] = 1                    # WOB=1: smooth random deformations as an additional kind of change
    np.savez(out, x=X[R], phi=P[R], **e); print(len(R), 'parents', np.round(P[R][:12], 3)); import time, collections; t = time.time(); M = [make(1, i, out) for i in range(300)]; print('%.1f ms per design' % ((time.time() - t) / 0.3)); [print(m[1], np.round(gen.lengths(m[0][None])[0], 1), np.round(m[0][396:], 2)) for m in M[:12]]

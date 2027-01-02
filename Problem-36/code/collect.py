"""distinct members of one funnel from all archives: collect.py REF.json|REF.npz:i RADIUS DF DMIN NMAX OUT.npz ARCHIVE...   (designs within RADIUS of the reference, F below the best + DF, mutual shape distance > DMIN)
The shape distance is the r.m.s. distance of the coil curves (after matching the parametrisation by arc length), so that different local minima with the same descriptor are kept."""
import os
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_k] = '4'
import sys, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import gen


def shape(x):
    """points equidistant in arc length, starting from the largest radius"""
    c = gen.canon(x)[0][:396].reshape(4, 3, 33); g = np.swapaxes(c @ gen.F0.T, 1, 2); out = []
    for p in g:
        d = np.linalg.norm(np.roll(p, -1, 0) - p, axis=1); s = np.r_[0, np.cumsum(d)]; q = np.vstack([p, p[:1]]); t = np.linspace(0, s[-1], 65)[:-1]; r = np.stack([np.interp(t, s, q[:, k]) for k in range(3)], 1); out.append(r)
    return np.array(out)


def sdist(a, b):
    """largest over the coils of the smallest r.m.s. distance over shifts and orientation"""
    m = 0.0
    for p in a:
        best = 9.0
        for q in b:
            if abs(np.linalg.norm(p.mean(0) - q.mean(0))) > 0.5: continue
            for r in (q, q[::-1]):
                f = np.fft.fft(p, axis=0) * np.conj(np.fft.fft(r, axis=0)); cc = np.fft.ifft(f.sum(1)).real; v = (p ** 2).sum() + (r ** 2).sum() - 2 * cc.max(); best = min(best, np.sqrt(max(v, 0) / len(p)))
        m = max(m, best)
    return m


if __name__ == '__main__':
    ref, rad, dF, dmin, nmax, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    if ref.endswith('.json'): o = json.load(open(ref)); x0 = np.r_[np.array(o['coils']).ravel(), np.array(o['currents'])[1:]]
    else: f, i = ref.split(':'); x0 = np.load(f)['x'][int(i)]
    x0 = gen.canon(x0)[0]; D0 = gen.desc(x0)[0]; X, F, M = [], [], []
    for f in sys.argv[7:]:
        z = np.load(f); m = json.loads(str(z['meta'])) if 'meta' in z else [dict(F=float(a)) for a in z['F']]; ff = np.array([a['F'] for a in m]); k = np.where(np.isfinite(z['x']).all(1))[0]; k = k[gen.ddist(D0, gen.desc(z['x'][k])) < rad]; X += list(z['x'][k]); F += list(ff[k]); M += [dict(F=float(ff[i]), src=m[i].get('src', f), counter=m[i].get('counter', int(i))) for i in k]
    F = np.array(F); o = np.argsort(F); print('members', len(F), 'best', F[o[:3]]); keep, S = [], []
    for i in o:
        if len(keep) >= nmax or F[i] > F[o[0]] + dF: break
        s = shape(X[i])
        if any(sdist(s, t) < dmin for t in S): continue
        keep.append(i); S.append(s)
    np.savez(out, x=np.array([X[i] for i in keep]), meta=json.dumps([M[i] for i in keep])); print('kept', len(keep), 'F', np.round(F[keep], 3))

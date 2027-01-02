"""best designs in which all pairs of the sixteen coils have link number zero (complexity 0; NOT sufficient for unlinked coils, see code/splittest.py), or per complexity: unlinked.py FMAX NMAX FILE.npz...   (GPU, a few ms per design)"""
import os, sys, json, glob
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, linkgpu, fineclass, gen
if __name__ == '__main__':
    fmax, nmax = float(sys.argv[1]), int(sys.argv[2]); X, F, S = [], [], []
    for p in sys.argv[3:]:
        for f in sorted(glob.glob(p)):
            try:
                z = np.load(f); FF = np.asarray(z['F']) if 'F' in z.files else np.array([m['F'] for m in json.loads(str(z['meta'] if 'meta' in z.files else z['rows']))])
                k = np.isfinite(FF) & (FF < fmax) & np.isfinite(z['x']).all(1)
            except Exception as e: print('skip', f, repr(e)[:80]); continue
            X.append(z['x'][k]); F.append(FF[k]); S += [f] * int(k.sum())
    X, F = np.concatenate(X), np.concatenate(F); T = linkgpu.complexity(X); print(len(X), 'designs; complexity: count, best F'); 
    for t in np.unique(T): print('%4d %7d %8.3f' % (t, (T == t).sum(), F[T == t].min()))
    i = np.flatnonzero(T == 0); i = i[np.argsort(F[i])]; seen = []; W = fineclass.windings(X[i[:4000]])
    for a, j in enumerate(i[:4000]):
        d = gen.desc(X[j])[0]
        if seen and gen.ddist(d, np.array(seen)).min() < 0.3: continue
        seen.append(d); print('F %8.3f  %-26s lengths %s cur %s  %s' % (F[j], fineclass.label(W[a]), np.round(np.sort(gen.lengths(X[j][None])[0])[::-1], 2), np.round(np.r_[1, X[j][396:]], 2), S[j]))
        if len(seen) >= nmax: break
    np.savez('analysis/unlinked.npz', x=X[i[:4000]], F=F[i[:4000]])

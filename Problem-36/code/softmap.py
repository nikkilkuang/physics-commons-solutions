"""collect the best designs of a relaxed run (archive + exports) into the format of restore2.py: softmap.py RUN OUT.npz"""
import sys, glob, json, numpy as np
r, out = sys.argv[1:3]; X, F = [], []
for f in sorted(glob.glob(r + '/export_*.npz')) + [r + '/archive.npz']: z = np.load(f); X.append(z['x']); F += [m['F'] for m in json.loads(str(z['meta']))]
X = np.concatenate(X); F = np.array(F); o = np.argsort(F)[:3000]; np.savez(out, xg=X[o], Fg=F[o], xc=X[:0], Fc=F[:0]); print(len(o), np.round(F[o[:5]], 3))

"""distinct good designs of several runs as parents for the surgery founders of evo9: elite.py OUT.npz FMAX RHO FILE...   (npz with x and meta/F/rows; best first, mutual descriptor distance > RHO)"""
import os
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_k] = '4'
import sys, json, glob, collections, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import gen
out, fmax, rho = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); X, F = [], []
for pat in sys.argv[4:]:
    for f in sorted(glob.glob(pat)):
        z = np.load(f); f0 = z['F'] if 'F' in z else np.array([a['F'] for a in json.loads(str(z['meta'] if 'meta' in z else z['rows']))])
        if not len(f0): continue
        k = np.where(np.isfinite(z['x']).all(1) & (f0 < fmax))[0]; X.append(z['x'][k]); F.append(f0[k])
X, F = np.concatenate(X), np.concatenate(F); o = np.argsort(F); X, F = X[o], F[o]; D = gen.desc(X); S = np.sort(D[:, :, 0], 1); keep = []; SK = np.zeros_like(S)
for i in range(len(F)):
    q = np.where(np.abs(SK[:len(keep)] - S[i]).max(1) < rho)[0]
    if len(q) and gen.ddist(D[i], D[np.array(keep)[q]]).min() < rho: continue
    SK[len(keep)] = S[i]; keep.append(i)
np.savez(out, x=X[keep], F=F[keep]); K = [gen.canon(x)[1] for x in X[keep]]; print(len(F), '->', len(keep), collections.Counter(K).most_common(8))
for k, _ in collections.Counter(K).most_common(6): print(k, np.round(F[keep][np.array(K) == k][:6], 2))

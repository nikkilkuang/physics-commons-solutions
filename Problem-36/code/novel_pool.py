"""start pool for the deep descents of the novelty search: novel_pool.py RUN OUTPREFIX ROUND FMAX NMAX
distinct designs (descriptor distance above 0.06) of RUN/shard_*.npz with F < FMAX that no earlier round has used (OUTPREFIX<k>/pool.npz, k < ROUND), best first -> OUTPREFIX<ROUND>/pool.npz (x, F, src)"""
import os, sys, json, glob
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.environ['JAX_PLATFORMS'] = 'cpu'
import numpy as np, gen
run, pre, k, fmax, nmax = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]); X, F, S = [], [], []; old = set(); DO = np.zeros((0, 4, 5))
for j in range(k):
    f = '%s%d/pool.npz' % (pre, j)
    if os.path.exists(f): z = np.load(f); old |= set(z['src'].tolist()); DO = np.concatenate([DO, gen.desc(z['x'])]) if len(z['x']) else DO
for f in sorted(glob.glob(run + '/shard_*.npz')):
    z = np.load(f); R = json.loads(str(z['rows'])); x = z['x']
    for i, r in enumerate(R[:len(x)]):
        s = '%s:%d' % (run, r['counter'])
        if r['F'] < fmax and s not in old and np.isfinite(x[i]).all(): X.append(x[i]); F.append(r['F']); S.append(s)
X, F, S = np.array(X), np.array(F), np.array(S); o = np.argsort(F); keep = []; D = gen.desc(X) if len(X) else None
for i in o:
    if len(keep) >= nmax: break
    if keep and gen.ddist(D[i], D[keep]).min() < 0.06: continue
    if len(DO) and gen.ddist(D[i], DO).min() < 0.03: continue
    keep.append(i)
os.makedirs('%s%d' % (pre, k), exist_ok=True); np.savez('%s%d/pool.npz' % (pre, k), x=X[keep], F=F[keep], src=S[keep]); print(len(F), 'designs below', fmax, '->', len(keep), 'in the pool', np.round(F[keep][:5], 2))

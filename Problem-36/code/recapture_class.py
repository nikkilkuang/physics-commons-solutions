"""completeness of the list of deep ghost funnels, separately for every combination of coil types: recapture_class.py DF RHO OUT.json RUN...
For every combination: funnels within DF of its best ghost design, number of independent clans that reached each (a clan = everything that descends from one random founder), Good-Turing probability of a new funnel at the next hit."""
import os
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_k] = '4'
import sys, json, glob, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import gen, fineclass
df, rho = float(sys.argv[1]), float(sys.argv[2]); X, F, C = [], [], []; TRUE = bool(os.environ.get('TRUE'))              # TRUE=1: designs at the true limits instead of ghost designs
for r in sys.argv[4:]:
    allg = r.split('/')[-1].startswith('ghost_')
    for f in sorted(glob.glob(r + '/shard_*.npz')):
        z = np.load(f); M = json.loads(str(z['rows'])); x = z['x']; g = np.array([m['F'] for m in M]); k = np.where((g < -20.3) & np.array([bool(allg or m.get('gh')) != TRUE for m in M]) & np.isfinite(x).all(1))[0]
        for i in k: m = M[i]; c = m.get('clan'); c = c if c is not None else (int(m['fam']) // 100000 if isinstance(m['fam'], int) else -int(m['counter'])); C.append((r, c))
        X.append(x[k]); F.append(g[k])
X, F = np.concatenate(X), np.concatenate(F); L = np.array([fineclass.label(w) for w in np.concatenate([fineclass.windings_fast(X[i:i + 4000]) for i in range(0, len(X), 4000)])]); D = np.concatenate([gen.desc(X[i:i + 4000]) for i in range(0, len(X), 4000)]); out = {}
print('%d ghost designs below -20.3 of %d clans' % (len(X), len(set(C)))); print('%-24s %8s %7s %6s | funnels within %.1f of the best: number, hits, hit once, P(new) | clans on the deepest funnels' % ('combination', 'best F_g', 'designs', 'clans', df))
for l in sorted(set(L), key=lambda l: F[L == l].min()):
    k = np.where(L == l)[0]; b = F[k].min(); q = k[F[k] < b + df]; q = q[np.argsort(F[q])]; left = list(q); K = []
    while left:
        i = left[0]; d = gen.ddist(D[i], D[left]); K.append((float(F[i]), len({C[j] for j, v in zip(left, d) if v < rho}))); left = [j for j, v in zip(left, d) if v >= rho]
    n = np.array([a[1] for a in K]); out[l] = dict(best=float(b), designs=len(k), clans=len({C[j] for j in k}), funnels=K[:60], n=len(K), hits=int(n.sum()), once=int((n == 1).sum()))
    print('%-24s %8.2f %7d %6d | %4d %5d %5d  %.2f | %s' % (l, b, len(k), len({C[j] for j in k}), len(K), n.sum(), (n == 1).sum(), (n == 1).sum() / n.sum(), ' '.join('%.2f:%d' % a for a in K[:9])))
    if len(out) >= 24: break
json.dump(out, open(sys.argv[3], 'w'))

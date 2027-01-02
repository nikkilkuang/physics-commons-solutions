"""how did the deepest designs of an independent run look when their lineage was young?  usage: youth.py RUNDIR [n] : F along the lineage of the best member of the n deepest funnels (first ancestor = random start)"""
import sys, json, glob, numpy as np
sys.path.insert(0, '/workspace/code'); import gen
run = sys.argv[1].rstrip('/'); n = int(sys.argv[2]) if len(sys.argv) > 2 else 12; R, X = [], []
for f in sorted(glob.glob(run + '/shard_*.npz')):
    z = np.load(f); r = json.loads(str(z['rows'])); R += r; X.append(z['x'])
X = np.concatenate(X); F = np.array([r['F'] for r in R]); by = {}
for i, r in enumerate(R):
    c = r['counter']
    if c not in by or F[i] < F[by[c]]: by[c] = i
ok = np.isfinite(X).all(1); o = [i for i in np.argsort(F) if ok[i]][:4000]; D = gen.desc(X[o]); keep = []
for k, i in enumerate(o):
    if not keep or gen.ddist(D[k], D[[q for q, _ in keep]]).min() > 0.45: keep.append((k, i))
    if len(keep) >= n: break
src = lambda p: p[0].split('/')[-1] == run.split('/')[-1]
for k, i in keep:
    path = [i]; 
    while True:
        p = R[path[-1]]['par']; q = by.get(p[0][1]) if p and p[0][0].rstrip('/') == run else None
        if q is None or q in path: break
        path.append(q)
    a = path[::-1]; r0 = R[a[0]]; fs = [round(float(F[j]), 1) for j in a]
    print('F %.3f %s gen %d first %s/%s F0 %.2f counter %d->%d  %s' % (F[i], '-'.join('%.1f' % v for v in np.sort(gen.desc(X[i:i + 1])[0][:, 0])[::-1]), len(a), r0['op'], r0['fam'], F[a[0]], r0['counter'], R[i]['counter'], fs if len(fs) < 26 else fs[:16] + ['..'] + fs[-6:]))

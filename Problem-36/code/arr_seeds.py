"""seeds for the arrangement search: the best designs of every (link signature, shape cluster): arr_seeds.py OUT.npz FMAX RHO NPER FILE...   (true designs only; npz with x and meta / rows / F)"""
import os, sys, json, glob, time
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, evo11, gen
out, fmax, rho, nper = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]); X, F, S = [], [], []
for p in sys.argv[5:]:
    for f in sorted(glob.glob(p)):
        z = np.load(f); M = json.loads(str(z['meta'] if 'meta' in z.files else z['rows'])) if 'F' not in z.files else [dict(F=float(a)) for a in z['F']]
        x = z['x']; fin = np.isfinite(x).all(1) if len(x) else []; k = [i for i, m in enumerate(M) if m['F'] < fmax and not m.get('gh') and fin[i]]
        if k: X.append(x[k]); F += [M[i]['F'] for i in k]; S += [(M[i].get('src', f), int(M[i].get('counter', i))) for i in k]
t0 = time.time(); X, F = np.concatenate(X), np.array(F); o = np.argsort(F, kind='stable'); X, F, S = X[o], F[o], [S[i] for i in o]; _, u = np.unique(np.round(X[:, :12], 6), axis=0, return_index=True); u.sort(); X, F, S = X[u], F[u], [S[i] for i in u]; print(len(o), 'designs,', len(u), 'different', flush=True); T = evo11.code(X); print('codes %.0f s' % (time.time() - t0), flush=True); C = [gen.canon(x) for x in X]; X = np.array([c[0] for c in C]); D = gen.desc(X); print(len(F), 'designs', len(set(T)), 'signatures %.0f s' % (time.time() - t0), flush=True)
cur = np.concatenate([np.ones((len(X), 1)), X[:, 396:]], 1); keep = []
for t in np.unique(T):
    q = np.where(T == t)[0]; cen, cnt = [], []
    for i in q:
        l = np.array([int(v) for v in C[i][1].split(',')])
        if cur[i].max() > 1.4958 * abs(l @ cur[i]) * 1.003: continue                        # 2 MA rule
        if cen: d = gen.ddist(D[i], D[cen]); j = int(d.argmin())
        if not cen or d[j] > rho: cen.append(i); cnt.append(1); keep.append(i)
        elif cnt[j] < nper and d[j] > 0.03: cnt[j] += 1; keep.append(i)
keep = np.array(sorted(keep)); np.savez(out, x=X[keep], meta=json.dumps([dict(F=float(F[i]), src=S[i][0], counter=S[i][1], niche=C[i][1] + '|0') for i in keep])); print(len(keep), 'seeds; below -22: %d, below -22.4: %d' % ((F[keep] < -22).sum(), (F[keep] < -22.4).sum()))

"""how much effort has every known true funnel received?  maturity.py FMAX RHO OUT.npz RUN...
All designs at the true limits of the archives and shards of the runs are assigned to funnels (greedy in F, radius RHO in descriptor distance); effort = number of children in the shards / archives whose
result fell into the funnel (every child that beat its parent or was new is in a shard) and, where the run kept clans, the largest number of children of a clan funnel at that place."""
import os
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_k] = '4'
import sys, json, glob, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import gen
fmax, rho, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]; X, F, S, TT = [], [], [], []; t0 = time.time()
for r in sys.argv[4:]:
    st = json.load(open(r + '/state.json')); fu = st.get('funnels', {}); n = 0
    for f in sorted(glob.glob(r + '/archive.npz')) + sorted(glob.glob(r + '/shard_*.npz')):
        z = np.load(f); M = json.loads(str(z['meta'] if 'meta' in z.files else z['rows'])); FF = np.array([m['F'] for m in M]); gh = np.array([bool(m.get('gh')) for m in M]); k = np.where((FF < fmax) & ~gh)[0]
        if not len(k): continue
        x = z['x'][k]; ok = np.isfinite(x).all(1); k = k[ok]; X.append(x[ok]); F.append(FF[k]); S += [r] * len(k); TT.append([float((fu.get(str(M[i].get('fid'))) or [0])[0]) if 'archive' in f else 0.0 for i in k]); n += len(k)
    print(r, n, '%.0f s' % (time.time() - t0), flush=True)
X, F, TT, S = np.concatenate(X), np.concatenate(F), np.concatenate(TT), np.array(S)
print(len(X), 'designs'); D = np.concatenate([gen.desc(np.array([gen.canon(x)[0] for x in X[i:i + 2000]])) for i in range(0, len(X), 2000)]); srt = np.sort(D[:, :, 0], 1)
left = np.argsort(F); C, n, tm, runs, fw = [], [], [], [], []
while len(left):
    i = left[0]; c = np.abs(srt[left] - srt[i]).max(1) < rho; near = np.zeros(len(left), bool); w = np.where(c)[0]; near[w] = gen.ddist(D[i], D[left[w]]) < rho; near[0] = True; m = left[near]
    C.append(i); n.append(len(m)); tm.append(TT[m].max()); runs.append(len(set(S[m]))); fw.append(F[m][-1]); left = left[~near]
C = np.array(C); print(len(C), 'funnels, %.0f s' % (time.time() - t0)); np.savez(out, x=X[C], F=F[C], D=D[C], n=np.array(n), tm=np.array(tm), runs=np.array(runs))
b = np.arange(np.floor(F.min() * 5) / 5, fmax, 0.1)
for a in b:
    q = (F[C] >= a) & (F[C] < a + 0.1)
    if q.any(): print('F %.1f..%.1f  funnels %4d  children recorded: median %5d, share with < 20: %.2f; most children in one clan funnel: median %4d, share < 60: %.2f' % (a, a + 0.1, q.sum(), np.median(np.array(n)[q]), (np.array(n)[q] < 20).mean(), np.median(np.array(tm)[q]), (np.array(tm)[q] < 60).mean()))

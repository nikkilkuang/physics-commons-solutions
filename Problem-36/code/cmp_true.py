"""compare the true designs of staged runs with everything known: cmp_true.py RUN[,RUN] [n] [Fmax]"""
import os
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_k] = '4'
import sys, json, glob, numpy as np
sys.path.insert(0, '/workspace/code'); import gen
n = int(sys.argv[2]) if len(sys.argv) > 2 else 25; fmax = float(sys.argv[3]) if len(sys.argv) > 3 else -21.7; cache = '/workspace/analysis/known_true.npz'
if not os.path.exists(cache):
    X, F = [], []
    for r in ['pool_r', 'ban_d', 'roll_a', 'roll_g', 'true_a', 'nov_a/i9201', 'rest_c', 'int_c/i2201', 'down_L24085', 'stage_a', 'stage_b', 'stage_c']:
        f = '/workspace/runs/%s/archive.npz' % r
        if not os.path.exists(f): continue
        z = np.load(f); f0 = np.array([a['F'] for a in json.loads(str(z['meta']))]); ok = np.isfinite(z['x']).all(1) & (f0 < -21.2); X.append(z['x'][ok]); F.append(f0[ok])
    X = np.concatenate(X); F = np.concatenate(F); D = gen.desc(X); o = np.argsort(F); keep = np.zeros(len(F), int); nk = 0; S = np.sort(D[:, :, 0], 1); SK = np.zeros_like(S)
    for i in o:
        q = np.where(np.abs(SK[:nk] - S[i]).max(1) < 0.05)[0]
        if not len(q) or gen.ddist(D[i], D[keep[q]]).min() > 0.05: keep[nk] = i; SK[nk] = S[i]; nk += 1
    keep = keep[:nk]
    np.savez(cache, D=D[keep], F=F[keep], x=X[keep]); print('known designs', len(keep))
z = np.load(cache); DK, FK = z['D'], z['F']; SK = np.sort(DK[:, :, 0], 1)
A = []
for run in sys.argv[1].split(','):
    z = np.load('/workspace/runs/%s/archive.npz' % run); m = json.loads(str(z['meta'])); best = {}
    for i, a in enumerate(m):
        a.setdefault('fid', 100000 * i)
        if a['F'] < fmax and (a['fid'] not in best or a['F'] < m[best[a['fid']]]['F']): best[a['fid']] = i
    A += [(m[i]['F'], z['x'][i], m[i]['niche'], run[-1] + str(m[i]['fid'] // 100000)) for i in best.values()]
A.sort(key=lambda a: a[0]); D = gen.desc(np.array([a[1] for a in A])); left = list(range(len(A))); shown = 0; print('funnels below %.1f: %d' % (fmax, len(A)))
while left and shown < n:
    i = left[0]; d = gen.ddist(D[i], D[left]); mem = [j for j, v in zip(left, d) if v < 0.2]; left = [j for j in left if j not in set(mem)]; k = np.where(np.abs(SK - np.sort(D[i][:, 0])).max(1) < 0.45)[0]; dk = gen.ddist(D[i], DK[k]) if len(k) else np.array([9.0]); b = k[dk < 0.3] if len(k) else []
    print('F %.3f %s %s clans %d | nearest known %.2f; best known within 0.3: %s' % (A[i][0], np.round(np.sort(D[i][:, 0])[::-1], 2), A[i][2], len({A[j][3] for j in mem}), dk.min(), '%.2f' % FK[b].min() if len(b) else 'NONE -> new'), sorted({A[j][3] for j in mem})[:12]); shown += 1

"""how completely has a ghost clan search covered the deep funnels?  coverage.py RUN[,RUN..] [Fmax]: clusters of the exported designs, number of independent clans that reached each cluster"""
import sys, json, glob, numpy as np
sys.path.insert(0, '/workspace/code'); import gen
fmax = float(sys.argv[2]) if len(sys.argv) > 2 else -22.0; X, M = [], []
for r in sys.argv[1].split(','):
    for f in sorted(glob.glob(r + '/export_*.npz')): z = np.load(f); m = json.loads(str(z['meta'])); X.append(z['x']); M += [dict(a, clan=r + ':%d' % a['clan']) for a in m]
X = np.concatenate(X); F = np.array([m['F'] for m in M]); k = np.where(F < fmax + 0.6)[0]; X, F, M = X[k], F[k], [M[i] for i in k]; D = gen.desc(X); left = np.argsort(F).tolist(); out = []
while left:
    i = left[0]; d = gen.ddist(D[i], D[left]); mem = [j for j, v in zip(left, d) if v < 0.2]; left = [j for j in left if j not in set(mem)]
    if F[i] > fmax: break
    out.append((F[i], len({M[j]['clan'] for j in mem}), len({M[j]['clan'] for j in mem if F[j] < F[i] + 0.15}), np.round(np.sort(D[i][:, 0])[::-1], 2).tolist(), M[i]['niche']))
for o in out[:40]: print('F_g %.2f  clans that came near %3d, within 0.15 of its best %3d  lengths %s  %s' % o)
n = np.array([o[1] for o in out]); f1, f2 = (n == 1).sum(), (n == 2).sum(); print('clusters below %.1f: %d; reached by one clan only %d, by two %d; Chao estimate of the unseen ones %.1f' % (fmax, len(n), f1, f2, f1 * (f1 - 1) / (2 * (f2 + 1))))

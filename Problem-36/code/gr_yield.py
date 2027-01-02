"""yield of the ghost step of a ghostramp run against the rank of the start design in the pool: gr_yield.py OUT POOL.npz"""
import sys, json, glob, numpy as np, collections
out, pool = sys.argv[1:3]; z = np.load(pool); F = z['F']; cls = z['group']; R = []
for f in glob.glob(out + '/log_*.jsonl'): R += [r for r in map(json.loads, open(f)) if r['ph'] == 'g']
I = np.array([int(r['job'][1:]) for r in R]); P = np.array([r['phi'] for r in R]); N = np.array([r['its'] for r in R]); W = np.array([r['why'] for r in R]); print(len(R), 'of', len(F), 'starts done')
e = np.r_[0, 250, 500, 1000, 1500, 2000, 3000, 4000, 6000, 8000, 12000, 16000, 20000, 24000, len(F)]
for a, b in zip(e[:-1], e[1:]):
    m = (I >= a) & (I < b)
    if m.any(): print('%5d-%5d  F %.2f..%.2f  done %5d  cut at 60: %4.0f %%, at 120: %4.0f %%, at 200: %4.0f %%  known %4d  new %3d  lowest %.3f  | lowest ghost value of starts cut: %.2f' % (a, b, F[a], F[b - 1], m.sum(), 100 * np.mean(N[m] == 60), 100 * np.mean(N[m] == 120), 100 * np.mean(N[m] == 200), (W[m] == 'known').sum(), (W[m] == 'new').sum(), P[m].min(), P[m & (W == 'cut')].min() if (m & (W == 'cut')).any() else 0))
C = collections.defaultdict(list)
for i, p, w in zip(I, P, W): C[str(cls[i])].append((p, w))
print('%-26s %6s %6s %5s %5s %8s' % ('class', 'pool', 'done', 'known', 'new', 'lowest'))
for c, n in collections.Counter(map(str, cls)).most_common(): v = C.get(c, []); print('%-26s %6d %6d %5d %5d %8s' % (c, n, len(v), sum(w == 'known' for _, w in v), sum(w == 'new' for _, w in v), '%.3f' % min(p for p, _ in v) if v else '-'))

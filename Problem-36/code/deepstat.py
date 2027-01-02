"""summary of a deepsearch run: deepstat.py OUT [N]  (best designs, reasons, distribution of the finished values per group, families by descriptor distance)"""
import os, sys, json, glob, collections
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '2')
os.environ['JAX_PLATFORMS'] = 'cpu'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen
def load(out):
    R, X = [], []
    for f in sorted(glob.glob(out + '/res_*.jsonl')):
        L = [json.loads(l) for l in open(f)]; p = f.replace('res_', 'fin_')[:-6] + '_'; k = 0; x = []
        while os.path.exists(p + '%d.npz' % k): x.append(np.load(p + '%d.npz' % k)['x']); k += 1
        x = np.concatenate(x) if x else np.zeros((0, 399)); m = min(len(L), len(x)); R += L[:m]; X.append(x[:m])
    return R, np.concatenate(X)
if __name__ == '__main__':
    R, X = load(sys.argv[1]); n = int(sys.argv[2]) if len(sys.argv) > 2 else 15; v = np.array([r.get('phi', np.log(r['J']) + 2 * min(r['viol'], 1)) for r in R]); print('finished', len(R), dict(collections.Counter(r['why'] for r in R)), 'iterations', sum(r['its'] for r in R)); G = np.array([r['group'] for r in R])
    for g in sorted(set(G)):
        i = np.where(G == g)[0]; i = i[np.argsort(v[i])]; D = gen.desc(X[i]); keep = []; cnt = []
        for a in range(len(i)):
            if R[i[a]]['its'] < 300: continue
            d = gen.ddist(D[a], D[np.array(keep)]) if keep else np.array([9.0]); k = int(np.argmin(d))
            if d[k] < 0.03: cnt[k] += 1
            elif len(keep) < n: keep.append(a); cnt.append(1)
        print('== %s: %d finished, %d beyond 300 its; families (descriptor distance 0.03):' % (g, len(i), sum(R[k]['its'] >= 300 for k in i)))
        for a, c in zip(keep, cnt): r = R[i[a]]; L = gen.lengths(X[i[a]][None])[0]; o = np.argsort(-L); print('   J %.5e viol %.0e x%-3d #%d %s its %d %s gain %.1e  lengths %s currents %s' % (r['J'], r['viol'], c, r['id'], r['src'], r['its'], r['why'], r['gain'], np.round(L[o], 2), np.round(np.r_[1, X[i[a]][396:]][o], 2)))

"""best F per class of plasma-linking numbers over all shards of the given run directories (only designs admissible under the 2 MA rule):
classes.py FMAX DIR [DIR ...]"""
import sys, glob, json, collections, os
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '1')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen
fmax = float(sys.argv[1]); best = {}; cnt = collections.Counter(); seen = set(); bad = 0
for d in sys.argv[2:]:
    for f in sorted(glob.glob(d + '/**/shard_*.npz', recursive=True)):
        try: z = np.load(f); R = json.loads(str(z['rows'])); X = z['x']
        except Exception as e: print(f, e); continue
        for r, x in zip(R, X):
            if r['F'] > fmax: continue
            c = x[:396].reshape(4, 3, 33); g = np.swapaxes(c @ gen.Q0.T, 1, 2); cur = np.r_[1.0, x[396:]]; lk = np.round(gen.linking(g, gen.AXC)).astype(int); s = lk @ cur
            if s < 0: lk = -lk; s = -s
            k = ','.join(str(int(v)) for v in sorted(lk.tolist(), reverse=True))
            if cur.max() > 1.4958 * s * 1.002: bad += 1; continue
            cnt[k] += 1
            if k not in best or r['F'] < best[k][0]: best[k] = (r['F'], f, r['counter'], np.round(gen.lengths(x[None])[0], 2).tolist(), np.round(cur, 3).tolist())
print('inadmissible currents:', bad)
for k, v in sorted(best.items(), key=lambda t: t[1][0]): print('%-12s F %.3f n %6d  %s #%d L %s I %s' % (k, v[0], cnt[k], v[1], v[2], v[3], v[4]))

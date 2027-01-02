import sys, os, glob, json
os.environ['CUDA_VISIBLE_DEVICES'] = ''
sys.path.insert(0, 'code')
import numpy as np, coilbase as cb, topo
n = int(sys.argv[1]); by = {}
for d in sys.argv[2:]:
    for f in sorted(glob.glob(d + '/shard_*.npz')):
        try: z = np.load(f)
        except Exception: continue
        rr = json.loads(str(z['rows'])); X = z['x']
        for r, x in zip(rr, X): by.setdefault(r['fam'], []).append((r['F'], r, x))
for fam, rows in by.items():
    rows.sort(key=lambda t: t[0])
    print('=====', fam, len(rows), 'quantiles', np.round(np.quantile([r[0] for r in rows], [0.01, .05, .1, .25, .5]), 2))
    for F, r, x in rows[:n]:
        c = x[:396].reshape(4, 3, 33); cur = np.concatenate([[1], x[396:]])
        ds = topo.describe(c, cur)
        print('%.3f %.2e' % (F, r['J']), r['fam'], r['counter'], ' '.join('%s=%s' % (k, ds[k]) for k in ('L', 'cur', 'axis', 'links', 'phi_out', 'phi_in', 'Rin', 'Rout')), 'tr', [r['trace'][i] for i in (2, 5, 9, 15)])

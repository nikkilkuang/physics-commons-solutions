import sys, os, glob, json
os.environ['CUDA_VISIBLE_DEVICES'] = ''
sys.path.insert(0, 'code')
import numpy as np, coilbase as cb, topo
rows = []
for d in sys.argv[2:]:
    for f in sorted(glob.glob(d + '/shard_*.npz')):
        try: z = np.load(f)
        except Exception: continue
        rr = json.loads(str(z['rows'])); X = z['x']
        for r, x in zip(rr, X): rows.append((r['F'], r, x, d))
rows.sort(key=lambda t: t[0])
print(len(rows), 'finished')
from collections import Counter
print(Counter(r[1]['fam'] for r in rows))
for F, r, x, d in rows[:int(sys.argv[1])]:
    c = x[:396].reshape(4, 3, 33); cur = np.concatenate([[1], x[396:]])
    ds = topo.describe(c, cur)
    print('%.3f %.2e' % (F, r['J']), r['fam'], r['counter'], ' '.join('%s=%s' % (k, v) for k, v in ds.items()), 'tr', [r['trace'][i] for i in (2, 5, 9, 15)])

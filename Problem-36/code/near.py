"""are the best funnels of run A known in run B?  near.py A/archive.npz B/archive.npz [n]: descriptor distance of the best member of the n deepest funnels of A to the designs of B"""
import os, sys, json
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '1')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen
def load(f): z = np.load(f); M = json.loads(str(z['meta'])); return z['x'], M, np.array([m['F'] for m in M]), gen.desc(z['x'])
Xa, Ma, Fa, Da = load(sys.argv[1]); Xb, Mb, Fb, Db = load(sys.argv[2]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 10; seen = set()
for i in np.argsort(Fa):
    if Ma[i]['fid'] in seen: continue
    seen.add(Ma[i]['fid']); d = gen.ddist(Da[i], Db); k = np.where(d < 0.45)[0]; j = int(d.argmin())
    print('%-12s F %.3f L %-28s nearest d %.2f (F %.3f); best within 0.45: %s' % (Ma[i]['niche'], Fa[i], np.round(np.sort(Da[i][:, 0])[::-1], 2).tolist(), d[j], Fb[j], '%.3f' % Fb[k].min() if len(k) else 'none: new'))
    if len(seen) >= n: break

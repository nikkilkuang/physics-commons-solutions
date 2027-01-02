"""hand the best members of the n deepest funnels of a run over to another run while that one is running: inject.py FROM/archive.npz TO_DIR [n] [per funnel]"""
import sys, json, os
import numpy as np
z = np.load(sys.argv[1]); M = json.loads(str(z['meta'])); n = int(sys.argv[3]) if len(sys.argv) > 3 else 40; per = int(sys.argv[4]) if len(sys.argv) > 4 else 2; cnt = {}; L = []
for i in np.argsort([m['F'] for m in M]):
    k = M[i].get('fid', M[i].get('niche'))
    if k not in cnt and len(cnt) >= n: continue
    if cnt.get(k, 0) >= per: continue
    cnt[k] = cnt.get(k, 0) + 1; L.append(dict(F=M[i]['F'], x=z['x'][i].tolist(), src=M[i]['src'], counter=M[i]['counter']))
p = sys.argv[2] + '/inject.json'
if os.path.exists(p): L = json.load(open(p)) + L
json.dump(L, open(p + '.tmp', 'w')); os.replace(p + '.tmp', p); print('handed over', len(L), 'designs')

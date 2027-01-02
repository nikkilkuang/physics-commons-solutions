"""which changes of semi_hop.py lead to new minima?  hop_ops.py PHIMAX [COIL TYPES]: for every operation the number of passed designs that were followed, of hits in minima known before the round, and of new minima below PHIMAX (runs/sm_k*/)"""
import os, sys, glob, re, collections
os.environ['JAX_PLATFORMS'] = 'cpu'; os.environ.setdefault('OPENBLAS_NUM_THREADS', '2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gather
cut = float(sys.argv[1]); kind = sys.argv[2] if len(sys.argv) > 2 else ''; C = collections.defaultdict(lambda: [0, 0, 0, 0])
for f in sorted(glob.glob('/workspace/runs/sm_k*/semi.npz')):
    z, p = np.load(f), np.load(f.replace('semi.npz', 'pool.npz'))
    lab = gather.label(z['x'])
    for i, k in enumerate(p['kind']):
        if not str(k).startswith('m') or kind and lab[i] != kind: continue
        ops = [re.sub(r'[-\d.]+', '', o) for o in str(k).split('_')[1:]]; ops = [{'largef': 'large', 'largen': 'large', 'smallp': 'small', 'smalls': 'small'}.get(o, o) for o in ops]; g = z['why'][i] == 3 and z['phi'][i] < cut
        for o in (ops if len(ops) == 1 else ['+'.join(sorted(ops))] + ['(%s in a pair)' % q for q in ops]): C[o][0] += 1; C[o][1] += z['why'][i] == 1; C[o][2] += g; C[o][3] += z['why'][i] == 0
for o, v in sorted(C.items(), key=lambda q: -q[1][2] / max(q[1][0], 30)): print('%-28s followed %4d  known %4d  cut %4d  new below %.2f: %3d' % (o, v[0], v[1], v[3], cut, v[2])) if v[0] >= 15 else None

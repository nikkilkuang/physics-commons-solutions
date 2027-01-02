"""parents for the hop search at the true limits: all different end designs of the long descents (descriptor distance above 0.05) below PHIMAX -> OUTDIR/gmin_0.npz, .jsonl:  true_seed.py OUTDIR PHIMAX"""
import os, sys, glob, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen, deepstat
out, pmax = sys.argv[1], float(sys.argv[2]); os.makedirs(out, exist_ok=True); A = []
for d in ('runs/deep_d', 'runs/deep_e', 'runs/rc_d'): R, X = deepstat.load(d); A += [(r['phi'], x, '%s:%d' % (d, r['id'])) for r, x in zip(R, X) if r['phi'] < pmax and r['viol'] < 1e-3]
for d in ('runs/hop_b', 'runs/hop_t', 'runs/gr_a', 'runs/rc_a'):
    for f in sorted(glob.glob(d + '/min_*.npz')): z = np.load(f); r = f.split('min_')[-1][:-4]; A += [(float(p), x, '%s:%s:%d' % (d, r, k)) for k, (x, p) in enumerate(zip(z['x'], z['phi'])) if p < pmax]
A.sort(key=lambda a: a[0]); D = gen.desc(np.array([a[1] for a in A])); keep = []
for i in range(len(A)):
    if not keep or gen.ddist(D[i], D[np.array(keep)]).min() > 0.05: keep.append(i)
np.savez(out + '/gmin_0.npz', x=np.array([A[i][1] for i in keep]), phi=np.array([A[i][0] for i in keep])); open(out + '/gmin_0.jsonl', 'w').write(''.join(json.dumps(dict(id='0:%d' % k, phi=A[i][0], src=A[i][2])) + '\n' for k, i in enumerate(keep))); print(len(A), 'designs,', len(keep), 'kept', np.round([A[i][0] for i in keep[:12]], 3))

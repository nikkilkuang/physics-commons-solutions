"""closed designs of the slow closings whose ancestry is complete back to a random start design: start list for basin hopping with a completely documented origin.   full_ancestry.py OUT.npz PHIMAX DIR[,DIR]
(x, phi, src, steps, root)"""
import os, sys, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.environ['JAX_PLATFORMS'] = 'cpu'
import numpy as np, lineage7
out, pmax, dirs = sys.argv[1], float(sys.argv[2]), sys.argv[3].split(','); X, P, S, N, R = [], [], [], [], []
for d in dirs:
    for f in sorted(glob.glob(d + '/min_*.jsonl')):
        r = f.split('min_')[-1][:-6]; z = np.load(f[:-5] + 'npz')
        for k, l in enumerate(open(f)):
            m = json.loads(l)
            if not (-22.9 < m['phi'] < pmax and m['viol'] < 3e-3): continue
            t = '%s:%s:%d' % (d, r, k)
            try: L, full = lineage7.trace(t)
            except Exception as e: print(t, repr(e)[:100]); continue
            if full and L[-1].get('text', '').find('random') > 0: X.append(z['x'][k]); P.append(m['phi']); S.append(t); N.append(len(L)); R.append(L[-1]['tag'])
o = np.argsort(P); np.savez(out, x=np.array(X)[o], phi=np.array(P)[o], src=np.array(S)[o], steps=np.array(N)[o], root=np.array(R)[o]); print(len(o), 'designs,', len(set(R)), 'different random starts'); [print('%.5f %s  %d steps, root %s' % (P[i], S[i], N[i], R[i])) for i in o[:40]]

"""parents for the hop search among designs with a coil in the opposite sense: best different ghost designs of an evolution run, written as a list of ghost minima:  neg_parents.py OUTDIR N FMAX EVODIR [EVODIR...]"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.environ['JAX_PLATFORMS'] = 'cpu'
import numpy as np, gen, ghosthop, glob
out, n, fmax, dirs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), sys.argv[4:]; L = []
for d in dirs:
    fs = [d + '/ghost.npz'] if os.path.exists(d + '/ghost.npz') else []
    for f in fs: z = np.load(f); M = json.loads(str(z['meta'])); L += [(m['F'], '%s:%d' % (m['src'].replace('/workspace/', ''), m['counter']), x) for m, x in zip(M, z['x'])]
    for f in glob.glob(d + '/gmin_*.npz'): z = np.load(f); R = [json.loads(l) for l in open(f[:-3] + 'jsonl')]; L += [(float(p), '%s:g%s:%d' % (d, f.split('gmin_')[-1][:-4], k), x) for k, (x, p) in enumerate(zip(z['x'], z['phi']))]
L.sort(key=lambda a: a[0]); D, X, P, S = [], [], [], []
for F, s, x in L:
    if F > fmax or len(X) == n: break
    if ghosthop.signed(x).min() >= 0: continue
    q = gen.desc(x[None])[0]
    if D and gen.ddist(q, np.array(D)).min() < 0.06: continue
    D.append(q); X.append(x); P.append(F); S.append(s)
os.makedirs(out, exist_ok=True); np.savez(out + '/gmin_0.npz', x=np.array(X), phi=np.array(P)); open(out + '/gmin_0.jsonl', 'w').write(''.join(json.dumps(dict(id='0:%d' % k, phi=P[k], src=S[k], cls=','.join(str(v) for v in sorted(ghosthop.signed(X[k]).tolist(), reverse=True)), its=300, J=float(np.exp(P[k])))) + '\n' for k in range(len(X)))); print(len(X), 'parents', np.round(P[:8], 3), S[:4])

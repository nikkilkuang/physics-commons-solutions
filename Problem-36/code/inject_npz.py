"""hand designs over to a running (or paused) search: inject_npz.py RUN FMAX RHO N FILE.npz...   writes RUN/inject.json (best first, thinned to descriptor distance RHO within the same plasma links and link number)"""
import os, sys, json, glob
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen
run, fmax, rho, n = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]); E = []
for p in sys.argv[5:]:
    for f in sorted(glob.glob(p)):
        z = np.load(f); x = z['x']; M = json.loads(str(z['meta']))
        E += [(m['F'], x[i], m.get('niche', ''), [m.get('src', f), m.get('counter', i)]) for i, m in enumerate(M) if m['F'] < fmax and np.isfinite(x[i]).all()]
E.sort(key=lambda e: e[0]); D = gen.desc(np.array([e[1] for e in E])); by, L = {}, []
for i, e in enumerate(E):
    q = by.setdefault(e[2], [])
    if q and gen.ddist(D[i], D[q]).min() < rho: continue
    q.append(i); L.append(dict(F=float(e[0]), x=e[1].tolist(), src=e[3][0], counter=int(e[3][1])))
    if len(L) >= n: break
f = run + '/inject.json'
if os.path.exists(f): L = json.load(open(f)) + L
json.dump(L, open(f + '.tmp', 'w')); os.replace(f + '.tmp', f); print('designs handed over', len(L), 'best %.3f worst %.3f' % (L[0]['F'], L[-1]['F']))

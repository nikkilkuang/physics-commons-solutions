"""results of a race7 run per class of coil types: raceclass.py OUT"""
import os, sys, json, collections
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '2')
os.environ['JAX_PLATFORMS'] = 'cpu'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, fineclass as fc
out = sys.argv[1]; z = np.load(out + '/pool.npz'); lf = out + '/labels.json'
if not os.path.exists(lf): json.dump([fc.label(w) for w in fc.windings_fast(z['x'])], open(lf, 'w'))
lab = json.load(open(lf)); R = [json.loads(l) for l in open(out + '/rows.jsonl')]; best = {}
for r in R:
    if np.isfinite(r['score']) and (r['id'] not in best or r['rung'] > best[r['id']]['rung']): best[r['id']] = r
n = collections.Counter(lab); C = collections.defaultdict(list)
for i, r in best.items(): C[lab[i]].append(r)
for l, v in sorted(C.items(), key=lambda q: min(r['J'] for r in q[1])):
    v.sort(key=lambda r: r['J']); d = np.array([np.log(r['J']) - r['F'] for r in v if r['F'] > -50]); print('%-20s pool %4d done %4d  median change of log J from the coarse F %.3f | ' % (l, n[l], len(v), np.median(d) if len(d) else 0) + '  '.join('#%d %.4e (F %.2f, %d its, g %.3f)' % (r['id'], r['J'], r['F'], r['its'], r['gain']) for r in v[:4]))

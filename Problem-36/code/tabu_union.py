"""union of the tabu lists of staged runs: tabu_union.py OUTPREFIX FTRUE RUN...   -> OUTPREFIX_ghost.npz (all restored ghost funnels), OUTPREFIX_true.npz (ripened true funnels + known true designs below FTRUE)"""
import os
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_k] = '4'
import sys, json, numpy as np
out, ft = sys.argv[1], float(sys.argv[2]); L = {0: [], 1: []}
for r in sys.argv[3:]:
    for s, D, F, own in json.load(open(r + '/state.json'))['dyn2']: L[s].append((np.array(D), F))
    for s, n in ((0, 'ghost'), (1, 'true')):                                  # lists a run has inherited itself
        z = np.load(r + '/tabu_%s.npz' % n); L[s] += list(zip(z['D'], z['F']))
z = np.load('/workspace/analysis/known_true.npz'); L[1] += [(d, f) for d, f in zip(z['D'], z['F']) if f < ft]
for s, n in ((0, 'ghost'), (1, 'true')):
    np.savez('%s_%s.npz' % (out, n), D=np.array([a[0] for a in L[s]]), F=np.array([a[1] for a in L[s]])); print(n, len(L[s]), 'best', np.round(sorted(a[1] for a in L[s])[:5], 3))

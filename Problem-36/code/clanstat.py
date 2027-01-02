"""statistics of a clan search: which founders lead to deep clans?  usage: clanstat.py RUNDIR ..."""
import sys, json, glob, numpy as np
from collections import defaultdict
sys.path.insert(0, '/workspace/code')
fam, R, F0 = {}, defaultdict(dict), {}
for n, run in enumerate(sys.argv[1:]):
    for f in sorted(glob.glob(run + '/shard_*.npz')):
        for r in json.loads(str(np.load(f)['rows'])):
            if r['op'] == 'random': fam[n, r['clan']] = r['fam']; F0[n, r['clan']] = r['F']
    for k, v in json.load(open(run + '/state.json'))['R'].items():
        for s, c, F, p in v: R[k][n, c] = (F, s, p)
print('rung: clans, best F 0/10/33/50%'); 
for k in sorted(R): F = [v[0] for v in R[k].values()]; print('  %s n %4d  %s' % (k, len(F), np.round(np.quantile(F, [0, .1, .33, .5]), 2)))
for lg in 'AB':
    for k in (0, 1):
        q = R.get('%s%d' % (lg, k), {}); d = defaultdict(list)
        for c, v in q.items():
            if c in fam: f = fam[c]; [d[g].append(v[0]) for g in ([f[:2]] if lg == 'A' else [f[0]]) + ['.' + l for l in sorted(set(f[2 if lg == 'A' else 1:]))]]
        print(lg, 'rung', k, {g: (len(v), round(float(np.quantile(v, .2)), 2), round(min(v), 2)) for g, v in sorted(d.items())})
from itertools import product
def rank(a): return np.argsort(np.argsort(a))
for lg in 'AB':
    q = R.get(lg + '0', {}); c = [x for x in q if x in F0]
    if len(c) > 10: print(lg, 'rank correlation F0 (founder) - F after rung 0: %.2f' % np.corrcoef(rank([F0[x] for x in c]), rank([q[x][0] for x in c]))[0, 1], '; share of the best 10%% after rung 0 whose founder was in the better half: %.2f' % np.mean(np.array([F0[x] for x in c])[np.argsort([q[x][0] for x in c])[:max(1, len(c) // 10)]] < np.median([F0[x] for x in c])))
    for a in (0, 1, 2, 3):
        p, q = R.get('%s%d' % (lg, a), {}), R.get('%s%d' % (lg, a + 1), {}); c = [x for x in q if x in p]
        if len(c) > 8: print(lg, 'rung %d -> %d: n %d rank correlation %.2f; mean gain %.2f' % (a, a + 1, len(c), np.corrcoef(rank([p[x][0] for x in c]), rank([q[x][0] for x in c]))[0, 1], np.mean([p[x][0] - q[x][0] for x in c])))

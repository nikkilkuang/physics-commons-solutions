"""yield of the jump moves by kind and way of choosing the new coils (r_ random, s_ one after the other, b_ beam search): jumpstat.py RUNDIR [STATE0.json]
STATE0: earlier copy of state.json; only what happened since then is counted"""
import sys, json, glob, collections
import numpy as np
d = sys.argv[1]; R = []; s0 = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else dict(counter=-1, rk={})
for f in sorted(glob.glob(d + '/shard_*.npz')): z = np.load(f); R += json.loads(str(z['rows']))
s = json.load(open(d + '/state.json')); G = collections.defaultdict(list)
for r in R:
    if r['op'] == 'jump' and 'rk' in r and r['its'] == 300 and r['counter'] >= s0['counter']: G[r['rk'][0]].append(r['F'])
for k, q in sorted(s['rk'].items()):
    if k[:2] in ('r_', 's_', 'b_'):
        q0 = s0['rk'].get(k, {}); q = {a: v - q0.get(a, 0) for a, v in q.items()}; n = sum(v for a, v in q.items() if a[:3] == 'cut' or a == 'fin'); F = np.array(G.get(k, []))
        if n > 30: print('%-8s started %6d  survivors %.3f  per 1000 started: F<-20.8 %5.1f  <-21.1 %5.1f  <-21.4 %5.2f  <-21.7 %5.2f  best %s' % ((k, n, q.get('fin', 0) / max(n, 1)) + tuple(1000 * (F < t).sum() / max(n, 1) for t in (-20.8, -21.1, -21.4, -21.7)) + (np.round(np.sort(F)[:3], 2),)))

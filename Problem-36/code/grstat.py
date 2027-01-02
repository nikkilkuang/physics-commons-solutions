"""summary of a ghostramp run: grstat.py OUT [n] : ghost minima with the best closed design of each, per class of coil types"""
import sys, json, glob, collections, numpy as np
out = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 30; G, T, L = {}, [], []
for f in sorted(glob.glob(out + '/gmin_*.jsonl')):
    for l in open(f): r = json.loads(l); G[r['id']] = r
for f in sorted(glob.glob(out + '/min_*.jsonl')): T += [r for r in map(json.loads, open(f)) if r['viol'] < 3e-3]
for f in sorted(glob.glob(out + '/log_*.jsonl')): r = f.split('_')[-1][:-6]; L += [dict(json.loads(l), rank=r) for l in open(f)]
B = collections.defaultdict(list); C = collections.Counter(); W = collections.Counter((l['ph'], l['why']) for l in L)
for t in T: B[t['a'][1:]].append((t['phi'], t['info'], t['id']))
for l in L:
    if l['ph'] == 'r': C['%s:%d' % (l['rank'], l['g'])] += 1
print('jobs', dict(W), 'iterations %.2f M' % (sum(l['its'] for l in L) / 1e6)); cls = collections.defaultdict(list)
for k, g in G.items(): cls[g['cls']].append(k)
for c in sorted(cls, key=lambda c: min(G[k]['phi'] for k in cls[c])):
    K = sorted(cls[c], key=lambda k: G[k]['phi']); b = [min(B[k])[0] for k in K if B[k]]; print('== %-22s %4d ghost minima, best %.3f; closed designs kept %4d, best %s' % (c, len(K), G[K[0]]['phi'], sum(len(B[k]) for k in K), '%.4f (J %.4e)' % (min(b), np.exp(min(b))) if b else '-'))
print('best closed designs:')
for t in sorted(T, key=lambda t: t['phi'])[:n]: g = G[t['a'][1:]]; print('   %-7s phi %.5f J %.5e v%.0e its %d  ghost %s %.4f %s %s %s' % (t['id'], t['phi'], t['J'], t['viol'], t['its'], g['id'], g['phi'], g['cls'], t['info'], g['src']))
print('largest gain of the ghost over the best known, price of the limit:'); K = [k for k in G if B[k]]
for k in sorted(K, key=lambda k: min(B[k])[0])[:n]: pass

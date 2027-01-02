"""summary of a deephop run: hopstat.py OUT [n]: best minima with their origin, yield of every kind of change, distribution"""
import sys, json, glob, collections, numpy as np
out = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 20; z = np.load(out + '/ref.npz', allow_pickle=True); P = {'i:%d' % k: float(p) for k, p in enumerate(z['phi'])}; R = []
for f in sorted(glob.glob(out + '/min_*.jsonl')): R += [json.loads(l) for l in open(f)]
for r in R: P[r['id']] = r['phi']
L = [json.loads(l) for f in sorted(glob.glob(out + '/log_*.jsonl')) for l in open(f)]; hit = collections.Counter(l.get('m') for l in L if l['why'] == 'known'); kids = collections.Counter(l['a'] for l in L); b0 = min(z['phi']); best = min(P.values()); src = {'i:%d' % k: str(s) for k, s in enumerate(z['src'])}; D = {r['id']: r for r in R}
print('%d children, %.2f Mit, %d start minima, %d new minima; best start %.5f, best %.5f' % (len(L), sum(l['its'] for l in L) / 1e6, len(z['phi']), len(R), b0, best))
for k in sorted(P, key=P.get)[:n]:
    r = D.get(k); print('  %-7s phi %.5f J %.5e  children %d, hits from others %d  %s' % (k, P[k], np.exp(P[k]), kids[k], sum(1 for l in L if l['why'] == 'known' and l['m'] == k and l['a'] != k), src.get(k) or '%s %s %s %s amp %s %s its %d %s' % (r['a'], '(%.5f)' % P[r['a']], r['kind'], r['b'], r['amp'], r['info'], r['its'], r['time'][11:19])))
K = sorted({l['kind'] for l in L}); print('kind: children, its/child, cut, same parent, other known, new, better than the parent, per Mit')
for q in K:
    l = [a for a in L if a['kind'] == q]; it = sum(a['its'] for a in l); be = sum(1 for a in l if a.get('m') and a['m'] != a['a'] and P.get(a['m'], 0) < P[a['a']] - 3e-4); print('  %-8s %6d %5.0f  %.2f %.2f %.2f %.3f  %5d  %.0f' % (q, len(l), it / len(l), np.mean([a['why'] == 'cut' for a in l]), np.mean([a.get('m') == a['a'] for a in l]), np.mean([a['why'] == 'known' and a['m'] != a['a'] for a in l]), np.mean([a['why'] == 'new' for a in l]), be, be / it * 1e6))

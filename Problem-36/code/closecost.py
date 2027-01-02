"""how dear is it to close the coil-coil limit for every ghost minimum?  closecost.py OUT [n]: lowest value reached by the closings of a ghost at the ages 80, 120, 160, 200, 300 and the last one"""
import sys, json, glob, collections, numpy as np
out = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 40; G = {}; A = collections.defaultdict(list)
for f in glob.glob(out + '/gmin_*.jsonl'):
    for l in open(f): r = json.loads(l); G[r['id']] = r
for f in glob.glob(out + '/log_*.jsonl'):
    k = f.split('_')[-1][:-6]
    for r in map(json.loads, open(f)):
        if r['ph'] == 'r' and not r['job'].startswith('r') or r['ph'] == 'r' and out.find('gr_a') < 0 or r['ph'] == 'r': A['%s:%d' % (k, r['g'])].append((r['its'], r['at'][-1], r['s'], r['at']))
ages = [40, 80, 120, 160, 200, 300]; L = []
for g, v in A.items():
    b = [min([a[3][i] for a in v if len(a[3]) > i], default=np.nan) for i in range(6)]; m = max(a[0] for a in v); e = min(a[1] for a in v if a[0] == m); L.append((-m, e, g, b, len(v)))
L.sort(); print('ghost     value  its   last | lowest value of its closings at the ages', ages)
for m, e, g, b, k in L[:n]: print('%-7s %8.3f %5d %7.3f |' % (g, G[g]['phi'], -m, e), ' '.join('%7.3f' % q for q in b), ' (%d closings) %s' % (k, G[g].get('src', '')[:90]))

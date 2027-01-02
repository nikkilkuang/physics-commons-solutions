"""yield of the kinds of change in a ghostramp run with POOL = hop:...: hopyield.py OUT"""
import sys, json, glob, collections, numpy as np
R = [r for f in glob.glob(sys.argv[1] + '/log_*.jsonl') for r in map(json.loads, open(f)) if r['ph'] == 'g']; C = collections.defaultdict(list)
for r in R: C[r['src'].split()[2]].append(r)
print('%-7s %6s %7s %7s %6s %6s  %8s  %s' % ('kind', 'done', 'cut60', 'cut120', 'known', 'new', 'mean its', 'lowest new'))
for k, v in sorted(C.items(), key=lambda a: -sum(r['why'] == 'new' for r in a[1]) / len(a[1])):
    n = len(v); new = [r['phi'] for r in v if r['why'] == 'new']; print('%-7s %6d %6.0f%% %6.0f%% %5.0f%% %5.1f%%  %8.0f  %s' % (k, n, 100 * np.mean([r['why'] == 'cut' and r['its'] == 60 for r in v]), 100 * np.mean([r['why'] == 'cut' and r['its'] == 120 for r in v]), 100 * np.mean([r['why'] == 'known' for r in v]), 100 * len(new) / n, np.mean([r['its'] for r in v]), np.round(sorted(new)[:4], 3)))

"""success and record rates per operator and per relax amplitude, summed over islands: rkstat.py DIR..."""
import json, sys, collections
O, K = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter)
for d in sys.argv[1:]:
    st = json.load(open(d + '/state.json'))
    for k, v in st['op'].items(): O[k].update(v)
    for k, v in st.get('rk', {}).items(): K[k].update(v)
def show(T, order=None):
    for k, v in sorted(T.items(), key=order or (lambda t: -t[1]['rec'] / max(1, sum(c for a, c in t[1].items() if a[:3] in ('cut', 'dup', 'fin'))))):
        cut = sum(c for a, c in v.items() if a[:3] == 'cut'); dup = sum(c for a, c in v.items() if a[:3] == 'dup')
        n = cut + dup + v['fin'] - v.get('cut200', 0); n = max(n, 1)
        print('  %-9s tried %6d  dup %.2f  finished %.2f  success %.3f  records %4d (%.2f %%)' % (k, n, dup / n, v['fin'] / n, v['succ'] / n, v['rec'], 100 * v['rec'] / n))
print('operators'); show(O); print('relax parameters'); show(K)

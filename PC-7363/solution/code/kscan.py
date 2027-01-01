"""Largest B_3 found (ascents with l = 3; best weights improved with Newton steps, localmax.py, and with the full derivative, ubfull.py) as a function of the number k of empty pairs, for every density: shows whether the maximum over k is bracketed.
usage: kscan.py [runs dir] [p ...]     output: for each p and alpha   k: largest value (number of evaluated weights with this k; N: improved with localmax.py or ubfull.py)"""
import sys, json, os, collections
def table(R):          # {(p, alpha): {k: [(B_3, error, improved), ...]}}
    G = collections.defaultdict(lambda: collections.defaultdict(list))
    for fn in ('ub3.jsonl', 'ub3loc.jsonl'):
        for x in open(os.path.join(R, 'rough', fn)):
            r = json.loads(x)
            if r['l'] == 3 and len(r['B']) >= 4: G[(r['p'], r['alpha'])][sum(1 for v in r['f'][r['p']//20:r['p']//2+1] if v == 0)].append((r['B'][3], r['err'][3], fn == 'ub3loc.jsonl'))
    return G
if __name__ == "__main__":
    G = table(sys.argv[1] if len(sys.argv) > 1 else '../runs')
    for p in [int(x) for x in sys.argv[2:]] or [400, 800, 1600, 3200]:
        for a in sorted(k[1] for k in G if k[0] == p):
            g = G[(p, a)]; best = max(g, key=lambda k: max(g[k])[0])
            print("p=%d alpha=%g: %s   best k = %d" % (p, a, "  ".join("%d: %.3f%s (%d)" % (k, max(g[k])[0], 'N' if max(g[k])[2] else '', len(g[k])) for k in sorted(g)), best))

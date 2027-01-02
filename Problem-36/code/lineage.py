"""ancestry of a design from the shards of all runs: lineage.py SRC COUNTER [OUT.json]
Follows the first parent (the design that was mutated) back to a random start.  Every step gives run, counter, operator, F, topology and,
if available, the coefficients, so that the chain documents how the search reached the design."""
import os, sys, json, glob
import numpy as np
W = '/workspace/'
_c = {}


def rows(src):
    """all recorded designs of a run: counter -> (row, x)"""
    if src not in _c:
        d = {}
        for f in sorted(glob.glob(W + src + '/shard_*.npz')):
            z = np.load(f)
            for r, x in zip(json.loads(str(z['rows'])), z['x']): d.setdefault(r['counter'], []).append((r, x))
        for f in (W + src + '/archive.json',):
            if os.path.exists(f):
                for e in json.load(open(f)):
                    if e.get('src') == src and e['counter'] not in d: d[e['counter']] = [(e, np.array(e['x']))]
        if os.path.exists(W + src + '/archive.npz'):
            z = np.load(W + src + '/archive.npz')
            for e, x in zip(json.loads(str(z['meta'])), z['x']):
                if e.get('src') == src and e['counter'] not in d: d[e['counter']] = [(e, x)]
        _c[src] = d
    return _c[src]


def chain(src, counter, nmax=2000):
    out = []
    while len(out) < nmax:
        L = rows(src).get(counter)
        if not L: out.append(dict(src=src, counter=counter, missing=True)); break
        r, x = min(L, key=lambda t: t[0]['F']); par = r.get('par') or []
        out.append(dict(src=src, counter=counter, op=r.get('op') or str(r.get('fam', '')).split(':')[0], fam=str(r.get('fam')), F=r['F'], J=r['J'], niche=str(r.get('niche')), par=par, x=[float(v) for v in x]))
        if not par: break
        p = par[0] if isinstance(par[0], (list, tuple, dict)) else par              # [src, counter, F] or [[src, counter, F], ...]
        if not isinstance(p, dict) and not isinstance(p[0], str): out[-1]['open'] = True; break
        if isinstance(p, dict): src, counter = p.get('src'), p.get('counter')
        else: src, counter = p[0], p[1]
        if src is None or counter is None or counter < 0: break
        src = src.rstrip('/')
        if src.endswith('.json') or src.endswith('.npz'): src = os.path.dirname(src)
    return out


if __name__ == '__main__':
    C = chain(sys.argv[1], int(sys.argv[2])); print('steps', len(C))
    for c in C: print('  %-22s %7d %-9s %-10s F %s' % (c['src'], c['counter'], c.get('op'), c.get('niche', '')[:10], '%.3f' % c['F'] if 'F' in c else 'NOT RECORDED'), c.get('fam', '')[:14], (c.get('par') or '')[:2])
    if len(sys.argv) > 3: json.dump(C, open(sys.argv[3], 'w'))

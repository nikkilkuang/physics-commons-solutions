"""Compare reviewer replay outputs with the run's archived residue records (reads only)."""
import json, glob, zipfile, os, sys
from collections import Counter
# Packaging edit: the three paths are arguments (the reviewer's copy had fixed paths of the review's folder).
# usage: compare.py <folder of stage2 JSON outputs> <solution/data/census> <solution/data/structured/quartic-residues-through-19.zip>
OUT, C, Q = sys.argv[1], sys.argv[2], sys.argv[3]
z16 = zipfile.ZipFile(f'{C}/16-residues.zip'); z15 = zipfile.ZipFile(f'{C}/15-residues.zip'); zq = zipfile.ZipFile(Q)

def theirs(n, r, m, quartic=False):
    if quartic:
        return json.loads(zq.read(f'quartic-{n}-{r}-of-{m}.json'))
    if n == 16:
        return json.loads(z16.read(f'd2D4-16-{r}-of-2048.json'))
    if n == 15:
        return json.loads(z15.read(f'd2D4-15-{r}-of-128.json'))
    return None

rows = []; agg = {}
for f in sorted(glob.glob(OUT + '/*.json')):
    d = json.load(open(f)); tag = os.path.basename(f)[:-5]
    quartic = tag.startswith('q')
    n, r, m = tag[1:].replace('_r', ' ').replace('_of_', ' ').split()
    n, r, m = int(n), int(r), int(m)
    mine_be = {int(k): v for k, v in d['by_edges'].items()}
    exc = sorted(e['g6'] for e in d['k44_exceptions'])
    status = 'ok' if not d['FAILS'] else 'FAILS %d' % len(d['FAILS'])
    t = theirs(n, r, m, quartic)
    if t is not None:
        be = t['by_edges']
        tb = {i: c for i, c in enumerate(be) if c} if isinstance(be, list) else {int(k): v for k, v in be.items()}
        texc = sorted(e['g6'] for e in t['exceptional'])
        match = (t['count'] == d['total'], tb == mine_be, texc == exc)
    else:
        match = None
        a = agg.setdefault(n, [0, Counter(), []]); a[0] += d['total']; a[1].update(mine_be); a[2].extend(exc)
    rows.append((tag, d['total'], d['graeffe_pass'], d['undecided_stage1'], d['flint_pass'], len(exc), status, match))
for row in rows:
    print(*row)
for n, (tot, be, exc) in sorted(agg.items()):
    p = f'{C}/{n:02d}.json'
    if not os.path.exists(p):
        continue
    t = json.load(open(p)); tb = t['by_edges']; tb = {i: c for i, c in enumerate(tb) if c} if isinstance(tb, list) else {int(k): v for k, v in tb.items()}
    texc = sorted(e['g6'] for e in t['exceptions'])
    full = (tot == t['count'])
    print('order', n, 'replayed', tot, 'of', t['count'], '| full-order match (count, edges, exceptions):' if full else '| partial sample',
          (tot == t['count'], dict(be) == tb, sorted(exc) == texc) if full else (len(exc), 'exceptions in sample; all in archived list:', set(exc) <= set(texc)))

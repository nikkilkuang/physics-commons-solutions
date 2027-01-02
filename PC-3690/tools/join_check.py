#!/usr/bin/env python3
"""Separately written parent-join check of a marked forest (reads data only). Written by our reviewer for the deep review
(`join_check.py`), adapted for this submission: paths are taken relative to a copy of the materials, the result is
compared with the run's own join record, and the exit code reports the outcome.

  python3 -I join_check.py --root <copy> --forest Wilson|E3 [--out result.json]

For every joined record: its sha256 against joined_records.json; its report (.tsv) and frontier (.bin) against the
digests in the record; the rows of the report (consecutive parent indices, child ranges, 2*leaves-1 visits per row,
retained count = child range); the frontier size (244 bytes per box) against the report. Every frontier file must be
consumed exactly once, as a partition of [0, n) by the [first, stop) ranges of the records that read it, and there must
be exactly one record whose source is ROOT. Totals (visits, resumed boxes, terminal boxes by exit code, depth) are
compared with the run's global_conclusion_join.json. This does not re-run any arithmetic (see replay_marked.py).
"""
import argparse, hashlib, json, sys
from collections import defaultdict
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--root', required=True, type=Path)
ap.add_argument('--forest', required=True, choices=['Wilson', 'E3'])
ap.add_argument('--out', type=Path)
a = ap.parse_args()
M = a.root.resolve() / 'solution' / 'data' / 'marked_tree'
stage = (M / 'third' if a.forest == 'E3' else M) / 'continuation'
recs = json.loads((stage / 'joined_records.json').read_text())
BOXBYTES = 4 + 30 * 8
WS = '/workspace/solution/data/marked_tree/'
produced, consumed = {}, defaultdict(list)
roots = nodes = 0
tallies = [0] * 9
maxdeep = 0
bad = []
for rel, h in recs:
    p = M / rel
    b = p.read_bytes()
    if hashlib.sha256(b).hexdigest() != h:
        bad.append(('digest', rel))
        continue
    r = json.loads(b)
    tsv = p.with_suffix('.tsv').read_bytes()
    fb = p.with_suffix('.bin').read_bytes()
    if hashlib.sha256(tsv).hexdigest() != r['report_sha256'] or hashlib.sha256(fb).hexdigest() != r['frontier_sha256']:
        bad.append(('outdigest', rel))
    if len(fb) % BOXBYTES:
        bad.append(('frontier_bytes', rel))
    nfront = len(fb) // BOXBYTES
    produced[WS + rel[:-5] + '.bin'] = nfront
    lines = [list(map(int, l.split())) for l in tsv.decode().split('\n') if l.strip()]
    if len(lines) != r['stop'] - r['first']:
        bad.append(('lines', rel))
    off = n = 0
    for j, (idx, nd, lev, deep, o0, o1, *t) in enumerate(lines):
        if idx != r['first'] + j or o0 != off:
            bad.append(('order', rel))
            break
        if nd != 2 * sum(t) - 1:
            bad.append(('leafcount', rel))
        if o1 - o0 != t[8]:
            bad.append(('retained', rel))
        off = o1
        n += nd
        maxdeep = max(maxdeep, deep)
        for k in range(9):
            tallies[k] += t[k]
    if off != nfront:
        bad.append(('frontier_size', rel))
    if n != r['nodes']:
        bad.append(('nodes', rel))
    nodes += n
    if r['source'] == 'ROOT':
        roots += 1
    else:
        consumed[r['source']].append((r['first'], r['stop'], rel))
for src, n in produced.items():
    pos = 0
    for lo, hi, rel in sorted(consumed.get(src, [])):
        if lo != pos:
            bad.append(('gap_or_overlap', src, pos, lo))
        pos = max(pos, hi)
    if pos != n:
        bad.append(('incomplete', src, pos, n))
for src in consumed:
    if src not in produced:
        bad.append(('unknown_source', src))
resumed = sum(produced.values())
out = dict(forest=a.forest, records=len(recs), roots=roots, nodes=nodes, resumed_boxes=resumed,
           distinct_nodes=nodes - resumed, terminal=sum(tallies[1:8]), retained=tallies[8], tallies=tallies,
           identity_2T_minus_1=(nodes - resumed) == 2 * sum(tallies[1:8]) - 1, max_depth_reached=maxdeep,
           problems=bad[:20], n_problems=len(bad))
run = json.loads((stage / 'global_conclusion_join.json').read_text())
agree = dict(nodes=run['nodes'] == nodes, retained=run['retained'] == resumed,
             terminal_boxes=run['terminal_boxes'] == out['terminal'],
             terminals={int(k): v for k, v in run['terminals'].items() if v} == {k: v for k, v in enumerate(tallies[:8]) if v},
             depth=run['depth'] == maxdeep, records=run['records'] == len(recs))
out['agrees_with_run_join'] = agree
ok = roots == 1 and not bad and out['identity_2T_minus_1'] and all(agree.values())
out['ok'] = ok
s = json.dumps(out, indent=1)
print(s)
if a.out:
    a.out.write_text(s + '\n')
sys.exit(0 if ok else 1)

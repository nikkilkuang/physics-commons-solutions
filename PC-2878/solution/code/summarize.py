"""Reads the logs of run_outer.sh and run_inner.sh, checks that every slab is PROVED with p in [0,1/4] and that the slabs cover D in [0,1] without gaps
(domains as printed by the programs themselves), prints the totals.          usage: summarize.py OUTER_LOG INNER_LOG"""
import re, sys
def read(fn):
    rows = []
    for l in open(fn):
        m = re.match(r'(PROVED|FAILED) D\[([^,]+),([^\]]+)\] p\[([^,]+),([^\]]+)\] (.*)', l)
        if not m: print('unreadable line: ' + l); return [], False
        rows.append((float(m[2]), float(m[3]), m[1] == 'PROVED' and float(m[4]) == 0.0 and float(m[5]) == 0.25, m[6]))
    rows.sort()
    ok = bool(rows) and all(r[2] for r in rows) and rows[0][0] == 0.0 and rows[-1][1] == 1.0 and all(a[1] == b[0] for a, b in zip(rows, rows[1:]))
    return rows, ok
num = lambda pat, rows, f: f(float(re.search(pat, r[3])[1]) for r in rows) if rows else 0
o, ok1 = read(sys.argv[1])
print('outer: %d slabs, all PROVED and gapless: %s; boxes: direct %d, empty %d, neck %d; bisections %d' % (len(o), ok1, *(num(k + r' (\d+)', o, sum) for k in ('direct', 'empty', 'neck', 'split'))))
i, ok2 = read(sys.argv[2])
print('inner: %d slabs, all PROVED and gapless: %s; parameter boxes %d (discarded, energy not above critical: %d); phase boxes %d (and %d in parameter boxes that were halved)' % (
    len(i), ok2, num(r'parameter boxes (\d+)', i, sum), num(r'below C_L1: (\d+)', i, sum), num(r'phase boxes (\d+)', i, sum), num(r'\(and (\d+)', i, sum)))
print("inner: max delta_T/p^6 %.3f (needed <=24); max |u_B|/k %.5f (needed <0.03); max |u_B'|/k %.5f (needed <0.1)" % (
    num(r'delta_T/p\^6 ([\d.]+)', i, max), num(r'\|u_B\|/k ([\d.]+)', i, max), num(r"\|u_B'\|/k ([\d.]+)", i, max)))
print('ALL PROVED' if ok1 and ok2 else 'NOT COMPLETE')
sys.exit(not (ok1 and ok2))

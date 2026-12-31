"""Added for this submission (packaging agent): the table of the end-to-end runs in out/sp_*.txt, as in the review.
For each (r, K, alpha): mean +- standard error of the mean over the instances (seeds) of sqrt(alpha)(fraction - 1/2), for the
unrounded (multilinear) readouts and for the rounded +-1 output, and the predicted C(g) of (11).
Usage: python summarise.py   (reads out/sp_*.txt only)"""
import glob, re, statistics as st
rows = {}
for p in sorted(glob.glob('out/sp_*.txt')):
    lines = open(p, encoding='utf-8').read().splitlines()
    for i, l in enumerate(lines):
        m = re.match(r'r=(\d+) K=(\d+) alpha=(\S+) n=(\d+) seed=(\d+) c=(\[.*\])', l)
        if m:
            pred = float(re.search(r'predicted C\(g\) = (\S+)', lines[i + 1]).group(1))
            ro, ml = map(float, re.search(r'rounded (\S+)\s+multilinear (\S+)', lines[i + 2]).groups())
            k = (int(m[1]), int(m[2]), float(m[3]), m[6])
            rows.setdefault(k, dict(pred=pred, ml=[], ro=[], n=int(m[4])))
            rows[k]['ml'].append(ml)
            rows[k]['ro'].append(ro)
print('| r | K | c | alpha | n | instances | multilinear | rounded | predicted C(g) |')
print('|---|---|---|---|---|---|---|---|---|')
for (r, K, a, c), d in sorted(rows.items()):
    f = lambda x: f'{st.mean(x):.4f} ± {st.stdev(x) / len(x) ** 0.5:.4f}' if len(x) > 1 else f'{x[0]:.4f}'
    print(f"| {r} | {K} | {c} | {a:g} | {d['n']} | {len(d['ml'])} | {f(d['ml'])} | {f(d['ro'])} | {d['pred']:.4f} |")

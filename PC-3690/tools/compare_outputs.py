#!/usr/bin/env python3
"""Compare a regenerated output file with the stored one. Written for this submission (not by the run).

  python3 -I compare_outputs.py NEW STORED [--ignore KEY ...] [--rtol KEY=R ...]

JSON files are compared value by value: keys given with --ignore are skipped at any depth (timings), and numbers under
a key given with --rtol may differ by the relative amount R. Other files are compared byte for byte.
Prints 'same' or the differences; exit code 0 only if the files agree.
"""
import argparse, json, sys

ap = argparse.ArgumentParser()
ap.add_argument('new')
ap.add_argument('stored')
ap.add_argument('--ignore', action='append', default=[])
ap.add_argument('--rtol', action='append', default=[])
a = ap.parse_args()
rtol = {k: float(v) for k, v in (x.split('=') for x in a.rtol)}
diffs = []


def cmp(x, y, path, tol):
    if isinstance(x, dict) and isinstance(y, dict):
        for k in sorted(set(x) | set(y)):
            if k in a.ignore:
                continue
            if k not in x or k not in y:
                diffs.append(f'{path}/{k}: only in {"stored" if k in y else "new"}')
            else:
                cmp(x[k], y[k], f'{path}/{k}', rtol.get(k, tol))
    elif isinstance(x, list) and isinstance(y, list):
        if len(x) != len(y):
            diffs.append(f'{path}: length {len(x)} vs {len(y)}')
        for i, (u, v) in enumerate(zip(x, y)):
            cmp(u, v, f'{path}[{i}]', tol)
    elif (tol is not None and isinstance(x, (int, float)) and isinstance(y, (int, float))
          and not isinstance(x, bool) and not isinstance(y, bool)):
        if abs(x - y) > tol * max(abs(x), abs(y)):
            diffs.append(f'{path}: {x!r} vs {y!r} (rtol {tol})')
    elif x != y:
        diffs.append(f'{path}: {x!r} vs {y!r}')


nb, sb = open(a.new, 'rb').read(), open(a.stored, 'rb').read()
try:
    nj, sj = json.loads(nb), json.loads(sb)
except ValueError:
    if nb != sb:
        diffs.append('files differ')
else:
    cmp(nj, sj, '', None)
print('same' if not diffs else f'{len(diffs)} differences')
for d in diffs[:20]:
    print('  ' + d[:300])
sys.exit(1 if diffs else 0)

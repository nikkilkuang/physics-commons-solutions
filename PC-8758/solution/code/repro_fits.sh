#!/bin/bash
# Added for the submission (not part of the run): reproduces the fits of the statement from the shipped block means.
#
#   bash solution/code/repro_fits.sh [work folder]        # in the folder that contains solution/; about 5 min on 8 cores
#
# The run's programs expect its folder layout, src/ (= solution/code), data/ (= solution/data) and solution/ side by side,
# with paths relative to that folder. This script copies solution/code and solution/data/red into a new work folder
# (default ./repro_fits; the shipped files are not changed), runs there the run's headline.py for d = 4, 5 and 6 (the
# statement and sections 5 to 7 of solution.md) and for d = 2 and 3 (the test of the method, section 4), each with the
# window k <= 0.8 and the smallest sizes of the run, and compares every output with the stored
# solution/tables/headline_d<D>.json (every stored field except the time stamp "date"; fields that the stored file does
# not have are listed: the stored files for d = 2 and 3 were written by an earlier version of headline.py that did not
# yet write the fitted amplitudes of one variation). Set PYTHON to choose the interpreter.
set -euo pipefail
M=$(cd "$(dirname "$0")/../.." && pwd)
W=${1:-$PWD/repro_fits}
PY=${PYTHON:-python3}
[ -e "$W" ] && { echo "$W exists; give a new folder"; exit 1; }
mkdir -p "$W/data" "$W/solution/tables"
cp -r "$M/solution/code" "$W/src"
cp -r "$M/solution/data/red" "$W/data/red"
cd "$W"
$PY -c 'import sys, numpy, scipy; print("python", sys.version.split()[0], "numpy", numpy.__version__, "scipy", scipy.__version__)'
for a in "4 1,0 24 0.8" "5 1,0 16 0.8" "6 1,0 12 0.8" "2 1,0 32 0.8" "3 1,0 24 0.8"; do
  d=${a%% *}; t0=$(date +%s)
  $PY src/headline.py $a > "headline_d$d.out" 2>&1
  echo "d = $d: python3 src/headline.py $a: exit 0, $(( $(date +%s) - t0 )) s, output solution/tables/headline_d$d.json"
done
$PY - "$M/solution/tables" solution/tables <<'EOF'
import json, sys
ref, new = sys.argv[1], sys.argv[2]
NAME = {'protocol': '(a)  k^2, k^(2-2 alpha), fixed in advance', 'k1_03': '(b)  (a) + k^1 per model, prior 0.3',
        'k05_03': '(b2) (a) + k^0.5 per model, prior 0.3 (main form)'}
bad = 0
for D in (4, 5, 6, 2, 3):
    a, b = json.load(open(f'{ref}/headline_d{D}.json')), json.load(open(f'{new}/headline_d{D}.json'))
    a.pop('date'); b.pop('date')
    diff, extra = [], []
    for k in sorted(set(a) | set(b)):
        if k not in a:
            extra.append(k)
        elif isinstance(a[k], dict) and isinstance(b.get(k), dict):
            diff += [f'{k}.{x}' for x in sorted(a[k]) if a[k][x] != b[k].get(x, object())]
            extra += [f'{k}.{x}' for x in sorted(set(b[k]) - set(a[k]))]
        elif a[k] != b.get(k, object()):
            diff.append(k)
    bad += len(diff)
    print(f'\nd = {D}: {len(b)} fields; ' + ('every stored field identical to the stored headline_d%d.json' % D if not diff else f'DIFFERENT: {diff}')
          + (f'; not in the stored file: {extra}' if extra else ''))
    print(f'  sizes L: ' + '; '.join(f'm = {m}: {v}' for m, v in sorted(b['L'].items())) + f'; published value {b["published"][0]}({b["published"][1]})')
    for k, n in NAME.items():
        o = b[k]
        print(f'  {n:48s} alpha = {o["alpha"]:.5f} +- {o["err"]:.5f}   (alpha - 1/d)/err = {o["dev"]:+.2f}   '
              f'(published - alpha)/combined err = {o["pub_dev"]:+.2f}   chi2 = {o["chi2"]}/{o["ndf"]}')
print('\nresult:', 'every stored field reproduced exactly' if not bad else f'{bad} fields differ')
sys.exit(1 if bad else 0)
EOF

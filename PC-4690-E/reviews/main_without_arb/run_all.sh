#!/bin/bash
# All computer-assisted inputs of Theorem 1 of solution.md (Theorem H) without Arb; python-flint is never loaded.   usage: bash run_all.sh [processes]      about 1 minute
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd); root=$(cd "$here/../.." && pwd); data=$root/solution/data/centers.json; ref=$root/reviews
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 SYMPY_GROUND_TYPES=python
noflint() { python3 -c "
import sys, runpy
class Block:
    def find_spec(self, name, path=None, target=None):
        if name.split('.')[0] == 'flint': raise ImportError('python-flint is blocked in this test')
sys.meta_path.insert(0, Block()); sys.argv = sys.argv[1:]; sys.path.insert(0, __import__('os').path.dirname(sys.argv[0]))
runpy.run_path(sys.argv[0], run_name='__main__'); assert 'flint' not in sys.modules; print('(python-flint was not loaded)')" "$@"; }
echo "== 1. Proposition 4.5: the 348 cells of the curve (program of a referee, own midpoint-radius arithmetic)"
python3 -c "import sys; sys.path.insert(0, '$ref/review1_computer_code'); import ind_midrad; assert 'flint' not in sys.modules; print('(python-flint was not loaded)')"
rm -f "$here/curve_cells.json"
python3 "$ref/review1_computer_code/ind_midrad.py" "$data" 0 348 "${1:-15}" "$here/curve_cells.json"
python3 - "$data" "$here/curve_cells.json" <<'EOF'
import json, sys
n, r = json.load(open(sys.argv[1]))['nodes'], json.load(open(sys.argv[2])); om = [float.fromhex(c['omega']) for c in n[:-1]]
assert len(n) == 349 and om[0] == 0.885 and all(a < b for a, b in zip(om, om[1:])) and om[-1] < 1.5707963267948965 and n[-1]['omega'] == 'pi/2'
assert [x['cell'] for x in r] == list(range(348)) and all(x[k] is True for x in r for k in ('okC', 'okD', 'okS'))
print('mesh: 349 increasing nodes from double(0.885) to pi/2; all three tests are true in all 348 records')
EOF
echo "== 2. Proposition 4.6: the junction at omega_0 (the same arithmetic, then intervals of mpmath)"
noflint "$here/junction_without_arb.py" "$data" "$ref/review1_computer_code"
echo "== 3. Section 5: all numbers for alpha >= 3 (program of a referee, intervals of mpmath; closed formulas with sympy)"
noflint "$ref/review1_analysis_code/check_numbers.py"
python3 -c "
import sys; from mpmath import iv; I = iv.mpf
assert (I('0.33')*iv.exp(I(3))).a > I('6.6').b and I('0.0495').b < I('0.06').a and I('0.054').b < I('0.06').a and 'flint' not in sys.modules
print('Section 6: 0.33 e^3 > 6.6 > 4;  0.0495 < kappa = 0.06;  0.054 < kappa: ok')"
echo "== ALL THREE PARTS VERIFIED"

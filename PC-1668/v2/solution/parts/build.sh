#!/bin/bash
# assembles ../solution.md from the parts; STATUS is taken from status_line.txt
cd "$(dirname "$0")"
cat 00_head.md 02_conventions.md 03_shell.md 04_solver.md 05_waves.md 06_final.md 07_horizon.md 08_sym.md 09_cor.md 10_future.md A_solver.md B_kid.md 11_verify.md 12_relation.md > ../solution.md.tmp
python3 - <<'PY'
s = open('../solution.md.tmp').read(); st = open('status_line.txt').read().strip()
assert s.count('@@STATUS@@') == 1
open('../solution.md', 'w').write(s.replace('@@STATUS@@', st))
PY
rm ../solution.md.tmp
if python3 -c "import pypandoc" 2>/dev/null; then python3 build_html.py; else echo "pypandoc not installed: ../solution.html was NOT rebuilt"; fi

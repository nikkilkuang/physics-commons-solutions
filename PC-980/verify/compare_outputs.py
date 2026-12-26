# Written by the drafting agent (Claude), not by the solver.
# Compares each program output in OUT_DIR with the stored transcript of the same name in expected/.
#   MATCH     identical text;
#   ROUNDOFF  the only differing tokens are printed numbers whose absolute values are both below 1e-14
#             (residuals at the level of double-precision round-off, which differ between machines);
#   CLOSE     (sweep summaries only) differing numbers agree to relative 1e-3, or are both below 1e-8 in absolute
#             value (the Wronskian-constancy diagnostics, which are only required to be small);
#   DIFF      anything else.  Exit status 1 if any DIFF or a missing output.
# expected/<name>.txt for the run's programs are the blocks of the run's own transcript solution/verification.txt
# (and solution/radiation_end_verification.txt for the --radiation option), unchanged.
# Usage: python compare_outputs.py OUT_DIR NAME [NAME ...]
import re, sys
from pathlib import Path

NUM = re.compile(r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?')
here = Path(__file__).resolve().parent


def classify(a, b, rel):
    if a == b:
        return 'MATCH', ''
    la, lb = a.splitlines(), b.splitlines()
    if len(la) != len(lb):
        return 'DIFF', 'line count %d vs %d' % (len(la), len(lb))
    worst, kind = '', 'ROUNDOFF'
    for x, y in zip(la, lb):
        if x == y:
            continue
        if NUM.sub('#', x) != NUM.sub('#', y):
            return 'DIFF', 'text differs: %r' % x[:120]
        for u, v in zip(NUM.findall(x), NUM.findall(y)):
            if u == v:
                continue
            fu, fv = float(u), float(v)
            if abs(fu) < 1e-14 and abs(fv) < 1e-14:
                worst = worst or '%s vs %s' % (u, v)
            elif rel and (abs(fu - fv) <= rel * max(abs(fu), abs(fv)) or max(abs(fu), abs(fv)) < 1e-8):
                kind, worst = 'CLOSE', '%s vs %s' % (u, v)
            else:
                return 'DIFF', '%s vs %s in %r' % (u, v, x[:120])
    return kind, worst


out, names, fail = Path(sys.argv[1]), sys.argv[2:], 0
for n in names:
    f, e = out / (n + '.txt'), here / 'expected' / (n + '.txt')
    if not f.exists():
        print('MISSING  %s' % n); fail = 1; continue
    a = f.read_text().rstrip('\n') + '\n'
    b = e.read_text().rstrip('\n') + '\n'
    k, why = classify(a, b, 1e-3 if n.startswith(('green_sweep', 'audit_r3')) else 0)
    print('%-8s %s%s' % (k, n, ('   (' + why + ')') if why else ''))
    fail |= k == 'DIFF'
sys.exit(fail)

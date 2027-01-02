"""Compare a command's output with the stored one.  Usage: compare_outputs.py MODE ACTUAL EXPECTED

Modes
  exact     byte-identical
  ws        identical after collapsing all runs of white space (GAP breaks long output lines at the screen width)
  gapws     as ws, after dropping GAP's "#I " information lines (missing optional data tables of other packages)
  gapsets   as ws, with the entries of every flat list of integers sorted (lists indexed by conjugacy classes,
            whose order GAP does not fix: two installations of GAP 4.16.1 printed one such list in two orders)
  multiset  the same lines with the same multiplicities, in any order (verifiers that print parallel results)
  fem       the same lines, numbers equal to 1e-6 relative, and every "max difference" below 1e-9
Exit status 0 if equal, 1 otherwise.
"""
import re
import sys

mode, actual, expected = sys.argv[1:4]
a = open(actual, 'rb').read()
b = open(expected, 'rb').read()


def words(data, drop_info=False):
    lines = data.decode().splitlines()
    if drop_info:
        lines = [s for s in lines if not s.startswith('#I ')]
    return ' '.join(lines).split()


LIST = re.compile(r'\[([\s\d,-]*)\]')


def sortlists(data):
    text = ' '.join(data.decode().split())
    return LIST.sub(lambda m: '[' + ','.join(sorted(m.group(1).replace(' ', '').split(','), key=lambda s: (len(s), s))) + ']', text)


NUM = re.compile(r'-?\d+\.\d+(?:e[-+]?\d+)?')


def fem_equal(x, y):
    xs, ys = x.decode().splitlines(), y.decode().splitlines()
    if len(xs) != len(ys):
        return False
    for s, t in zip(xs, ys):
        if NUM.sub('#', s) != NUM.sub('#', t):
            return False
        u, v = [float(m) for m in NUM.findall(s)], [float(m) for m in NUM.findall(t)]
        if 'max difference' in s:
            if not u[-1] < 1e-9:
                return False
            u, v = u[:-1], v[:-1]
        if any(abs(p - q) > 1e-6 * max(1.0, abs(q)) for p, q in zip(u, v)):
            return False
    return True


if mode == 'exact':
    ok = a == b
elif mode == 'ws':
    ok = words(a) == words(b)
elif mode == 'gapsets':
    ok = sortlists(a) == sortlists(b)
elif mode == 'gapws':
    ok = words(a, True) == words(b, True)
elif mode == 'multiset':
    ok = sorted(a.splitlines()) == sorted(b.splitlines())
elif mode == 'fem':
    ok = fem_equal(a, b)
else:
    raise SystemExit(f'unknown mode {mode}')
sys.exit(0 if ok else 1)

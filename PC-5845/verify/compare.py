#!/usr/bin/env python3
"""Compare the outputs of run.sh (out/<name>.txt) with the run's own stored outputs (expected/<name>.out).

  python3 -I compare.py            (from the folder verify/)

Written for this submission; it is not part of the run. Most of the run's scripts end with an assertion or print
"ALL ... CHECKS PASSED"; this script also makes the comparison with the stored outputs a pass criterion:
  - printed running times are not compared: in a line that ends with "(<n> s)" or reads "total time <n> s" the number
    of seconds is ignored (only verify_reduction prints such lines);
  - otherwise the two texts must agree line by line after every number is replaced by a placeholder;
  - integers must agree exactly;
  - a number with a decimal point or an exponent may differ by at most 2 units of its last printed digit, or by a
    relative 1e-9; and two numbers of modulus at most 1e-12 (round-off residuals) count as equal.
So a change in the last printed digit, which other versions of Python or of the numerical libraries can cause, does
not fail the check, while any other change in a printed value does. Exit status 0 iff all outputs agree.
"""
import os, re, sys

NUM = re.compile(r'(?<![A-Za-z_])[-+]?(?:\d+\.\d+|\.\d+|\d+)(?:[eE][-+]?\d+)?')
TIME = [re.compile(r'\((\d+) s\)$'), re.compile(r'^total time (\d+) s$')]


def untime(line):
    for p in TIME:
        line = p.sub(lambda m: m.group(0).replace(m.group(1), '<t>'), line)
    return line


def unit(tok):
    """2 units of the last printed digit of a number token, or None for an integer."""
    m = re.fullmatch(r'[-+]?(\d*)(?:\.(\d*))?(?:[eE]([-+]?\d+))?', tok)
    dec, exp = m.group(2), m.group(3)
    if dec is None and exp is None:
        return None
    return 2 * 10.0 ** (int(exp or 0) - len(dec or ''))


def same_number(a, b):
    if a == b:
        return True
    x, y = float(a), float(b)
    ua, ub = unit(a), unit(b)
    if ua is None and ub is None:
        return False                         # integers: exact
    if abs(x) <= 1e-12 and abs(y) <= 1e-12:
        return True                          # both are round-off residuals
    tol = max(ua or 0.0, ub or 0.0)
    return abs(x - y) <= tol or abs(x - y) <= 1e-9 * max(abs(x), abs(y))


def compare(out, exp):
    a = [untime(l) for l in open(out, encoding='utf-8').read().rstrip('\n').split('\n')]
    b = [untime(l) for l in open(exp, encoding='utf-8').read().rstrip('\n').split('\n')]
    if len(a) != len(b):
        return [f'{len(a)} lines, expected {len(b)}'], []
    bad, loose = [], []
    for i, (la, lb) in enumerate(zip(a, b), 1):
        if la == lb:
            continue
        if NUM.sub('#', la) != NUM.sub('#', lb):
            bad.append(f'line {i}: text differs: {la[:150]!r} vs {lb[:150]!r}')
            continue
        diff = [(ta, tb) for ta, tb in zip(NUM.findall(la), NUM.findall(lb)) if ta != tb]
        wrong = [(ta, tb) for ta, tb in diff if not same_number(ta, tb)]
        if wrong:
            bad.append(f'line {i}: {wrong[0][0]} vs {wrong[0][1]}: {la[:150]!r}')
        else:
            loose.append(f'line {i}: ' + ', '.join(f'{ta} (stored {tb})' for ta, tb in diff))
    return bad, loose


def main():
    jobs = [l.split('#', 1)[0].strip() for l in open('jobs.txt', encoding='utf-8')]
    jobs = [j for j in jobs if j]
    nbad = 0
    for n in jobs:
        bad, loose = compare(f'out/{n}.txt', f'expected/{n}.out')
        if bad:
            nbad += 1
            print(f'DIFFERENT {n}')
            for x in bad[:10]:
                print('    ' + x)
        elif loose:
            print(f'MATCH     {n}  ({len(loose)} line(s) differ only in a last printed digit or in round-off residuals)')
            for x in loose[:5]:
                print('    ' + x)
        else:
            print(f'MATCH     {n}  (identical apart from printed running times)' if n == 'verify_reduction' else f'MATCH     {n}  (identical)')
    print(f'{len(jobs) - nbad} of {len(jobs)} outputs agree with the run\'s stored outputs')
    sys.exit(1 if nbad else 0)


if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()

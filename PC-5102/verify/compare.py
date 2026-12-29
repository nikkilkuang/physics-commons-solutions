#!/usr/bin/env python3
"""Compare the outputs of run.sh (out/<name>.txt) with the run's stored outputs (expected/<file>.txt). Information only.

  python3 compare.py            (from the folder verify/)

Written for this submission; it is not part of the run. Where a stored file holds several jobs, or more than the jobs of
jobs.txt, the corresponding lines are compared. Lines are matched in order. In each pair of lines every number is
compared, and the text around the numbers must be the same (up to white space). For each file the script prints
whether the text agrees, how many numbers are identical, and the largest relative difference among the numbers printed
with 6 or more significant digits and modulus above 1e-9 (the computed values), with its line. The other numbers are
mostly residuals and differences, such as |u - u_per| for a nearly periodic field, that change with round-off between machines
and library versions; for them only the count of differing ones is printed. Timings are skipped. check.py, not this
script, decides whether a run passes. Exit status is always 0.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
NUM = re.compile(r'(?<![A-Za-z_])[-+]?(?:\d+\.\d+|\.\d+|\d+)(?:[eE][-+]?\d+)?')
SKIP = re.compile(r'(time \d+ s|setup \d+s|total \d+s|\(\d+ s\))')

# stored file: list of (job name, function that selects the lines of the stored file for this job)
def first_last(lines):
    return [lines[0], lines[-1]]


def spectrum(lines):  # the stored file holds only the spectrum lines; out/ also holds the stderr line "no form ..."
    return [l for l in lines if l.startswith('m=')]


PLAN = [
    ('check_closed_forms', [('closed_forms', None)]),
    ('check_identities', [('identities', None)]),
    ('growth_sign', [('growth_sign', None)]),
    ('lorenz_static', [('lorenz_static_' + q, None) for q in
                       ('a0.0_r8', 'a0.6_r8', 'a-0.6_r8', 'a0.8_r8', 'a-0.8_r8', 'a0.6_r6', 'a0.6_r10')]),
    ('test_final_state', [('final_state_' + q, None) for q in ('a0.0_r8', 'a0.6_r8', 'a0.6_r12')]),
    ('test_final_state_a-0.8_J24', [('final_state_a-0.8_r8_J24', None)]),
    ('cures_m1', [('cures', None)]),
    ('projection', [('projection', None)]),
    ('run_lg', [('run_lg_m0_J14', first_last), ('run_lg_m1_J14', first_last)]),
    ('step_small', [('step_small', None)]),
    ('step_generator', [('step_generator_J' + J, spectrum) for J in '34']),
] + [('freq_' + q + ('_J40' if q == 'a0.9_r8.0' else '_J30'), [('freq_' + q, None)]) for q in
     ('a0.0_r8.0', 'a0.6_r8.0', 'a-0.6_r8.0', 'a0.8_r8.0', 'a-0.8_r8.0', 'a0.6_r6.0', 'a0.9_r8.0')]


def read(p):
    return [l for l in open(p).read().splitlines() if l.strip()] if os.path.exists(p) else None


def digits(tok):
    """number of significant digits printed in a number token"""
    m = re.fullmatch(r'[-+]?(\d*)(?:\.(\d*))?(?:[eE][-+]?\d+)?', tok)
    return len((m.group(1) + (m.group(2) or '')).lstrip('0'))


def compare(ours, theirs):
    """ours, theirs: lists of lines.  Returns (text agrees, identical numbers, total, differing short numbers,
    largest rel. diff. of numbers with >= 6 digits, its line)"""
    same_text, ident, total, short, worst, where = len(ours) == len(theirs), 0, 0, 0, 0.0, ''
    for a, b in zip(ours, theirs):
        a, b = SKIP.sub('', a), SKIP.sub('', b)
        if ''.join(NUM.sub('#', a).split()) != ''.join(NUM.sub('#', b).split()):
            same_text = False
            continue
        for x, y in zip(NUM.findall(a), NUM.findall(b)):
            total += 1
            if x == y:
                ident += 1
                continue
            fx, fy = float(x), float(y)
            if min(digits(x), digits(y)) < 6 or max(abs(fx), abs(fy)) < 1e-9:
                short += 1
                continue
            r = abs(fx - fy) / max(abs(fx), abs(fy), 1e-300)
            if r > worst:
                worst, where = r, f'{x} vs {y} in: {b.strip()[:100]}'
    return same_text, ident, total, short, worst, where


# The stored assemble_td output covers all 25 modes; only the line with max_l |H_td - H_fd| is compared, for m = 1, 2, 12.
def assemble():
    ours = ''.join(read(os.path.join(HERE, 'out', 'assemble_td_a0.6_r8.0.txt')) or [])
    theirs = ''.join(read(os.path.join(HERE, 'expected', 'assemble_td_a0.6_r8.0.txt')) or [])
    get = lambda s: dict(re.findall(r'\b(\d+):(\S+)', s.split('max_l |H_td - H_fd|:')[1].split('(')[0])) if 'max_l' in s else {}
    o, t = get(ours), get(theirs)
    return ', '.join(f'm={m}: {o.get(m)} (run {t.get(m)})' for m in ('1', '2', '12'))


print(f'{"stored file":34s} {"text":6s} {"identical numbers":>18s} {"residuals differing":>20s}   largest rel. difference of values')
for f, jobs in PLAN:
    theirs = read(os.path.join(HERE, 'expected', f + '.txt'))
    ours, missing = [], False
    for name, pick in jobs:
        o = read(os.path.join(HERE, 'out', name + '.txt'))
        missing = missing or not o
        ours += (pick(o) if pick else o) if o else []
    if theirs is None or missing:
        print(f'{f:34s} missing')
        continue
    if f == 'run_lg':  # the stored file has two lines for each J = 10, 14, 18, 22 and m = 0, 1; J = 14 is lines 5-8
        theirs = theirs[4:8]
    if f == 'test_final_state':  # the stored file also has a=-0.8M with J=14 (not rerun)
        theirs = theirs[:21]
    st, i, n, sh, w, where = compare(ours, theirs)
    print(f'{f:34s} {"same" if st else "DIFF":6s} {f"{i} of {n}":>18s} {sh:>20d}   {w:.1e}' + (f'  ({where})' if w else ''))
print(f'{"assemble_td_a0.6_r8.0":34s} max_l |H_td - H_fd|: {assemble()}')

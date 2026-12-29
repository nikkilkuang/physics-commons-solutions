#!/usr/bin/env python3
"""Checks the outputs that run.sh wrote to out/ against the statements of proof.md, and the intervals of Theorem 8 that
run.sh proved again against the run's certificates in data/.  Written for this package; it does not import the run's code.

  python3 check.py quick|full

- Computer algebra (cap_derive, cap_sys, cap_identities, pointcharge_check, scale_invariant_identities and part 1 of
  scale_invariant_horizon): the output must equal expected/<name>.txt, the output of the same program under the pinned
  versions of requirements.txt. These outputs are lists of residuals, which are all 0, and exact or 12- to 15-digit values.
- Numbers: each one is compared with the statement of proof.md, with a margin far above round-off (stated in each check).
- Theorem 8, intervals proved again: every selected interval must be PROVED, and the new certificate must have the
  interval, the centre data X, |F - r xi|/r and the curvature bound K of the stored one (relative difference <= 1e-3 for
  dev and K; these come from the untrusted numerical candidate and differ in their last digits between machines).
Exit status 0 iff every check passes.
"""
import json, os, re, sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
OUT, EXP, DATA = (os.path.join(HERE, d) for d in ('out', 'expected', 'data'))
MODE = sys.argv[1] if len(sys.argv) > 1 else 'quick'
bad, lines = 0, []
CH = {'q1.5': '3/2', 'q1.6': '8/5', 'q2': '2', 'q2.4': '12/5'}


def rec(ok, msg):
    global bad
    bad += not ok
    lines.append(('PASS ' if ok else 'FAIL ') + msg)


def rd(name, d=OUT):
    p = os.path.join(d, name + '.txt')
    return open(p, encoding='utf-8').read() if os.path.exists(p) else ''


def num(s):
    return float(s)


# 1. computer algebra: exact agreement with the reference output
for name in ('derive', 'sys', 'identities', 'pointcharge', 'si_identities'):
    rec(rd(name) != '' and rd(name) == rd(name, EXP), f'{name}: output equals expected/{name}.txt (all residuals 0)')
part1 = lambda s: s.split('\n\n')[0]
rec(rd('si_horizon') != '' and part1(rd('si_horizon')) == part1(rd('si_horizon', EXP)),
    'si_horizon, part 1 (identities and the inequality R_abcd^2 <= 144 of Theorem 10(ii)): equals expected/si_horizon.txt')
p = rd('pointcharge')
rec('a= 0.677490746943573' in p and 'd(a^2)/dlam= 0' in p,
    'Theorem 8(a), arXiv:1412.1830 (II.10)-(II.11): a_max = 0.677490746943573 at lambda = (sqrt33 - 3)/2')

# 2. Theorem 8: coverage and summary (exact fractions in cap_cover.py)
TAB = {'q1.5': (.6774, 164, 14, 132.4, 79.7, .223, .774), 'q1.6': (.677, 124, 12, 100.6, 59.2, .104, .367),
       'q2': (.65, 107, 12, 53.7, 36.4, .118, .152), 'q2.4': (.6, 104, 14, 43.5, 30.6, .883, .056)}
for k, (lo, nf, nl, Kf, Kl, df, dl) in TAB.items():
    s = rd('cover_' + k)
    m1 = re.search(r'finite part covers .* with (\d+) intervals .* large-amplitude part covers .* with (\d+) intervals', s)
    m2 = re.search(r'largest \|F-r xi\|/r: finite (\S+), large (\S+);  Kretschmann scalar <= (\S+) \(finite\), (\S+) \(large', s)
    ok = bool(m1 and m2) and ('ALL AMPLITUDES a>=%.7f COVERED' % lo) in s and (int(m1.group(1)), int(m1.group(2))) == (nf, nl)
    ok = ok and (num(m2.group(3)), num(m2.group(4))) == (Kf, Kl) and num(m2.group(1)) <= df <= 1 and num(m2.group(2)) <= dl <= .9
    rec(ok, f'Theorem 8, q = {CH[k]}: intervals cover all a >= {lo} ({nf} finite + {nl} large-amplitude), K_q = {Kf} '
            f'(large a: {Kl}), largest |F-r xi|/r <= {df} (finite, limit 1) and {dl} (large, limit 0.9)')
rec(sum(v[1] + v[2] for v in TAB.values()) == 551, 'Theorem 8: 551 certified intervals in total')

# 3. Theorem 8: double-precision integration of the original system (5.11) from the certified centre data
for k in TAB:
    rows = re.findall(r'a in \[(\S+),(\S+)\] centre \S+: found amplitude (\S+)  u\(oo\)=(\S+)  Z\(oo\)-1=(\S+)  constraints (\S+)  '
                      r'max K=(\S+) at s=\S+ \(certificate K<=(\S+)\)', rd('check_' + k))
    ok = len(rows) == TAB[k][1] and all(float(a) - 1e-5 <= float(f) <= float(b) + 1e-5 and abs(float(u)) < 2e-3 and
                                        abs(float(z)) < 2e-3 and float(c) < 1e-10 and float(K) <= float(Kc)
                                        for a, b, f, u, z, c, K, Kc in rows)
    worst = max((abs(float(r[3])) for r in rows), default=0.)
    rec(ok, f'Theorem 8, q = {CH[k]}: all {len(rows)} finite intervals: an ordinary integration from the centre data finds an '
            f'amplitude inside the interval, |u(oo)| and |Z(oo)-1| < 2e-3 (largest |u(oo)| {worst:.1e}), constraints < 1e-10, '
            'largest K below the certified bound')

# 4. tests of the verifier
s = rd('tm')
m = re.search(r'200 random expressions: violations (\d+), largest error/bound (\S+)', s)
rec(bool(m) and m.group(1) == '0' and float(m.group(2)) < 1, 'cap_tm.py: 200 random expressions, 0 violations, error/bound < 1')
s = rd('destroy').splitlines()
rec(len(s) == 14 and s[0].startswith('original: (True') and all(' rejected: ' in x for x in s[1:]),
    'cap_destroy.py: the original candidate is accepted, all 13 manipulated inputs are rejected')
for name in ('test_finite', 'test_large'):
    s = rd(name)
    viol = re.findall(r'violations (\d+) of (\d+)', s)
    rec(s.startswith('verify: (True') and len(viol) == 2 and all(v == '0' for v, n in viol),
        f'cap_test.py ({name[5:]}): 60-digit integrations of (5.11) lie inside the enclosures, '
        f'{viol[-1][1] if viol else "?"} comparisons, 0 violations')

# 5. Theorem 9: onset amplitudes of the linearised system (5.17) against the DeTurck code
rows = re.findall(r"onset a = \['(\S+)'\]   \(DeTurck code (\S+)\)", rd('si_onset'))
rec(len(rows) == 6 and all(abs(float(a) - float(b)) <= 1e-7 for a, b in rows),
    'Theorem 9 check: 6 onset amplitudes of (5.17) agree with the DeTurck code to 1e-7: ' + ', '.join(b for a, b in rows))

# Corollary 7 (arithmetic, no program output): q = Delta lies in the range q < sqrt2 m of Theorem 9 iff 2 m^2 - Delta^2 > 0,
# with m^2 = (Delta-1)(Delta-2) (vector), (Delta-3/2)^2 (fluid), Delta(Delta-3) (scalar); the stated thresholds are the roots
TH = [('vector', lambda D: 2 * (D - 1) * (D - 2) - D * D, 3 + 5 ** .5),
      ('fluid', lambda D: 2 * (D - 1.5) ** 2 - D * D, 3 * (2 + 2 ** .5) / 2),
      ('scalar', lambda D: 2 * D * (D - 3) - D * D, 6.)]
rec(all(f(t - 1e-9) < 0 < f(t + 1e-9) and all(f(D) > 0 for D in (t + 1, t + 10, t + 100)) for _, f, t in TH),
    'Corollary 7: q = Delta < sqrt2 m exactly for Delta > ' + ', '.join(f'{t:.4f} ({n})' for n, _, t in TH))

# 6. Theorem 10: proved enclosures of a(Y0), the numerical family and the tidal exponent
enc = {y: (float(a), float(b)) for y, a, b in re.findall(r'^\s*(\S+)\s+(\S+) < a < (\S+)\s', rd('horizon_bound'), re.M)}
TEN = {'5.99': 0.2968904, '5.5': 0.4021045, '5': 0.4769800, '4': 0.6250849, '3.68': 0.6774860, '2': 1.0748832, '1': 1.6310336,
       '0.1': 5.4464605, '0.01': 17.310814}
ok = len(enc) == 12 and all(b - a <= 1e-6 for a, b in enc.values()) and all(enc[y][0] - 5e-7 <= v <= enc[y][1] + 5e-7 for y, v in TEN.items())
rec(ok, 'Theorem 10(iii): 12 proved enclosures of a(Y0), each of width <= 1e-6, contain the values of the table of section 5‴ '
        'to 5e-7')
rec('5.99' in enc and enc['5.99'][1] < 0.29690 and '3.68' in enc and enc['3.68'][1] < 0.677490746943573,
    'Theorem 10(iii): a(5.99) < 0.29690, and a(3.68) < a_max = 0.677490746943573')
s = rd('si_horizon')
tab = re.findall(r'^\s*(\d\S*)\s+\S+\s+(\S+)\s+\S+\s+\S+\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+) (\S+) (\S+)\s+(True|False)$', s, re.M)
ok = len(tab) == 17 and all(float(K) <= 144.00005 and chi == '0.707107' and E2 == '3.00000' and float(c) < 1e-10 and
                            (k1, k2, k3) == ('1.00000000',) * 3 and mono == 'True' for y, a, K, chi, E2, c, k1, k2, k3, mono in tab)
fam = {y: float(a) for y, a, *_ in tab}
ok = ok and all(abs(fam[y] - (enc[k][0] + enc[k][1]) / 2) < 1e-6 for y, k in (('5.99000', '5.99'), ('5.50000', '5.5'), ('4.00000', '4'),
                                                                             ('2.00000', '2'), ('0.10000', '0.1'), ('0.01000', '0.01')))
rec(ok, 'Theorem 10, numerical family (17 values of Y0): max R_abcd^2 <= 144 (to the 4 printed decimals), max chi = 0.707107, '
        'max E^2 = 3, k_i -> 1 at the boundary, monotone; its a(Y0) agree with the proved enclosures to 1e-6')
td = re.findall(r'^\s*(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)$', s.split('tidal force')[-1], re.M)
td = [t for t in td if re.match(r'^\d', t[0])]
rec(len(td) == 8 and all(abs(float(t[4]) - float(t[5])) < 1e-4 and 0 < float(t[1]) < 1 for t in td),
    'Theorem 10(v): along an infalling geodesic d ln R(T,phi,T,phi)/d ln V = gamma0 - 2 to 1e-4, 0 < gamma0 < 1, for 8 values of Y0')

# 7. Theorem 8: intervals proved again, compared with the stored certificates
def stored(k):
    L = json.load(open(os.path.join(DATA, f'cap_{k}_finite.json'))) + json.load(open(os.path.join(DATA, f'cap_{k}_large.json')))
    key = lambda z: ('a', tuple(z['a'])) if 'a' in z else ('delta', tuple(z['delta']))
    return {key(z): z for z in L}, key


def compare(prefix, k, n_expected):
    S, key = stored(k)
    log = rd(f'{prefix}_{k}')
    m = re.search(r'DONE q=\S+: (\d+) of (\d+) intervals proved', log)
    p = os.path.join(OUT, f'{prefix}_{k}.json')
    new = json.load(open(p)) if os.path.exists(p) else []
    ok = bool(m) and int(m.group(1)) == int(m.group(2)) == n_expected == len(new) and 'FAILED' not in log
    worst = 0.
    for z in new:
        s = S.get(key(z))
        ok = ok and s is not None and z['X'] == s['X'] and z['dev'] <= (1 if 'a' in z else .9)
        if s is not None:
            for f in ('dev', 'K'):
                d = abs(z[f] - s[f]) / abs(s[f]); worst = max(worst, d); ok = ok and d <= 1e-3
    rec(ok, f'Theorem 8, q = {CH[k]}: {len(new)} of {n_expected} intervals PROVED again; interval, centre data, dev and K as in the '
            f'stored certificate (largest relative difference of dev, K: {worst:.1e})')


for k, n in (('q1.5', 10), ('q1.6', 9), ('q2', 10), ('q2.4', 9)):
    compare('recheck', k, n)
s = rd('det')
m = re.search(r'DONE: (\d+) intervals, (\d+) without proof, smallest ratio (\S+)', s)
rec(bool(m) and m.group(1) == '52' and m.group(2) == '0' and float(m.group(3)) > .5,
    'Lemma 8.2, separate check (cap_det.py): det T(p) != 0 on all 52 large-amplitude intervals' + (f', smallest ratio {m.group(3)}' if m else ''))
if MODE == 'full':
    for k in TAB:
        compare('full', k, TAB[k][1] + TAB[k][2])

lines.append('ALL %d CHECKS PASSED' % len(lines) if not bad else f'{bad} CHECK(S) FAILED')
print('\n'.join(lines))
sys.exit(1 if bad else 0)

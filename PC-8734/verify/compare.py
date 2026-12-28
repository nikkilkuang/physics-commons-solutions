#!/usr/bin/env python3
"""Compare the results that run.sh wrote to data/ with the run's stored results in expected/ (copied unchanged from
the run's solution/data/).  Written for this package; it checks reproducibility only, not the mathematics.

  python3 compare.py quick|full

For every file of the mode, every number in the JSON tree is compared with its stored value: it passes if
|new - stored| <= 1e-6 * max(|new|, |stored|) + 1e-9.  Strings, list lengths and keys must agree exactly.
Two stored files contain numbers that are differences of nearly equal entropies, or are the output of a deliberately
ill-conditioned division; their last digits depend on the eigenvalue solver.  For these numbers only (listed in LOOSE)
the tolerance is 1e-3 relative, and the largest deviation is printed.  Exit status 0 iff every file passes.
"""
import json, math, os, re, sys

QUICK = ['theorem2_slit', 'fold_inequality', 'fold_bounds_L400_b20_tw10', 'fold_bounds_L800_b20_tw10', 'fold_late_L400_b10',
         'fold_old_L400_b10', 'fold_xxz_0.5', 'fold_xxz_1', 'rings_xxz_N20_D0.5', 'rings_potts_N12', 'maps', 'cross_ratio',
         'mixed_strip_L200_b10', 'mixed_strip_L400_b20', 'explicit_ring_L400_b20', 'explicit_reversed_L400_b20',
         'explicit_halves_L400_b20', 'slits_two_L400_b40_e4', 'slits_rule', 'joined_L400_b20_tau20_line',
         'joined_L400_b20_tau20_tw20', 'orbifold', 'upper_bound', 'upper_bound_potts_N8', 'upper_bound_potts_N10',
         'upper_bound_potts_N12', 'step6', 'segment_L400_b20', 'single_states_L200_b10', 'single_states_L400_b20']
FULL = QUICK + ['rings_xxz_N24_D0.5', 'rings_potts_N14', 'potts_rule_ground', 'potts_rule_slit1', 'potts_rule_slit2',
                'potts_rule_slit4', 'potts_rule_smooth2', 'potts_rule_smooth4', 'potts_rule_smooth8', 'potts_rule_smooth16',
                'potts_rule_all']
# (file, regex on the path of a number): numbers that are differences of nearly equal entropies (slits_rule: smooth joint
# minus slit, and the range of these differences), or the variant (a) of the bound (2.15a) in step6.json (entry [1] of
# 'standard' and 'joined'), whose ill-conditioned division check_step6.py exhibits on purpose
LOOSE = [('slits_rule', r'^/(eps = [0-9]+/smooth|range)'), ('step6', r'^\[[0-9]+\]/(standard|joined)\[1\]$')]
TIGHT, LOOSE_TOL = 1e-6, 1e-3
HERE = os.path.dirname(os.path.abspath(__file__))


def walk(x, y, path, out):
    if isinstance(x, dict) and isinstance(y, dict):
        if set(x) != set(y):
            out.append((math.inf, path + ' (keys differ)'))
        for k in set(x) & set(y):
            walk(x[k], y[k], path + '/' + k, out)
    elif isinstance(x, list) and isinstance(y, list):
        if len(x) != len(y):
            out.append((math.inf, path + f' (length {len(x)} vs {len(y)})'))
            return
        for i, (u, v) in enumerate(zip(x, y)):
            walk(u, v, path + f'[{i}]', out)
    elif isinstance(x, bool) or isinstance(y, bool) or not (isinstance(x, (int, float)) and isinstance(y, (int, float))):
        if x != y:
            out.append((math.inf, path + f' ({str(x)[:40]!r} vs {str(y)[:40]!r})'))
    elif x != y:
        if any(isinstance(z, float) and (math.isnan(z) or math.isinf(z)) for z in (x, y)):
            out.append((0.0 if (x != x and y != y) else math.inf, path))
        else:
            out.append((abs(x - y) / (max(abs(x), abs(y)) + 1e-9 / TIGHT), path))


def main():
    names = FULL if (sys.argv[1:] or ['quick'])[0] == 'full' else QUICK
    bad = 0
    print(f'{"file":34s} {"numbers":>8s} {"largest relative deviation":>27s}  where')
    for nm in names:
        new, old = os.path.join(HERE, 'data', nm + '.json'), os.path.join(HERE, 'expected', nm + '.json')
        if not os.path.exists(new):
            print(f'{nm:34s} MISSING in data/'); bad += 1
            continue
        a, b = json.load(open(new)), json.load(open(old))
        out = []
        walk(a, b, '', out)
        count = [0]

        def n(z):
            if isinstance(z, dict):
                for v in z.values(): n(v)
            elif isinstance(z, list):
                for v in z: n(v)
            elif isinstance(z, (int, float)) and not isinstance(z, bool): count[0] += 1
        n(b)
        loose = [p for f, p in LOOSE if f == nm]
        worst_t = max([d for d in out if not any(re.search(p, d[1]) for p in loose)] or [(0.0, '')])
        worst_l = max([d for d in out if any(re.search(p, d[1]) for p in loose)] or [(0.0, '')])
        ok = worst_t[0] <= TIGHT and worst_l[0] <= LOOSE_TOL
        bad += not ok
        print(f'{nm:34s} {count[0]:8d} {worst_t[0]:27.1e}  {worst_t[1][:70]}' + ('' if ok else '   FAIL'))
        if loose:
            print(f'{"":34s} {"":8s} {worst_l[0]:27.1e}  {worst_l[1][:70]} (tolerance {LOOSE_TOL:g}, see compare.py)')
    print(f'{len(names) - bad} of {len(names)} files agree with the stored results' + ('' if not bad else f'; {bad} FAILED'))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())

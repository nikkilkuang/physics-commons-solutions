"""Test (not a step of the verification): the output second_slope.jsonl against P'(alpha) of orbits from a time integration (orbit() of ../../solution/code_extension/tests/compare_tail.py).
python3 sample_second.py PROCESSES NUMBER [OUT.jsonl]
(0) with exact fractions: the blocks of part B have no common interior points, and in every part of TABLE_B their areas have the right sum
(1) part B: NUMBER random blocks, one random point in each: P' - 4 must not be smaller than the lower bound of the line (which is rounded to the nearest double)"""
import os, sys, json
from fractions import Fraction
from concurrent.futures import ProcessPoolExecutor
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True
for f in ('../../solution/code_slope/tests', '../../solution/code_slope', '../../solution/code_extension', '../../solution/code_extension/tests', '.'): sys.path.append(os.path.join(HERE, f))
from sample_slope import slope
import own_slope_new as o
def one(a):
    c0, c1, a0, a1, low, seed = a; r = np.random.default_rng(seed); c = c0 + (c1 - c0) * r.random(); al = max(1.65, a0 + (a1 - a0) * r.random())
    if al > a1: return None
    P, dP = slope(al, c); return c, al, dP - 4, low
if __name__ == '__main__':
    R = [json.loads(l) for l in open(sys.argv[3] if len(sys.argv) > 3 else os.path.join(HERE, 'second_slope.jsonl'))]
    B = [(r['c'][0], r['c'][1], r['alpha'][0], r['alpha'][-1], r['low']) for r in R if r['kind'] == 'B' and len(r['alpha']) > 1]
    for u, v, a1, k in o.TABLE_B:
        S = [[Fraction(x) for x in b[:4]] for b in B if u <= (b[0] + b[1]) / 2 <= v]; S.sort()
        area = sum((b[1] - b[0]) * (b[3] - b[2]) for b in S); full = (Fraction(v) - Fraction(u)) * (Fraction(a1) - Fraction(float(np.pi / 2)))
        common = 0
        for i, x in enumerate(S):
            for y in S[i + 1:]:
                if y[0] >= x[1]: break
                common += x[2] < y[3] and y[2] < x[3]
        print('c in [%g, %g]: %d blocks, common interior points: %d pairs, area %s' % (u, v, len(S), common, 'exactly the whole region' if area == full else 'covered: %.9f' % float(area / full)))
    rnd = np.random.default_rng(11); pick = rnd.choice(len(B), size=min(int(sys.argv[2]), len(B)), replace=False)
    with ProcessPoolExecutor(int(sys.argv[1])) as ex: T = [t for t in ex.map(one, [(*B[i], int(i)) for i in pick]) if t]
    d = [t[2] - t[3] for t in T]; print('%d points: P\' - 4 minus the bound of the block: smallest %.5f, median %.5f; violations: %d; smallest P\' - 4: %.5f' % (len(T), min(d), np.median(d), sum(x < 0 for x in d), min(t[2] for t in T)))

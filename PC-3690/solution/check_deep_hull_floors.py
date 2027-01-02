"""Check both systole floors on every physical hull in the deep-box comparison."""
from argparse import ArgumentParser
from fractions import Fraction
from hashlib import sha256
from math import ceil, floor
import json

from audit_deep_marked_values import D, triangular
from check_deep_marked_values import MARKED, VERSIONS


def close_rows(lo, hi, dual, lower, upper):
    pivots = [(Fraction(float(a)), Fraction(float(b))) for a, b in zip(lo[:5], hi[:5], strict=True)]
    p = [floor(D * (1 / b if dual else a)) for a, b in pivots]
    assert min(p) > D // 8
    order = list(range(5)) if dual else list(reversed(range(5)))
    z = [0] * 5
    leaves = 0
    tested = 0

    def visit(k, total):
        nonlocal leaves, tested
        if k == 5:
            assert z == [0] * 5, (dual, z, total)
            leaves += 1
            return
        i = order[k]
        assert int(lower[i, i]) == int(upper[i, i]) == D
        assert all(lower[i, j] == upper[i, j] == 0 for j in order[k+1:])
        a = sum(min(int(lower[i,j])*z[j], int(upper[i,j])*z[j]) for j in order[:k])
        b = sum(max(int(lower[i,j])*z[j], int(upper[i,j])*z[j]) for j in order[:k])
        # A squared norm below one requires |(Tz)_i| < sqrt(8) < 3.
        for xi in range(ceil(Fraction(-3*D-b,D)), floor(Fraction(3*D-a,D))+1):
            tested += 1
            z[i] = xi
            point_floor = max(0, a+D*xi, -(b+D*xi))
            value = total + p[i]*point_floor**2
            if value < D**3:
                visit(k+1, value)
        z[i] = 0

    visit(0,0)
    assert leaves == 1
    return tested


def check(objective):
    file = MARKED / f'deep_{objective}.json'
    data = json.loads(file.read_text())
    counts = [0,0]
    for row in data['tests']:
        for side, rank, _, lower, upper in triangular(row['lo'],row['hi']):
            if rank == 1:
                counts[side] += close_rows(row['lo'],row['hi'],side,lower,upper)
    out = dict(objective=objective, inputs=len(data['boxes']), hulls=len(data['tests']),
               source_sha256=sha256(file.read_bytes()).hexdigest(), squared_floor=1,
               tested_coordinates=counts)
    (MARKED / f'deep_{objective}_floors.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out,flush=True)


if __name__ == '__main__':
    args = ArgumentParser()
    args.add_argument('objectives', choices=tuple(VERSIONS), nargs='+')
    for obj in args.parse_args().objectives:
        check(obj)

"""Count simple unlabeled degree-two-to-four graphs at small edge budgets."""
from argparse import ArgumentParser
from collections import Counter
from functools import cache
from itertools import product
import json
from math import comb, factorial, gcd, prod
from pathlib import Path

from burnside import partitions


@cache
def permutation_types(n):
    """Cycle lengths and number of permutations of that type in S_n."""
    order = factorial(n)
    types = []
    for shape in partitions(n):
        centralizer = prod(s**a * factorial(a) for s,a in Counter(shape).items())
        types.append((shape, order // centralizer))
    assert sum(weight for _, weight in types) == order
    return types


@cache
def distribute_group(length, other, remaining, number, need):
    """Choose edge orbits from one cycle to equal target cycles."""
    common = gcd(length, other)
    cost = other // common
    other_cost = length // common
    choices = min(common, remaining // other_cost, need // cost)
    rows = []

    def choose(j, free, left, assignments, weight):
        if j == 0:
            changes = ((other,remaining),) * free + assignments
            rows.append((need-left, changes, weight))
            return
        for take in range(min(free, left//(j*cost)) + 1):
            value = remaining - j*other_cost
            added = ((other,value),)*take if value else ()
            ways = comb(free,take) * comb(common,j)**take
            choose(j-1, free-take, left-j*cost*take, added+assignments, weight*ways)

    choose(choices, number, need, (), 1)
    return rows


@cache
def fixed(state):
    """Simple invariant graphs realizing each cycle's exact remaining degree."""
    if not state:
        return 1
    size = sum(s for s,_ in state)
    if any(d >= size for _,d in state) or sum(s*d for s,d in state) % 2:
        return 0
    length, degree = state[-1]
    groups = tuple(Counter(state[:-1]).items())
    lower_distances = (length - 1) // 2
    result = 0
    # Each non-diameter cyclic distance contributes degree two, the diameter one.
    for diameter in range(1 + int(length % 2 == 0)):
        for pairs in range(min(lower_distances, (degree-diameter)//2)+1):
            need = degree - diameter - 2*pairs
            def complete(index, left, updated):
                if index == len(groups):
                    return fixed(tuple(sorted(updated))) if left == 0 else 0
                if left == 0:
                    rest = tuple(item for item,count in groups[index:] for _ in range(count))
                    return fixed(tuple(sorted(updated + rest)))
                (other, remaining), number = groups[index]
                return sum(
                    weight * complete(index+1, left-used, updated+changes)
                    for used, changes, weight in distribute_group(
                        length, other, remaining, number, left)
                )
            result += comb(lower_distances,pairs) * complete(0, need, ())
    return result


@cache
def profile_count(twos, threes, fours):
    kinds = (twos,threes,fours)
    if min(kinds) < 0 or threes % 2:
        return 0
    denominator = prod(factorial(k) for k in kinds)
    total = 0
    for cycles in product(*(permutation_types(k) for k in kinds)):
        state = tuple(sorted((s,d) for d,(shape,_) in enumerate(cycles,2) for s in shape))
        total += prod(weight for _,weight in cycles) * fixed(state)
    assert total % denominator == 0
    return total // denominator


def inventory(n, m):
    extra = 2*(m-n)
    profiles = {}
    for fours in range(min(n,extra//2)+1):
        threes = extra - 2*fours
        twos = n-threes-fours
        if twos >= 0:
            amount = profile_count(twos,threes,fours)
            if amount:
                profiles[f'{twos},{threes},{fours}'] = amount
    return profiles


def size_count(n, m):
    if n == 0:
        return int(m == 0)
    if n < 3 or m < n or m > min(2*n, n*(n-1)//2):
        return 0
    return sum(inventory(n,m).values())


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('orders', type=int, nargs='+')
    parser.add_argument('--limit', type=int, default=26)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    if not __debug__:
        parser.error('run with assertions enabled')
    args.out.mkdir(parents=True,exist_ok=True)
    for n in args.orders:
        assert 3 <= n <= 26
        max_m = min(args.limit, 2*n, n*(n-1)//2)
        per_size = {m:inventory(n,m) for m in range(n,max_m+1)}
        counts = {m:sum(row.values()) for m,row in per_size.items()}
        doc = dict(order=n, edge_limit=args.limit, by_size=counts, profiles=per_size)
        (args.out/f'order-{n:02}.json').write_text(json.dumps(doc,indent=2)+'\n')
        print(n, counts, flush=True)

"""A standard-library reference audit of the degree-four finite comparison."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
import json
from math import comb, gcd
from pathlib import Path
import sys
from zipfile import ZipFile

from burnside import counts, fixed_counts


DATA = Path(__file__).resolve().parent / 'data'
INNER = ((0, 25, 6), (1, 25, 7))
SEXTIC = (675, -1255, 981, -419, 105, -15, 1)
F = Fraction


def multiply(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return tuple(result)


def decode(text):
    values = [ord(c) - 63 for c in text.strip()]
    assert values and all(0 <= v < 64 for v in values)
    n = values[0]
    size = n * (n - 1) // 2
    assert n < 63 and len(values) == 1 + (size + 5) // 6
    graph = [0] * n
    k = 0
    for v in range(n):
        for u in range(v):
            if values[1 + k // 6] >> (5 - k % 6) & 1:
                graph[u] |= 1 << v
                graph[v] |= 1 << u
            k += 1
    if size % 6:
        assert values[-1] % (1 << (6 - size % 6)) == 0
    return tuple(graph)


def induced(g, vertices):
    return tuple(sum(1 << j for j, v in enumerate(vertices) if g[u] >> v & 1) for u in vertices)


def components(g):
    unused = set(range(len(g)))
    while unused:
        root = min(unused)
        todo = [root]
        unused.remove(root)
        for v in todo:
            more = {u for u in unused if g[v] >> u & 1}
            unused.difference_update(more)
            todo.extend(sorted(more))
        yield tuple(sorted(todo))


def biclique(g):
    if len(g) != 8:
        return False
    left = g[0]
    right = 255 ^ left
    return left.bit_count() == 4 and all(row == (right if left >> u & 1 else left) for u, row in enumerate(g))


def connected_polynomial(g):
    """Count partitions into nonempty independent sets by assigning vertices one at a time."""
    n = len(g)
    order = sorted(range(n), key=lambda v: -g[v].bit_count())
    groups = []
    shapes = [0] * (n + 1)

    def assign(at):
        if at == n:
            shapes[len(groups)] += 1
            return
        v = order[at]
        bit = 1 << v
        for j in range(len(groups)):
            if g[v] & groups[j] == 0:
                groups[j] |= bit
                assign(at + 1)
                groups[j] ^= bit
        groups.append(bit)
        assign(at + 1)
        groups.pop()

    assign(0)
    p = [0] * (n + 1)
    falling = (1,)
    for k, count in enumerate(shapes):
        for i, value in enumerate(falling):
            p[i] += count * value
        falling = multiply(falling, (-k, 1))
    return tuple(p)


def strict_disk(p, center, a, b):
    """Scale the circle to the unit circle and use primitive integer Schur reductions."""
    n = len(p) - 1
    coeff = [sum(p[j] * comb(j, i) * center ** (j - i) for j in range(i, n + 1))
             * a ** i * b ** (n - i) for i in range(n + 1)]
    while len(coeff) > 1:
        lo, hi = coeff[0], coeff[-1]
        if abs(lo) >= abs(hi):
            return False
        reduced = [hi * x - lo * y for x, y in zip(coeff[1:], reversed(coeff[:-1]), strict=True)]
        divisor = gcd(*reduced)
        coeff = [x // divisor for x in reduced]
    return coeff[0] != 0


def comparator():
    # Integer numerators for the rational input centers and radius at denominator 10^15.
    centers = ((2143097445672759, 157276280125347),
               (2554413401616924, 1361229586960001),
               (2802489152710318, 3097443804552857))
    bounds = (((21488607423, 21488607424), (11538663694, 11538663695)),
              ((28944729770, 28944729771), (20661914266, 20661914267)),
              ((41770927178, 41770927179), (35837306355, 35837306356)))
    scale, rad = 10 ** 15, F(1, 10 ** 12)
    disks = []
    for (x, y), limits in zip(centers, bounds, strict=True):
        z = (F(x, scale), F(y, scale))
        powers = [(F(1), F(0))]
        for _ in SEXTIC[1:]:
            u, v = powers[-1]
            powers.append((u*z[0]-v*z[1], u*z[1]+v*z[0]))
        t = [(sum(SEXTIC[k]*comb(k,j)*powers[k-j][0] for k in range(j,7)),
              sum(SEXTIC[k]*comb(k,j)*powers[k-j][1] for k in range(j,7))) for j in range(7)]
        assert max(map(abs, t[1])) * rad > sum((abs(u) + abs(v)) * rad**i
                                                for i, (u, v) in enumerate(t) if i != 1)
        disks.extend((z, (z[0], -z[1])))
        for c, (lower, upper) in enumerate(limits):
            squared = (z[0] - c)**2 + z[1]**2
            assert (F(lower, 10**10) + rad)**2 < squared < (F(upper, 10**10) - rad)**2
    assert all((x-u)**2 + (y-v)**2 > 4*rad**2 for (x,y),(u,v) in combinations(disks, 2))
    for c, a, b in INNER:
        assert max(10**10, *(bounds[i][c][1] for i in (0,1))) < bounds[2][c][0]
        assert F(a,b) < F(bounds[2][c][0],10**10)
    reference = multiply((0,-1,1), SEXTIC)
    assert reference == connected_polynomial((240,)*4 + (15,)*4)
    return reference


def isomorphic(g, h):
    """Refine vertex colors jointly, then check every required adjacency in a bijection."""
    if len(g) != len(h):
        return False
    n = len(g)
    colors = [[r.bit_count() for r in t] for t in (g, h)]
    while True:
        signatures = {}
        refined = []
        for graph, col in zip((g,h), colors, strict=True):
            vcol = []
            for v, adj in enumerate(graph):
                key = (col[v], tuple(sorted(col[j] for j in range(n) if adj >> j & 1)))
                vcol.append(signatures.setdefault(key, len(signatures)))
            refined.append(vcol)
        if Counter(refined[0]) != Counter(refined[1]):
            return False
        if len(set(colors[0])) == len(signatures):
            colors = refined
            break
        colors = refined
    order = sorted(range(n), key=lambda v: colors[0].count(colors[0][v]))
    chosen = {}
    def extend(at, used):
        if at == n:
            return True
        v = order[at]
        for w in range(n):
            if used >> w & 1 or colors[0][v] != colors[1][w]:
                continue
            if any(((g[v] >> x) ^ (h[w] >> y)) & 1 for x, y in chosen.items()):
                continue
            chosen[v] = w
            if extend(at + 1, used | (1 << w)):
                return True
            del chosen[v]
        return False
    return extend(0, 0)


def analyze(g, reference):
    whole = (1,)
    remainder = (1,)
    removed = ()
    number = 0
    for vertices in components(g):
        h = induced(g, vertices)
        if biclique(h):
            number += 1
            if not removed:
                removed = vertices
            factor = reference
        else:
            factor = connected_polynomial(h)
            remainder = multiply(remainder, factor)
        whole = multiply(whole, factor)
    for circle in INNER:
        if not strict_disk(remainder, *circle):
            raise ValueError(f'An inner-disk test failed at center {circle[0]}. '
                             f'The graph adjacency masks are {g} and its coefficients are {whole}. '
                             'Compare with the algebraic biclique radius.')
    companion = induced(g, tuple(v for v in range(len(g)) if v not in removed)) if number else ()
    return whole, number, companion


def verify_shards(file, prefix, n, parts, merged):
    raw = Counter()
    flagged = []
    fallback = 0
    with ZipFile(file) as archive:
        names = [s for s in archive.namelist() if s.startswith(f'{prefix}-{n}-')]
        expected = [f'{prefix}-{n}-{i}-of-{parts}.json' for i in range(parts)]
        assert sorted(names) == sorted(expected)
        for i, name in enumerate(expected):
            row = json.loads(archive.read(name))
            assert row['n'] == n
            if 'residue' in row:
                assert row['residue'] == i and row['modulus'] == parts
            else:
                # These original files predate the metadata fields. The archive names
                # preserve their residue numbers. The independent inventory checks
                # the merged edge buckets and the separate exception calculation.
                assert prefix == 'd2D4' and ((n == 15 and i <= 36) or (n == 16 and i == 0))
            assert row['count'] == sum(row['by_edges'])
            raw.update({str(m):v for m,v in enumerate(row['by_edges']) if v})
            flagged.extend(row['exceptional'])
            fallback += row['fallback_count']
    assert raw == merged['by_edges'] and fallback == merged['fallback_count']
    assert sorted(flagged, key=lambda r:r['g6']) == sorted(merged['exceptions'], key=lambda r:r['g6'])


def check_exceptions(record, n, minimum, reference, expected):
    seen = defaultdict(list)
    for item in record['exceptions']:
        g = decode(item['g6'])
        assert len(g) == n and all(minimum <= row.bit_count() <= 4 for row in g)
        p, copies, companion = analyze(g, reference)
        assert copies and list(p) == item['coeff'] and item['comparison'] == ['equal','equal']
        assert all(not strict_disk(p, *circle) for circle in INNER)
        # Knowing the full graph polynomial is a necessary invariant once the same
        # biclique factor is removed. Equal keys still need the adjacency check.
        key = (p, tuple(sorted(row.bit_count() for row in companion)))
        assert not any(isomorphic(earlier, companion) for earlier in seen[key])
        seen[key].append(companion)
    assert sum(map(len, seen.values())) == expected


def audit(quartic):
    # This pair defeats degree-only refinement: the adjacency bijection distinguishes it.
    cycle = tuple((1 << ((v-1)%6)) | (1 << ((v+1)%6)) for v in range(6))
    triangles = tuple(sum(1 << w for w in range(6) if w != v and w//3 == v//3) for v in range(6))
    assert not isomorphic(cycle,triangles) and isomorphic(cycle,induced(cycle,(2,4,0,1,5,3)))
    assert strict_disk((0,-2,1),0,3,1) and not strict_disk((-3,1),0,3,1)
    assert not strict_disk((9,0,1),0,3,1) and not strict_disk((-5,1),1,3,1)
    reference = comparator()
    radix = 121
    mask = (1 << radix) - 1
    fixed = fixed_counts(2, 4, bits_per_degree=radix)
    all_counts = {}
    count = exceptions = 0
    for n in range(3, 17):
        row = json.loads((DATA / 'census' / f'{n:02d}.json').read_bytes())
        packed, _ = counts(n, fixed)
        buckets = Counter()
        for i in range(4*n + 1):
            number = packed & mask
            packed >>= radix
            if number:
                assert i % 2 == 0
                buckets[str(i//2)] = number
        assert not packed and buckets == row['by_edges'] and row['count'] == sum(buckets.values())
        expected = 1 if n == 8 else all_counts.get(n-8, 0)
        check_exceptions(row, n, 2, reference, expected)
        if n in (15, 16):
            parts = 128 if n == 15 else 2048
            verify_shards(DATA/'census'/f'{n}-residues.zip', 'd2D4', n, parts, row)
        all_counts[n] = row['count']
        count += row['count']
        exceptions += len(row['exceptions'])
    print('All graphs through 16 vertices', count, 'cores and', exceptions, 'biclique-component cases.', flush=True)
    if quartic:
        fixed = fixed_counts(4, 4)
        for n, parts in ((16,48), (17,192), (18,192), (19,1024)):
            if n > quartic:
                break
            row = json.loads((DATA/'structured'/f'quartic-{n}.json').read_bytes())
            complete, _ = counts(n, fixed)
            assert row['count'] == complete and row['by_edges'] == {str(2*n):complete}
            expected, _ = counts(n-8, fixed)
            check_exceptions(row, n, 4, reference, expected)
            verify_shards(DATA/'structured'/f'quartic-residues-through-{quartic}.zip', 'quartic', n, parts, row)
            print('Quartic order', n, complete, 'classes and', expected, 'biclique-component cases.', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('audit', 'stream'))
    parser.add_argument('--quartic', type=int, choices=(18,19))
    args = parser.parse_args()
    if not __debug__:
        parser.error('use Python with assertions enabled')
    if args.mode == 'audit':
        audit(args.quartic)
    else:
        benchmark = comparator()
        total = tied = 0
        for line in sys.stdin:
            graph = decode(line)
            assert max((k.bit_count() for k in graph), default=0) <= 4
            _, copies, _ = analyze(graph, benchmark)
            total += 1
            tied += bool(copies)
        print(total, 'graph6 records checked directly;', tied, 'have a biclique component.')

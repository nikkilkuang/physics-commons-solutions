"""Audit the two order-seventeen size strata from their ordinary-graph records."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from math import factorial
import json
from pathlib import Path

from finite_branch_reference import degree_inventory
from edge_profile_count import fixed, inventory as profile_inventory, permutation_types
from finite_reference import (DATA, INNER, analyze, biclique, comparator, components, decode, induced,
                              isomorphic, multiply, strict_disk)


def read(path):
    return json.loads(path.read_bytes())


def identify(g, chosen):
    first = chosen[0]
    mask = sum(1 << u for u in chosen)
    neighbors = 0
    for v in chosen:
        neighbors |= g[v]
    assert not (mask & neighbors)
    keep = [i for i in range(len(g)) if i == first or not (mask >> i & 1)]
    rows = list(g)
    rows[first] = neighbors
    for i in keep:
        if neighbors >> i & 1:
            rows[i] |= 1 << first
    return induced(rows, keep)


@lru_cache(maxsize=65536)
def ordinary(g):
    """Signed neighborhood elimination, here using only Python integer arithmetic."""
    n = len(g)
    if n == 0:
        return (1,)
    sets = list(components(g))
    if len(sets) > 1:
        product = (1,)
        for component in sets:
            product = multiply(product, ordinary(induced(g, component)))
        return product
    v = min(range(n), key=lambda u: g[u].bit_count())
    kept = [u for u in range(n) if u != v]
    neighbors = [j for j,u in enumerate(kept) if g[v] >> u & 1]
    d = len(neighbors)
    smaller = induced(g, kept)
    base = ordinary(smaller)
    out = [0] * (n+1)
    for i,a in enumerate(base):
        out[i] -= d*a
        out[i+1] += a
    for k in range(2, d+1):
        for chosen in combinations(neighbors,k):
            if any(smaller[u] >> w & 1 for u,w in combinations(chosen,2)):
                continue
            merged = ordinary(identify(smaller,chosen))
            sign = -1 if k % 2 else 1
            for i,val in enumerate(merged):
                out[i] += sign*val
    assert out[-1] == 1 and out[-2] == -sum(v.bit_count() for v in g)//2
    return tuple(out)


class CompanionAudit:
    def __init__(self, size):
        self.size = size
        self.benchmark = comparator()
        self.by_invariant = defaultdict(list)
        self.occurrences = 0

    def add(self, item):
        g = decode(item['graph6'])
        ds = [w.bit_count() for w in g]
        assert len(g) == 17 and min(ds) >= 2 and max(ds) <= 4 and sum(ds) == 2*self.size
        assert item['biclique'] and item['comparison'] == ['equal','equal']
        p,copies,h = analyze(g,self.benchmark)
        assert copies == 1 and len(h) == 9 and list(p) == item['coefficients']
        assert list(ordinary(h)) == list(analyze(h,self.benchmark)[0])
        self.occurrences += 1
        key = (p,tuple(sorted(v.bit_count() for v in h)))
        group = self.by_invariant[key]
        for other in group:
            if isomorphic(other,h):
                return False
        group.append(h)
        return True

    def finish(self):
        count = sum(len(v) for v in self.by_invariant.values())
        expected = size_count(degree_inventory(9),9,self.size-16)
        assert count == expected
        return count


def size_count(degrees,n,m):
    return sum(v for pair,v in degrees.items() if sum(map(int,pair.split(','))) == 2*(m-n))


def verify_shortcut(g, reason):
    """Check a structural witness using only the actual sample adjacency."""
    if reason == 0:
        return
    assert not any(biclique(induced(g,vs)) for vs in components(g) if len(vs)==8)
    if reason == 1:
        for row in g:
            neighborhood = [j for j in range(len(g)) if row >> j & 1]
            if all(g[u] >> v & 1 for u,v in combinations(neighborhood,2)):
                return
    elif reason == 2:
        assert sum(r.bit_count() >= 3 for r in g) <= 10
        return
    elif reason == 3:
        assert len(list(components(g))) >= 2
        return
    elif reason == 4:
        # Search all cliques, independently of how production found its separator.
        for size in range(5):
            for separator in combinations(range(len(g)),size):
                if any(not (g[u] >> v & 1) for u,v in combinations(separator,2)):
                    continue
                h = induced(g, [i for i in range(len(g)) if i not in separator])
                if len(list(components(h))) >= 2:
                    return
    raise ValueError(f'Missing witness for reduction {reason} on adjacency {g}')


def audit_26(folder):
    expected = size_count(degree_inventory(17),17,26)
    cases = CompanionAudit(26)
    dispositions = Counter()
    samples = 0
    for i in range(512):
        row = read(folder/f'n17-m26-r{i:04d}-of-0512.json')
        assert (row['n'],row['m'],row['residue'],row['parts']) == (17,26,i,512)
        by_kind = row['totals']['reasons']
        assert not any(by_kind[5:]) and sum(by_kind) == row['totals']['count']
        dispositions.update({i:k for i,k in enumerate(by_kind) if k})
        for item in row['exceptions']:
            assert cases.add(item)
        indices = []
        for index, reason, code, coeff in row['samples']:
            assert 0 <= reason <= 4
            indices.append(index)
            g = decode(code)
            ds = [w.bit_count() for w in g]
            assert len(g) == 17 and sum(ds) == 52 and all(2 <= d <= 4 for d in ds)
            verify_shortcut(g,reason)
            p = ordinary(g)
            assert list(p) == coeff
            if not all(strict_disk(p,*circle) for circle in INNER):
                whole,copies,_ = analyze(g,cases.benchmark)
                assert copies == 1 and whole == p
            samples += 1
        assert indices == [j for j in (0,149,1823,31865) if j < row['totals']['count']]
    assert sum(dispositions.values()) == expected
    report = dict(order=17,size=26,distinct_graphs=expected,dispositions=dict(dispositions),
                  biclique_companions=cases.finish(),full_sample_polynomials=samples)
    print(json.dumps(report),flush=True)
    return report


def audit_branch_26(folder):
    target = profile_inventory(17,26)
    expected = {key:v for key,v in target.items() if 17-int(key.split(',')[0]) <= 10}
    actual = Counter()
    cases = CompanionAudit(26)
    controls = 0
    for i in range(256):
        row = read(folder/f'17-26-r{i:03d}-of-256.json')
        assert (row['n'],row['m'],row['residue'],row['parts']) == (17,26,i,256)
        assert sum(row['by_degree'].values()) == row['count']
        assert 0 < row['color_class_controls'] <= row['count']
        for key,count in row['by_degree'].items():
            branches, fours = map(int,key.split(','))
            profile = f'{17-branches},{branches-fours},{fours}'
            assert profile in expected
            actual[profile] += count
        for code,coeff in row['exceptions'].items():
            g = decode(code)
            assert sum(v.bit_count() >= 3 for v in g) <= 10
            assert cases.add(dict(graph6=code,coefficients=coeff,biclique=True,
                                  comparison=['equal','equal']))
        controls += row['color_class_controls']
    assert actual == expected
    companions = sum(len(group) for group in cases.by_invariant.values())
    expected_companions = sum(v for key,v in profile_inventory(9,10).items()
                              if 9-int(key.split(',')[0]) <= 2)
    assert companions == expected_companions
    report = dict(order=17,size=26,low_branch_graphs=sum(actual.values()),profiles=dict(actual),
                  color_class_controls=controls,biclique_companions=companions)
    print(json.dumps(report),flush=True)
    return report


def audit_ordinary_residue(folder,replay):
    row = read(replay)
    n,m,i,parts = (row[k] for k in ('order','edges','residue','parts'))
    assert (n,m,parts) == (17,26,512) and 0 <= i < parts
    first = read(folder/f'n17-m26-r{i:04d}-of-0512.json')
    assert (first['n'],first['m'],first['residue'],first['parts']) == (n,m,i,parts)
    assert row['count'] == first['totals']['count']
    assert row['exceptions'] == {item['graph6']:item['coefficients'] for item in first['exceptions']}
    benchmark = comparator()
    for code,coeff in row['exceptions'].items():
        p,copies,h = analyze(decode(code),benchmark)
        assert copies == 1 and len(h) == 9 and list(p) == coeff
    report = dict(order=n,size=m,residue=i,parts=parts,graphs=row['count'],
                  biclique_companions=len(row['exceptions']),graph6_sha256=row['graph6_sha256'])
    print(json.dumps(report),flush=True)
    return report


def audit_unmarked_33(replay):
    """Compare the plain signed stream with the two-polynomial winding replay."""
    row = read(replay)
    other = read(DATA/'deficit-two/ordinary-109-of-8192.json')
    assert (row['order'],row['edges'],row['residue'],row['parts']) == (17,33,109,8192)
    assert (other['order'],other['size'],other['residue'],other['modulus']) == (17,33,109,8192)
    assert row['count'] == other['ordinary_graphs'] == sum(other['by_deficiency'].values())
    assert row['exceptions'] == {v['graph6']:v['coefficients'] for v in other['biclique_cases']}
    for key in ('graph6_sha256','coefficients_le_i64_sha256'):
        assert row[key] == other[key]
    for code,coeff in row['exceptions'].items():
        p,copies,h = analyze(decode(code),comparator())
        assert list(p)==coeff and copies==1 and len(h)==9
    report = dict(order=17,size=33,residue=109,parts=8192,graphs=row['count'],
                  biclique_companions=len(row['exceptions']),by_deficiency=other['by_deficiency'],
                  graph6_sha256=row['graph6_sha256'],
                  coefficients_le_i64_sha256=row['coefficients_le_i64_sha256'])
    print(json.dumps(report),flush=True)
    return report


@lru_cache(maxsize=None)
def cubic_pair_placements(n, outside, shared):
    """Fix the two cubic neighborhoods before counting the residual graph."""
    single = outside - shared
    other = n - 2 - 2*single - shared
    if other < 0:
        return 0
    regular = permutation_types(other)
    common = permutation_types(shared)
    singles = permutation_types(single)
    # Unswapped ends give independent permutations on the two one-end sets.
    # Swapped ends have alternating cycles of twice the lengths of their
    # two-step composition on the first set. It has single! lifts.
    actions = Counter()
    for (left, m), (right, v) in product(singles, repeat=2):
        actions[tuple(sorted(left+right))] += m*v
    for shape, m in singles:
        actions[tuple(2*l for l in shape)] += factorial(single)*m
    total = 0
    for (lengths, weight), (c, x), (d, y) in product(actions.items(), common, regular):
        state = tuple(sorted([(l,3) for l in lengths] + [(l,2) for l in c] + [(l,4) for l in d]))
        total += weight*x*y*fixed(state)
    denominator = 2*factorial(single)**2 * factorial(shared)*factorial(other)
    assert total % denominator == 0
    return total // denominator


def separated_sizes(n):
    cases = {'nonadjacent cubic':sum(cubic_pair_placements(n,3,j) for j in range(4))}
    for j in range(3):
        cases[f'adjacent cubic, {j} common'] = cubic_pair_placements(n,2,j)
    # Removing the unique vertex of degree two marks the two cubic vertices
    # of the remaining graph, retaining whether they are adjacent.
    cases['degree two, nonadjacent neighbors'] = sum(cubic_pair_placements(n-1,3,j) for j in range(4))
    cases['degree two, adjacent neighbors'] = sum(cubic_pair_placements(n-1,2,j) for j in range(3))
    return cases


def audit_33(folder):
    cases = CompanionAudit(33)
    separated = read(DATA/'deficit-two/separated-inventory-17.json')
    rows = 0
    output = Counter()
    for n in range(5,18):
        deg = degree_inventory(n)
        split = separated_sizes(n)
        assert {k:v for k,v in split.items() if v} == {k:v for k,v in separated[str(n)].items() if v}
        assert sum(split.values()) == size_count(deg,n,2*n-1)
        for family in ('quartic','two deficient vertices'):
            if family == 'quartic':
                kind = 'Q'
                parts = 256 if n==17 else 64 if n==16 else 16 if n>=14 else 1
                count = inputs = deg.get(f'{n},{n}',0)
                if n==17:
                    multiplicity = [34,0,0,0,0]
                else:
                    remaining = 16-n
                    endings = 2**remaining
                    cap = endings//2
                    multiplicity = [0,2*n if n==16 else 0,3*n*endings,0,3*n*cap]
            else:
                if n>15:
                    continue
                kind = 'D'
                parts = 64 if n==15 else 16 if n>=13 else 1
                count = deg.get(f'{n-2},{n-2}',0)
                inputs = size_count(deg,n,2*n-2)
                endings = 2**(15-n)
                multiplicity = [0,0,0,endings,endings//2]
            actual_count = actual_inputs = 0
            for i in range(parts):
                row = read(folder/f'{kind}-{n:02d}-{i:03d}-of-{parts:03d}.json')
                assert (row['kind'],row['n'],row['residue'],row['parts'],row['target']) == (kind,n,i,parts,17)
                t = row['totals']
                actual_count += t['selected parents']
                actual_inputs += t['parent inputs']
                assert len(row['exceptions']) <= t.get('fallbacks',0)
                assert row['by_origin'] == [v*t['selected parents'] for v in multiplicity]
                output.update({i:a for i,a in enumerate(row['by_origin']) if a})
                for item in row['exceptions']:
                    cases.add(item)
                rows += 1
            assert (actual_count,actual_inputs) == (count,inputs)
    n=17
    from size33_companion_multiplicities import run as check_multiplicities
    multiplicities = check_multiplicities(folder,False,None)
    assert multiplicities['exceptional_presentations'] == cases.occurrences
    report = dict(order=n,size=33,distinct_graphs=size_count(degree_inventory(n),n,33),
                  unmarked_deficiency_types=separated_sizes(n),parent_residue_files=rows,marked_polynomial_checks=sum(output.values()),
                  origins=dict(output),component_occurrences=cases.occurrences,biclique_companions=cases.finish(),
                  companion_multiplicities=multiplicities)
    print(json.dumps(report),flush=True)
    return report


if __name__=='__main__':
    cli=ArgumentParser(description=__doc__)
    cli.add_argument('size',type=int,choices=(26,33))
    cli.add_argument('--root',type=Path)
    cli.add_argument('--report',type=Path)
    special=cli.add_mutually_exclusive_group()
    special.add_argument('--low-branch',action='store_true')
    special.add_argument('--replay',type=Path)
    opts=cli.parse_args()
    if not __debug__:
        cli.error('Run with assertions enabled.')
    area = DATA / ('finite-edge-budget' if opts.size==26 else 'deficit-two')
    if opts.low_branch:
        if opts.size != 26:cli.error('The low-branch records are for size 26.')
        result = audit_branch_26(opts.root or area/'branch-replay/residues')
    elif opts.replay:
        result = (audit_ordinary_residue(opts.root or area/'residues',opts.replay) if opts.size==26
                  else audit_unmarked_33(opts.replay))
    else:
        result = (audit_26 if opts.size==26 else audit_33)(opts.root or area/'residues')
    if opts.report:
        opts.report.write_text(json.dumps(result,indent=2)+'\n')

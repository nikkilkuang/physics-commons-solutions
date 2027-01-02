"""Verify the order-sixteen low-branch receipts with Python integers."""

from collections import Counter
import json
from math import comb
from zipfile import ZipFile

from burnside import counts, fixed_counts
from finite_reference import DATA, analyze, comparator, decode, isomorphic


def read(path):
    return json.loads(path.read_bytes())


def degree_inventory(n):
    # Digit index = branches + (n+1) * quartic vertices.
    bits = comb(n, 2) + 1
    weight = (0, 0, 0, 1, n + 2)
    fixed = fixed_counts(2, 4, bits_per_degree=bits, degree_weights=weight)
    packed, _ = counts(n, fixed)
    mask = (1 << bits) - 1
    result = {}
    for quartic in range(n + 1):
        for branches in range(n + 1):
            count = packed & mask
            packed >>= bits
            if count:
                assert branches >= quartic and (branches - quartic) % 2 == 0
                result[f'{branches},{quartic}'] = count
    assert not packed
    return result


def audit():
    n = 16
    area = DATA / 'finite-branch-replay'
    merged = read(DATA / 'census/16.json')
    expected = degree_inventory(n)
    assert expected == read(area / 'inventory-16.json')
    edges = Counter()
    for pair, value in expected.items():
        branches, quartic = map(int, pair.split(','))
        edges[str(n + (branches + quartic) // 2)] += value
    assert edges == merged['by_edges']
    low = {key: v for key, v in expected.items() if int(key.split(',')[0]) <= 9}

    benchmark = comparator()
    companions = []
    for row in merged['exceptions']:
        g = decode(row['g6'])
        if sum(r.bit_count() >= 3 for r in g) <= 9:
            polynomial, copies, companion = analyze(g, benchmark)
            assert copies == 1 and list(polynomial) == row['coeff']
            companions.append(companion)
    bins = Counter()
    controls = replays = 0
    cases = []
    for i in range(256):
        row = read(area / '16-parts-256' / f'16-{i:04}-of-256.json')
        assert (row['n'], row['residue'], row['parts']) == (n, i, 256)
        assert sum(row['by_degree'].values()) == row['count']
        assert min(1, row['count']) <= row['ordinary_controls'] <= row['count']
        assert 0 <= row['coefficient_replays'] <= row['count']
        bins.update(row['by_degree'])
        controls += row['ordinary_controls']
        replays += row['coefficient_replays']
        for item in row['flags']:
            g = decode(item['g6'])
            assert len(g) == n and all(2 <= r.bit_count() <= 4 for r in g)
            assert sum(r.bit_count() >= 3 for r in g) <= 9
            _, copies, companion = analyze(g, benchmark)
            assert copies == 1 and item['comparison'] == ['equal', 'equal']
            matches = [j for j, other in enumerate(companions) if isomorphic(other, companion)]
            assert len(matches) == 1 and matches[0] not in cases
            cases.extend(matches)
    assert bins == low and sorted(cases) == list(range(len(companions)))
    report = read(area / 'replay-16.json')
    assert (dict(bins), len(cases), controls, replays) == (
        report['by_degree'], report['biclique_component_cases'],
        report['ordinary_controls'], report['coefficient_replays'])
    assert sum(bins.values()) == report['total']

    # Reconcile the dispositions of the original unrestricted calculation.
    dispositions = Counter()
    with ZipFile(DATA / 'census/16-residues.zip') as archive:
        for i in range(2048):
            row = json.loads(archive.read(f'd2D4-16-{i}-of-2048.json'))
            by_kind = row.get('reduction_counts', [row['count']])
            assert sum(by_kind) == row['count'] and not any(by_kind[5:])
            if len(by_kind) > 2 and by_kind[2]:
                assert row['branch_limit'] == 9
            dispositions.update({j: x for j, x in enumerate(by_kind) if x})
    assert sum(dispositions.values()) == merged['count']
    assert dispositions[2] <= sum(bins.values()) - len(cases)
    print('Order-sixteen production dispositions, in proof order:', *[dispositions[i] for i in range(5)])
    print('Low-branch replay:', sum(bins.values()), 'graphs,', len(bins), 'degree pairs,',
          len(cases), 'biclique cases,', controls, 'ordinary controls,', replays, 'coefficient replays.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    audit()

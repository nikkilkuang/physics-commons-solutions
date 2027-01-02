"""Exact binary-field checks for majority RFS and the bounded-ambiguity bound."""

from fractions import Fraction
from itertools import combinations, product
from math import comb
from pathlib import Path
import json
import sys


def major(s, m):
    return int(2 * s.bit_count() > m)


def monomials(m, degree):
    return [sum(1 << i for i in group)
            for size in range(degree + 1)
            for group in combinations(range(m), size)]


def evaluation_row(point, masks):
    return sum(1 << i for i, mask in enumerate(masks) if (point & mask) == mask)


def row_basis(rows):
    """Keep the original-row combination for every echelon pivot."""
    basis = {}
    for i, row in enumerate(rows):
        combination = 1 << i
        while row:
            pivot = row.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = row, combination
                break
            old_row, old_combination = basis[pivot]
            row ^= old_row
            combination ^= old_combination
    return basis


def express(vector, basis):
    combination = 0
    while vector:
        pivot = vector.bit_length() - 1
        if pivot not in basis:
            return None
        row, used = basis[pivot]
        vector ^= row
        combination ^= used
    return combination


def node_duals(m):
    c = (m + 1) // 2
    masks = monomials(m, c - 1)
    rows = [evaluation_row(point, masks) for point in range(1 << m)]
    expansions = {}
    for color in (0, 1):
        opposite = [s for s in range(1 << m) if major(s, m) != color]
        basis = row_basis(rows[s] for s in opposite)
        assert len(basis) == len(masks)
        for s in range(1 << m):
            if major(s, m) != color:
                continue
            used = express(rows[s], basis)
            assert used is not None
            selected = [point for i, point in enumerate(opposite) if used & (1 << i)]
            reconstructed = 0
            for point in selected:
                reconstructed ^= rows[point]
            assert reconstructed == rows[s] and len(selected) % 2 == 1
            expansions[s] = selected
    max_walsh = max(abs(sum((-1) ** (major(s, m) + (s & x).bit_count())
                            for s in range(1 << m))) for x in range(1, 1 << m))
    central = Fraction(comb(m - 1, c - 1), 1 << (m - 1))
    assert Fraction(max_walsh, 1 << m) == central
    assert c * central * central <= 1
    record = dict(m=m, low_degree=c - 1, evaluation_rank_each_color=len(masks),
                  target_rows_checked=len(rows), maximum_character_bias=str(central))
    return expansions, record


def hadamard_word(secrets, m):
    word = 0
    for x, secret in enumerate(secrets):
        for y in range(1 << m):
            word |= (((secret & y).bit_count() & 1) << ((x << m) | y))
    return word


def certificate_for(point, m):
    color = major(point, m)
    coords = [1 << i for i in range(m) if ((point >> i) & 1) == color]
    return coords[:(m + 1) // 2]


def minimal_witness(words, m, t):
    # Basis-address leaf bits linearly span all raw coordinates within a block.
    # Degree below t in those bits therefore spans every low-degree evaluation.
    positions = [(x << m) | (1 << i) for x in range(1 << m) for i in range(m)]
    tests = monomials(len(positions), t - 1)
    rows = []
    for word in words:
        point = sum(((word >> pos) & 1) << i for i, pos in enumerate(positions))
        rows.append(evaluation_row(point, tests))
    independent = row_basis(rows[1:])
    chosen = express(rows[0], independent)
    assert chosen is not None
    opposite = [row for i, row in enumerate(rows[1:]) if chosen & (1 << i)]
    assert len(row_basis(opposite)) == len(opposite)
    witness_rows = [rows[0]] + opposite
    size = len(witness_rows)
    assert size >= 1 << t
    columns = [sum(((row >> j) & 1) << i for i, row in enumerate(witness_rows))
               for j in range(len(tests))]
    outputs = row_basis(columns)
    assert len(outputs) == size - 1 and express(1, outputs) is None
    for error_at in range(size):
        # Bit zero indexes the unique positive table.
        assert express(1 ^ (1 << error_at), outputs) is not None
    return dict(size=size, rank=len(outputs), attainable_single_error_patterns=size,
                optimal_worst_input_error=str(Fraction(1, size)))


def height_two(expansions):
    m = 3
    blocks = 1 << m
    data = []
    for s in (3, 4):
        mandated = [(s & x).bit_count() % 2 for x in range(blocks)]
        # Use different actual secrets of the same color across the child slots.
        actual = [sorted(q for q in range(blocks) if major(q, m) == bit)[x % 4]
                  for x, bit in enumerate(mandated)]
        target_word = hadamard_word(actual, m)
        support = set()
        for root in expansions[s]:
            assert major(root, m) != major(s, m)
            required = [(root & x).bit_count() % 2 for x in range(blocks)]
            choices = [([actual[x]] if required[x] == mandated[x] else expansions[actual[x]])
                       for x in range(blocks)]
            for children in product(*choices):
                assert [major(q, m) for q in children] == required
                word = hadamard_word(children, m)
                support.symmetric_difference_update([word])
        # Compute parity independently across the completed leaf tables, using
        # one machine-integer column per leaf and all genuine leaf monomials.
        words = [target_word] + sorted(support)
        columns = [sum(((word >> leaf) & 1) << i for i, word in enumerate(words))
                   for leaf in range(blocks * blocks)]
        checked = 0
        for d in range(4):
            for term in combinations(columns, d):
                intersection = (1 << len(words)) - 1
                for column in term:
                    intersection &= column
                assert intersection.bit_count() % 2 == 0
                checked += 1

        cert = [(x << m) | y for x in certificate_for(s, m)
                for y in certificate_for(actual[x], m)]
        # A fixed witness checks these certificate literals with single-query
        # challenges. A second verifier combines two challenges by an OR.
        assert len(cert) == 4
        failures = {sum((((word ^ target_word) >> pos) & 1) << i for i, pos in enumerate(cert))
                    for word in support}
        grouped = {int(bool(vector & 3)) | (int(bool(vector & 12)) << 1)
                   for vector in failures}
        assert failures == set(range(1, 16)) and grouped == {1, 2, 3}
        record = dict(root_secret=s, root_color=major(s, m), opposite_tables=len(support),
                      leaf_monomials_checked=checked, one_query_patterns=len(failures),
                      two_query_patterns=len(grouped))
        extension_checks = []
        for query_bound in range(1, 5):
            dimension = (len(cert) + query_bound - 1) // query_bound
            responses = set()
            for vector in failures:
                coordinates = [int(bool(vector & (((1 << query_bound) - 1) << start)))
                               for start in range(0, len(cert), query_bound)]
                responses.add(sum(bit << j for j, bit in enumerate(coordinates)))
            assert responses == set(range(1, 1 << dimension))
            maps = 0
            for rows in product(range(1 << dimension), repeat=dimension - 1):
                missed = any(all((row & value).bit_count() % 2 == 0 for row in rows)
                             for value in responses)
                assert missed
                maps += 1
            extension_checks.append(dict(q=query_bound, dimension=dimension,
                                         smaller_fingerprint_maps=maps))
        record['extension_checks'] = extension_checks
        if major(s, m):
            record['minimal_witness'] = minimal_witness(words, m, t=4)
        data.append(record)
    return data


def shatters(points, mask):
    return len({s & mask for s in points}) == 1 << mask.bit_count()


def response_interpolation():
    m = 3
    checked = attained = 0
    for family in range(1 << ((1 << m) - 1)):
        others = [z for z in range(1, 1 << m) if family & (1 << (z - 1))]
        points = [0] + others
        vc = max(s.bit_count() for s in range(1 << m) if shatters(points, s))
        for d in range(m + 1):
            masks = monomials(m, d)
            basis = row_basis(evaluation_row(z, masks) for z in others)
            if express(evaluation_row(0, masks), basis) is None:
                isolating_degree = d
                break
        else:
            raise AssertionError('Every point has a full-degree indicator.')
        assert isolating_degree <= vc
        attained += isolating_degree == vc
        checked += 1
    return dict(response_families=checked, equality_cases=attained)


def few_paths():
    tested = 0
    for bound in range(1, 17):
        for count in range(33):
            truncated = sum(comb(count, j) for j in range(1, min(count, bound) + 1)) % 2
            if count <= bound:
                assert truncated == int(count > 0)
                tested += 1
    return dict(bounded_counts_checked=tested)


def adaptive_parity_paths():
    # Form the coefficient vector of the parity machine independently from the
    # accepting two-query transcripts. Bit m in the vector denotes monomial m.
    variables = 5
    n = 1 << variables
    coefficients = 0
    for witness in range(64):
        i = witness % variables
        for a in range(2):
            j = (witness // variables + 2 * a + i) % variables
            for b in range(2):
                if (a * (witness & 1)) ^ b ^ ((witness >> 1) & 1):
                    first_terms = [1 << i] if a else [0, 1 << i]
                    second_terms = [1 << j] if b else [0, 1 << j]
                    for u, v in product(first_terms, second_terms):
                        coefficients ^= 1 << (u | v)
    max_degree = max(t.bit_count() for t in range(n) if coefficients & (1 << t))
    counts = set()
    values = []
    for point in range(n):
        accepting = 0
        for witness in range(64):
            i = witness % variables
            a = (point >> i) & 1
            j = (witness // variables + 2 * a + i) % variables
            b = (point >> j) & 1
            accepting += (a * (witness & 1)) ^ b ^ ((witness >> 1) & 1)
        from_polynomial = sum(1 for term in range(n)
                              if coefficients & (1 << term) and point & term == term) % 2
        assert from_polynomial == accepting % 2
        counts.add(accepting)
        values.append(from_polynomial)
    assert max_degree <= 2 and set(values) == {0, 1}
    return dict(assignments=n, possible_paths=64, distinct_counts=sorted(counts),
                polynomial_degree=max_degree, parity_one=sum(values))


def main():
    nodes = []
    for m in (1, 3, 5, 7, 9):
        expansions, record = node_duals(m)
        nodes.append(record)
        if m == 3:
            trees = height_two(expansions)
    result = dict(nodes=nodes, height_two=trees, interpolation=response_interpolation(),
                  few_paths=few_paths(), adaptive_parity=adaptive_parity_paths())
    rendered = json.dumps(result, indent=2) + '\n'
    if sys.argv[1:] == ['--verify']:
        if rendered != Path(__file__).with_name('majority_checks.json').read_text():
            raise SystemExit('Majority checks differ from majority_checks.json.')
        print('All majority dual, response-pattern, counting and fingerprint checks match.')
    elif not sys.argv[1:]:
        print(rendered, end='')
    else:
        raise SystemExit('Usage: python solution/majority_check.py [--verify]')


if __name__ == '__main__':
    main()

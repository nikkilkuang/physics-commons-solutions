"""Exact examples for the positive moment test on cycle tables."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, prod

from sympy import Matrix, nextprime


def check_positive_moment_test():
    # The parity square matches the two linear coordinates at their midpoints.
    # In the lift (x,y,xy), exact primal and dual witnesses both give 1/4.
    even = ((0, 0, 0), (1, 1, 1))
    odd = ((0, 1, 0), (1, 0, 0))
    difference = [Fraction(3 * a + b, 4) - Fraction(c + d, 2)
                  for a, b, c, d in zip(*even, *odd)]
    normal = [Fraction(-1, 4), Fraction(-1, 4), Fraction(1, 2)]
    score = lambda point: sum(c * x for c, x in zip(normal, point))
    assert max(map(abs, difference)) == min(map(score, even)) - max(map(score, odd)) == Fraction(1, 4)
    assert sum(map(abs, normal)) == 1

    points = list(product((0, 1), repeat=3))
    dimension = 3
    for size in range(1, len(points)):
        k = size.bit_length() - 1
        for positive in combinations(points, size):
            for weights in ([1] * size, [19 ** i for i in range(size)]):
                total = sum(weights)
                current = dict(zip(positive, weights))
                fixed = {}
                while True:
                    mass = sum(current.values())
                    for bit in range(dimension):
                        ones = sum(count for point, count in current.items() if point[bit])
                        if min(ones, mass - ones) * 4 * dimension >= mass:
                            value = int(2 * sum(point[bit] for point in current) <= len(current))
                            fixed[bit] = value
                            current = {p: c for p, c in current.items() if p[bit] == value}
                            break
                    else:
                        break
                assert len(fixed) <= k and Fraction(mass, total) >= Fraction(1, (4 * dimension) ** k)
                center = tuple(int(2 * sum(c * p[j] for p, c in current.items()) >= mass)
                               for j in range(dimension))
                assert center in positive

                def isolating_score(p):
                    selected = all(p[j] == b for j, b in fixed.items())
                    return int(selected) * (1 - sum(x != y for x, y in zip(center, p)))

                mean = Fraction(sum(c * isolating_score(p) for p, c in zip(positive, weights)), total)
                assert mean >= Fraction(3, 4 * (4 * dimension) ** k)
                assert all(isolating_score(p) <= 0 for p in points if p not in positive)
    print("Lifted parity distance and the bounded-support moment obstruction checked with exact positive weights.")


def check_cycle_fingerprints():
    # Round-robin factorization of K_10. Every two-cycle table belongs to C_5,
    # and their average has the edge probabilities of the uniform ten-cycle.
    dim = 10
    rows = []
    for pivot in range(dim - 1):
        table = [0] * dim
        for a, b in [(dim - 1, pivot)] + [((pivot - j) % 9, (pivot + j) % 9) for j in range(1, 5)]:
            table[a], table[b] = b, a
        assert all(p != i and table[p] == i for i, p in enumerate(table))
        rows.append(table)
    laws = []
    for swap in ((0, 0), (0, 1), (2, 4)):
        labels = list(range(dim))
        a, b = swap
        labels[a], labels[b] = labels[b], labels[a]
        law = [tuple(labels[table[labels[i]]] for i in range(dim)) for table in rows]
        assert all({p[i] for p in law} == set(range(dim)) - {i} for i in range(dim))
        laws.append(law)
    variables = dim ** 2
    prime = int(nextprime(2 * len(laws) * variables * dim))
    best = None
    distinct_collisions = 0
    for seed in range(prime):
        coeff = [1]
        for _ in range(1, variables):
            coeff.append(coeff[-1] * seed % prime)
        mass_counts, collisions = [], []
        for law in laws:
            levels = Counter(sum(coeff[i * dim + v] for i, v in enumerate(table)) for table in law)
            mass_counts.append(max(levels.values()))
            collisions.append(sum(a * (a - 1) for a in levels.values()))
        distinct_collisions += sum(collisions)
        key = (sum(collisions), max(mass_counts))
        if best is None or key < best:
            best = key
    pairs_per_law = len(rows) ** 2
    assert distinct_collisions <= (variables - 1) * len(laws) * pairs_per_law
    assert 2 * dim * best[0] < pairs_per_law
    assert dim * best[1] <= (dim - 1) * len(rows)

    # Every restriction map of degree-two Boolean polynomials to a two-flat
    # in four coordinates has full rank, independently of the affine offset.
    masks = [x for x in range(16) if x.bit_count() <= 2]
    flats = {tuple(sorted((a, a ^ i, a ^ j, a ^ i ^ j)))
             for a in range(16) for i, j in combinations(range(1, 16), 2)}
    for flat in flats:
        basis = {}
        for point in flat:
            row = sum(1 << k for k, mask in enumerate(masks) if mask & point == mask)
            while row and row.bit_length() in basis:
                row ^= basis[row.bit_length()]
            if row:
                basis[row.bit_length()] = row
        assert len(basis) == 4
    for n in range(1, 150):
        s = 4 * (n + 3)
        assert 2 ** s > (5 * 2 ** n) ** 2 * (s + 1) + 1
    print("One seed over actual five-cycle laws, affine restriction ranks and the flat-count cutoff checked.")


def check_omitted_edges():
    # This omitted graph is a single undirected ten-cycle across its two roles.
    left = tuple(range(5))
    right = tuple(range(5, 10))
    edges = {(i, 5 + (i + step) % 5) for i in left for step in (0, 1)}
    matrix = Matrix(10, 10, lambda i, j: int((i, j) in edges))
    unrestricted = sum(
        prod(sum((u, cols[j]) in edges and (u, cols[(j + 1) % 5]) in edges for u in left)
             for j in range(5))
        for cols in product(right, repeat=5)
    )
    injective = sum(
        all((rows[j], cols[j]) in edges and (rows[j], cols[(j + 1) % 5]) in edges
            for j in range(5))
        for rows in permutations(left) for cols in permutations(right)
    )
    assert unrestricted == ((matrix.T * matrix) ** 5).trace()
    assert unrestricted >= injective == 10

    # Use integer comparisons for (58)-(59) at two finite scales.
    for n in (720, 1200):
        size = 5 * 2 ** n
        density = Fraction(1, 2 ** (n // 12))
        trials = int(density * size / 40)
        remaining = size - 10 * trials
        lower = density ** 10 / 2 ** 11
        assert density ** 12 * size >= 1
        assert density * size ** 2 - 20 * trials * size >= density * size ** 2 / 2
        assert (density / 2) ** 10 - Fraction(45, remaining) >= lower
        assert lower * trials >= size * density ** 11 / (80 * 2 ** 11)
        assert lower * trials / 2 > 4 * (n ** 2 + 1) + n ** 3
    print("Ten-cycle trace and injective placements checked by direct enumeration, with exact trial bounds.")


def check_visible_cycle_moments():
    length, groups = 32, 3
    size = 5 * length

    def label(layer, strand):
        return (37 * (5 * (layer % length) + strand % 5) + 19) % size

    assert len({label(j, h) for j in range(length) for h in range(5)}) == size
    layers = {2 * (4 * i + step): (i, step) for i in range(groups) for step in range(4)}
    omitted = {(label(j, h), label(j + 1, h + rotate))
               for j in layers for h in range(5) for rotate in (0, 1)}
    counts = [Counter(), Counter()]
    base = None
    for symbols in product(range(5), repeat=groups):
        residue = sum(symbols) % 5
        if residue not in (0, 1):
            continue
        table = [None] * size
        for j in range(length):
            rotate = 0
            if j in layers:
                group, step = layers[j]
                rotate = int(step < symbols[group])
            for h in range(5):
                table[label(j, h)] = label(j + 1, h + rotate)
        if base is None:
            assert symbols == (0, 0, 0)
            base = table.copy()
        changed = {u for u in range(size) if table[u] != base[u]}
        assert all((u, table[u]) in omitted and (u, base[u]) in omitted for u in changed)
        if symbols == (1, 4, 0):
            assert len(changed) == 25

        unseen = set(range(size))
        cycles = []
        while unseen:
            u = next(iter(unseen))
            cycle = 0
            while u in unseen:
                unseen.remove(u)
                cycle += 1
                u = table[u]
            cycles.append(cycle)
        assert sorted(cycles) == ([length] * 5 if residue == 0 else [size])
        edges = [(u, v) for u, v in enumerate(table) if (u, v) in omitted]
        for degree in range(groups):
            counts[residue].update(combinations(edges, degree))
    assert counts[0][()] == counts[1][()] == 5 ** (groups - 1)
    assert counts[0] == counts[1]
    print("Matched degree-two moments on complete 160-vertex tables with a shared visible view and both cycle types.")


def check_sign_value_fibers():
    # Count the exceptional vectors within each joint integer value, then
    # verify the modular orthogonality of every pair of translated exceptions.
    for weights in (
        [(1, 0)] * 10,
        [(i % 3, 1 - i % 4) for i in range(9)],
        [(1 << i, 0) for i in range(8)],
        [(0, 0)] * 7,
    ):
        t = len(weights)
        fibers = {}
        for signs in product((-1, 1), repeat=t):
            key = tuple(sum(s * w[a] for s, w in zip(signs, weights)) for a in range(2))
            fibers.setdefault(key, []).append(signs)
        for points in fibers.values():
            bad = []
            for x in points:
                for y in points:
                    changed = [j for j in range(t) if x[j] != y[j]]
                    if len(changed) % 5:
                        assert all(sum(x[j] * weights[j][a] for j in changed) == 0
                                   for a in range(2))
                        break
                else:
                    bad.append(x)
            assert len(bad) <= 2 ** (t // 2)
            if bad:
                translated = [tuple(a - b for a, b in zip(x, bad[0])) for x in bad]
                assert all(sum(a * b for a, b in zip(x, y)) % 5 == 0
                           for x in translated for y in translated)
    # A nonsingleton exceptional family with distances divisible by five.
    repeated = [a * 5 + b * 5 for a in [(-1,), (1,)] for b in [(-1,), (1,)]]
    assert all(sum(a != b for a, b in zip(x, y)) % 5 == 0 for x in repeated for y in repeated)
    print("Joint-value sign fibers, integer cancellations and the orthogonality bound checked exactly.")


def oriented_cycle_table(length, layers, reflected, toggled):
    slots = [[5 * j + h for h in range(5)] for j in range(length)]
    for j in reflected:
        slots[j] = [slots[j][-h % 5] for h in range(5)]
        slots[j + 1] = [slots[j + 1][(1 - h) % 5] for h in range(5)]
    assert reflected <= layers and toggled <= layers
    table = [None] * (5 * length)
    for j in range(length):
        for h, tail in enumerate(slots[j]):
            table[tail] = slots[(j + 1) % length][(h + int(j in toggled)) % 5]
    return table


def check_linear_cycle_statistics():
    length, groups = 64, 3
    layers = {2 * j for j in range(8 * groups)}
    reflected = {j for j in layers if j % 4 == 2}
    # Tune a single edge of each trial so its two signed weighted changes
    # cancel those of the other trial in its pair after reflection.
    adjustments = {}

    def coefficients(u, v):
        return adjustments.get((u, v), (((3 * u + 7) * (v + 2)) % 97,
                                        ((u + 3) * (5 * v - 1)) % 89))

    for j in layers:
        tail, head = 5 * j, 5 * (j + 1)
        diffs = [sum(coefficients(tail + h, head + (h + 1) % 5)[a]
                     - coefficients(tail + h, head + h)[a] for h in range(5))
                 for a in range(2)]
        wanted = (1 + j // 4, 2 + (j // 4) % 3)
        original = coefficients(tail, head + 1)
        adjustments[tail, head + 1] = tuple(original[a] + wanted[a] - diffs[a] for a in range(2))

    def tallies(table):
        return tuple(sum(coefficients(u, v)[a] for u, v in enumerate(table)) for a in range(2))

    default = oriented_cycle_table(length, layers, reflected, set())
    values = tallies(default)
    for j in layers:
        single = tallies(oriented_cycle_table(length, layers, reflected, {j}))
        assert all(x != y for x, y in zip(values, single))
    for symbols in product(range(5), repeat=groups):
        activated = {16 * group + 4 * slot + offset for group, count in enumerate(symbols)
                     for slot in range(count) for offset in (0, 2)}
        table = oriented_cycle_table(length, layers, reflected, activated)
        assert tallies(table) == values
        vertex, period = 0, 0
        while True:
            vertex = table[vertex]
            period += 1
            if vertex == 0:
                break
        assert period == (length if sum(symbols) % 5 == 0 else 5 * length)

    # The old orientation occurs on the preceding edge in (63).
    layers = {2, 5, 8, 11, 14}
    subsets = [set(js) for k in range(len(layers) + 1) for js in combinations(sorted(layers), k)]
    for reflected in subsets:
        for toggled in subsets:
            table = oriented_cycle_table(16, layers, reflected, toggled)
            discrepancy = sum((int(table[5 * j] == 5 * (j + 1))
                               - int(table[5 * (j - 1) + 1] == 5 * j + 1)) ** 2
                              for j in layers)
            assert discrepancy == len(toggled)
    print("Whole-table linear statistics preserved by grouped toggles, and the quadratic adjacent-edge obstruction checked.")


def check_conditioned_edge_statistics():
    # Count complete bipartite homomorphisms in two orders for (64).
    side = range(3)
    edges = {(0, 0), (0, 1), (1, 0), (1, 1), (1, 2), (2, 2)}
    hom_by_left = sum(sum(all((u, v) in edges for u in left) for v in side) ** 5
                      for left in product(side, repeat=5))
    hom_by_right = sum(sum(all((u, v) in edges for v in right) for u in side) ** 5
                       for right in product(side, repeat=5))
    average = Fraction(hom_by_left, len(side) ** 10)
    middle = (sum(Fraction(sum((u, v) in edges for u in side), len(side)) ** 5 for v in side)
              / len(side)) ** 5
    assert hom_by_left == hom_by_right
    assert average >= middle >= Fraction(len(edges), len(side) ** 2) ** 25

    length = 32
    triples = ((1, 5, 8), (11, 15, 19), (21, 25, 30))
    signs = list(product((False, True), repeat=len(triples)))
    cuts = {j for triple in triples for j in triple}
    omitted = {(5 * j + a, 5 * (j + 1) + b) for j in cuts for a in range(5) for b in range(5)}

    def build(orientations, middle_toggles):
        slots = [[5 * j + h for h in range(5)] for j in range(length)]
        for reflect, (left, center, right) in zip(orientations, triples):
            if reflect:
                for j in range(left + 1, right + 1):
                    offset = int(j > center)
                    slots[j] = [slots[j][(offset - h) % 5] for h in range(5)]
        table = [None] * (5 * length)
        for j in range(length):
            for h, u in enumerate(slots[j]):
                table[u] = slots[(j + 1) % length][(h + int(j in middle_toggles)) % 5]
        return table

    def joint_replies(table):
        visible = frozenset((u, v) for u, v in enumerate(table) if (u, v) not in omitted)
        seed = sum(u * (v + 1) for u, v in visible) % 101
        first = sum(((u + seed) * (v + 19)) % 97 for u, v in enumerate(table))
        second_at = lambda claim: sum(((u + seed) * (v + seed + claim)) % 89
                                      for u, v in enumerate(table))
        return visible, first, second_at

    original = build(signs[0], set())
    view, first, second_at = joint_replies(original)
    reference = (first, second_at(first))
    changes = []
    for _, center, _ in triples:
        _, a, b_at = joint_replies(build(signs[0], {center}))
        changes.append((a - reference[0], b_at(first) - reference[1]))
    assert all(any(delta) for delta in changes)
    for reflect in signs:
        current_view, a, b_at = joint_replies(build(reflect, set()))
        assert current_view == view
        for selected in signs:
            toggles = {center for yes, (_, center, _) in zip(selected, triples) if yes}
            seen, a_new, b_new_at = joint_replies(build(reflect, toggles))
            assert seen == view
            measured = (a_new - a, b_new_at(first) - b_at(first))
            predicted = tuple(sum((1 - 2 * flip) * change[k]
                                  for yes, flip, change in zip(selected, reflect, changes) if yes)
                              for k in range(2))
            assert measured == predicted
    print("Complete bipartite count, preservation of the entire visible view and fixed-transcript adaptive tallies checked.")


def check_signed_density_transport():
    def transitions(bits):
        return sum(a * (1 - b) for a, b in zip(bits, bits[1:]))

    for a, b, c, e in product((0, 1), repeat=4):
        assert transitions([a, c, b, e]) - transitions([a, b, c, e]) == (b - c) * (a - e)

    def circle_hist(length):
        hist = Counter({(0, 0): 1, (length, 0): 1})
        for black in range(1, length):
            for k in range(1, min(black, length - black) + 1):
                marked = length * comb(black - 1, k - 1) * comb(length - black - 1, k - 1)
                assert marked % k == 0
                hist[black, k] = marked // k
        return hist

    length = 8
    size = 5 * length
    small = circle_hist(length)
    enumerated = Counter((sum(bits), transitions(bits + (bits[0],)))
                         for bits in product((0, 1), repeat=length))
    assert small == enumerated
    five = Counter({(0, 0): 1})
    for _ in range(5):
        updated = Counter()
        for (b, t), weight in five.items():
            for (extra_b, extra_t), extra_weight in small.items():
                updated[b + extra_b, t + extra_t] += weight * extra_weight
        five = updated
    one = circle_hist(size)
    laws = [{t: count for (b, t), count in hist.items() if b == size // 2}
            for hist in (five, one)]
    total = comb(size, size // 2)
    assert all(sum(law.values()) == total for law in laws)
    v = max(laws[0], key=laws[0].get)
    moments = [[Fraction(sum(count * t ** order for t, count in law.items()), total)
                for order in range(length)] for law in laws]
    assert moments[0] == moments[1]

    # Exact projection in the smaller space spanned by 1,T,T^2.
    gram = Matrix(3, 3, lambda i, j: moments[0][i + j])
    coefficients = gram.inv() * Matrix([1, v, v ** 2])
    signed = {t: count * sum(coefficients[j] * t ** j for j in range(3)) / total
              for t, count in laws[1].items()}
    assert [sum(mass * t ** j for t, mass in signed.items()) for j in range(3)] == [1, v, v ** 2]
    assert sum(max(0, -m) for m in signed.values()) > Fraction(1, 3 * size ** 2)

    # All blocks on this named 20-cycle are available (two black, two white).
    # Check the cancellation on complete tours with a degree-four score.
    total_signed = [0] * 5
    for flips in product((0, 1), repeat=5):
        order = []
        for i, flip in enumerate(flips):
            four = [2 * i, 2 * i + 1, 10 + 2 * i, 11 + 2 * i]
            if flip:
                four[1], four[2] = four[2], four[1]
            order.extend(four)
        edges = list(zip(order, order[1:] + order[:1]))
        tally = sum(u < 10 <= w for u, w in edges)
        score = sum((7 * u + 11 * w + u * w) % 31 for u, w in edges)
        for j in range(5):
            total_signed[j] += (-1) ** tally * score ** j
    assert total_signed == [0] * 5
    print("Signed conditional moments, negative mass, cyclic color counts and swap-orbit parity cancellation verified.")


def check_conditioned_relabelings():
    from sympy import simplify, symbols

    # Use exact rational density boosts in a small permutation space.
    labels = tuple(range(6))
    ambient = list(permutations(labels))
    success = [s for s in ambient if s[0] < s[1] < s[2] and s[3] != 1]
    initial_density = Fraction(len(success), len(ambient))
    factor = Fraction(4, 3)
    free = set(labels)
    pinned = 0
    while free:
        before = Fraction(len(success), len(ambient))
        choice = None
        for width in range(1, min(3, len(free)) + 1):
            for slots in combinations(sorted(free), width):
                def assignment(s):
                    return tuple(s[i] for i in slots)

                totals = Counter(map(assignment, ambient))
                hits = Counter(map(assignment, success))
                choice = next(((slots, value) for value, count in hits.items()
                               if Fraction(count, totals[value]) > before * factor ** width), None)
                if choice:
                    break
            if choice:
                break
        if choice is None:
            break
        slots, value = choice
        ambient = [s for s in ambient if tuple(s[i] for i in slots) == value]
        success = [s for s in success if tuple(s[i] for i in slots) == value]
        free.difference_update(slots)
        pinned += len(slots)
        assert Fraction(len(success), len(ambient)) > initial_density * factor ** pinned
    assert pinned > 0 and initial_density * factor ** pinned < 1
    for width in range(1, min(3, len(free)) + 1):
        for slots in combinations(sorted(free), width):
            totals = Counter(tuple(s[i] for i in slots) for s in ambient)
            hits = Counter(tuple(s[i] for i in slots) for s in success)
            for value, count in totals.items():
                assert Fraction(hits[value], len(success)) <= factor ** width * Fraction(count, len(ambient))

    # Count red-red edges directly over all balanced colorings of five four-cycles.
    length = 4
    dim = 5 * length
    half = dim // 2
    red_pairs = list(combinations(range(length), length // 2))
    patterns = [frozenset(group * length + i for group, pair in enumerate(pairs) for i in pair)
                for pairs in product(red_pairs, repeat=5)]
    red_probability = Fraction(len(patterns), comb(dim, half))
    assert red_probability == Fraction(comb(length, length // 2) ** 5, comb(dim, half))
    assert red_probability >= Fraction(1, (length + 1) ** 5)

    def falling(m, count):
        return prod(range(m - count + 1, m + 1))

    for required_red, required_other in [((0,), ()), ((0, 1), (4,)),
                                          ((0, 4, 8), (1, 9)), ((), (0, 4))]:
        conditional = Fraction(sum(all(i in red for i in required_red)
                                   and not any(i in red for i in required_other)
                                   for red in patterns), len(patterns))
        u = Counter(i // length for i in required_red)
        v = Counter(i // length for i in required_other)
        predicted = prod(Fraction(falling(2, u[j]) * falling(2, v[j]), falling(4, u[j] + v[j]))
                         for j in range(5))
        assert predicted == conditional

    positive = [i - i % length + (i + 1) % length for i in range(dim)]
    orderings = [list(range(dim)), [j * length + i for i in range(length) for j in range(5)]]
    pair_count = len(patterns) * half * (half - 1)

    def one_entry(perm):
        return Fraction(sum(sum(perm[i] in red for i in red) for red in patterns), pair_count)

    positive_entry = one_entry(positive)
    for order in orderings:
        negative = [0] * dim
        for i, j in zip(order, order[1:] + order[:1]):
            negative[i] = j
        crossings = sum(i // length != j // length for i, j in enumerate(negative))
        assert crossings >= 5
        assert one_entry(negative) - positive_entry == Fraction(crossings, 2 * dim * (length - 1) * (half - 1))

    n, crossings = symbols('N k', positive=True)
    inside = (n / 2 - 1) / (n - 1)
    change = ((5 * n - crossings) * inside + crossings / 2) / (5 * n) - inside
    assert simplify(change - crossings / (10 * n * (n - 1))) == 0
    print("Stopped relabeling densities, balanced slot marginals and both single-cycle entry discrepancies checked exactly.")

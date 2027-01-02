"""Exact finite checks for the fixed-predicate RFS bounds. No network access."""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import comb
from pathlib import Path
import json
import sys


def dot(left, right):
    return (left & right).bit_count() % 2


def predicate(secret, m):
    r = (m - 1) // 2
    mask = (1 << r) - 1
    u = secret & mask
    v = (secret >> r) & mask
    t = (secret >> (2 * r)) & 1
    return t ^ dot(u, v)


def fiber_lists(m):
    return [[s for s in range(1 << m) if predicate(s, m) == b]
            for b in (0, 1)]


def vector_subspaces(m):
    """Enumerate each direction space once, via its reduced row echelon basis."""
    for dim in range(m + 1):
        for pivots in combinations(range(m), dim):
            entries = [(row, col) for row, pivot in enumerate(pivots)
                       for col in range(pivot + 1, m) if col not in pivots]
            for choice in range(1 << len(entries)):
                rows = [1 << p for p in pivots]
                for index, (row, col) in enumerate(entries):
                    if (choice >> index) & 1:
                        rows[row] |= 1 << col
                vectors = [0]
                for row in rows:
                    vectors += [x ^ row for x in vectors]
                yield dim, vectors


def check_flats():
    results = []
    for m in range(1, 7):
        n = 1 << m
        r = (m - 1) // 2
        g = list(map(lambda s: predicate(s, m), range(n)))
        assert g.count(0) == g.count(1)
        min_codim = [m + 1] * n
        histogram = [0] * (m + 1)
        for dim, space in vector_subspaces(m):
            covered = set()
            for shift in range(n):
                if shift in covered:
                    continue
                flat = [shift ^ x for x in space]
                covered.update(flat)
                histogram[dim] += 1
                if all(g[x] == g[shift] for x in flat):
                    for x in flat:
                        min_codim[x] = min(m - dim, min_codim[x])
        assert set(min_codim) == {r + 1}
        max_walsh = max(abs(sum((-1) ** (g[s] ^ dot(x, s)) for s in range(n)))
                        for x in range(n))
        assert max_walsh * (1 << r) == n
        results.append(dict(m=m, flat_count=sum(histogram), pointwise_codim=min_codim[0],
                            maximum_normalized_Walsh=str(Fraction(max_walsh, n))))
    return results


def local_constraints(m):
    """List every consistent colored result of a partial one-node assignment."""
    n = 1 << m
    fibers = fiber_lists(m)
    glob = (1 << n) - 1
    ones = [sum(1 << s for s in range(n) if dot(s, x)) for x in range(n)]
    colored = [sum(1 << s for s in part) for part in fibers]
    constraints = []
    for values in product((None, 0, 1), repeat=n):
        allowed = glob
        for x, bit in enumerate(values):
            if bit is not None:
                allowed &= ones[x] if bit else (glob ^ ones[x])
        if not allowed:
            continue
        for bit in (0, 1):
            if not allowed & colored[1 - bit]:
                constraints.append((bit, allowed.bit_count(), values.count(0), values.count(1)))
    return constraints


def certificate_dp():
    """Optimize over all pinned-child patterns, rather than using the closed form."""
    rows = []
    for m in (1, 2, 3):
        pats = local_constraints(m)
        widths = [1, 1]
        masses = [Fraction(1), Fraction(1)]
        for height in (1, 2, 3):
            best_width = [None, None]
            best_mass = [Fraction(0), Fraction(0)]
            for bit, n_secrets, n_zero, n_one in pats:
                cost = n_zero * widths[0] + n_one * widths[1]
                density = Fraction(n_secrets, 1 << (m - 1)) * (
                    masses[0] ** n_zero) * (masses[1] ** n_one)
                if best_width[bit] is None or cost < best_width[bit]:
                    best_width[bit] = cost
                best_mass[bit] = max(best_mass[bit], density)
            widths, masses = best_width, best_mass
            d = ((m - 1) // 2 + 1) ** height
            assert widths == [d, d] and masses == [Fraction(1, 1 << (d - 1))] * 2
            rows.append(dict(m=m, height=height, minimum_width=widths[0],
                             maximum_monochromatic_term_mass=str(masses[0])))
    return rows


def canonical_terms(m, height, bit):
    if not height:
        return [(1, bit)]
    r = (m - 1) // 2
    terms = []
    child_leaf_count = 1 << (m * (height - 1))
    for a in range(1 << r):
        queries = [(1 << i, (a >> i) & 1) for i in range(r)]
        queries.append(((1 << (2 * r)) | (a << r), bit))
        child_terms = [canonical_terms(m, height - 1, value) for _, value in queries]
        for choices in product(*child_terms):
            forced = answers = 0
            for (label, _), (submask, subbits) in zip(queries, choices):
                offset = label * child_leaf_count
                forced |= submask << offset
                answers |= subbits << offset
            terms.append((forced, answers))
    return terms


def all_height_two_tables(m):
    fibers = fiber_lists(m)
    n = 1 << m
    words = [sum(dot(s, x) << x for x in range(n)) for s in range(n)]
    for root in range(n):
        choices = [fibers[dot(root, x)] for x in range(n)]
        for children in product(*choices):
            table = sum(words[s] << (n * x) for x, s in enumerate(children))
            yield predicate(root, m), table


def check_all_tables():
    m = 3
    terms = [canonical_terms(m, 2, b) for b in (0, 1)]
    counts = [[0] * len(cover) for cover in terms]
    for bit, table in all_height_two_tables(m):
        matches = 0
        for color, cover in enumerate(terms):
            for idx, (mask, assignment) in enumerate(cover):
                if table & mask == assignment:
                    assert color == bit
                    counts[color][idx] += 1
                    matches += 1
        assert matches == 1
    assert all(len(cover) == 8 and set(cover) == {32768} for cover in counts)
    # Select a certificate term existentially and one of its literals universally.
    # The exhaustive match check above then verifies the resulting one-query game.
    assert {mask.bit_count() for cover in terms for mask, _ in cover} == {4}
    existential_bits = (len(terms[1]) - 1).bit_length()
    universal_bits = (terms[1][0][0].bit_count() - 1).bit_length()
    assert 1 << min(existential_bits, universal_bits) == 4
    return dict(m=3, height=2, valid_tables=sum(map(sum, counts)),
                terms_per_color=list(map(len, terms)), counts_by_term=counts,
                quantified_verifier=dict(existential_bits=existential_bits,
                                         universal_bits=universal_bits, queries=1))


def linear_masks(m):
    n = 1 << m
    # Bit i refers to the secret i, so intersections count solutions directly.
    return [sum(1 << s for s in range(n) if dot(s, x)) for x in range(n)]


def local_probability_check():
    m = 9
    w = 2
    masks = linear_masks(m)
    colors = [sum(1 << s for s in f) for f in fiber_lists(m)]
    n = 1 << m
    full = (1 << n) - 1
    by_width = [n, n, n]
    for x, mx in enumerate(masks):
        for px in (mx, full ^ mx):
            if px:
                by_width[1] = min(by_width[1], *((col & px).bit_count() for col in colors))
            for y in range(x + 1, n):
                for py in (masks[y], full ^ masks[y]):
                    both = px & py
                    if both:
                        by_width[2] = min(by_width[2],
                                          *((col & both).bit_count() for col in colors))
    singles = Fraction(by_width[1], n // 2)
    same = Fraction(by_width[2], n // 2)
    across = singles ** 2
    alpha = Fraction(1, 1 << (w + 1))
    assert min(singles, same, across) >= alpha
    return dict(m=m, width=w, minimum_one_literal=str(singles),
                minimum_two_same_block=str(same), minimum_two_separate_blocks=str(across),
                uniform_lower_bound=str(alpha))


def check_cnf_conditioning():
    """A finite CNF block-fixing run, averaging over a correlated prescribed vector."""
    # Three leaf blocks at labels 1, 2, 3 of one parent. Only the displayed
    # linear views of the independent fiber secrets in these blocks are needed.
    m = 9
    n = 1 << m
    fibers = fiber_lists(m)
    views = [(1, 1 << 8), ((1 << 8) | 1, 2), (1 << 8, 16)]
    laws = []
    for forms in views:
        local = []
        for part in fibers:
            masses = [0] * 4
            for s in part:
                k = dot(s, forms[0]) + 2 * dot(s, forms[1])
                masses[k] += 1
            local.append(masses)
        laws.append(local)
    weights = {}
    for states in product(range(4), repeat=3):
        weights[states] = sum(
            laws[0][dot(root, 1)][states[0]] *
            laws[1][dot(root, 2)][states[1]] *
            laws[2][dot(root, 3)][states[2]] for root in fibers[1])
    # Each triple describes (block, view bit index, satisfying bit).
    clauses = [[(0, 0, 1), (1, 1, 0)], [(2, 0, 1)], [(1, 0, 1), (2, 1, 0)]]
    def is_true(states):
        return all(any((states[b] >> i) & 1 == v for b, i, v in clause)
                   for clause in clauses)
    def density(subset):
        return Fraction(sum(weights[s] for s in subset if is_true(s)),
                        sum(weights[s] for s in subset))
    current = list(weights)
    initial = density(current)
    fixed = {}
    alpha = Fraction(1, 8)
    rounds = []
    while True:
        residual = []
        for clause in clauses:
            if any(b in fixed and (fixed[b] >> i) & 1 == v for b, i, v in clause):
                continue
            live = tuple(b for b, _, _ in clause if b not in fixed)
            assert live
            residual.append(live)
        if not residual:
            break
        family = []
        used = set()
        for support in residual:
            if used.isdisjoint(support):
                family.append(support)
                used.update(support)
        old = density(current)
        assert old <= (1 - alpha) ** len(family)
        indices = sorted(used)
        parts = {}
        for state in current:
            key = tuple(state[i] for i in indices)
            parts.setdefault(key, []).append(state)
        key, current = max(parts.items(), key=lambda item: density(item[1]))
        fixed.update(zip(indices, key))
        assert density(current) >= old
        rounds.append(dict(disjoint_clauses=len(family), density_before=str(old),
                           density_after=str(density(current))))
    assert density(current) == 1 and sum(weights.values()) == (n // 2) ** 4
    # Unseen coordinates inside a fixed block can then be fixed by averaging:
    # all clauses in this finite example depend only on the two displayed views.
    return dict(m=m, width=2, initial_density=str(initial), rounds=rounds)


def check_couplings():
    tables = [[], []]
    for b, table in all_height_two_tables(2):
        tables[b].append(table)
    distances = [(x ^ y).bit_count() for x in tables[0] for y in tables[1]]
    delta = min(distances)
    assert delta == 4
    # Count all (index, keep-bit) sequences on a minimum-distance pair.
    n, q = 16, 4
    even, odd = 1, 0
    for _ in range(q):
        even, odd = even * (2*n - delta) + odd * delta, odd * (2*n - delta) + even * delta
    disagreement = Fraction(odd, (2*n) ** q)
    # Independent count by number of sampled differing positions before thinning.
    hit_count = sum(comb(q, k) * delta**k * (n-delta)**(q-k) for k in range(1, q+1))
    assert disagreement == Fraction(hit_count, 2 * n**q)
    assert disagreement == (1 - (1 - Fraction(delta,n))**q) / 2
    examples = []
    for m, h in [(3, 2), (4, 2), (5, 2)]:
        r = (m - 1) // 2
        local = [dot(u,v) for u in range(1 << r) for v in range(1 << r)]
        bias = Fraction(sum((-1)**sum(noise) for noise in product(local, repeat=h)), len(local)**h)
        assert bias == Fraction(1, 1 << (r*h))
        examples.append(dict(m=m, height=h, distinguished_path_gap=str(bias)))
    # Miniature block-switch example: 3 groups of 2 probes, minimal 1-level
    # trees with exactly half their coordinates live, independent leaf choices.
    patterns = list(product((0, 1), repeat=6))
    survive = sum(all(any(pat[2*i:2*i+2]) for i in range(3)) for pat in patterns)
    assert Fraction(survive, len(patterns)) == (1-Fraction(1,2)**2)**3
    # The large-m union estimate uses (1-1/m)^m <= 1/2; test it with integers.
    for m in range(2, 129):
        assert 2*(m-1)**m <= m**m
    return dict(m=2, height=2, zero_one_pairs=len(distances), minimum_changed=delta,
                leaves=n, parity_disagreement=str(disagreement), marginal_examples=examples,
                miniature_switch_survival=str(Fraction(survive, len(patterns))))


def check_transcript_likelihoods():
    m = 9
    r = (m - 1) // 2
    threshold = r // 2
    epsilon = Fraction(1, 1 << (r - threshold))
    step_ratio = (1 + epsilon) / (1 - epsilon)
    fibers = fiber_lists(m)

    @lru_cache(maxsize=None)
    def likelihood(height, partial):
        if height == 0:
            assert len(partial) == 1
            return tuple(Fraction(b == partial[0][1]) for b in (0, 1))
        grouped = {}
        for path, observed in partial:
            grouped.setdefault(path[0], []).append((path[1:], observed))
        child_laws = [(x, likelihood(height - 1, tuple(entries)))
                      for x, entries in grouped.items()]
        results = []
        for fiber in fibers:
            # Group secrets having the same vector of relevant child bits.
            cell_sizes = {}
            for secret in fiber:
                bits = tuple(dot(secret, x) for x, _ in child_laws)
                cell_sizes[bits] = cell_sizes.get(bits, 0) + 1
            total = Fraction(0)
            for bits, multiplicity in cell_sizes.items():
                mass = Fraction(multiplicity, len(fiber))
                for bit, (_, child) in zip(bits, child_laws):
                    mass *= child[bit]
                total += mass
            results.append(total)
        return tuple(results)

    queries = [
        [(256,), (1,)],
        [(256, 256), (256, 1), (3, 256), (259, 257)],
        [(256, 256, 256), (256, 256, 1), (256, 11, 256), (256, 267, 257),
         (3, 256, 256), (3, 1, 256), (259, 257, 256), (260, 257, 256)]]
    records = []
    for height, paths in enumerate(queries, 1):
        q = len(paths)
        assert q <= threshold**height
        sums = [Fraction(0), Fraction(0)]
        maximum = Fraction(1)
        gap_sum = Fraction(0)
        for answers in product((0, 1), repeat=q):
            p0, p1 = likelihood(height, tuple(zip(paths, answers)))
            sums[0] += p0
            sums[1] += p1
            gap_sum += abs(p0 - p1)
            if p0 or p1:
                assert p0 > 0 and p1 > 0
                maximum = max(maximum, p0/p1, p1/p0)
        assert sums == [1, 1] and maximum <= step_ratio ** (height*q)
        records.append(dict(m=m, height=height, queries=q, answer_vectors=2**q,
                            exact_maximum_ratio=str(maximum), total_variation=str(gap_sum/2)))
    return records


def check_upper_promise():
    # Full target height 3, batch height 1. All 256^2 cut coordinates
    # are computed from legal upper secrets on each of 64 configurations.
    m, variables = 8, 6
    n = 1 << m
    zeros, ones = fiber_lists(m)
    root = next(s for s in zeros if s)
    s0, s1 = zeros[:2]
    xstar = next(x for x in range(n) if dot(s0 ^ s1, x))
    selected = [j for j in range(n) if dot(root, j) == 0][:variables]
    rows = {v: [dot(v, x) for x in range(n)] for v in (s0, s1, zeros[0], ones[0])}
    signatures = {}
    for parent in range(n):
        if parent in selected:
            bit_index = selected.index(parent)
            possible = [s1 if (z >> bit_index) & 1 else s0 for z in range(1 << variables)]
        else:
            possible = [[zeros[0], ones[0]][dot(parent, root)]] * (1 << variables)
        assert all(predicate(secret, m) == dot(root, parent) for secret in possible)
        for label in range(n):
            signature = sum(rows[s][label] << k for k, s in enumerate(possible))
            signatures[parent, label] = signature
    all_bits = (1 << (1 << variables)) - 1
    selected_columns = [signatures[j, xstar] for j in selected]
    rows_of_cube = {tuple((col >> k) & 1 for col in selected_columns)
                    for k in range(1 << variables)}
    assert len(rows_of_cube) == 1 << variables
    permitted = {0, all_bits, *selected_columns, *(all_bits ^ c for c in selected_columns)}
    assert set(signatures.values()) <= permitted
    return dict(m=m, target_height=3, batch_height=1, cut_coordinates=len(signatures),
                varied_parents=variables, realized_assignments=len(rows_of_cube))


def main():
    out = dict(affine_flats=check_flats(), optimum_by_dynamic_program=certificate_dp(),
               exhaustive_tree=check_all_tables(), local_probabilities=local_probability_check(),
               cnf_conditioning=check_cnf_conditioning(), couplings=check_couplings(),
               legal_upper_cube=check_upper_promise(),
               transcript_likelihoods=check_transcript_likelihoods())
    rendered = json.dumps(out, indent=2) + '\n'
    if len(sys.argv) == 2 and sys.argv[1] == '--verify':
        saved = Path(__file__).with_name('checks.json').read_text()
        if rendered != saved:
            raise SystemExit('Computed results differ from checks.json.')
        print('All finite checks match checks.json.')
    elif len(sys.argv) == 1:
        print(rendered, end='')
    else:
        raise SystemExit('Usage: python solution/check.py [--verify]')


if __name__ == '__main__':
    main()

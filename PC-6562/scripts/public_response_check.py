"""Exact checks for public challenge coverage and the adaptive-oracle budgets."""

import argparse
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
import json
from math import comb
from pathlib import Path

import sympy

from adaptive_ma_oracle_check import color, dot, observed_words


def response_matrices():
    """Compare subset coverage with the optimal response to all four challenges."""
    histogram = Counter()
    cases = 0
    for columns in product(range(16), repeat=3):
        passing = columns[0] | columns[1] | columns[2]
        smallest = None
        for size in range(4):
            for indices in combinations(range(3), size):
                covered = 0
                for index in indices:
                    covered |= columns[index]
                best = max(
                    (sum((columns[reply] >> tape) & 1
                         for tape, reply in enumerate(strategy))
                     for strategy in product(indices, repeat=4)),
                    default=0,
                )
                assert best == covered.bit_count()
                cases += 1
                if smallest is None and best >= 2:
                    smallest = size
        if passing.bit_count() >= 3:
            assert smallest in (1, 2)
            histogram[smallest] += 1
    return {"four_tape_three_reply_matrices": 16**3,
            "list_strategy_comparisons": cases,
            "complete_matrices_by_minimum_list": dict(sorted(histogram.items()))}


def public_check(word, question, tape, reply):
    """A two-message check on an ordinary, adaptively addressed leaf marginal."""
    first = (question // 2) % 8
    previous = (word >> first) & 1
    later = (question + 3*tape + previous) % 8
    response = (tape + 2*((word >> later) & 1) + previous) % 4
    return reply == response and (tape < 3 if previous == question % 2 else tape == 3)


def legal_tables():
    counts = Counter()
    examples = []
    for kind in ("majority", "masked"):
        fibers = [Counter(map(int, words)) for words in observed_words(kind)]
        universe = set(fibers[0]) | set(fibers[1])
        held = {}
        witnesses = {}
        for word in sorted(universe):
            for question in range(12):
                columns = [sum(int(public_check(word, question, tape, reply)) << tape
                               for tape in range(4)) for reply in range(4)]
                full = (columns[0] | columns[1] | columns[2] | columns[3]).bit_count()
                is_yes = ((word >> (question // 2)) & 1) == question % 2
                assert full == (3 if is_yes else 1)
                good_lists = [(i, j) for i in range(4) for j in range(i, 4)
                              if (columns[i] | columns[j]).bit_count() >= 2]
                assert bool(good_lists) == is_yes
                held[word, question] = is_yes
                witnesses[word, question] = good_lists
                counts["table_question_cases"] += 1
                counts["positive_needing_two_replies"] += int(
                    is_yes and max(map(int.bit_count, columns)) < 2)
                # One fixed algorithm reads two bits, the second at an address
                # selected by the first. Four indices change its answers on
                # specified tapes. Appending the tape itself to the required
                # reply changes the message strings but not these coverages.
                rules = []
                for index in range(4):
                    selected = []
                    for tape in range(4):
                        first = (word >> (question // 2)) & 1
                        address = (question + 3*tape + first) % 8
                        later = (word >> address) & 1
                        shift = int(index > 0 and tape % index == 0)
                        answer = (tape + first + 2*later + shift) % 4
                        selected.append(answer)
                    via_columns = sum(((columns[answer] >> tape) & 1) << tape
                                      for tape, answer in enumerate(selected))
                    decorated = [(tape, answer) for tape, answer in enumerate(selected)]
                    via_echo = sum((1 << tape) for tape, (echo, answer) in enumerate(decorated)
                                   if echo == tape and public_check(word, question, tape, answer))
                    assert via_columns == via_echo
                    rules.append(via_columns)
                assert rules[0].bit_count() == full
                for subset in range(16):
                    coverage = 0
                    for index, column in enumerate(rules):
                        if subset & (1 << index):
                            coverage |= column
                    assert coverage.bit_count() <= full
                    counts["decoded_index_list_cases"] += 1
        for seed in range(32):
            allowed = set(universe)
            assertions = []
            path = []
            state = seed
            for iteration in range(10):
                question = (state + iteration) % 12
                answer = any(held[word, question] for word in allowed)
                path.append((question, answer))
                if answer:
                    assertions.append(question)
                    allowed = {word for word in allowed if witnesses[word, question]}
                elif any(held[word, question] for word in universe):
                    counts["no_replies_forced_by_prior_assertions"] += 1
                state = (3*state + answer + question) % 31
            expected = {word for word in universe if all(held[word, q] for q in assertions)}
            assert allowed == expected
            assert all(held[word, q] == answer for word in allowed for q, answer in path)
            masses = [sum(fiber[w] for w in allowed) for fiber in fibers]
            assert min(masses) > 0
            if seed == 0:
                examples.append([kind, *[str(Fraction(n, sum(f.values())))
                                        for n, f in zip(masses, fibers)]])
            counts["adaptive_paths"] += 1
        counts["native_seed_settings"] += sum(sum(fiber.values()) for fiber in fibers)
    return {**dict(counts), "first_path_fiber_masses": examples}


def tails_and_clocks():
    odds = sympy.symbols("odds", positive=True)
    tilted = odds / (1 + odds)
    variance = sympy.simplify(odds * sympy.diff(tilted, odds))
    assert sympy.simplify(sympy.Rational(1, 4) - variance
                          - (1 - odds)**2 / (4 * (1 + odds)**2)) == 0
    tails = 0
    for k in range(1, 193):
        cutoff = (5*k + 11) // 12
        false_positive = Fraction(sum(comb(k, j)*2**(k-j) for j in range(cutoff, k+1)),
                                  3**k)
        false_negative = Fraction(sum(comb(k, j) for j in range(cutoff)), 2**k)
        # This rational upper comparison is itself at most exp(-k/72).
        assert max(false_positive, false_negative) <= Fraction(71, 72)**k
        tails += 2
    clocks = []
    for scale in (160, 192, 224, 256):
        m = (1 << scale) - 1
        h = scale - 1
        c = (m + 1) // 2
        for kind, numerator in (("majority", 1), ("masked", 2)):
            # alpha=numerator/2, eta=1/8 for both predicates.
            K = 1 << ((2*numerator - 1)*h*h // 8)
            T = 1 << ((8*numerator - 1)*h*h // 16)
            q, length = m*m, m**3
            k = T // (K*q)
            target_power = ((8*numerator + 1)*h*h + 31) // 32
            assert k // 72 - K*length - 2 >= 2 * (1 << target_power)
            combined_q, combined_length = K*m**4, K*m**3
            exponent = 3 * (m-1) * h * combined_q + combined_length + 4
            amplified = combined_q * (18*exponent + 1)
            assert amplified < T
            if kind == "majority":
                assert 9*T*T*64**h < c**h
            else:
                r = (m-1) // 2
                t0 = r // 2
                assert T <= t0**h
                assert (8*h*T).bit_length() < r-t0
            clocks.append([kind, h, K.bit_length()-1, T.bit_length()-1,
                           amplified.bit_length()])
    return {"exact_binomial_tail_comparisons": tails, "integer_clock_checks": clocks}


def grid_states(side):
    vertices = side**2
    edges = []
    for vertex in range(vertices):
        if vertex % side + 1 < side:
            edges.append((vertex, vertex+1))
        if vertex + side < vertices:
            edges.append((vertex, vertex+side))
    incidence = [sum(1 << i for i, pair in enumerate(edges) if v in pair)
                 for v in range(vertices)]
    planted = []
    for word in range(1 << len(edges)):
        failures = [v for v, star in enumerate(incidence)
                    if (word & star).bit_count() % 2 != int(v == 0)]
        assert len(failures) % 2 == 1
        if len(failures) == 1:
            planted.append((word, failures[0]))
    frequencies = Counter(v for _, v in planted)
    assert set(frequencies) == set(range(vertices))
    assert set(frequencies.values()) == {1 << (len(edges)-vertices+1)}
    return edges, planted


def grid_check():
    edges, planted = grid_states(3)
    cells = 0
    for width in range(5):
        for queried in combinations(range(len(edges)), width):
            mask = sum(1 << i for i in queried)
            components = [{v} for v in range(9)]
            for i, (u, v) in enumerate(edges):
                if not mask & (1 << i):
                    first = next(c for c in components if u in c)
                    second = next(c for c in components if v in c)
                    if first != second:
                        components.remove(second)
                        first.update(second)
            by_answers = {}
            for word, vertex in planted:
                by_answers.setdefault(word & mask, Counter())[vertex] += 1
            for observed, counts in by_answers.items():
                adjusted = [int(v == 0) for v in range(9)]
                for i in queried:
                    if observed & (1 << i):
                        u, v = edges[i]
                        adjusted[u] ^= 1
                        adjusted[v] ^= 1
                odd = [c for c in components if sum(adjusted[v] for v in c) % 2]
                assert odd == [set(counts)] and len(set(counts.values())) == 1
                cells += 1
            if width < 3:
                assert max(map(len, components)) >= 9-width**2

    @lru_cache(None)
    def optimal(mask, answers, left):
        feasible = [(word, v) for word, v in planted if word & mask == answers]
        if not feasible:
            return 0
        best = max(Counter(v for _, v in feasible).values())
        if left:
            for i in range(len(edges)):
                bit = 1 << i
                if not mask & bit:
                    best = max(best, optimal(mask | bit, answers, left-1)
                               + optimal(mask | bit, answers | bit, left-1))
        return best

    optima = [Fraction(optimal(0, 0, s), len(planted)) for s in range(4)]
    for s in (0, 1, 2):
        assert optima[s] <= Fraction(s**3+1, 9-s**2)

    _, small = grid_states(2)
    conditional = {}
    list_events = 0
    for boards in product(small, repeat=4):
        initial = boards[0][0] & 1
        other = 1 + initial
        history = (initial, boards[other][0] & 3)
        for fresh in set(range(4)) - {0, other}:
            conditional.setdefault((history, fresh), Counter())[boards[fresh]] += 1
        covered = []
        for decoder in range(4):
            good = set()
            for j, (_, defect) in enumerate(boards):
                bit = (boards[j][0] >> decoder) & 1
                helper = (j + bit + 1) % 4
                guess = (decoder + (boards[helper][0] & 3)) % 4
                if guess == defect:
                    good.add(j)
            covered.append(good)
        for subset in range(1, 16):
            good = set().union(*(covered[i] for i in range(4) if subset & (1 << i)))
            repeated = sum(j in good and k in good for j, k in product(range(4), repeat=2))
            assert repeated == len(good)**2
            list_events += 1
    for counts in conditional.values():
        assert set(counts) == set(small) and len(set(counts.values())) == 1
    rows = 0
    for m in (5, 7):
        for incoming, kind in product(range(2), ("majority", "masked")):
            base = incoming*((1 << m)-2) if kind == "majority" else incoming << (m-1)
            assert color(base, m, kind) == color(base | 1, m, kind) == incoming
            for label in range(1 << m):
                assert dot(base | 1, label) == (dot(base, label) ^ (label & 1))
                rows += 1
    scales = []
    for m in (1025, 2049, 4097, 8193):
        M = L = 1 << (m//8)
        K, k = 1 << (m//32), 1 << (m//16)
        q, d = m**2, m**3
        s = K*(q+4)
        epsilon = Fraction(k*(s+1), M) + Fraction(s**3+1, L**2-s*s)
        assert 2*M*L*(L-1) < 1 << m and 2*s*s < L*L
        assert epsilon < Fraction(1, 8) and K*d < 2*k
        scales.append(m)
    return {"single_fault_grid_arrays": len(planted), "grid_posterior_cells": cells,
            "optimal_three_by_three_success": list(map(str, optima)),
            "fresh_board_conditionals": len(conditional), "two_challenge_lists": list_events,
            "grid_storage_leaf_checks": rows, "grid_integer_scales": scales}


def message_lengths():
    no_matrices = []
    positive_fixings = []
    for matrix in range(1 << 12):
        rows = [(matrix >> (3*tape)) & 7 for tape in range(4)]
        successful = [tape for tape, row in enumerate(rows) if row]
        if len(successful) <= 1:
            no_matrices.append(matrix)
        if len(successful) >= 3:
            marked = 0
            for tape in successful[:2]:
                first_passing_reply = rows[tape] & -rows[tape]
                marked |= first_passing_reply << (3*tape)
            positive_fixings.append(marked)
    for marked in positive_fixings:
        assert all(matrix & marked != marked for matrix in no_matrices)
    for r in range(12):
        tapes = 1 << r
        count = tapes//3 + 1
        assert 3*count > tapes and count <= (2*tapes+2)//3
    tails = 0
    for n in range(1, 97):
        threshold = (n+1)//2
        on_no = Fraction(sum(comb(n, j)*2**(n-j) for j in range(threshold, n+1)), 3**n)
        on_yes = Fraction(sum(comb(n, j)*2**j for j in range(threshold)), 3**n)
        assert max(on_no, on_yes) <= Fraction(17, 18)**n
        tails += 2
    clocks = 0
    for scale in (160, 192, 224, 256):
        m, h = (1 << scale)-1, scale-1
        p, q = m**3, m**2
        r = 7*h*h//8
        assert p*(1+q*((1 << r)//3+1)) < ((m+1)//2)**h
        for numerator in (1, 2):
            length = (4*numerator-1)*h*h//8
            T = 1 << ((8*numerator-1)*h*h//16)
            samples = 18*(6*(p+1)).bit_length()
            assert p*(1+(1 << length)*q*samples) <= T
            clocks += 1
    return {"tape_fixing_comparisons": len(no_matrices)*len(positive_fixings),
            "tape_thresholds": 12, "short_reply_tail_checks": tails,
            "message_length_clock_checks": clocks}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    data = {**response_matrices(), **legal_tables(), **tails_and_clocks(),
            **grid_check(), **message_lengths()}
    encoded = json.dumps(data, indent=2) + "\n"
    path = Path(__file__).with_name("public_response_checks.json")
    if args.verify:
        assert json.loads(encoded) == json.loads(path.read_text())
    else:
        path.write_text(encoded)
    print(encoded, end="")


if __name__ == "__main__":
    main()

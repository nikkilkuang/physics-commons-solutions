"""Offline algebra and small-instance checks for solution.md, using exact arithmetic where possible."""
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import xml.etree.ElementTree as ET
from math import comb, isqrt, lcm, prod

import mpmath as mp
import numpy as np
import sympy as sp
from sympy.combinatorics import Permutation
import effective_oracle
from verify_classical_queries import (
    check_all_gap_retained_state, check_classical_address_witnesses, check_coherent_sample_projection, check_coherent_sample_spans, check_fiber_ranks,
    check_honest_cut_projections, check_paired_column_queries, check_perfect_word_query_bound, check_query_memory_tradeoff, check_rejecting_supports, check_retained_quantum_memory, check_sampled_history, check_uniform_query_batch,
    check_word_fiber_interpolation,
)
from verify_complement import (check_biased_disjointness, check_complement_reductions,
                               check_disjoint_masks, check_hidden_tally_rows,
                               check_joint_degree_cutoff, check_local_row_marking,
                               check_local_row_rank, check_moment_radius,
                               check_reciprocal_residues, check_scaled_torus_rows)
from verify_cycle import (check_anchored_cycle_splice, check_cycle_congruences, check_cycle_density, check_cycle_edits, check_cycle_filters,
                          check_common_cycle_slice, check_common_partition_counts, check_common_partition_signs,
                          check_cycle_preparation, check_dihedral_slice, check_preparation_thresholds,
                          check_cycle_interpolation, check_cycle_moments, check_cycle_stabilizers,
                          check_erased_endpoints, check_exact_cycle_cover, check_symmetric_cycle_verifier)
from verify_gap import (check_anchored_restriction, check_coefficient_normalization, check_local_labels_and_deletion,
                        check_slice_density_and_threshold, check_stabilizer_gap, check_support_thinning,
                        check_uniform_coefficient_rows, check_word_history_matchings)
from verify_moments import (check_conditioned_edge_statistics, check_conditioned_relabelings, check_cycle_fingerprints, check_linear_cycle_statistics,
                            check_omitted_edges, check_positive_moment_test,
                            check_sign_value_fibers, check_signed_density_transport, check_visible_cycle_moments)
from verify_masked import check_common_lower_datum, check_shared_labels, check_universal_calibration
from verify_ordered import (check_four_scan_phases, check_four_scan_score, check_ordered_programs, check_order_sections,
                            check_phase_powering, check_word_frequency_suffix)
from verify_word import (check_accepting_sets, check_adaptive_counting, check_adaptive_rival_tallies, check_addressed_columns,
                         check_aligned_exchanges, check_auxiliary_graph_route, check_calibration_filters,
                         check_full_label_comparisons, check_layered_permutation_masks, check_rival_minimum_rows,
                         check_paired_witness_masks, check_table_mask_profiles, check_calibrated_table_decisions,
                         check_repeated_graph_masks, check_restored_signs, check_permutation_calibration,
                         check_selective_calibration, check_masked_endpoint_lists,
                         check_matrix_calibration, check_matrix_challenges,
                         check_block_argument, check_checkpoint_calibration, check_dual_profiles, check_dual_scores,
                         check_distinguished_word_point, check_factorization_route, check_composed_mask_scores,
                         check_checkpoint_phase, check_checkpoint_sections, check_checkpoint_seeds, check_fixed_rival_targets,
                         check_gip_summaries, check_mixed_tally_helpers, check_neutral_padding, check_nonzero_row_sketches,
                         check_group_corners, check_induced_checkpoints, check_local_checkpoint_lists, check_modular_histograms,
                         check_modular_lifting_limit, check_prefix_decoder, check_private_word_sections, check_row_bound,
                         check_row_orbits, check_row_slices, check_rw_witness, check_shared_moments,
                         check_simultaneous_modular_rows, check_single_prime_obstruction, check_single_run_certificates, check_singleton_levels,
                         check_position_coefficients, check_prime_witness_order, check_product_colors, check_product_projections,
                         check_subgroup_scores, check_tree_tallies,
                         check_two_party_word_scores)


def check_advice_residues():
    # Repeated entries are different advice words for the same oracle table.
    examples = [(0, [0]), (0, [1, 0, 0, 1]), (1, [3, 3, 3, 3]),
                (2, [0, 15, 6, 9, 0, 9, 6, 15]),
                (3, [0, 210, 105, 255, 1, 210, 128, 1])]
    for length, tables in examples:
        size = 1 << length
        addresses = list(product((0, 1), repeat=length))
        assert len(addresses) == size and (length or addresses == [()])
        distinct = set(tables)
        advice_width = (len(tables) - 1).bit_length()
        limit = 1 << (2 * advice_width + length + 3)
        modulus = next(p for p in sp.primerange(2, 2 * limit**2 + 1)
                       if len({table % p for table in distinct}) == len(distinct))
        for table in tables:
            count = 0
            for index, address in enumerate(addresses):
                bit_index = sum(bit << j for j, bit in enumerate(reversed(address)))
                weight = pow(2, bit_index, modulus)
                assert bit_index == index
                if (table >> bit_index) & 1:
                    count += sum(guess < weight
                                 for guess in range(1 << modulus.bit_length()))
            lo, hi = 0, size * (modulus - 1)
            while lo < hi:
                mid = (lo + hi) // 2
                if count > mid:
                    lo = mid + 1
                else:
                    hi = mid
            assert lo == count and lo % modulus == table % modulus
            recovered = next(v for v, other in enumerate(tables)
                             if other % modulus == lo % modulus)
            assert recovered == tables.index(table)
    for k in (8, 16, 32):
        u = k*k
        middle = comb(2*u, u)
        prime_count = int(sp.primepi(2*u))
        assert (1 << (2*u)) <= (2*u+1)*middle
        assert middle <= (2*u)**prime_count and prime_count > k
    print("Advice residues: prime selection, empty addresses, duplicate tables, weighted counts and recovery passed.")


def check_one_sided_tables():
    reverse_byte = tuple(int(format(digit, "08b")[::-1], 2) for digit in range(256))

    def word_accepts(digits):
        byte_count = 1 << (len(digits) - 1).bit_length()
        coded = bytes(reverse_byte[digit] for digit in digits).ljust(byte_count, b"\0")
        return effective_oracle.word_accepts(3 + byte_count.bit_length() - 1,
                                             int.from_bytes(coded, "big"))

    # The negative catalogue can have duplicates and omit arbitrary positive tables.
    described = [0, 128, 128, 64, 192, 255, 0, 64]
    listed = [value for value in described if not word_accepts(bytes([value]))]
    for value in range(256):
        positive = word_accepts(bytes([value]))
        if positive or value in listed:
            allowed = any(all(value % modulus != other % modulus for other in listed)
                          for modulus in range(2, 264))
            assert allowed == positive
    for bound in range(6):
        addresses = [format(i+1, "b")[1:] for i in range((1 << (bound+1))-1)]
        assert addresses[0] == "" and max(map(len, addresses)) == bound
        assert [2**len(y)-1+int(y or "0", 2) for y in addresses] == list(range(len(addresses)))

    # In each pair the integers have the same residue. If their word products
    # were equal in all three pairs, the two chosen transpositions would commute.
    for modulus in [*range(2, 401), 65536, 65537, 2**191 - 1, 2**192, 2**192 + 1]:
        width = ((modulus-1).bit_length() + 7) // 8
        zeros = bytes(width)
        first = bytes([reverse_byte[1]]).ljust(width, b"\0")
        second = bytes([reverse_byte[2]]).ljust(width, b"\0")
        first_residue = (int.from_bytes(zeros + first, "little") % modulus).to_bytes(width, "little")
        second_residue = (int.from_bytes(zeros + second, "little") % modulus).to_bytes(width, "little")
        comparisons = [(zeros + first, first_residue + zeros),
                       (zeros + second, second_residue + zeros),
                       (first_residue + second, second_residue + first)]
        nonidentity_multiple = None
        for left, right in comparisons:
            residue = int.from_bytes(left, "little") % modulus
            assert int.from_bytes(right, "little") % modulus == residue
            low_part = ((-256**width * residue) % modulus).to_bytes(width, "little")
            for block in (low_part + left, low_part + right):
                assert len(block) == 3*width and int.from_bytes(block, "little") % modulus == 0
                if not word_accepts(block):
                    nonidentity_multiple = block
        assert nonidentity_multiple is not None
        for residue in (0, modulus//2, modulus-1):
            low_block = residue.to_bytes(width, "little")
            left = bytes([1, 129]) + low_block + bytes(3*width) + bytes([243])
            right = bytes([1, 129]) + low_block + nonidentity_multiple + bytes([243])
            assert int.from_bytes(left, "little") % modulus == int.from_bytes(right, "little") % modulus
            assert left[:2] == right[:2] and left[-1:] == right[-1:]
            assert not (word_accepts(left) and word_accepts(right))
    # A local violation count can use arbitrary payload bits even with a fixed
    # nonidentity product. Here the two small constraint systems have opposite outcomes.
    for satisfiable in (True, False):
        found = False
        for a, b, c in product((0, 1), repeat=3):
            requirements = [a or b or c, not a, not b]
            if not satisfiable:
                requirements.append(not c)
            violation_count = sum(not satisfied for satisfied in requirements)
            word = bytes(reverse_byte[code] for code in [1, 128+a, 128+b, 128+c])
            assert not word_accepts(word)
            found |= violation_count == 0
        assert found == satisfiable
    print("One-sided tables: modulus exclusion, prefix indexing, full negative residue range and local payloads passed.")


def check_computable_oracle():
    def code(exponent, instructions):
        fields = [exponent-1] + [field for instruction in instructions for field in instruction]
        bits = "".join("0"*value+"1" for value in fields)
        return int("1"+bits, 2)-1

    halt = ((1, 0, 0, 0, 0),)
    reject = ((0, 0, 0, 0, 0),)
    for exponent in (1, 4):
        assert effective_oracle.decode_program(code(exponent, halt)) == (exponent, halt)
    assert effective_oracle.decode_program(0) == (1, ())
    lookup = lambda address: int(address in ("", "111", "101"))
    for register, decision in ((1, True), (2, False)):
        program = ((5, register, 2, 2, 1),) + halt + reject
        assert effective_oracle.majority_row(program, 3, 3, lookup) == decision
    query = ((6, 0, 4, 0, 0), (7, 4, 5, 0, 0), (5, 5, 4, 4, 3)) + halt + reject
    assert effective_oracle.run_program(query, 3, "", "", 5, lookup)
    assert not effective_oracle.run_program(query, 4, "", "", 5, lookup)
    stack = ((2, 3, 0, 0, 0), (4, 3, 0, 0, 0), (3, 3, 0, 0, 0),
             (4, 3, 0, 0, 0), (7, 3, 4, 0, 0), (5, 4, 7, 7, 6)) + halt + reject
    assert effective_oracle.run_program(stack, 3, "", "", 7, lookup)
    assert not effective_oracle.run_program(((8, 0, 0, 0, 0),), 3, "", "", 5, lookup)
    for a in range(256):
        expected = Permutation.unrank_lex(5, a) if a < 120 else Permutation(4)
        assert tuple(expected(i) for i in range(5)) == effective_oracle.BYTE_PERMUTATIONS[a]
        assert effective_oracle.word_accepts(3, a) == expected.is_Identity
        for b in (0, 1, 3, 17, 37, 69, 119, 255):
            second = Permutation.unrank_lex(5, b) if b < 120 else Permutation(4)
            assert effective_oracle.word_accepts(4, 256*a+b) == (expected*second).is_Identity
    first, second = (Permutation.unrank_lex(5, index) for index in (1, 2))
    undo = ((first*second)**-1).rank()
    assert effective_oracle.word_accepts(5, int.from_bytes(bytes([1, 2, undo, 0]), "big"))
    assert not effective_oracle.word_accepts(5, int.from_bytes(bytes([2, 1, undo, 0]), "big"))
    assert effective_oracle.first_failure(3, halt, 5, {}) == 1
    assert effective_oracle.first_failure(3, reject, 5, {}) == 0
    assert effective_oracle.committed_blocks(13, decode=lambda _: (1, halt)) == {3: 1, 11: 1}
    assert [effective_oracle.table_bit(format(i, "03b"), 1) for i in range(8)] == [0]*7+[1]
    assert not any(effective_oracle.oracle_bit(format(i, "03b")) for i in range(8))

    tried = []
    def sparse_failure(n, instructions, clock, blocks):
        tried.append((n, instructions == halt, tuple(sorted(blocks))))
        return 3 if n == 8 else None

    def decode(index):
        return (2, halt) if index == 0 else (1, reject)

    # The first clock is too long at lengths 3–5; missing a failure at 6
    # and 7 must not advance the candidate. Lengths 9–200 are frozen.
    assert effective_oracle.committed_blocks(202, decode, sparse_failure) == {8: 3}
    assert tried == [(6, True, ()), (7, True, ()), (8, True, ()),
                     (201, False, (8,)), (202, False, (8,))]
    print("Computable oracle normal form, byte products, lexicographic failures, stalls and frozen lengths checked.")


def check_computable_query_budgets():
    program = ((7, 0, 3, 0, 0), (7, 0, 4, 0, 0), (1, 0, 0, 0, 0))
    for cap in range(3):
        queries = []
        def lookup(address):
            queries.append(address)
            return 1
        assert effective_oracle.run_program(program, 1, "00", "00", 3, lookup, cap) == (cap == 2)
        assert queries == ["1"]*cap

    layout = effective_oracle.QueryBlock("10", 3, 2, 1)
    first_yes = None
    for encoded in range(64):
        bits = [int(bit) for bit in format(encoded, "06b")]
        observed = [layout.bit("10"+format(i, "02b")+str(j), encoded)
                    for i in range(3) for j in range(2)]
        assert observed == bits
        target = bool(sum(bits[j]*bits[2+j]*bits[4+j] for j in range(2)) % 2)
        assert layout.answer(encoded) == target
        if target and first_yes is None:
            first_yes = encoded
        assert layout.bit("10110", encoded) == 0 and layout.bit("11100", encoded) == 0
    assert first_yes == 0b010101
    assert all(layout.bit(format(i, "05b"), first_yes) ==
               layout.bit(format(i, "05b"), effective_oracle.LAST_COLUMN) for i in range(32))

    # These branches query a length-2 committed block before returning its bit.
    test_previous = ((7, 0, 3, 0, 0), (5, 3, 3, 3, 2),
                     (1, 0, 0, 0, 0), (0, 0, 0, 0, 0))
    earlier = effective_oracle.QueryBlock("", 2, 1, 1)
    assert effective_oracle.first_cap_failure(2, test_previous, 3, 1, layout, {}) == first_yes
    assert effective_oracle.first_cap_failure(2, test_previous, 3, 1, layout, {2: (earlier, 1)}) == 0

    for row in range(8):
        tag = "1010"+format(row, "03b")
        assert effective_oracle.cap_oracle_bit(tag+"1"*25) == 1
        assert effective_oracle.cap_oracle_bit(tag+"0"+"1"*24) == 0
    assert effective_oracle.cap_oracle_bit("1"*32) == 0
    for d in range(1, 6):
        last_length = 0
        for n in range(1, 10):
            rows = 2*(n+2)**d+2
            h = 3*rows+n
            length = d+n+2+(rows-1).bit_length()+h
            assert length > last_length and length-h >= (rows-1).bit_length()
            last_length = length
    print("Capped branch calls, complete toy GIP tables, protected lookups and the first actual separating block checked.")


def check_amplification():
    u, z = sp.symbols("u z")

    def g(x):
        return 3*x**2 - 2*x**3

    assert sp.expand(g(1-z) + g(z) - 1) == 0
    assert sp.expand(g(sp.Rational(1, 2)+u) - sp.Rational(1, 2)
                     - u*(sp.Rational(3, 2)-2*u**2)) == 0
    assert sp.expand(sp.diff(g(z), z) - 6*z*(1-z)) == 0
    assert sp.Rational(3, 2) - 2*sp.Rational(1, 4)**2 >= sp.Rational(5, 4)
    assert Fraction(5, 4)**4 > 2 and Fraction(3, 4)**3 < Fraction(1, 2)
    assert 3*3 + 2*7 == 23
    mp.mp.dps = 80
    for p, w in product(range(13), range(9)):
        x = mp.mpf('0.5')-mp.power(2, -p-3)
        for _ in range(4*(p+3) + 3*(w+3)):
            x = x*x*(3-2*x)
        assert (2**w)*x <= mp.mpf('0.125')
        R = 4*(p+3) + 3*(w+3)
        D = 2**w
        b = (R+1)*(2*w+6) + w+6
        assert (24*D*D)**R * (16*D) < 2**b
    print("Scalar amplifier identities, precision recurrence, and 117 endpoint checks passed.")


def check_transcripts():
    # The second query selects a different pair of input bits after the first reply.
    for bits in product(range(2), repeat=4):
        first = 2*sum(bits[:3])-3

        def second(positive):
            return 2*(bits[1]+bits[3] if positive else bits[0]+bits[2])-1

        expected = second(first > 0) > 0
        good = []
        for a, b in product(range(-3, 4), repeat=2):
            score = 1 - (first-a)**2 - (second(a > 0)-b)**2 if b > 0 else 0
            if score > 0:
                good.append((a, b))
        assert good == ([(first, second(first > 0))] if expected else [])
    challenge = sp.Symbol("r")
    assert sp.gcd(2*challenge-1, 2*challenge**2-1) == 1
    for prime in (3, 5, 7):
        for root, point in product(range(prime), repeat=2):
            counts = [0] * prime
            for a, b in product(range(prime), repeat=2):
                c = (root - 2*a - b) % prime
                counts[(a + b*point + c*point*point) % prime] += 1
            assert counts == [prime] * prime
    print("Adaptive signed-count transcripts checked on all 16 four-bit oracles.")


def check_parallel_transcripts():
    # Classical sign depends on the measured answer to a data-dependent second call.
    for bits in product(range(2), repeat=4):
        original = parallel = 0
        for r in range(2):
            addr = 2+bits[r]
            value = 1-2*bits[addr]
            original += value
            for a, b in product(range(2), repeat=2):
                # Both addresses are determined before either oracle answer.
                first, second = bits[r], bits[2+a]
                if (first, second) == (a, b):
                    parallel += 1-2*b
        assert original == parallel
        assert Fraction(parallel, 8) == Fraction(original, 2)/4
    print("Parallel transcript normalization checked on all 16 four-bit oracles.")


def check_query_polynomial():
    # Compare integer phase-kickback propagation with a full address/target circuit.
    walsh = np.array([[1-2*((i & j).bit_count() % 2) for j in range(8)]
                      for i in range(8)], dtype=np.int64)
    h_address = np.kron(walsh/np.sqrt(8), np.eye(2))
    minus = np.array([1, -1])/np.sqrt(2)
    initial = np.kron(np.ones(8)/np.sqrt(8), minus)
    values = []
    for table in range(256):
        signs = np.array([1-2*((table >> i) & 1) for i in range(8)])
        a = np.ones(8, dtype=np.int64)
        for _ in range(2):
            a = walsh @ (a*signs)
        numerator = int(a[0]**2)
        values.append(numerator)
        perm = np.array([i ^ ((table >> (i//2)) & 1) for i in range(16)])
        oracle = np.eye(16)[perm]
        state = h_address @ oracle @ h_address @ oracle @ initial
        assert np.isclose(state[:2] @ state[:2], numerator/8**3, rtol=0, atol=1e-14)
    coeffs = list(values)
    for i in range(8):
        for mask in range(256):
            if mask & (1 << i):
                coeffs[mask] -= coeffs[mask ^ (1 << i)]
    degree = max(mask.bit_count() for mask, c in enumerate(coeffs) if c)
    assert degree == 4
    for mask in range(256):
        assert sum(c for t, c in enumerate(coeffs) if t & mask == t) == values[mask]
    print(f"Two-query XOR circuit checked on 256 tables. Multilinear degree {degree}.")


def schedule(depth, a, b):
    if not depth:
        return [(a, b)]
    c = depth+1
    prefix = schedule(depth-1, a, c)
    return prefix + schedule(depth-1, c, b) + prefix[::-1]


def indexed(depth, index):
    a, b = 0, 1
    while depth:
        c = depth+1
        digit, index = divmod(index, 3**(depth-1))
        if digit == 1:
            a = c
        else:
            b = c
        depth -= 1
    return a, b


def check_checkpointing():
    for depth in range(7):
        ops = schedule(depth, 0, 1)
        assert len(ops) == 3**depth <= 2**(2*depth+1)-1
        assert ops == [indexed(depth, t) for t in range(len(ops))]
    count = 0
    for transition in product(range(4), repeat=4):
        for depth in range(4):
            ops = schedule(depth, 0, 1)
            for a, b in product(range(4), repeat=2):
                regs = [a, b] + [0]*depth
                for left, right in ops:
                    regs[right] ^= transition[regs[left]]
                current = a
                for _ in range(2**depth):
                    current = transition[current]
                assert regs == [a, b ^ current] + [0]*depth
                count += 1
    print(f"Ternary indexing and {count} exact checkpoint simulations passed.")


def check_history():
    rng = np.random.default_rng(5557)
    for D, dim in product((2, 4, 8, 16), (2, 4)):
        ident = np.eye(dim)
        H = np.zeros((D*dim, D*dim))
        W = ident
        frames = [W]
        for j in range(1, D):
            U = ident[rng.permutation(dim)]
            left = slice((j-1)*dim, j*dim)
            right = slice(j*dim, (j+1)*dim)
            H[left, left] += ident/2
            H[right, right] += ident/2
            H[right, left] -= U/2
            H[left, right] -= U.T/2
            W = U @ W
            frames.append(W)
        z = ident[:, 0]
        H[:dim, :dim] += ident - np.outer(z, z)
        final = W @ z
        v = np.concatenate([frame @ z for frame in frames])/np.sqrt(D)
        for no in (False, True):
            H2 = H.copy()
            H2[-dim:, -dim:] += np.outer(final, final) if no else ident-np.outer(final, final)
            least = np.linalg.eigvalsh(H2/(2*D))[0]
            if no:
                assert least >= 1/(4*D**3) - 1e-12
            else:
                assert abs(least) < 1e-12
                assert np.linalg.norm(H2 @ v) < 1e-12
    print("Direct history Hamiltonian diagonalization passed on 16 endpoint cases.")


def check_cylinders(k, m):
    assignments = list(product(range(1 << m), repeat=k))
    masks = []
    for i in range(k):
        groups = {}
        for pos, rows in enumerate(assignments):
            view = rows[:i] + rows[i+1:]
            groups[view] = groups.get(view, 0) | (1 << pos)
        values = [0]
        for group in groups.values():
            values += [mask | group for mask in values]
        masks.append(values)
    ones = 0
    for pos, rows in enumerate(assignments):
        common = (1 << m)-1
        for row in rows:
            common &= row
        ones |= (common.bit_count() % 2) << pos
    power = 2**(k-1)
    count = len(assignments)
    max_diff = 0
    for cylinders in product(*masks):
        C = (1 << count)-1
        for cylinder in cylinders:
            C &= cylinder
        diff = abs(C.bit_count()-2*(C & ones).bit_count())
        max_diff = max(diff, max_diff)
    assert Fraction(max_diff, count)**power <= Fraction(power-1, power)**m
    return prod(map(len, masks))


def check_box_identity():
    total = 0
    for k, m in ((2, 2), (2, 3), (3, 1)):
        total += check_cylinders(k, m)
    for k, m in ((2, 3), (3, 2), (4, 1)):
        success = cases = 0
        for prefix in product(range(1 << m), repeat=2*(k-1)):
            coefficient = (1 << m)-1
            for i in range(0, len(prefix), 2):
                coefficient &= prefix[i] ^ prefix[i+1]
            inner_sum = 0
            for last in range(1 << m):
                sign = 1
                for pattern in product(range(2), repeat=k-1):
                    shared = last
                    for i, choice in enumerate(pattern):
                        shared &= prefix[2*i+choice]
                    sign *= (-1)**shared.bit_count()
                inner_sum += sign
            assert inner_sum == ((1 << m) if coefficient == 0 else 0)
            success += coefficient == 0
            cases += 1
        power = 2**(k-1)
        assert Fraction(success, cases) == Fraction(power-1, power)**m
    n, k = sp.symbols('n k', integer=True, positive=True)
    assert sp.simplify(2**(3*k+n)/4**(k-1) - 2**(n+k+2)) == 0
    print(f"Discrepancy checked on {total} cylinder tuples; box identity and exponent verified.")


def check_shared_oracle_addresses():
    addresses = set()
    for exponent, n in product(range(1, 5), range(1, 7)):
        rows = 2*(n+2)**exponent + 2
        width = (rows-1).bit_length()
        height = 3*rows + n
        for row, column in product((0, rows-1), (0, 1, 1 << (height-1), (1 << height)-1)):
            prefix = "1"*exponent + "0" + "1"*n + "0"
            address = prefix + format(row, f"0{width}b") + format(column, f"0{height}b")
            d_field, n_field, indices = address.split("0", maxsplit=2)
            parsed_rows = 2*(len(n_field)+2)**len(d_field) + 2
            parsed_width = (parsed_rows-1).bit_length()
            assert len(indices[parsed_width:]) == 3*parsed_rows + len(n_field)
            decoded = (len(d_field), len(n_field), int(indices[:parsed_width], 2),
                       int(indices[parsed_width:], 2))
            assert decoded == (exponent, n, row, column) and len(address) > n
            assert address not in addresses
            addresses.add(address)
    print(f"Joint query-cap construction: {len(addresses)} sampled addresses decoded uniquely across all tested tags.")


def check_leaf_word():
    identity = tuple(range(5))

    def cycles(*parts):
        images = list(identity)
        for part in parts:
            for start, end in zip(part, part[1:] + part[:1]):
                images[start-1] = end-1
        return tuple(images)

    a = cycles((1, 2, 3, 4, 5))
    pattern = (identity, cycles((2, 3), (4, 5)), *('x',)*4,
               cycles((1, 2, 4, 3, 5)), *('y',)*4, cycles((2, 4, 3)),
               'x', cycles((3, 4, 5)), 'y', cycles((1, 5, 2)))
    assert len(pattern) == 16

    def ordered_product(word):
        images = identity
        for factor in word:
            images = tuple(factor[i] for i in images)
        return images

    for x, y in product((identity, a), repeat=2):
        word = [x if p == 'x' else y if p == 'y' else p for p in pattern]
        expected = a if x == identity and y == identity else identity
        assert ordered_product(word) == expected
        symbolic = prod((Permutation(list(p)) for p in word), start=Permutation(4))
        assert tuple(symbolic.array_form) == expected

    def factor_at(leaves, height, address):
        position = 0
        for level in reversed(range(height)):
            slot, address = divmod(address, 16**level)
            entry = pattern[slot]
            if entry == 'x':
                position *= 2
            elif entry == 'y':
                position = 2*position+1
            else:
                return identity if address else entry
        return a if leaves[position] else identity

    cases = 0
    inverse = cycles((5, 4, 3, 2, 1))
    for height in range(4):
        for leaves in product((False, True), repeat=2**height):
            layer = leaves
            while len(layer) > 1:
                layer = [not (x or y) for x, y in zip(layer[::2], layer[1::2])]
            word = (factor_at(leaves, height, i) for i in range(16**height))
            assert (ordered_product([ordered_product(word), inverse]) == identity) == layer[0]
            cases += 1
    def nor(s, t):
        return not (s or t)

    for x, y in product((False, True), repeat=2):
        assert nor(nor(x, y), nor(x, y)) == (x or y)
        assert nor(nor(x, x), nor(y, y)) == (x and y)
    print(f"S5 products checked by two implementations; indexed NOR word checked on {cases} trees.")

    swap = cycles((4, 5))
    flip = cycles((1, 3), (2, 5))
    assert ordered_product((a, swap, a, swap)) == flip
    assert ordered_product((flip, flip)) == identity
    column_words = {}
    for x, y in product((False, True), repeat=2):
        single = [factor_at((x, x, y, y), 2, j) for j in range(256)]
        extended = single + [ordered_product((swap, letter, swap)) for letter in single]
        assert ordered_product(extended) == (flip if x and y else identity)
        column_words[x, y] = extended
    for left, right in product(column_words, repeat=2):
        encoded = column_words[left] + column_words[right] + [flip]
        assert (ordered_product(encoded) == identity) == (all(left) ^ all(right))
    print("GIP transfer to the identity fiber checked on explicit noncommuting column words.")


def check_uniform_circuit_simulation():
    t = sp.symbols('t')

    def amplify(x, k):
        return sum(comb(2*k-1, h)*x**h*(1-x)**(2*k-1-h) for h in range(k, 2*k))

    def mod_gate(tally, prime, exponent, k):
        residue = prod(1-comb(tally, prime**j)**(prime-1) for j in range(exponent))
        return amplify(residue, k)

    for k in range(1, 7):
        assert sp.expand(amplify(t, k) + amplify(1-t, k)) == 1
        for p, e, tally in product((2, 3, 5), range(1, 4), range(61)):
            value = mod_gate(tally, p, e, k)
            assert value % p**k == int(tally % p**e == 0)

    # Enumerate all affine maps from two to three bits. Select the prefix length
    # according to the support size, independently of the sampled map.
    for support in range(1, 16):
        indices = [i for i in range(4) if support >> i & 1]
        j = (len(indices)-1).bit_length()+1
        counts = [0]*5
        for rows in product(range(8), repeat=3):
            selected = sum(all(((u & (x | 4)).bit_count() % 2) == 0
                               for u in rows[:j]) for x in indices)
            counts[selected] += 1
        lam = Fraction(len(indices), 2**j)
        assert Fraction(counts[1], 512) >= lam-lam*lam >= Fraction(1, 8)
    assert 2*Fraction(7, 8)**32 < Fraction(1, 4)

    # A signed polynomial above two layers with different primes.
    # Recover each intermediate value using the appropriate centered residue.
    def centered(x, modulus):
        return (x+modulus//2) % modulus - modulus//2

    for values in product(range(4), repeat=3):
        low = [int(v % 3 == 0) for v in values]
        high = [int(sum(low[:2]) % 2 == 0), int(sum(low[1:]) % 2 == 0)]
        expected = 3*high[0] - 2*high[1] - 1
        k_top = 4
        # Lift a mod-2 test on a tally using e=1, for which U(T)=1-T.
        def high_polynomial(bits):
            return 3*amplify(1-sum(bits[:2]), k_top) - 2*amplify(1-sum(bits[1:]), k_top) - 1

        boundary = high_polynomial(low)
        k_low = 12
        assert 2*abs(boundary) < 3**k_low
        lifted = [mod_gate(v, 3, 1, k_low) for v in values]
        recovered = centered(high_polynomial(lifted), 3**k_low)
        assert recovered == boundary
        assert centered(recovered, 2**k_top) == expected
    print("Modulus amplification, affine isolation on 15 supports and 64 mixed-prime decodings passed.")


def check_long_sum_protocol():
    def lift(value, exponent):
        modulus = 1 << exponent
        return sum(comb(2*exponent-1, i) * pow(value, i, modulus)
                   * pow(1-value, 2*exponent-1-i, modulus)
                   for i in range(exponent, 2*exponent)) % modulus

    def divides_power_of_two(value, bits, exponent):
        selector = prod(1-comb(value, 1 << i) for i in range(bits))
        return lift(selector, exponent)

    for bits, exponent, value in product(range(1, 5), (2, 5, 11), range(100)):
        assert divides_power_of_two(value, bits, exponent) == (value % (1 << bits) == 0)

    # Direct binomial evaluation versus the row-local coefficient expansion.
    for digits in product(range(4), repeat=3):
        for constant, order in product(range(3), range(5)):
            expanded = 0
            for chosen in product(range(order+1), repeat=3):
                remaining = order-sum(chosen)
                if 0 <= remaining <= constant:
                    expanded += comb(constant, remaining)*prod(
                        comb(d, i) for d, i in zip(digits, chosen))
            assert expanded == comb(sum(digits)+constant, order)

    # Exhaust the transformed numbers, including nonzero totals modulo the radix power.
    # Test a full carry interval and a short one that excludes realizable carries.
    base, places, players = 4, 2, 3
    modulus = base**places
    exponent = (places*(players*base)**2).bit_length()
    for allowed in ((0, 1, 2), (1, 2)):
        residues = {s: sum(c*divides_power_of_two(s+c, 2, exponent) for c in allowed)
                    for s in range(players*(base-1)+1)}
        for numbers in product(range(modulus), repeat=players):
            columns = [sum((x//base**j) % base for x in numbers) for j in range(places)]
            middle = residues[columns[1]]
            accepted = any((columns[0]-base*middle)**2
                           + (columns[1]+middle-base*v)**2 == 0 for v in range(players+1))
            if accepted:
                assert sum(numbers) % modulus == 0
            if sum(numbers) % modulus == 0 and columns[0]//base in allowed:
                assert accepted
            for v in range(players+1):
                energy = (columns[0]-base*middle)**2 + (columns[1]+middle-base*v)**2
                assert energy < 2**exponent and (energy % 2**exponent == 0) == (energy == 0)

    # Count exact carry tails by convolution on one digit, separately from the bound.
    for radix, count in ((8, 7), (16, 11), (32, 15)):
        histogram = [1]
        for _ in range(count-1):
            nxt = [0]*(len(histogram)+radix-1)
            for total, ways in enumerate(histogram):
                for digit in range(radix):
                    nxt[total+digit] += ways
            histogram = nxt
        for gap in (2, 3):
            tails = sum(ways for s, ways in enumerate(histogram)
                        if abs(Fraction((s+radix-1)//radix)-Fraction(count, 2)) > gap)
            assert mp.mpf(tails)/radix**(count-1) <= 2*mp.exp(-2*mp.mpf(gap-1)**2/(count-1))

    for n in (4096, 16384, 65536):
        groups = (n+2)**4
        square = 9*groups*(n+2)
        width = isqrt(square) + int(isqrt(square)**2 < square) + 2
        q = 1 << (2*width+1).bit_length()
        base = 1 << (max(q, groups+1)-1).bit_length()
        places = (1 << n)+n+2
        exponent = (places*(groups*base)**2).bit_length()
        assert base % q == 0 and 2*(2*exponent-1)*(q-1) < groups

    for maximum in range(2, 75):
        multiple = lcm(*range(1, maximum+1))
        assert all(multiple % comb(maximum, j) == 0 for j in range(maximum+1))
        assert multiple*(maximum+1) >= 2**maximum
    for rows in product(range(8), repeat=3):
        difference = sum(rows)-4
        for divisor in range(2, 15):
            weighted = sum(pow(2, j, divisor) for x in rows for j in range(3) if x >> j & 1)
            assert (weighted-(4 % divisor)) % divisor == difference % divisor
        assert (difference != 0) == any(difference % u != 0 for u in range(2, 15))
    print("Long-sum carries, modular selectors, exact carry tails, party-degree and fingerprint bounds passed.")


def check_coded_gip_route():
    for k, q, width in product(range(2, 10), (2, 4, 16, 64), (1, 3, 9)):
        base = 1-(1-Fraction(1, q))**(k-1)
        assert base**width >= Fraction(1, q**width)

    # Integer tallies and polynomial lifting versus direct arithmetic in F_4.
    def multiply(x, y):
        constant = ((x & 1)*(y & 1)) ^ ((x >> 1)*(y >> 1))
        linear = ((x & 1)*(y >> 1)) ^ ((x >> 1)*(y & 1)) ^ ((x >> 1)*(y >> 1))
        return constant + 2*linear

    for left in product(range(4), repeat=4):
        terms = [multiply(left[0], left[1]), multiply(left[2], left[3])]
        for right in range(4):
            bad_bits = (terms[0] ^ terms[1] ^ right).bit_count()
            ordinary = [sum((v >> bit) & 1 for v in terms+[right]) for bit in range(2)]
            representative = sum(3*v*v-2*v**3 for v in ordinary)
            assert representative % 4 == bad_bits
    print("Coded-GIP cylinder exponent and lifted integer tallies of characteristic-two equations passed.")


def check_composed_gip():
    def gate(a, b, c, d):
        return (a & b) ^ (c & d)

    for x, y in product(range(2), repeat=2):
        assert gate(gate(1, x, 1, 1), gate(1, y, 1, 1), 0, 0) == int(not (x or y))

    # Two layers, binary rows and columns. Player = first and second row indices.
    def bit(table, player, column):
        return (table >> (4*player+column)) & 1

    def child(table, row, column):
        return gate(*(bit(table, 2*row+i, 2*column+j) for j in range(2) for i in range(2)))

    def evaluate(table):
        return gate(*(child(table, i, j) for j in range(2) for i in range(2)))

    probability = Fraction(1, 2)
    survival = Fraction(1)
    for _ in range(2):
        survival = 1-(1-probability*survival)**2
        probability = (1-(1-2*probability**2)**2)/2
    truth = [evaluate(table) for table in range(1 << 16)]
    assert Fraction(sum(truth), len(truth)) == probability
    nonzero = sum(any(truth[other*16+(1 << j)] for j in range(4)) for other in range(1 << 12))
    assert Fraction(nonzero, 1 << 12) == survival
    for table, value in enumerate(truth):
        sent = (child(table, 0, 0), child(table, 0, 1))
        assert value == gate(sent[0], child(table, 1, 0), sent[1], child(table, 1, 1))

    # The Mobius transform recovers the actual monomial supports from the evaluations.
    coeffs = truth.copy()
    for j in range(16):
        for mask in range(1 << 16):
            if mask & (1 << j):
                coeffs[mask] ^= coeffs[mask ^ (1 << j)]
    supports = [mask for mask, coefficient in enumerate(coeffs) if coefficient]
    assert len(supports) == 2**3 and all(mask.bit_count() == 4 for mask in supports)
    flattening = [[0]*16 for _ in range(16)]
    for mask in supports:
        indices = []
        for player in range(4):
            column_mask = (mask >> (4*player)) & 15
            assert column_mask.bit_count() == 1
            indices.append(column_mask.bit_length()-1)
        flattening[4*indices[0]+indices[1]][4*indices[2]+indices[3]] = 1
    rows = {tuple(row) for row in flattening}
    rows.discard((0,)*16)
    assert len(rows) == 2  # Distinct nonzero rows are independent over F_2.

    def incompatible(first, second):
        row_a, col_a = divmod(first, 4)
        row_b, col_b = divmod(second, 4)
        return col_a//2 != col_b//2 or (row_a//2 == row_b//2 and col_a % 2 != col_b % 2)

    compatible_tables = []
    for table in range(1 << 16):
        if table.bit_count() == 4:
            ones = [i for i in range(16) if table >> i & 1]
            no_conflict = all(not incompatible(first, second)
                              for j, first in enumerate(ones) for second in ones[j+1:])
            assert no_conflict == bool(truth[table])
            if no_conflict:
                compatible_tables.append(table)
    assert compatible_tables == supports

    # Ordinary matrix multiplication over the nonnegative integers implements the
    # midpoint formula. Check every binary partial sum and every deterministic map.
    def binary_sum(values):
        while len(values) > 1:
            values = [values[i]+values[i+1] for i in range(0, len(values), 2)]
            assert max(values) <= 1
        return values[0]

    for successor in product(range(4), repeat=4):
        paths = [[int(successor[i] == j) for j in range(4)] for i in range(4)]
        for _ in range(2):
            paths = [[binary_sum([paths[i][z]*paths[z][j] for z in range(4)])
                      for j in range(4)] for i in range(4)]
        for start in range(4):
            actual = start
            for _ in range(4):
                actual = successor[actual]
            assert paths[start] == [int(actual == j) for j in range(4)]
            for accepting in range(16):
                result = binary_sum([paths[start][j]*((accepting >> j) & 1) for j in range(4)])
                assert result == (accepting >> actual) & 1
    print("Composed GIP truth, coefficient survival, rank, sparse supports and unambiguous midpoint encoding passed.")


def check_source_snapshots():
    sources = Path(__file__).resolve().parent.parent / 'sources'
    ns = {'a': 'http://www.w3.org/2005/Atom',
          's': 'http://a9.com/-/spec/opensearch/1.1/'}
    counts = {}
    for name in ('novelty-atom', 'precise-all', 'classical-dec', 'dec-precise'):
        root = ET.parse(sources / (name+'.xml'))
        entries = root.findall('a:entry', ns)
        counts[name] = int(root.findtext('s:totalResults', namespaces=ns))
        assert len(entries) == counts[name]
        if name == 'precise-all':
            assert entries[0].findtext('a:id', namespaces=ns).split('/')[-1].startswith('2411.03096')
    assert list(counts.values()) == [0, 4, 2, 2]
    january = ET.parse(sources / 'post-midnight-arxiv.xml')
    assert int(january.findtext('s:totalResults', namespaces=ns)) == 0
    assert not january.findall('a:entry', ns)
    revisions = ET.parse(sources / 'final-revisions.html')
    dates = [e.findtext('a:updated', namespaces=ns) for e in revisions.findall('a:entry', ns)]
    assert int(revisions.findtext('s:totalResults', namespaces=ns)) == 81
    assert len(dates) == 32 and dates == sorted(dates, reverse=True)
    assert dates[0] == '2026-11-30T22:11:50Z'
    coding = ET.parse(sources / 'coding-lemma-search.html')
    assert int(coding.findtext('s:totalResults', namespaces=ns)) == 1
    assert '2203.01082' in coding.findtext('a:entry/a:id', namespaces=ns)
    broad = ET.parse(sources / 'cscc-dec-all.xml')
    records = broad.findall('a:entry', ns)
    assert len(records) == int(broad.findtext('s:totalResults', namespaces=ns)) == 340
    assert len({e.findtext('a:id', namespaces=ns) for e in records}) == len(records)
    assert all('2026-12-05' <= e.findtext('a:published', namespaces=ns)[:10] <= '2026-12-31'
               for e in records)
    citations = json.loads((sources/'posing-citers.json').read_text())
    ids = {item['citingPaper']['externalIds']['ArXiv'] for item in citations['data']}
    assert ids == {'2611.08180', '2609.13032', '2609.03628'}
    issues = json.loads((sources/'commons-search.json').read_text())
    assert issues['total_count'] == 0
    # Rearrange the two guesser bounds on base-two logarithms before weakening the bound.
    good_log, bits, copies, query_log, inverse_gap, width = sp.symbols('a t ell q g n', real=True)
    lower_log = good_log - bits + copies*(-2*inverse_gap-4-2*query_log)
    upper_log = -width**2*copies/32
    crossover, = sp.solve(lower_log-upper_log, inverse_gap)
    assert sp.simplify(crossover-(width**2/64-2-query_log+(good_log-bits)/(2*copies))) == 0
    for n in range(1, 12):
        for t in (0, 1, 2, 13, 94):
            ell = max(1, t)
            assert Fraction(2**n-1, 2**n) * 2**(2*ell) >= 2**t
    print("Saved arXiv searches (340 December cs.CC records and 32 latest revisions), three indexed citers and Commons search verified.")


def check_spectral_traces():
    from itertools import combinations_with_replacement

    # Evaluate the quadratic trace in coefficients and in eigenvalues.
    threshold = sp.Rational(3, 4)
    grid = tuple(map(sp.Rational, (0, 1))) + (sp.Rational(1, 4), sp.Rational(1, 2))
    poly_var = sp.Symbol("x")
    for spectrum in combinations_with_replacement(grid, 4):
        low = {u for u in spectrum if u < threshold}
        degree = len(low)
        moments = [sum(u**j for u in spectrum)/4 for j in range(2*degree+2)]
        matrix = sp.Matrix(degree+1, degree+1,
                           lambda i, j: moments[i+j+1]-threshold*moments[i+j])
        filt = sp.Poly(sp.prod(poly_var-u for u in low), poly_var)
        vec = sp.Matrix([filt.nth(i) for i in range(degree+1)])
        weighted = sum((u-threshold)*filt.eval(u)**2 for u in spectrum)/4
        assert (vec.T*matrix*vec)[0] == weighted
        assert (weighted > 0) == (max(spectrum) > threshold)
        assert any(c < 0 for c in matrix.charpoly().all_coeffs()) == (max(spectrum) > threshold)

    for g, p, r, w in product(range(1, 6), range(1, 4), range(3), range(1, 5)):
        length = g*(w+(2*r+1)*(p+2)+2)
        ratio_bound = Fraction(2*g-1, 2*g)**(2*length)
        assert 2**w*ratio_bound <= Fraction(1, 2**(1+(2*r+1)*(p+2)))

    def doubled_energy(sites, swaps):
        # Unconjugated history matrices; add an outer product for every
        # legal basis edge and the physical endpoint penalties.
        mat = sp.zeros(2*sites)
        for site in range(sites-1):
            for work in range(2):
                u, v = 2*site+work, 2*(site+1)+(work ^ int(site in swaps))
                mat[u, u] += 1
                mat[v, v] += 1
                mat[u, v] -= 1
                mat[v, u] -= 1
        mat[1, 1] += 2
        mat[-1, -1] += 2
        return mat

    for sites in range(2, 10):
        dim = 2*sites
        eye = sp.eye(dim)
        even_swaps = {0, sites-2} if sites > 2 else set()
        hyv = doubled_energy(sites, even_swaps)
        hno = doubled_energy(sites, {sites//2-1})
        for yes, no in [(hyv, hno), (4*sites*eye-hyv, 4*sites*eye-hno)]:
            left, right = eye, eye
            for j in range(2*sites+1):
                assert left.trace()-right.trace() == (8*sites if j == 2*sites else 0)
                left, right = left*yes, right*no
        if sites <= 6:
            delta = sp.Rational(1, 4*sites**3)
            for tau in (delta/(4*dim), sp.Rational(1, 3), sp.Rational(1)):
                values = [(tau*eye+h/(4*sites)).inv().trace()*tau/dim for h in (hyv, hno)]
                assert abs(values[0]-values[1]) <= (1+tau)**(-2*sites)
                if tau == delta/(4*dim):
                    assert values[0] >= sp.Rational(1, dim)
                    assert values[1] <= sp.Rational(1, 4*dim)
    for sites in range(4, 10):
        energy = doubled_energy(sites, set())
        acceptance = sp.eye(2*sites)-energy/(4*sites)
        gap = sp.Rational(1, 4*sites**3)
        for width in range(1, min(4, sites)+1):
            groups = [range(j, min(j+width, sites)) for j in range(0, sites, width)]
            vectors = sp.zeros(2*sites, len(groups))
            for i, members in enumerate(groups):
                for j in members:
                    vectors[2*j, i] = 1
                    # Tilt one group's work direction by a small rational
                    # amount, so the exact history need not lie in range.
                    vectors[2*j+1, i] = sp.Rational(int(i == 0), 16*sites**2)
            gram = vectors.T*vectors
            compressed = gram.inv()*vectors.T*acceptance*vectors
            # This matrix is similar to the orthonormal compression.
            c = compressed.charpoly(poly_var).as_poly()
            shifted = c.shift(1-gap/4)
            assert any(b < 0 for b in shifted.all_coeffs())
            assert any(b < 0 for b in c.shift(1-gap/2).all_coeffs())
            distinct = c.sqf_part().degree()
            assert distinct*(2*(width-1)+1) >= sp.Rational(3*sites, 4)-1

    # Compute sparse columns before restricting them by the two isometries.
    # Clock-diagonal coefficients never survive the slot-copy projection.
    for values in [(byte,) for byte in range(256)] + [(235, 17), (0, 255)]:
        for i, slot, target in product(range(len(values)), range(8), range(2)):
            time = 32*i+slot
            bit = (values[i] >> (7-slot)) & 1
            source_buf = target << slot
            diagonal = 128*len(values)-(1 if time == 0 else 2)-2*int(time == 0 and target == 1)
            col = {(slot, time, source_buf): diagonal,
                   (slot, time+1, source_buf ^ (bit << slot)): 1}
            if time:
                prev = (values[i] >> (8-slot)) & 1 if slot else 0
                col[(slot, time-1, source_buf ^ (prev << max(0, slot-1)))] = 1
            outputs = {(j, s, t): col.get((s, 32*j+s+1, t << s), 0)
                       for j, s, t in product(range(len(values)), range(8), range(2))}
            assert {k: v for k, v in outputs.items() if v} == {(i, slot, target ^ bit): 1}
    print("Spectral simulation: signed moments, filtering margin, first distinguishing history trace, shifted inverse, clock compression and XOR recovery passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so all checks are active.")
    check_amplification()
    check_transcripts()
    check_parallel_transcripts()
    check_query_polynomial()
    check_checkpointing()
    check_history()
    check_sampled_history()
    check_classical_address_witnesses()
    check_retained_quantum_memory()
    check_all_gap_retained_state()
    check_query_memory_tradeoff()
    check_perfect_word_query_bound()
    check_paired_column_queries()
    check_honest_cut_projections()
    check_uniform_query_batch()
    check_coherent_sample_projection()
    check_rejecting_supports()
    check_coherent_sample_spans()
    check_word_fiber_interpolation()
    check_fiber_ranks()
    check_spectral_traces()
    check_box_identity()
    check_shared_oracle_addresses()
    check_leaf_word()
    check_computable_oracle()
    check_advice_residues()
    check_one_sided_tables()
    check_computable_query_budgets()
    check_uniform_circuit_simulation()
    check_accepting_sets()
    check_block_argument()
    check_row_orbits()
    check_row_slices()
    check_modular_histograms()
    check_modular_lifting_limit()
    check_simultaneous_modular_rows()
    check_nonzero_row_sketches()
    check_mixed_tally_helpers()
    check_complement_reductions()
    check_biased_disjointness()
    check_disjoint_masks()
    check_local_row_rank()
    check_local_row_marking()
    check_hidden_tally_rows()
    check_joint_degree_cutoff()
    check_moment_radius()
    check_two_party_word_scores()
    check_prime_witness_order()
    check_scaled_torus_rows()
    check_reciprocal_residues()
    check_rw_witness()
    check_long_sum_protocol()
    check_coded_gip_route()
    check_composed_gip()
    check_group_corners()
    check_single_prime_obstruction()
    check_gip_summaries()
    check_addressed_columns()
    check_support_thinning()
    check_coefficient_normalization()
    check_uniform_coefficient_rows()
    check_position_coefficients()
    check_anchored_restriction()
    check_slice_density_and_threshold()
    check_stabilizer_gap()
    check_word_history_matchings()
    check_checkpoint_sections()
    check_private_word_sections()
    check_local_checkpoint_lists()
    check_checkpoint_phase()
    check_shared_moments()
    check_distinguished_word_point()
    check_neutral_padding()
    check_checkpoint_seeds()
    check_single_run_certificates()
    check_checkpoint_calibration()
    check_induced_checkpoints()
    check_singleton_levels()
    check_adaptive_rival_tallies()
    check_fixed_rival_targets()
    check_dual_scores()
    check_dual_profiles()
    check_cycle_moments()
    check_cycle_filters()
    check_cycle_stabilizers()
    check_anchored_cycle_splice()
    check_symmetric_cycle_verifier()
    check_exact_cycle_cover()
    check_cycle_edits()
    check_cycle_interpolation()
    check_cycle_preparation()
    check_common_partition_counts()
    check_common_partition_signs()
    check_erased_endpoints()
    check_preparation_thresholds()
    check_cycle_congruences()
    check_cycle_density()
    check_common_cycle_slice()
    check_dihedral_slice()
    check_positive_moment_test()
    check_cycle_fingerprints()
    check_omitted_edges()
    check_visible_cycle_moments()
    check_sign_value_fibers()
    check_linear_cycle_statistics()
    check_conditioned_edge_statistics()
    check_signed_density_transport()
    check_conditioned_relabelings()
    check_local_labels_and_deletion()
    check_subgroup_scores()
    check_ordered_programs()
    check_order_sections()
    check_four_scan_score()
    check_four_scan_phases()
    check_word_frequency_suffix()
    check_phase_powering()
    check_product_projections()
    check_product_colors()
    check_factorization_route()
    check_composed_mask_scores()
    check_adaptive_counting()
    check_auxiliary_graph_route()
    check_matrix_challenges()
    check_matrix_calibration()
    check_full_label_comparisons()
    check_aligned_exchanges()
    check_calibration_filters()
    check_layered_permutation_masks()
    check_rival_minimum_rows()
    check_paired_witness_masks()
    check_table_mask_profiles()
    check_calibrated_table_decisions()
    check_repeated_graph_masks()
    check_restored_signs()
    check_permutation_calibration()
    check_selective_calibration()
    check_masked_endpoint_lists()
    check_shared_labels()
    check_universal_calibration()
    check_common_lower_datum()
    check_tree_tallies()
    check_prefix_decoder()
    check_row_bound()
    check_source_snapshots()

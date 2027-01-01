"""Checks for the history verifier with a measured oracle address."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import prod
from random import Random

import numpy as np
import sympy as sp


def check_all_gap_retained_state():
    from verify_word import IDENTITY, compose, inverse

    def cycle(i, j, k):
        v = list(IDENTITY)
        v[i], v[j], v[k] = j, k, i
        return tuple(v)

    def commutator(u, v):
        return compose(compose(u, v), compose(inverse(u), inverse(v)))

    g, h, final = cycle(0, 1, 2), cycle(0, 3, 4), cycle(0, 1, 3)
    assert commutator(g, h) == cycle(0, 4, 2)
    involution = commutator(g, final)
    assert involution == (1, 0, 3, 2, 4)
    cycles = set(cycle(*points) for points in permutations(range(5), 3))
    pairs = {commutator(u, v): (u, v) for u in cycles for v in cycles}
    assert cycles.issubset(pairs)
    ranks = {v: i for i, v in enumerate(permutations(IDENTITY))}

    def inverse_word(slots):
        return [(row, inverse(letter)) for row, letter in reversed(slots)]

    def program(rows, output):
        if len(rows) == 1:
            return [(rows[0], output)]
        u, v = pairs[output]
        midpoint = len(rows)//2
        left = program(rows[:midpoint], u)
        right = program(rows[midpoint:], v)
        return left + right + inverse_word(left) + inverse_word(right)

    for k in (1, 3, 5, 7, 9):
        slots = 1 << (k-1).bit_length()
        root = program(list(range(k)) + [k-1]*(slots-k), g)
        word = root + [(0, final)] + inverse_word(root) + [(0, inverse(final))]
        assert len(word) == 2*slots*slots+2
        readers = [next((i, ranks[letter] & -ranks[letter])
                        for i, (row, letter) in enumerate(root) if row == j) for j in range(k)]
        for x in product((0, 1), repeat=k):
            encoded = [letter if x[row] else IDENTITY for row, letter in word]
            total = IDENTITY
            for letter in encoded:
                total = compose(total, letter)
            assert total == (involution if all(x) else IDENTITY)
            assert all(bool(ranks[encoded[i]] & bit) == bool(x[j]) for j, (i, bit) in enumerate(readers))
            if not any(x):
                assert all(ranks[letter] == 0 for letter in encoded)

    # Build complete channels from actual XOR matrices and trace all index
    # wires. Include a dephasing and a label-dependent basis change after the
    # first query in the two-call round. Evaluate on indefinite inputs too.
    for k, calls in ((3, 1), (5, 2)):
        width = 1 << (k-1).bit_length()
        dim = 2*width
        v = np.arange(1, dim+1, dtype=float)
        mixer = np.eye(dim) - 2*np.outer(v, v)/(v @ v)
        embed = mixer[:, :2]
        masks = list(range(1 << k))
        swap = np.eye(dim)[np.arange(dim) ^ 1]

        def channel(bits, a):
            p = np.array([i ^ ((bits >> (i//2)) & 1) for i in range(dim)])
            work = embed @ a @ embed.T
            for step in range(calls):
                work = work[np.ix_(p, p)]
                if step+1 < calls:
                    first = work.copy()
                    first[dim//2:, :] = 0
                    first[:, dim//2:] = 0
                    second = work.copy()
                    second[:dim//2, :] = 0
                    second[:, :dim//2] = 0
                    work = first + swap @ second @ swap.T
                work = mixer.T @ work @ mixer
            return np.trace(work.reshape(width, 2, width, 2), axis1=0, axis2=2)

        for a in (np.array([[1., 0.], [0., 0.]]), np.array([[1., 2.], [2., -1.]])):
            tab = [channel(x, a) for x in masks]
            for x in masks:
                parts = [np.zeros((2, 2)) for _ in range(k)]
                for subset in masks[:-1]:
                    player = next(i for i in range(k) if subset & (1 << i) == 0)
                    parts[player] += (-1)**(k-1-subset.bit_count()) * tab[x & subset]
                assert np.max(np.abs(sum(parts)-tab[x])) < 5e-13
                unit = 1 << 17
                approx = sum(np.rint(part*unit)/unit for part in parts)
                assert np.linalg.norm(approx-tab[x], ord='nuc') <= 2*k*4/unit
                assert abs(np.trace(tab[x])-np.trace(a)) < 3e-13

    # Construct both conditional environments with integer numerators, then
    # directly contract their Gram matrices and the final observable.
    def gram(size, mask):
        env = np.zeros((2*size, 2*size*size), dtype=np.int64)
        for a, b in product(range(size), repeat=2):
            pair = a*size+b
            env[a, 2*pair+1] = 1
            env[size+b, 2*pair+((mask >> pair) & 1)] = 1
        answer = env @ env.T
        assert np.all(answer.diagonal() == size)
        return answer

    rng = Random(5557100)
    for size, k in ((2, 3), (4, 3), (8, 5)):
        cases = (product(range(16), repeat=3) if size == 2 else
                 (tuple(rng.getrandbits(size*size) for _ in range(k)) for _ in range(30)))
        cache = {}
        for masks in cases:
            numer = np.ones((2*size, 2*size), dtype=np.int64)
            for mask in masks:
                if mask not in cache:
                    cache[mask] = gram(size, mask)
                numer *= cache[mask]
            tally = sum(prod((mask >> i) & 1 for mask in masks) for i in range(size*size))
            recorded = Fraction(int(numer[:size, size:].sum() + numer[size:, :size].sum()), 2*size**(k+2))
            assert recorded == Fraction(tally, size**(k+2))
            for claim in (0, 2, size*size):
                mean = (recorded - Fraction(claim, size**(k+2)))/2
                plus = (1+mean)/2
                assert 2*plus*(1-plus) == Fraction(1, 2)-Fraction((tally-claim)**2, 8*size**(2*k+4))
    tally, claim, denom = sp.symbols('t v D', nonzero=True)
    p1 = (1+(tally-claim)/(2*denom))/2
    assert sp.simplify(2*p1*(1-p1) - sp.Rational(1, 2) + (tally-claim)**2/(8*denom**2)) == 0
    for n in range(8, 300):
        odd = n//(n & -n)
        t = min(n//8, odd)
        k = 2*t+1
        slots = 1 << (k-1).bit_length()
        cap = (1 << (n-3))//(2*slots**2+2)
        if cap:
            size = 1 << ((cap.bit_length()-1)//2)
            assert size**2 <= cap < 4*size**2
            assert size**2*(2*slots**2+2)*4 > 1 << (n-3)
    print('All-gap retained state: word templates, physical-bit readout, rounded channel updates and half-index verifier passed.')


def check_query_memory_tradeoff():
    """Check the common table distribution and both normalizations of its tally."""
    # Partition the very same raw distribution according to the exposed
    # symbol rows. Include a position-dependent test of the even tables.
    measured = []
    for symbols in product(range(2), repeat=4):
        for table in product(range(2), repeat=5):
            even = table[sum(symbols)] == 0
            marked = even and (table[0] ^ symbols[0])
            measured.append((symbols, even, marked))
    assert sum(even for _, even, _ in measured) * 2 == len(measured)
    for t in (1, 2):
        strata = Counter()
        marked_count = Counter()
        for symbols, _, marked in measured:
            key = symbols[2 * t:]
            strata[key] += 1
            marked_count[key] += marked
        mixed = sum(Fraction(strata[key], len(measured)) *
                    Fraction(marked_count[key], size) for key, size in strata.items())
        assert mixed == Fraction(sum(item[2] for item in measured), len(measured))

    rng = Random(5557103)
    for width in (4, 6, 8):
        alphabet = 1 << (2 * width - 1).bit_length()
        for t in range(1, width // 2 + 1):
            # Compare the character selected by the complete doubled cube
            # with the product polynomial after shifting all public rows.
            for _ in range(16):
                public_sum = sum(rng.randrange(alphabet) for _ in range(width - 2 * t))
                pairs = [(rng.randrange(alphabet), rng.randrange(alphabet))
                         for _ in range(2 * t)]
                bits = 0
                for choice in product(*pairs):
                    bits ^= 1 << (public_sum + sum(choice))
                poly = 1 << public_sum
                for first, second in pairs:
                    poly = (poly << first) ^ (poly << second)
                assert poly == bits
                assert (bits == 0) == any(first == second for first, second in pairs)
                assert bits.bit_length() <= width * (alphabet - 1) + 1
            collision = 1 - Fraction(alphabet - 1, alphabet)**(2 * t)
            assert collision <= Fraction(2 * t, alphabet) <= Fraction(1, 2)

    # The two Hadamard-test output amplitudes for the paired phase oracle
    # determine the exact decoded bit, without calling a parity routine.
    def paired_bit(a, b):
        phase0, phase1 = 1 - 2 * a, 1 - 2 * b
        assert ((phase0 + phase1)**2 + (phase0 - phase1)**2) == 4
        return (phase0 - phase1)**2 // 4

    alphabet, width, side = 4, 2, 2
    columns = side**2
    for case in range(13):
        symbols = [[rng.randrange(alphabet) for _ in range(columns)] for _ in range(width)]
        tables = [[rng.randrange(2) for _ in range(width * (alphabet - 1) + 1)]
                  for _ in range(columns)]
        tally = sum(table[sum(row[j] for row in symbols)] for j, table in enumerate(tables))
        blank = case == 0
        if blank:
            tally = 0
        signs = []
        cross_means = []
        for guesses in product(range(alphabet), repeat=width):
            bit_rows = [[int(not blank and row[j] == guess) for j in range(columns)]
                        for row, guess in zip(symbols, guesses)]
            bit_rows.append([int(not blank and table[sum(guesses)]) for table in tables])
            cross = [Fraction(1, 2 * side)] * columns
            for row in bit_rows:
                cross = [z * Fraction(bit, side) for z, bit in zip(cross, row)]
            cross_means.append(Fraction(2, side) * sum(cross))
            for j in range(columns):
                for mask in product(range(2), repeat=width + 1):
                    selected = [row[j] for row, take in zip(bit_rows, mask) if take]
                    parity = len(selected) % 2
                    for i in range(0, len(selected) - 1, 2):
                        parity ^= paired_bit(selected[i], selected[i + 1])
                    if len(selected) % 2:
                        parity ^= selected[-1]
                    signs.append(1 - 2 * parity)
        assert Fraction(sum(signs), len(signs)) == Fraction(tally, columns * alphabet**width)
        assert sum(cross_means) / len(cross_means) == Fraction(
            tally, alphabet**width * side**(width + 3))

    actual, claim, norm = sp.symbols('actual claim norm', nonzero=True)
    one = (1 + (actual - claim) / (2 * norm)) / 2
    assert sp.simplify(2 * one * (1 - one) -
                       (sp.Rational(1, 2) - (actual - claim)**2 / (8 * norm**2))) == 0
    # Price enumeration with the empty profile, and the t=0 endpoint.
    for n in range(3, 45):
        for price in range(n + 2):
            profiles = {t: n - 2 * t - price for t in range(1, n // 2 + 1)
                        if n - 2 * t >= price}
            assert bool(profiles) == (price <= n - 2)
            for t in range(n + 1):
                for storage in (0, 1, max(0, n - 2 * t - price)):
                    represented = profiles.get(max(1, t), -1) >= storage
                    assert represented == (storage + 2 * max(1, t) <= n - price)
    print("Per-witness tradeoff: shared conditioned tables, shifted difference, query pairs, both tally biases and cutoff profiles passed.")


def check_perfect_word_query_bound():
    """Check rejecting-vector projection and the one-batch perfect verifier."""
    # Start a four-address register in the plus state, phase-query one
    # three-bit table with padded fourth entry zero, and apply its Walsh
    # transform. One reject coordinate gets a final multiplication by i.
    vectors = []
    for raw in product(range(2), repeat=3):
        phase = [1 - 2 * bit for bit in (*raw, 0)]
        numerators = [sum(value * (-1)**((i & j).bit_count())
                          for i, value in enumerate(phase)) for j in (1, 2)]
        vectors.append((numerators[0], numerators[1]))
    good = [z for z in range(9) if all((a + z * b == 0) == (a * a + b * b == 0)
                                         for a, b in vectors)]
    assert good and len(good) < 9 and any(a == b == 0 for a, b in vectors)

    # Test a genuinely complex product of functions on the two players'
    # independent views. The bound uses two columns and a public shift of one.
    x_domain = list(product(range(2), repeat=2))
    y_domain = list(product(range(2), repeat=4))
    for angle in (0., .19, .73, 1.61, 2.97):
        terms = []
        for x, y in product(x_domain, y_domain):
            tables = [(1, *y[:2]), (0, *y[2:])]
            selected = sum(table[1 + bit] for table, bit in zip(tables, x))
            score = 2 * x[0] - x[1] + 3 * sum(y)
            terms.append((-1)**selected * np.exp(1j * angle * score))
        assert abs(sum(terms) / len(terms)) <= .5 + 1e-12

    # Directly contract the full three-qubit target of a parallel XOR call
    # with the original product of plus and minus states. Use integer
    # Walsh-vector entries and put the normalization back after contraction.
    rng = Random(5557104)
    m, alphabet, width = 4, 2, 2
    norm = m * alphabet**width
    slots = width + 1
    for case in range(9):
        symbols = [[rng.randrange(alphabet) for j in range(m)] for i in range(width)]
        y = [[rng.randrange(2) for u in range(width + 1)] for j in range(m)]
        blank = case == 0
        tally = 0 if blank else sum(table[sum(row[j] for row in symbols)]
                                   for j, table in enumerate(y))
        phase_sum = 0
        for j, guesses in product(range(m), product(range(alphabet), repeat=width)):
            raw = [int(row[j] == v) for row, v in zip(symbols, guesses)]
            raw.append(y[j][sum(guesses)])
            shift = 0 if blank else sum(bit << i for i, bit in enumerate(raw))
            for mask in range(1 << slots):
                basis = [(-1)**((i & mask).bit_count()) for i in range(1 << slots)]
                overlap = sum(basis[i] * basis[i ^ shift] for i in range(1 << slots))
                phase_sum += (-1)**mask.bit_count() * overlap
        first = Fraction(phase_sum, norm * (1 << (2 * slots)))
        assert first == Fraction(tally, norm)
        for claim in range(0, m + 1, 2):
            second = Fraction(sum(-1 if a < claim else (-1)**coin
                                  for a in range(norm) for coin in range(2)), 2 * norm)
            assert ((first + second) / 2)**2 == Fraction((tally - claim)**2, 4 * norm**2)

    def approximate(values):
        lo, hi = Fraction(-1), Fraction(1)
        for j, value in enumerate(values, 1):
            radius = Fraction(1, 1 << j)
            new_lo, new_hi = max(lo, value - radius), min(hi, value + radius)
            if new_lo > new_hi:
                return lo, lo
            lo, hi = new_lo, new_hi
        return lo, hi

    real = Fraction(1, 3)
    for precision in range(1, 16):
        values = [Fraction(int(real * (1 << j)), 1 << j) for j in range(1, precision + 1)]
        lo, hi = approximate(values)
        assert lo <= real <= hi and hi - lo <= Fraction(2, 1 << precision)
    assert approximate([0, 5, -1]) == approximate([0, 5])
    for log_count in (24, 43, 90):
        for width in (1, 50, 10000):
            cap = log_count - (width + 3).bit_length() - 2
            assert cap >= 1 and 2**(log_count - cap) >= 4 * (width + 4)
    print("Perfect word queries: rejecting-vector zero set, complex phase bound, parallel XOR target contraction and certified enclosures passed.")


def check_paired_column_queries():
    """Build physical paired readouts and independently compute all four sign means."""
    values = list(permutations(range(5)))
    a = (1, 2, 0, 3, 4)
    inverse = tuple(a.index(i) for i in range(5))
    code, undo = values.index(a), values.index(inverse)
    probe_bit = (code & -code).bit_length() - 1
    rng = Random(5557105)
    for k, q, columns in ((2, 2, 4), (3, 2, 2)):
        y_width = k * (q - 1) + 1
        for trial in range(5):
            symbols = [[rng.randrange(q) for _ in range(columns)] for _ in range(k)]
            tables = [[rng.randrange(2) for _ in range(y_width)] for _ in range(columns)]
            tally = sum(row[sum(x[j] for x in symbols)] for j, row in enumerate(tables))
            physical = bytearray()
            # Order each tuple by row (or table), first and second column,
            # then by first and second symbol or table index.
            for i in range(k + 1):
                bound = q if i < k else y_width
                for j, jj, z, zz in product(range(columns), range(columns),
                                            range(bound), range(bound)):
                    bit = ((symbols[i][j] == z and symbols[i][jj] == zz) if i < k
                           else tables[j][z] * tables[jj][zz])
                    physical.extend((code, undo) if bit else (0, 0))
            if trial == 0:
                physical = bytearray(len(physical))
                tally = 0
            assert all(tuple(values[right][j] for j in values[left]) == values[0]
                       for left, right in zip(physical[::2], physical[1::2]))

            def read(i, j, jj, z, zz):
                prefix = min(i, k) * (columns * q)**2
                bound = q if i < k else y_width
                slot = prefix + (((j * columns + jj) * bound + z) * bound + zz)
                return (physical[2 * slot] >> probe_bit) & 1

            universe = list(product(range(columns), product(range(q), repeat=k)))
            singles, squares = 0, 0
            for left, right in product(universe, repeat=2):
                j, x = left
                jj, xx = right
                factors = [read(i, j, jj, v, vv)
                           for i, (v, vv) in enumerate(zip((*x, sum(x)), (*xx, sum(xx))))]
                subtotal = sum((-1)**sum(1 - bit for take, bit in zip(mask, factors) if take)
                               for mask in product(range(2), repeat=k + 1))
                squares += subtotal
                if left == right:
                    singles += subtotal
            u = len(universe)
            first = Fraction(singles, u * (1 << (k + 1)))
            square = Fraction(squares, u**2 * (1 << (k + 1)))
            assert first == Fraction(tally, u) and square == Fraction(tally**2, u**2)
            for claim in range(0, columns + 1, 2):
                v = Fraction(claim, u)
                acceptance = (1 + (-square + 2 * v * first - v**2) / 4) / 2
                assert acceptance == Fraction(1, 2) - Fraction((tally - claim)**2, 8 * u**2)
    print("Paired-column upper bound: physical word identity, repeated and independent samples, exact four-branch acceptance and blank blocks passed.")


def check_retained_quantum_memory():
    # Directly evolve the eight-dimensional work register, then compare it
    # with two local updates of the two-dimensional state at the cut.
    walsh = np.array([[(-1) ** ((s & i).bit_count()) for i in range(4)]
                      for s in range(4)])
    identity = np.eye(2, dtype=int)
    flip = np.array([[0, 1], [1, 0]])
    rotation = np.array([[3, -4], [4, 3]]) * Fraction(1, 5)
    left = np.kron(walsh, identity) * Fraction(1, 2)
    initial = np.array([1, 0])
    fields = 20
    unit = 1 << fields

    def rounded(vector):
        return np.array([Fraction(round(value * unit), unit) for value in vector])

    def local_update(data, side, cut, observed, vector):
        result = np.array([Fraction(0), Fraction(0)])
        gate = rotation if observed else identity
        for address in side:
            response = flip if data[address] else identity
            result += walsh[cut, address] * (gate @ response @ vector) * Fraction(1, 4)
        return result

    for data in product((0, 1), repeat=4):
        oracle = np.zeros((8, 8), dtype=int)
        for address, bit in enumerate(data):
            start = 2 * address
            oracle[start:start + 2, start:start + 2] = flip if bit else identity
        total = Fraction(0)
        for first, second in product(range(4), repeat=2):
            exact = initial
            approx = initial
            for cut, measured_address in [(first, 0), (second, first)]:
                observed = data[measured_address]
                full = np.zeros(8, dtype=object)
                full[:2] = exact
                workgate = np.kron(np.eye(4, dtype=int), rotation if observed else identity)
                output = left @ workgate @ oracle @ left @ full
                old = exact
                exact = output[2 * cut:2 * cut + 2]
                summed = sum((local_update(data, side, cut, observed, old)
                              for side in [(0, 3), (1, 2)]), np.zeros(2, dtype=object))
                assert np.array_equal(summed, exact)
                approx = sum((rounded(local_update(data, side, cut, observed, approx))
                              for side in [(0, 3), (1, 2)]), np.zeros(2, dtype=object))
            total += sum(v * v for v in exact)
            assert sum((a - e) ** 2 for a, e in zip(approx, exact)) <= Fraction(32, unit ** 2)
        assert total == 1

    for bits in product((0, 1), repeat=3):
        missed = sum(sum(v * z for v, z in zip(coeffs, bits)) % 3 == 0
                     for coeffs in product(range(3), repeat=3))
        assert missed == (9 if any(bits) else 27)
    assert 2 * Fraction(1, 3 ** 9) < Fraction(1, 512)
    for x, y in product(product((0, 1), repeat=4), repeat=2):
        true = sum(a * b for a, b in zip(x, y))
        for claim in [0, 2, 4]:
            terms = sum((-1) ** (x[i] * y[i]) - (-1) ** (i < claim) for i in range(4))
            # Overlap with plus of the index, selector and two recorded answers.
            assert Fraction(terms, 16) == Fraction(claim - true, 8)
    print("Retained quantum memory: exact cut contractions, rounded party transcripts, ternary OR and two-query tally passed.")


def check_honest_cut_projections():
    identity = np.eye(2)
    rotate = np.array([[3, -4], [4, 3]]) / 5
    rotate2 = np.array([[5, -12], [12, 5]]) / 13
    directions = [np.array([1., 0.]), np.array([0., 1.]),
                  np.array([3., 4.]) / 5, np.array([5., 12.]) / 13]
    projections = [np.outer(v, v) for v in directions]
    for chosen in product(projections, repeat=3):
        original = np.array([1., 0.])
        retained = original.copy()
        failed = 0.
        leak_norm_sum = 0.
        for gate, projection in zip([rotate, rotate2, rotate.T], chosen):
            original = gate @ original
            advanced = gate @ retained
            leak_norm_sum += np.linalg.norm((identity - projection) @ original)
            lost = (identity - projection) @ advanced
            failed += lost @ lost
            retained = projection @ advanced
        for reject in projections + [identity - np.outer(original, original)]:
            modified = failed + retained @ reject @ retained
            old = original @ reject @ original
            assert abs(modified - (1 - retained @ (identity - reject) @ retained)) < 2e-14
            assert old <= (1 + np.sqrt(3)) ** 2 * modified + 2e-14
            if abs(old) < 2e-14:
                assert modified <= 2 * leak_norm_sum + 2e-14
    for x, y in product(product((0, 1), repeat=4), repeat=2):
        zx = np.array([(-1) ** i for i in x]) / 2
        zy = np.array([(-1) ** i for i in y]) / 2
        assert (zx - zy) @ (zx - zy) == sum(i != j for i, j in zip(x, y))
    assert 17 ** 2 < 2 ** 9 and 3 ** 8 < 2 ** 13
    assert Fraction(11, 16) + Fraction(9, 64) < 1
    print("Honest trajectory projections: conditioned loss, NO disturbance, YES leakage and sign-vector covering constants passed.")


def check_sampled_history():
    # Integer matrices represent twice each projector. Construct the two
    # operators independently, using the unitary and its basis transitions.
    for dim in (2, 3, 4):
        eye = np.eye(dim, dtype=int)
        for successor in permutations(range(dim)):
            unitary = eye[:, successor]
            expected = np.block([[eye, -unitary.T], [-unitary, eye]])
            measured = np.zeros_like(expected)
            for v, target in enumerate(successor):
                state = np.zeros(2*dim, dtype=int)
                state[v] = 1
                state[dim+target] = -1
                measured += np.outer(state, state)
            assert np.array_equal(measured, expected)
            # One uniform independent address is accepted for each term,
            # including for a transition whose prescribed address is zero.
            for v, target in enumerate(successor):
                required = (v+target) % 8
                assert Fraction(sum(y == required for y in range(8)), 8) == Fraction(1, 8)

    # Follow the actual byte slots, including unused encodings, using the
    # written-order action of permutations as the independent reference.
    group = list(permutations(range(5)))
    ranks = {perm: i for i, perm in enumerate(group)}
    for byte in range(256):
        buf = 0
        for bit in range(8):
            buf ^= ((byte >> (7-bit)) & 1) << (7-bit)
        assert buf == byte
        factor = group[buf] if buf < 120 else group[0]
        step = [ranks[tuple(factor[j] for j in g)] for g in group] + list(range(120, 128))
        assert sorted(step) == list(range(128))
        assert step[0] == (byte if byte < 120 else 0)
        for bit in range(8):
            buf ^= ((byte >> (7-bit)) & 1) << (7-bit)
        assert buf == 0

    for n in range(3, 10):
        m = 2**(n-3)
        sites = 32*m
        hits = Counter()
        for edge in range(sites-1):
            index, slot = divmod(edge, 32)
            if slot < 8 or 9 <= slot < 17:
                offset = slot if slot < 8 else slot-9
                hits[8*index+offset] += 1
        assert hits == Counter({y: 2 for y in range(2**n)})
        dummy_labels = 2*sites-hits.total()
        for count in hits.values():
            assert Fraction(count, 2*sites)+Fraction(dummy_labels, 2*sites*2**n) == Fraction(1, 2**n)
        assert Fraction(1, 4*sites**3) == Fraction(1, 2**(3*n+8))
        assert sites.bit_length()-1+7+8 == n+17
    print("Single basis query: two-state projector sums, all byte updates, exact address distributions, witness widths and gaps passed.")


def check_classical_address_witnesses():
    # Enumerate every 3-variable satisfying set. A width-q CNF can describe
    # it precisely when its complement is a union of forbidden subcubes of
    # codimension at most q.
    size = 3
    assignments = range(1 << size)
    universe = (1 << (1 << size))-1
    for width in range(1, size+1):
        forbidden = []
        for mask in assignments:
            if mask.bit_count() <= width:
                for pattern in assignments:
                    if pattern & ~mask == 0:
                        forbidden.append(sum(1 << x for x in assignments if x & mask == pattern))
        for satisfying in range(universe+1):
            rejected = 0
            for subcube in forbidden:
                if not (satisfying & subcube):
                    rejected |= subcube
            if rejected != universe ^ satisfying:
                continue
            isolated = sum(1 for x in assignments if satisfying >> x & 1 and all(
                not satisfying >> (x ^ (1 << i)) & 1 for i in range(size)))
            assert isolated**width <= 2**(size*width-size)

    # Fixed rejected transcripts of an adaptive two-call procedure. A repeat
    # query must receive the same reply on the actual table.
    for claim in (0, 1):
        rejected = []
        for first, alpha, beta in product((0, 1), repeat=3):
            second = first if alpha else 2
            if alpha ^ beta ^ claim:
                rejected.append(((first, alpha), (second, beta)))
        for table in product((0, 1), repeat=3):
            rejection = 0
            for first in (0, 1):
                second = first if table[first] else 2
                rejection += table[first] ^ table[second] ^ claim
            avoided = all(any(table[i] != bit for i, bit in transcript) for transcript in rejected)
            assert avoided == (rejection == 0)

    for m in (1, 2, 4, 8):
        for table in product((0, 1), repeat=m):
            actual = sum(table)
            for claim in range(0, m+1, 2):
                signed_tokens = [bit-int(i < claim) for i, bit in enumerate(table)]
                prob = Fraction(1, 2)-Fraction(sum(a*b for a, b in product(signed_tokens, repeat=2)), 2*m*m)
                assert prob == Fraction(1, 2)-Fraction((actual-claim)**2, 2*m*m)
                phase_sum = 0
                for b, j in product((0, 1), range(m)):
                    prepared = (1, -1 if b == 0 else 1)
                    after = tuple(prepared[t ^ table[j]] for t in (0, 1))
                    overlap = sum(x*y for x, y in zip(prepared, after))//2
                    phase = -(-1)**(j < claim) if b == 1 else 1
                    phase_sum += phase*overlap
                assert Fraction(phase_sum, 2*m) == Fraction(claim-actual, m)
    print("Measured-address perfect completeness: all three-bit CNF sets, adaptive transcript clauses and both parity verifiers passed.")


def check_uniform_query_batch():
    # Each slot supplies addresses at lengths 0, 1, 2 and two padding coins.
    # The original deterministic branch can stop early or ask a second
    # query at an address depending on its first reply.
    slots = [(('', str(short), format(long, '02b')), pad)
             for short, long, pad in product(range(2), range(4), range(4))]

    def matches(slot, address):
        length = len(address)
        addresses, pad = slot
        return addresses[length] == address and pad >> length == 0

    for bits in product((0, 1), repeat=4):
        oracle = {'0': bits[0], '00': bits[1], '10': bits[2], '01': bits[3]}
        for selector in range(3):
            target = ('00', '10', '01')[selector]
            required = target if oracle['0'] else ''
            original_sign = 1 if not required or oracle[target] else -1
            signed_total = 0
            for first, second in product(slots, repeat=2):
                if matches(first, '0') and matches(second, required):
                    value = 1 if not required or oracle[second[0][2]] else -1
                    signed_total += value
            assert Fraction(signed_total, len(slots)**2) == Fraction(original_sign, 16)
    print("Independent uniform query batches preserve the exact signed expectation with variable lengths and early stopping.")


def check_coherent_sample_projection():
    # One sample at each of widths 0, 1, 2, with a one-bit signed-sum index.
    # A stored state has 7 uniform coordinates and 3 extra reply coordinates.
    addresses = ('', '0', '1', '00', '01', '10', '11')
    for reply_values in product((0, 1), repeat=len(addresses)):
        oracle = dict(zip(addresses, reply_values))
        exact_count = (1 if oracle['0'] else -1) + (0 if oracle['10'] else -1)
        vector = np.zeros((128, 8), dtype=int)
        row = 0
        for r, bit, pair, pad, v in product(range(2), range(2), range(4), range(4), range(2)):
            sampled = ('', str(bit), format(pair, '02b'))
            replies = tuple(oracle[y] for y in sampled)
            reply_index = 4*replies[0]+2*replies[1]+replies[2]
            if r == 0:
                valid = sampled[1] == '0' and pad < 2
                e = 1 if replies[1] else -1
            else:
                valid = sampled[2] == '10'
                e = 0 if replies[2] else -1
            if not valid:
                e = 0
            vector[row, reply_index] = e if e else (-1)**v
            row += 1
        assert row == 128 and np.square(vector).sum() == 128
        plus_probability = Fraction(int(vector.sum())**2, 128*vector.size)
        assert plus_probability == Fraction(exact_count**2, 2**9)
    group = tuple(permutations(range(3)))
    moment = [np.zeros((18, 18), dtype=int) for _ in group]
    for word in product(range(6), repeat=3):
        value = group[0]
        vector = np.zeros(18, dtype=int)
        for position, letter in enumerate(word):
            value = tuple(group[letter][i] for i in value)
            for bit in range(3):
                vector[2*(3*position+bit)+((letter >> bit) & 1)] = 1
        moment[group.index(value)] += np.outer(vector, vector)
    assert all(np.array_equal(moment[0], m) for m in moment)

    for m in (2, 4):
        physical_size = 8*m
        for bits in product((0, 1), repeat=m):
            table = [bits[y//8] if y % 8 == 7 else 0 for y in range(physical_size)]
            for claim in range(0, m+1, 2):
                phase_sum = sum((-1)**bit-(-1)**(y < claim) for y, bit in enumerate(table))
                assert Fraction(phase_sum**2, 8*physical_size**2) == Fraction(
                    (claim-sum(bits))**2, 2*physical_size**2)
    print("Coherent samples: exact joint projection, identical permutation-fiber means and the one-copy parity test passed.")


def check_rejecting_supports():
    # Follow a measured outcome of a two-phase-query circuit. Its second
    # address support is determined by interference at the first Hadamard.
    tables = tuple(product((0, 1), repeat=5))

    def runs(table):
        phased = [(-1)**table[i] for i in (0, 1)]
        amplitudes = (sum(phased), phased[0]-phased[1])
        paths = {}
        for bit, amp in enumerate(amplitudes):
            lo, hi = 1+bit, 2+bit
            minus = (-1)**table[lo]-(-1)**table[hi]
            if amp and minus:
                paths[bit] = ({0, 1, lo, hi}, amp*minus)
        return paths

    for table in tables:
        for key, (fixed, amp) in runs(table).items():
            for other in tables:
                if all(table[i] == other[i] for i in fixed):
                    assert runs(other)[key] == (fixed, amp)

    # For each partition of the even cube between two candidate witnesses,
    # find an odd input and witness that need at least two fixed coordinates
    # to certify exclusion from that witness's set.
    nvars = 4
    even = [x for x in range(16) if x.bit_count() % 2 == 0]
    odd = [x for x in range(16) if x.bit_count() % 2 == 1]
    for coloring in range(1 << len(even)):
        classes = [[x for i, x in enumerate(even) if coloring >> i & 1 == color] for color in (0, 1)]
        widest = 0
        for x, accepted in product(odd, classes):
            cost = min(mask.bit_count() for mask in range(16)
                       if all((x ^ y) & mask for y in accepted))
            widest = max(widest, cost)
        assert 2*widest >= nvars

    for m, groups in ((4, 1), (4, 2), (8, 2), (8, 4)):
        block = m//groups
        for true_counts in product(range(block+1), repeat=groups):
            for claims in product(range(block+1), repeat=groups):
                if sum(claims) % 2:
                    continue
                scaled = sum((a-c)**2 for a, c in zip(true_counts, claims))
                prob = Fraction(scaled, groups*block**2)
                assert (prob == 0) == (claims == true_counts)
                if sum(true_counts) % 2:
                    assert prob >= Fraction(1, groups*block**2)
    print("Rejecting histories: frozen coherent supports, every two-color parity cover on four bits and all small grouped tally claims passed.")


def check_coherent_sample_spans():
    from functools import cache
    from itertools import combinations
    import sympy as sp

    group = tuple(permutations(range(5)))
    ranks = {g: i for i, g in enumerate(group)}
    identity = group[0]

    def multiply(p, q):
        return tuple(q[i] for i in p)

    def inverse(p):
        return tuple(p.index(i) for i in range(5))

    def word_product(letters):
        acc = identity
        for letter in letters:
            acc = multiply(acc, letter)
        return acc

    cycles = [g for g in group if sum(g[i] == i for i in range(5)) == 2
              and word_product([g]*3) == identity]
    children = {}
    for p, q in product(cycles, repeat=2):
        children[word_product((p, q, inverse(p), inverse(q)))] = (p, q)
    assert all(g in children for g in cycles)
    assert word_product(((1, 2, 0, 3, 4), (3, 1, 2, 4, 0),
                         (2, 0, 1, 3, 4), (4, 1, 2, 0, 3))) == (4, 1, 0, 3, 2)

    def controlled_word(leaves, target):
        if len(leaves) == 1:
            return [(leaves[0], target)]
        middle = len(leaves)//2
        p, q = children[target]
        first = controlled_word(leaves[:middle], p)
        second = controlled_word(leaves[middle:], q)
        return (first + second + [(i, inverse(g)) for i, g in reversed(first)]
                + [(i, inverse(g)) for i, g in reversed(second)])

    for s in (1, 2, 3, 4):
        padded = 1 << (s-1).bit_length()
        program = controlled_word(list(range(s))+[None]*(padded-s), cycles[0])
        controls = tuple(product(range(2), repeat=s))
        tables = []
        for bits in controls:
            letters = [g if i is None or bits[i] else identity for i, g in program]
            assert word_product(letters) == (cycles[0] if all(bits) else identity)
            tables.append(int.from_bytes(bytes(ranks[g] for g in letters), "big"))
        N = 8*len(program)
        masks = [tables[0] ^ tables[1 << i] for i in range(s)]
        assert N == 8*padded**2 and len(set(tables)) == 2**s
        assert all(0 < mask.bit_count() <= 8*padded for mask in masks)
        assert all(not (a & b) for a, b in combinations(masks, 2))
        alternating = sp.Matrix([(-1)**sum(bits) for bits in controls])
        for t in range(max(1, s-1), s+2):
            gram = sp.Matrix([[(N-(x^y).bit_count())**t for y in tables] for x in tables])
            # Inclusion-exclusion counts address tuples that hit every support.
            hitting = sum((-1)**len(omitted)
                          * (N-sum(mask.bit_count() for mask in omitted))**t
                          for size in range(s+1) for omitted in combinations(masks, size))
            assert (alternating.T * gram * alternating)[0] == 2**s*hitting
            if t < s:
                assert gram.rank() == len(tables)-1 and gram*alternating == sp.zeros(len(tables), 1)
            else:
                # Schur complement gives the squared residual in Gram's scale.
                residual = gram.det()/gram[:-1, :-1].det()
                assert hitting <= residual <= 2**s*hitting
                assert 2**s*hitting <= (16*t*padded)**s * N**(t-s)

    # Exhaust all subsets of a three-dimensional Boolean cube in a four-bit
    # physical table. Compute distances by independent exact Gram determinants.
    for t in (1, 2):
        N = 4
        allowance = 2+2*t*(t+3)+t*3

        @cache
        def determinant(subset):
            return sp.Matrix([[(N-(x^y).bit_count())**t for y in subset]
                              for x in subset]).det() if subset else 1

        for size in range(1, min(2**(t+1)-1, 8)+1):
            for subset in combinations(range(8), size):
                total = determinant(subset)
                for i in range(size):
                    smaller = subset[:i]+subset[i+1:]
                    assert 2**allowance * total >= N**t * determinant(smaller) > 0
        if t == 1:
            for subset in combinations(range(8), 4):
                if determinant(subset):
                    continue
                # A projection onto two raw coordinates must give every corner.
                compatible = False
                for a, b in combinations(range(3), 2):
                    projected = {((x >> a) & 1, (x >> b) & 1): x for x in subset}
                    if len(projected) == 4:
                        c = 3-a-b
                        values = [((projected[u] >> c) & 1) for u in product(range(2), repeat=2)]
                        compatible |= values[0]+values[3] == values[1]+values[2]
                assert compatible

    # On four bits the signed density for t=2 is parity times an affine
    # function. Enumerate affine hyperplanes through four independent vertices.
    # Seven or more Boolean zeros have affine dimension at least three.
    # The normals use integer minors of [1 | x], evaluated by permutations.
    def small_det(rows):
        total = 0
        for perm, sign in signed_permutations:
            total += sign*rows[0][perm[0]]*rows[1][perm[1]]*rows[2][perm[2]]*rows[3][perm[3]]
        return total

    signed_permutations = [(perm, (-1)**sum(perm[i] > perm[j] for i, j in combinations(range(4), 2)))
                           for perm in permutations(range(4))]
    vertices = tuple(product(range(2), repeat=4))
    minimum_words = set()
    for chosen in combinations(vertices, 4):
        rows = [(1,)+x for x in chosen]
        normal = [(-1)**j * small_det([row[:j]+row[j+1:] for row in rows]) for j in range(5)]
        if not any(normal):
            continue
        support = tuple(x for x in vertices
                        if normal[0]+sum(v*a for v, a in zip(x, normal[1:])))
        if len(support) >= 10:
            continue
        assert len(support) == 8
        minimum_words.add(support)
    for support in minimum_words:
        choices = []
        for projected in combinations(range(4), 3):
            external = next(j for j in range(4) if j not in projected)
            values = {tuple(x[j] for j in projected): x[external] for x in support}
            if len(values) == 8:
                choices.append(all(v == values[(0, 0, 0)] for v in values.values())
                               or any(all(v == (u[j]^values[(0, 0, 0)]) for u, v in values.items())
                                      for j in range(3)))
        assert any(choices)
    assert minimum_words

    # The map from degree < s field coefficients to any punctured truth
    # table has full rank over F_2. Eliminate the rows as integer bitsets.
    for s in range(1, 6):
        full = (1 << s)-1
        for omit in range(1 << s):
            pivots = {}
            for u in range(1 << s):
                if u == omit:
                    continue
                row = sum(1 << j for j in range(full) if (u & j) == j)
                while row and row.bit_length() in pivots:
                    row ^= pivots[row.bit_length()]
                assert row
                pivots[row.bit_length()] = row
            assert len(pivots) == full

    for d in range(1, 5):
        values = {x: tuple(sum(i**j for i in range(6) if (x >> i) & 1)
                           for j in range(d)) for x in range(64)}
        for x, y in combinations(values, 2):
            assert values[x] != values[y] or (x^y).bit_count() > d
    # Direct amplitude sum for a claimed moment over the selector, the index,
    # the bounded-weight register, and the cancellation bit.
    n, d = 2, 2
    N, b = 2**n, (d+1)*(n+1)
    for bits in (0, 3, 7, 15):
        for j in range(d):
            moment = sum(i**j for i in range(N) if (bits >> i) & 1)
            for claim in (0, moment, moment+1):
                total = 0
                for selector, i, z in product(range(2), range(N), range(2**b)):
                    positive = selector == 0 and z < i**j and (bits >> i) & 1
                    negative = selector == 1 and i*2**b+z < claim
                    signed = int(bool(positive))-int(negative)
                    total += 2*signed  # Sum both phases of the cancellation bit.
                branches = 4*N*2**b
                assert Fraction(total**2, 2*branches**2) == Fraction(
                    (moment-claim)**2, 8*N**2*2**(2*b))
    print("Coherent-sample spans: exact sparse-distance, commutator cube, hitting-probability, minimum-support and tally-refinement checks passed.")


def check_word_fiber_interpolation():
    from itertools import combinations
    from math import comb
    import sympy as sp

    j = sp.symbols("j", integer=True)
    for t in range(1, 8):
        weights = [(-1)**i * comb(2*t+1, t) * comb(t, i)
                   * sp.Rational(t+1, t+1+i) for i in range(t+1)]
        assert sum(abs(weight) for weight in weights) <= 2**(3*t+1)
        for spacing in (1, 2, 5):
            radii = [(t+1+i)*spacing for i in range(t+1)]
            size = radii[-1]+4
            for a in range(t+1):
                multiplier = sp.FallingFactorial(size-j, a)/sp.FallingFactorial(size, a)
                assert sum(weight*multiplier.subs(j, r) for weight, r in zip(weights, radii)) == 1

    group = tuple(permutations(range(3)))
    words = tuple(product(range(6), repeat=3))
    identity_words = []
    for w in words:
        p = group[0]
        for letter in w:
            p = tuple(group[letter][i] for i in p)
        if p == group[0]:
            identity_words.append(w)
    for z in words:
        weights = [1+sum(6*int(a == b)-1 for a, b in zip(z, w)) for w in identity_words]
        assert sum(weights) == len(identity_words)
        for i, g in product(range(3), range(6)):
            assert sum(c for c, w in zip(weights, identity_words) if w[i] == g) == len(identity_words)*(z[i] == g)

    alphabet = tuple(permutations(range(5)))
    count = [0, 0]
    for index, perm in enumerate(alphabet):
        if sum(perm[i] > perm[j] for i, j in combinations(range(5), 2)) % 2 == 0:
            count[index & 1] += 1
            assert (index & 1) == (perm[-2] > perm[-1])
    assert count == [30, 30]

    for m in range(1, 25):
        central = Fraction(comb(2*m, m), 2**(2*m))
        components = [central*Fraction(comb(m, i)**2, comb(2*m, 2*i)) for i in range(m+1)]
        assert sum(components) == 1
        assert min(components) >= Fraction(1, (2*m+1)**2)

    # Evaluate the masked projection directly on one and two full parity
    # fibers. Each Krawtchouk sum depends on the raw Hamming distance.
    for blocks, width, h in [(1, 8, [1, 1, 1]), (1, 16, [1, 1, 1, Fraction(1, 2)]),
                             (2, 8, [1, 1, 1, Fraction(2, 3)])]:
        selected = [b*width+i for b in range(blocks) for i in range(width//4)]
        total = blocks*width
        m = len(selected)//2
        sel_mask = sum(1 << i for i in selected)
        outside = [i for i in range(total) if i not in selected][:2]
        outer_mask = sum(1 << i for i in outside)
        targets = [sum(1 << j for j in selected[:m]), sum(1 << j for j in selected[:m]) | outer_mask]
        block_mask = (1 << width)-1
        positives = [x for x in range(1 << total) if all(
            ((x >> (b*width)) & block_mask).bit_count() % 2 == 0 for b in range(blocks))]
        balanced = [x for x in positives if (x & sel_mask).bit_count() == m]

        def eigenvalue(a):
            return h[a] if a < len(h) else 0

        kernel = []
        for distance in range(total+1):
            kernel.append(sum(weight*sum((-1)**e * comb(distance, e)*comb(total-distance, a-e)
                                         for e in range(max(0, a-total+distance), min(a, distance)+1))
                              for a, weight in enumerate(h)))
        central = Fraction(comb(2*m, m), 2**(2*m))
        components = [central*Fraction(comb(m, a)**2, comb(2*m, 2*a)) for a in range(m+1)]
        mass = sum(c*eigenvalue(2*a) for a, c in enumerate(components))
        error = sum(c*(eigenvalue(2*a)-eigenvalue(2*a+2)) for a, c in enumerate(components))
        assert error >= Fraction(1, (2*m+1)**2)
        for z in targets:
            raw_mass = sum(kernel[(z^x).bit_count()] for x in balanced)
            raw_signed = sum(kernel[(z^x).bit_count()]*(-1)**((x & outer_mask).bit_count()) for x in balanced)
            assert raw_mass == len(positives)*mass
            assert raw_signed == len(positives)*(-1)**((z & outer_mask).bit_count())*(mass-error)
    print("Full word fibers: exact signed interpolation, balanced tally components and the one- and two-block masking obstruction passed.")


def check_fiber_ranks():
    from itertools import combinations_with_replacement
    import sympy as sp

    # Embed the six permutations of three points in A5 by swapping the
    # last two points exactly for odd permutations of the first three.
    # Row-action matrices multiply in the written factor order.
    group = []
    for p in permutations(range(3)):
        inversions = sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3))
        group.append(p+((4, 3) if inversions % 2 else (3, 4)))
    rho = [sp.eye(5)[list(p), :] for p in group]
    h = group.index((1, 2, 0, 3, 4))
    fibers = {0: [], h: []}
    for a, b in product(range(len(group)), repeat=2):
        value = tuple(group[b][i] for i in group[a])
        tag = group.index(value)
        if tag in fibers:
            fibers[tag].append((a, b))

    def matrices(tag):
        return [sp.diag(*(rho[word[i]] for word in fibers[tag])) for i in range(2)]

    left, right = matrices(0), matrices(h)
    size = len(fibers[h])
    assert len(fibers[0]) == size
    assert left[0]*left[1] == sp.eye(5*size)
    assert right[0]*right[1] == sp.kronecker_product(sp.eye(size), rho[h])
    jmat = sp.Matrix(size, size, lambda i, j: 0 if i == 0 else ((i+2*j+1)**2 % 7)-3)
    extended = sp.kronecker_product(jmat, sp.eye(5))
    terms = [right[i]*extended-extended*left[i] for i in range(2)]
    difference = right[0]*terms[1]+terms[0]*left[1]
    assert difference == sp.kronecker_product(jmat, rho[h]-sp.eye(5))
    assert difference.rank() == 2*jmat.rank()

    def diagonal(tag, func):
        return sp.diag(*(func(word) for word in fibers[tag]))

    def score(word):
        return int(word != fibers[0][0])*(1+word[0]+2*word[1])

    pl, pr = diagonal(0, score), diagonal(h, score)
    assert pr.det() != 0
    dp = pr*jmat-jmat*pl
    for i, letter in product(range(2), range(len(group))):
        def indicator(word):
            return int(word[i] == letter)
        bl, br = diagonal(0, indicator), diagonal(h, indicator)
        dl, dr = (sp.eye(size)+bl)*pl, (sp.eye(size)+br)*pr
        assert pr*(br*jmat-jmat*bl) == (dr*jmat-jmat*dl)-dp-dp*bl

    def cyclic_block(aa, bb):
        m = len(aa)
        u = sp.Matrix([[x**k for k in range(m)] for x in aa])
        v = sp.Matrix([[x**k for k in range(m)] for x in bb])
        change = v*u.inv()
        assert change.det() != 0
        return (sp.diag(*bb)*change-change*sp.diag(*aa)).rank()

    for length in range(1, 5):
        spectra = list(combinations_with_replacement(range(4), length))
        for aa, bb in product(spectra, repeat=2):
            ca, cb = Counter(aa), Counter(bb)
            excess_a, excess_b = sorted((ca-cb).elements()), sorted((cb-ca).elements())
            lower = max(abs(ca[x]-cb[x]) for x in range(4))
            rank = 0
            for bin_id in range(lower):
                rank += cyclic_block(excess_a[bin_id::lower], excess_b[bin_id::lower])
            assert rank == lower
    print("Word-fiber ranks: exact product telescope, copied-score identity and optimal multiplicity discrepancies passed.")

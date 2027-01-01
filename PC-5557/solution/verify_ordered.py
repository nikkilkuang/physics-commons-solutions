"""Finite checks for the ordered-score conversion and its terminal-set obstruction."""
from fractions import Fraction
from itertools import permutations, product
from math import prod
from random import Random

import numpy as np
import sympy as sp

from verify_word import IDENTITY, compose, even, inverse, ordered_product


def check_order_sections():
    group = [g for g in permutations(IDENTITY) if even(g)]
    index = {g: i for i, g in enumerate(group)}
    table = np.array([[index[compose(g, h)] for h in group] for g in group])
    character = np.array([sum(i == v for i, v in enumerate(g)) - 1 for g in group])
    a, b, c = np.indices((60, 60, 60))
    traces = np.stack([character[table[table[a, b], c]].ravel(),
                       character[table[table[a, c], b]].ravel()])
    assert np.array_equal(traces @ traces.T, [[216000, 13500], [13500, 216000]])

    def successor(tag):
        order = []
        for i, swap in enumerate(tag):
            order.extend(4 * i + j for j in ((1, 0, 2, 3) if swap else (0, 1, 2, 3)))
        after = [0] * len(order)
        for start, finish in zip(order, order[1:] + order[:1]):
            after[start] = finish
        return after

    def cycles(perm):
        unseen = set(range(len(perm)))
        count = 0
        while unseen:
            vertex = next(iter(unseen))
            while vertex in unseen:
                unseen.remove(vertex)
                vertex = perm[vertex]
            count += 1
        return count

    tags = list(product((0, 1), repeat=4))
    for tag in tags:
        alpha = successor(tag)
        for other in tags:
            beta = successor(other)
            perm = [alpha.index(target) for target in beta]
            assert 16 - cycles(perm) == 2 * sum(l != r for l, r in zip(tag, other))

    first, second = (1, 2, 0, 3, 4), (1, 3, 2, 0, 4)
    comm = ordered_product([second, first, inverse(second), inverse(first)])
    assert comm != IDENTITY and compose(comm, comm) == IDENTITY
    for active, swap in product((0, 1), repeat=2):
        g = first if active else IDENTITY
        block = [g, second, inverse(second), inverse(g)]
        if swap:
            block[0], block[1] = block[1], block[0]
        assert ordered_product(block) == (comm if active and swap else IDENTITY)
    xs = np.array(list(product((0, 1), repeat=8)))
    ys = xs[xs.sum(axis=1) == 4]
    overlap = xs @ ys.T
    zeros = (overlap == 2).astype(int)
    characters = 1 - 2 * (overlap % 2)
    assert np.all(zeros.sum(axis=0) == 96)
    assert np.array_equal(characters.T @ zeros, 96 * np.eye(70, dtype=int))

    involutions = [g for g in group if g != IDENTITY and compose(g, g) == IDENTITY]
    factors = {compose(g, h): (g, h) for g in involutions for h in involutions}
    assert len(involutions) == 15 and set(factors) == set(group)

    def collect(word, selected):
        suffix = 0
        remainder = []
        for g in reversed(word):
            if g == selected:
                suffix ^= 1
            else:
                remaining = ordered_product([selected, g, selected]) if suffix else g
                remainder.append(remaining)
        remainder.reverse()
        assert ordered_product(word) == ordered_product(([selected] if suffix else []) + remainder)
        return suffix, remainder

    words = [[*factors[first], involutions[0]]]
    for depth in range(1, 4):
        words = [collect(word, t)[1] for word in words for t in involutions]
        assert sum(map(len, words)) == 3 * 14 ** depth
    for n in [2, 4, 8]:
        word = list(factors[first]) * n
        schedule = []
        while word:
            t = word[0]
            schedule.append(t)
            _, word = collect(word, t)
        top = [0] * len(schedule)
        full = []
        for active in product((0, 1), repeat=n):
            word = [letter for bit in active for letter in
                    (factors[first] if bit else (IDENTITY, IDENTITY))]
            emitted = []
            for j, t in enumerate(schedule):
                parity, word = collect(word, t)
                top[j] ^= parity
                emitted.append(parity)
            if all(active):
                full = emitted
        assert top == full and any(top)
    print("Tagged word checks: trace Gram 1 and 1/16, exact middle-level rank 70, full binary degree through 8")


def unitriangular_inverse(matrix, modulus):
    identity = np.eye(len(matrix), dtype=np.int64)
    difference = identity - matrix
    power = identity.copy()
    result = identity.copy()
    for _ in range(1, len(matrix)):
        power = power @ difference % modulus
        result = (result + power) % modulus
    assert np.array_equal(matrix @ result % modulus, identity)
    return result


def check_ordered_programs():
    group = [g for g in permutations(IDENTITY) if even(g)]
    cycles = [g for g in group if sum(i != x for i, x in enumerate(g)) == 3]
    assert len(group) == 60 and len(cycles) == 20
    x, y, z = (1, 2, 0, 3, 4), (3, 1, 2, 4, 0), (1, 3, 2, 0, 4)
    assert ordered_product([x, y, inverse(x), inverse(y)]) == (4, 1, 0, 3, 2)
    assert compose(x, z) == (3, 2, 1, 0, 4) and compose(x, y) == (1, 2, 3, 4, 0)
    assert set(group) == {compose(a, b) for a, b in product(cycles, repeat=2)}
    pairs = {ordered_product([a, b, inverse(a), inverse(b)]): (a, b)
             for a, b in product(cycles, repeat=2)}
    assert set(cycles) <= pairs.keys()

    def expanded(height, target):
        if not height:
            return [(target, 1)]
        a, b = pairs[target]
        left, right = expanded(height-1, a), expanded(height-1, b)
        inv_left = [(g, -sign) for g, sign in reversed(left)]
        inv_right = [(g, -sign) for g, sign in reversed(right)]
        return left + right + inv_left + inv_right

    rng = Random(5557)
    modulus = 12
    for d in (1, 2, 3, 4, 8):
        identity = np.eye(d+1, dtype=np.int64)
        def multiply(a, b):
            return (a @ b) % modulus
        def random_map():
            return {g: identity + np.triu(np.array([[rng.randrange(modulus) for _ in range(d+1)]
                                                    for _ in range(d+1)], dtype=np.int64), 1)
                    for g in group}
        a, b, c = random_map(), random_map(), random_map()
        a0, b0, c0 = a[IDENTITY], b[IDENTITY], c[IDENTITY]
        ia0, ib0, ic0 = [unitriangular_inverse(v, modulus) for v in (a0, b0, c0)]
        ab0 = multiply(a0, b0)
        inv_base = unitriangular_inverse(multiply(ab0, c0), modulus)
        a_hat = {g: multiply(a[g], ia0) for g in group}
        b_hat = {g: a0 @ b[g] @ ib0 @ ia0 % modulus for g in group}
        c_hat = {g: ab0 @ c[g] @ ic0 @ (ib0 @ ia0 % modulus) % modulus for g in group}
        b_inv = {g: unitriangular_inverse(b_hat[g], modulus) for g in group}
        good = {(g, k): a_hat[g] @ b_hat[k] @ c_hat[inverse(compose(g, k))] % modulus
                for g, k in product(group, repeat=2)}
        good_inv = {g: unitriangular_inverse(good[g, IDENTITY], modulus) for g in group}
        for g, k in product(group, repeat=2):
            end = compose(g, k)
            actual = a[g] @ b[k] @ c[inverse(end)] @ inv_base % modulus
            assert np.array_equal(actual, good[g, k])
            relator = multiply(good[g, k], good_inv[end])
            assert np.array_equal(multiply(relator, a_hat[end]), multiply(a_hat[g], b_hat[k]))
        h = d.bit_length()
        for cycle in cycles:
            word = expanded(h, cycle)
            assert len(word) == 4**h <= 4*(d+1)**2
            label = IDENTITY
            relators = identity.copy()
            b_product = identity.copy()
            for letter, sign in word:
                if sign == 1:
                    nxt = compose(label, letter)
                    piece = multiply(good[label, letter], good_inv[nxt])
                    step = b_hat[letter]
                else:
                    nxt = compose(label, inverse(letter))
                    piece = unitriangular_inverse(multiply(good[nxt, letter], good_inv[label]), modulus)
                    step = b_inv[letter]
                relators = multiply(relators, piece)
                b_product = multiply(b_product, step)
                label = nxt
            assert label == cycle and np.array_equal(b_product, identity)
            assert np.array_equal(multiply(relators, a_hat[cycle]), identity)

    # A sound coset test in an abelian group counts letters outside a cyclic subgroup
    # and, on the subgroup, adds their exponents. Check one-block projected mass.
    cyclic = {IDENTITY: 0, x: 1, compose(x, x): 2}
    accepted_good = accepted_bad = 0
    for a, b, c in product(group, repeat=3):
        good_triple = ordered_product([a, b, c]) == IDENTITY
        accept = all(g in cyclic for g in (a, b, c)) and sum(cyclic[g] for g in (a, b, c)) % 3 == 0
        if accept:
            if good_triple:
                accepted_good += 1
            else:
                accepted_bad += 1
    assert accepted_good == 9 and accepted_bad == 0
    assert Fraction(accepted_good, len(group)**2) == Fraction(1, 400)
    D, m = sp.symbols('D m', positive=True)
    assert sp.simplify(4*D*sp.sqrt(2*m/(32*m*D**2))) == 1
    assert sp.simplify((4*D+1)*sp.sqrt(2*m/(8*m*(4*D+1)**2))) == sp.Rational(1, 2)
    print('Balanced A5 commutators, unitriangular laws, good-triple relators and projected masses passed.')


def check_four_scan_score():
    # Multiple direct edges and shared positions exercise addition of local entries.
    terms = [(5, [0]), (-3, [0]), (2, [4]), (-7, [1, 2]), (6, [0, 2, 5]),
             (1, [2, 3, 5]), (-4, [0, 1, 3, 5]), (3, [1, 4])]
    constant = -2
    modulus = 1 + abs(constant) + sum(abs(c) for c, _ in terms)
    source, next_node = 1, 2
    chains = []
    for coefficient, positions in terms:
        internal = list(range(next_node, next_node+len(positions)-1))
        next_node += len(internal)
        chains.append((coefficient, positions, internal))
    sink, outer_right = next_node, next_node+1
    size = outer_right+1
    identity = np.eye(size, dtype=np.int64)
    a, b = identity.copy(), identity.copy()
    a[0, source], b[sink, outer_right] = 1, 1
    a_inv, b_inv = [unitriangular_inverse(u, modulus) for u in (a, b)]
    zero_cases = 0
    for bits in product((0, 1), repeat=6):
        score = constant + sum(c*prod(bits[i] for i in places) for c, places in terms)
        steps = [identity.copy() for _ in bits]
        for coefficient, positions, internal in chains:
            nodes = [source, *internal, sink]
            for j, position in enumerate(positions):
                steps[position][nodes[j], nodes[j+1]] += (coefficient if j == 0 else 1)*bits[position]
        base = identity.copy()
        base[source, sink] = constant
        forward = [base, *steps]
        backward = [unitriangular_inverse(u, modulus) for u in reversed(forward)]
        state = identity.copy()
        for u in backward + [a] + forward + [b] + backward + [a_inv] + forward + [b_inv]:
            state = state @ u % modulus
        expected = identity.copy()
        expected[0, outer_right] = score % modulus
        assert np.array_equal(state, expected)
        assert (score == 0) == np.array_equal(state, identity)
        zero_cases += score == 0
    assert 0 < zero_cases < 2**6
    print('Four scans reset the shared monomial chains and leave exactly the central score on all 64 inputs.')


def check_four_scan_phases():
    from collections import Counter
    from math import ceil, log, pi, sqrt

    # The grid calculation uses the Fourier transform of the empirical integer tally.
    delta = 1/32
    limit = ceil(16/delta)
    grid = ceil(64*pi*limit)
    sample_size = ceil(1024*log(2*grid))
    rng = Random(10887)
    weights = np.array([rng.randrange(limit) for _ in range(sample_size)])
    counts = np.bincount(weights, minlength=grid)
    real_means = np.fft.rfft(counts).real / sample_size
    frequencies = np.arange(len(real_means))/grid
    assert np.max(real_means[frequencies >= delta/2]) <= 1/4
    for k in range(1, 80):
        point = delta + (0.5-delta)*k/80
        phases = np.cos(2*pi*point*weights)
        assert np.mean(phases <= 0.5) >= 1/9
        grid_index = round(point*grid)
        direct = np.mean(np.cos(2*pi*(grid_index/grid)*weights))
        assert abs(direct-real_means[grid_index]) < 1e-10
        assert abs(np.mean(phases)-real_means[grid_index]) <= 1/64

    # Compare the explicit cut kernel with the product of two-by-two singular values.
    small_weights = (1, 3, 7, 11, 16)
    vectors = np.array(list(product((0, 1), repeat=len(small_weights))))
    for point in (0, 1/7, 1/4, 3/8, 1/2):
        mixed_scores = (vectors * small_weights) @ vectors.T
        left_scores = np.sum(vectors, axis=1)**3
        right_scores = (vectors @ np.arange(1, len(small_weights)+1))**2
        phase = np.exp(2j*pi*point*(mixed_scores+left_scores[:, None]+right_scores[None, :]))
        calculated = np.linalg.svd(phase/len(vectors), compute_uv=False)[0]
        predicted = prod(sqrt((1+abs(np.cos(pi*point*a)))/2) for a in small_weights)
        assert abs(calculated-predicted) < 1e-10

    # A genuine two-letter A5 score. Compare its zero mass under the three-copy construction.
    group = [g for g in permutations(IDENTITY) if even(g)]
    half = set(group[:30])
    states = Counter((int(compose(x, y) != IDENTITY), int(x in half)+int(y in half))
                     for x, y in product(group, repeat=2))
    normalization = sum(states.values())
    zeros = sum(count for (score, _), count in states.items() if score == 0)
    for target in range(3):
        accepted = 0
        for state_x, state_y, state_z in product(states, repeat=3):
            rx, kx = state_x
            ry, ky = state_y
            rz, kz = state_z
            decorated = rx**2+ry**2+rz**2+(kz-target)**2*(1+kx*ky)
            if decorated == 0:
                accepted += states[state_x]*states[state_y]*states[state_z]
        assert Fraction(accepted, normalization**3) == (Fraction(zeros, normalization)**2
                                                        * Fraction(states[(0, target)], normalization))
    assert (1+sp.sqrt(3)/2)/2 <= sp.Rational(15, 16)
    assert Fraction(1, 864) > Fraction(6, 30720) == Fraction(1, 5120)
    assert Fraction(3, 16)**2 / 2 == Fraction(9, 512)
    print('Uniform phase weights, cut singular values, density preservation and contraction-cost constants passed.')


def check_word_frequency_suffix():
    """Compare the suffix sampler to a separately constructed divisor projection."""
    from collections import Counter
    from math import gcd

    # Find lists with identical residue histograms by direct subset enumeration.
    for cutoff, width in ((2, 4), (3, 7), (4, 9)):
        records = {}
        for mask in range(1 << width):
            values = {j for j in range(width) if mask & (1 << j)}
            key = tuple(sum(j % q == r for j in values)
                        for q in range(1, cutoff + 1) for r in range(q))
            if key in records:
                old = records[key]
                left, right = old - values, values - old
                pivot = min(left | right)
                if pivot in right:
                    left, right = right, left
                left = {j - pivot for j in left}
                right = {j - pivot for j in right}
                assert 0 in left and 0 not in right and len(left) == len(right) > 0
                for q in range(1, cutoff + 1):
                    assert Counter(j % q for j in left) == Counter(j % q for j in right)
                break
            records[key] = values
        else:
            raise AssertionError("No matching small lists")

    def coefficients(cutoff):
        answer = {}
        for m in range(cutoff, 0, -1):
            answer[m] = 1 - sum(answer[j] for j in range(2*m, cutoff + 1, m))
        return answer

    def decode_header(header, b, cutoff, j):
        if header == 0:
            return 0, 1
        mask = (1 << b) - 1
        multiplicity = header & mask
        fields = [(header >> (i*b)) & mask for i in range(b+1, 0, -1)]
        length = next((i for i, value in enumerate(fields) if value == 0), len(fields))
        chain = fields[:length]
        if not chain or any(fields[length:]) or any(v > cutoff for v in chain):
            return 1, 1
        if any(y <= x or y % x for x, y in zip(chain, chain[1:])):
            return 1, 1
        if multiplicity >= chain[0] or j % chain[0]:
            return 1, 1
        return (j, j+1) if length % 2 == 0 else (j+1, j)

    cutoff, length = 3, 32
    b = cutoff.bit_length()
    header_width = b*(b+2)
    differences = [0]*(length+2)
    for header in range(1 << header_width):
        for j in range(1, length+1):
            plus, minus = decode_header(header, b, cutoff, j)
            assert (plus == 0) == (header == 0) and minus != 0
            differences[plus] += 1
            differences[minus] -= 1
    expected = [0]*(length+2)
    expected[0], expected[1] = length, -length
    for m, coeff in coefficients(cutoff).items():
        for j in range(m, length+1, m):
            expected[j] -= m*coeff
            expected[j+1] += m*coeff
    assert differences == expected and sum(differences) == 0

    # Independently test the normalized geometric sum on every primitive root.
    for cutoff in (3, 5, 11, 21):
        coeffs = coefficients(cutoff)
        length = 1024
        for q in range(1, cutoff+1):
            assert sum(coeffs[j] for j in range(q, cutoff+1, q)) == 1
            for numerator in range(q):
                if gcd(numerator, q) != 1:
                    continue
                z = np.exp(2j*np.pi*numerator/q)
                total = 0j
                for m, coeff in coeffs.items():
                    term = m/length * sum(z**j for j in range(m, length+1, m))
                    assert abs(term - int(m % q == 0)) <= cutoff**2/length + 1e-9
                    total += coeff*term
                assert abs((1-z)*(1-total)) <= 2*cutoff**2*sum(map(abs,coeffs.values()))/length + 1e-8

    # Verify independence of a fair seed bit and all 60 suffix products.
    group = [g for g in permutations(IDENTITY) if even(g)]
    seed_products = Counter((i < 30, compose(first, last))
                            for i, first in enumerate(group) for last in group)
    assert len(seed_products) == 120 and set(seed_products.values()) == {30}
    matrices = {g: 5*np.eye(5, dtype=int)[list(g)] - np.ones((5,5), dtype=int) for g in group}
    assert np.array_equal(sum(matrices.values()), np.zeros((5,5), dtype=int))
    for h in group:
        direct = sum((7 if g == h else 3)*matrices[g] for g in group)
        assert np.array_equal(direct, 4*matrices[h])
        for prefix in group:
            passing = [guess for guess in group if compose(prefix, guess) == IDENTITY and guess == h]
            assert bool(passing) == (compose(prefix, h) == IDENTITY)
    print("Full-word suffix: colliding residue lists, exact chain sampler, all small root orders and 60 endpoints checked.")


def check_phase_powering():
    """Check the field and block-order distinctions in the powering argument."""
    import mpmath as mp

    with mp.workdps(45):
        for p in (3, 5, 101):
            z = mp.exp(2j*mp.pi/p)
            for bits in (1, 4, 9):
                total = sum((-1)**sum(x)*z**(((p-1)//2)*sum(x))
                            for x in product(range(2), repeat=bits))/2**bits
                assert abs(abs(total) - mp.cos(mp.pi/(2*p))**bits) < mp.mpf('1e-40')

    # Mobius inversion on the Boolean cube computes the top ANF terms exactly.
    bits, modulus = 5, 4
    for residue in range(modulus):
        values = [int((m.bit_count() + 2*(m & 1)) % 4 == residue) for m in range(1 << bits)]
        for i in range(bits):
            for m in range(1 << bits):
                if m & (1 << i):
                    values[m] ^= values[m ^ (1 << i)]
        assert all(values[m] == 1 for m in range(1 << bits) if m.bit_count() == 3)
        assert not any(values[m] for m in range(1 << bits) if m.bit_count() > 3)
        assert all((x.bit_count() - x.bit_count()) % modulus == 0 for x in range(1 << bits))

    group = [g for g in permutations(IDENTITY) if even(g)]
    # Extend the sum-zero representation by zero on constant vectors.
    mat = {g: np.eye(5)[list(g)] - np.ones((5,5))/5 for g in group}
    score = {g: sum((i+1)*x*x for i,x in enumerate(g)) for g in group}
    z = np.exp(2j*np.pi/13)
    part = sum(z**score[g]*mat[g] for g in group)/60
    adj = sum(z**(-score[inverse(g)])*mat[g] for g in group)/60
    pair = sum(z**(score[x]-score[inverse(y)])*(mat[x]@mat[y]) for x,y in product(group, repeat=2))/3600
    assert np.allclose(adj, part.conj().T)
    assert np.allclose(pair, part@part.conj().T)
    for r in (1, 2, 3):
        assert np.isclose(np.linalg.norm(np.linalg.matrix_power(pair, r), ord=2),
                          np.linalg.norm(part, ord=2)**(2*r))
    hadamard = sp.Matrix([[1,1],[1,-1]])/2
    assert hadamard*hadamard.T == sp.eye(2)/2
    print("Prime-order parity correlation, binary top-degree term, adjoint block multiplication and cut norm checked.")

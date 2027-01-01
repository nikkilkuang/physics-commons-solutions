"""Exact finite checks for the complete long-cycle promise and its attempted reductions."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, isqrt, perm, prod
from random import Random

import numpy as np
import sympy as sp


def check_erased_endpoints():
    # Each of four labels is the unique zero on a separate score hyperplane.
    labels = range(4)
    for bound in (1, 2):
        nonzero = [i for i in range(-bound, bound + 1) if i]
        points = []
        for zero in labels:
            for other in product(nonzero, repeat=3):
                point = other[:zero] + (0,) + other[zero:]
                points.append(point)
                cofactors = [prod(point[:v] + point[v + 1:]) for v in labels]
                indicators = [prod(Fraction(j*j - t*t, j*j) for j in range(1, bound + 1))
                              for t in point]
                for weights in (cofactors, indicators):
                    denominator = sum(weights)
                    assert denominator
                    for mask in labels:
                        numerator = sum((-1)**((mask & v).bit_count()) * weights[v] for v in labels)
                        assert numerator == (-1)**((mask & zero).bit_count()) * denominator
                for bit in (1, 2):
                    left = prod(point[v] for v in labels if not (bit & v))
                    right = prod(point[v] for v in labels if bit & v)
                    assert right + left
                    assert right - left == (1 if not (zero & bit) else -1) * (right + left)

        # Independently determine when a numerator vanishing at every rival
        # can first be nonzero on the desired zero hyperplane.
        critical_degree = min(3, 2 * bound)
        for degree in (critical_degree - 1, critical_degree):
            monomials = [indices for size in range(degree + 1)
                         for indices in combinations_with_replacement(labels, size)]
            evaluation = [[prod(point[i] for i in indices) for indices in monomials]
                          for point in points]
            rival_rows = [row for point, row in zip(points, evaluation) if point[0]]
            full_rank = sp.Matrix(evaluation).to_DM().rank()
            rival_rank = sp.Matrix(rival_rows).to_DM().rank()
            assert (full_rank > rival_rank) == (degree == critical_degree)

    # One erasure with affine scores. Check every complemented character on
    # the actual success set, with a denominator of changing sign.
    block_size = 8
    active = [x for x in range(1 << block_size) if x.bit_count() in (4, 5)]
    assert len(active) <= sum(comb(block_size, j) for j in range(block_size // 2 + 2))
    for x in active:
        weight = x.bit_count()
        g0, g1 = weight - 4, weight - 5
        denominator = g1 + g0
        assert denominator
        for mask in range(1 << block_size):
            complement = mask.bit_count() > block_size // 2
            sparse = mask ^ ((1 << block_size) - 1) if complement else mask
            numerator = g1 - g0 if complement else denominator
            assert denominator * (-1)**((x & mask).bit_count()) == numerator * (-1)**((x & sparse).bit_count())

    triples = list(product(labels, repeat=3))
    event = [z for z in triples if z[0] ^ z[1] ^ z[2] == 0]
    assert Fraction(len(event), len(triples)) == Fraction(1, 4)
    for omitted in range(3):
        counts = Counter(z[:omitted] + z[omitted + 1:] for z in event)
        assert len(counts) == 16 and set(counts.values()) == {1}

    # Five blocks and three erasures, with the two supplied outside
    # parities fixed to zero. Count private assignments by block weights.
    width, erased, all_blocks = 4, 3, 5
    t = sp.Symbol("t")
    polynomial = 10*t**3 - 15*t**4 + 6*t**5
    assert sp.expand(sum(comb(5, i)*t**i*(1-t)**(5-i) for i in range(3, 6))) == polynomial
    lifted = [int(polynomial.subs(t, value)) for value in range(width + 2)]
    claims = Counter()
    for weights in product(range(width + 1), repeat=erased):
        truth = tuple(weight % 2 for weight in weights)
        true_claim = sum(lifted[weight + bit] for weight, bit in zip(weights, truth))
        claims[true_claim] += prod(comb(width, weight) for weight in weights)
        assert true_claim % 8 == 0
        for proposal in product(range(2), repeat=erased):
            rival = sum(lifted[weight + bit] for weight, bit in zip(weights, proposal))
            assert (rival == true_claim) == (proposal == truth)
    magnitude = all_blocks * (2 * (width + 1))**5
    assert max(map(abs, claims)) <= magnitude and sum(claims.values()) == 2**(width*erased)
    assert max(claims.values()) * (2*magnitude + 1) >= sum(claims.values())
    for n in (1024, 1536, 2048):
        r, m, k = n**3, 2**(n//2), 2**(n//16)
        h = k.bit_length()
        bound = k * (2*(m+1))**(2*h-1)
        assert r <= k and 32*r < isqrt(m)
        assert 16*(isqrt(m)//32+1)**2 < m//2+1
        assert r//3 > (2*bound+1).bit_length()+1 and 2*3**3 < 4**3
    for r in range(1, 33):
        assert (1 + Fraction(1, 16*r))**r - 1 <= Fraction(1, 15)
    print("Erased-label interpolation, sharp grid degrees, conditional fibers and the dense scalar row checked.")


def check_common_partition_counts():
    # Both predictions depend on the other block. Reduction must decrease
    # total degree even when it increases the degree in that other block.
    field = 5
    blocks = (0b000111, 0b111000)
    predictors = ({8: 1, 16: 1, 1: -1}, {2: 1, 4: 1, 32: -1})

    def value(polynomial, assignment):
        return sum(c*(-1)**((mask & assignment).bit_count()) for mask, c in polynomial.items()) % field

    active = [a for a in range(64)
              if all(value(polynomial, a) == value({block: 1}, a)
                     for block, polynomial in zip(blocks, predictors))]
    assert 1 < len(active) <= sum(comb(3, j) for j in range(3))**2
    for original in range(64):
        reduced = Counter({original: 1})
        while True:
            item = next(((mask, block, polynomial) for mask in reduced
                         for block, polynomial in zip(blocks, predictors)
                         if (mask & block).bit_count() > 2), None)
            if item is None:
                break
            mask, block, polynomial = item
            coeff = reduced.pop(mask)
            for term, weight in polynomial.items():
                smaller = mask ^ block ^ term
                assert smaller.bit_count() < mask.bit_count()
                reduced[smaller] = (reduced[smaller] + coeff*weight) % field
                if not reduced[smaller]:
                    del reduced[smaller]
        assert all(value(reduced, a) == value({original: 1}, a) for a in active)

    # Follow the actual successor map, including the inverse halves.
    k, m, period = 2, 2, 128
    pairs = list(combinations(range(5), 2))
    rng = Random(5557)
    for trial in range(16):
        edges = [(0, 1, 2, 3, 4) for _ in range(period)]
        checks = []
        j = 0
        for pair_index, (left, right) in enumerate(pairs):
            for run in range(k):
                bits = ([trial >> (run*m+i) & 1 for i in range(m)] if pair_index == 0
                        else [rng.randrange(2) for _ in range(m)])
                swap = list(range(5))
                swap[left], swap[right] = swap[right], swap[left]
                checks.append((j+m, left, right, sum(bits) % 2))
                for bit in bits + bits[::-1]:
                    if bit:
                        edges[j] = tuple(swap)
                    j += 1
        for twisted in (False, True):
            edges[-1] = (1, 2, 3, 4, 0) if twisted else (0, 1, 2, 3, 4)
            successor = [5*((layer+1) % period)+edges[layer][h]
                         for layer, h in product(range(period), range(5))]
            assert sorted(cycle_lengths(successor)) == ([5*period] if twisted else [period]*5)
            if not twisted:
                component = {}
                for anchor in range(5):
                    vertex = anchor
                    for _ in range(period):
                        component[vertex] = anchor
                        vertex = successor[vertex]
                    assert vertex == anchor
                assert all(component[5*j+left] == (right if odd else left)
                           and component[5*j+right] == (left if odd else right)
                           for j, left, right, odd in checks)

    counts = (0, -2, 3*5, 0, -7*11)
    magnitude_bits = max(abs(v).bit_length() for v in counts)
    limit = 16*(len(counts)*magnitude_bits+2)**2
    p = next(p for p in sp.primerange(3, limit+1) if all(v % p for v in counts if v))
    assert all((1-2*pow(v, p-1, p)) % p == (1 if v == 0 else p-1) for v in counts)
    for n in (2048, 4096):
        blocks_per_pair, width = 2**(n//16), 2**(n//2)
        d, b, w = n**2, n**3, n**4
        prime_bound = 16*(b*blocks_per_pair+2)**2
        assert 20*blocks_per_pair*width < 2**n
        assert (4*(d*prime_bound+2))**2 < width//2+1
        assert blocks_per_pair//3 > w+(20*prime_bound).bit_length()
    print("Parity monomial reductions, five-strand component recovery, common primes and the parameter bounds passed.")


def check_common_partition_signs():
    # Check the common row scaling against all character columns, with both
    # denominators varying across active inputs and one crossing blocks.
    width = 3
    blocks = (7, 56)

    def character(assignment, positions):
        return (-1)**((assignment & positions).bit_count())

    rows = [x for x in range(64) if character(x, blocks[0]) == character(x, 8)
            and character(x, blocks[1]) == character(x, 1)]
    exact = np.array([[character(x, subset) for subset in range(64)] for x in rows])
    assert np.array_equal(exact @ exact.T, 64*np.eye(len(rows), dtype=int))
    for x in rows:
        numerators = (255*character(x, 8), 255*character(x, 1))
        denominators = (256+character(x, 1), 256+character(x, 16))
        for subset in range(64):
            complement = [j for j, block in enumerate(blocks)
                          if (subset & block).bit_count() > width/2]
            low = subset
            for j in complement:
                low ^= blocks[j]
            factors = [numerators[j] if j in complement else denominators[j] for j in range(2)]
            scaled = Fraction(character(x, low)*prod(factors), prod(denominators))
            direct = character(x, low)*prod(Fraction(numerators[j], denominators[j]) for j in complement)
            assert direct == scaled
            assert abs(scaled-character(x, subset)) < Fraction(1, 8)
    for k, width in ((2, 4), (3, 5), (4, 3)):
        h = k.bit_length()
        def lifted(t):
            return sum(comb(2*h-1, i)*t**i*(1-t)**(2*h-1-i) for i in range(h, 2*h))

        values = [lifted(t) for t in range(width+2)]
        for weights in product(range(width+1), repeat=k):
            for proposed in product(range(2), repeat=k):
                residue = sum(values[t+y] for t, y in zip(weights, proposed)) % (2**h)
                assert residue == sum(t % 2 != y for t, y in zip(weights, proposed))
    for n in (1024, 2048):
        k, width = 2**(n//16), 2**(n//2)
        l, d, b = (16*k-1).bit_length(), n**2, n**3
        e = 2*l*(b+3)*d
        assert 9**l >= 16*k
        assert (4*(k*e+2))**2 < width//2+1
    print("Common-denominator character columns, Walsh row orthogonality and supplied parity-list verification passed.")


def check_cycle_preparation():
    # Conditional edge moments with one freely reassigned, separated anchor.
    period = 8
    points = list(product(range(period), range(5)))
    for other_anchors in (((3, 0), (4, 0), (5, 1)), ((3, 0), (4, 0))):
        histograms = []
        for cycle in range(5):
            anchors = ((0, cycle), *other_anchors)
            free = [v for v in points if v not in anchors]
            counts = Counter()
            for pair in permutations(free, 2):
                placement = anchors + pair
                index = {v: i for i, v in enumerate(placement)}
                edges = []
                for i, (j, h) in enumerate(placement):
                    head = ((j + 1) % period, h)
                    if head in index:
                        edges.append((i, index[head]))
                for degree in (0, 1, 2):
                    counts.update(combinations(edges, degree))
            histograms.append(counts)
        assert all(hist == histograms[0] for hist in histograms)

    # A one-query phase depends on the edge from named vertex 2 to 0.
    # Symmetry of the fixed cycles permits assigning name 0 to (0,0).
    period = 12
    points = list(product(range(period), range(5)))
    for power in (1, 2):
        degree = 2 * power
        isolated_sum = total = evaluated = 0
        tests = list(product(list(product(range(2), repeat=2)), repeat=power))
        for p1, p2 in permutations(points[1:], 2):
            loc = (points[0], p1, p2)
            phase = -1 if p2 == (period - 1, 0) else 1
            # One summand is scaled by 10N to keep arithmetic integral.
            evaluated += (8 + 2 * phase * (5 * int(p1[1] == 0) - 1)) ** power
            for pairs in tests:
                coords = [loc[i][0] for pair in pairs for i in pair]
                isolated = any(all(i == j or min(abs(t - s), period - abs(t - s)) > degree
                                   for j, s in enumerate(coords))
                               for i, t in enumerate(coords))
                term = prod(phase ** (u + v) * (5 * int(loc[u][1] == loc[v][1]) - 1)
                            for u, v in pairs)
                total += term
                isolated_sum += int(isolated) * term
        assert total == evaluated and isolated_sum == 0

    # Count the surviving pairs in all rows and columns of the small time table.
    for period, power, radius in ((13, 1, 2), (9, 2, 0), (5, 3, 1)):
        tuples = list(product(range(period), repeat=power))
        rows = Counter()
        cols = Counter()
        for left, right in product(tuples, repeat=2):
            times = left + right
            if all(any(i != j and min(abs(t - s), period - abs(t - s)) <= radius
                       for j, s in enumerate(times)) for i, t in enumerate(times)):
                rows[left] += 1
                cols[right] += 1
        assert rows == cols
        assert max(rows.values()) ** 2 <= (period * (2 * power) ** 2 * (2 * radius + 1)) ** power

    print("Conditioned anchor moments, cancellation in the prepared-state overlap and surviving tuple counts checked.")


def check_preparation_thresholds():
    for n in (1, 2, 3):
        period = 2 ** n
        valid, dim = 5 * period, 8 * period
        names = list(range(valid))
        Random(n).shuffle(names)
        components = np.zeros((dim, 5))
        reject = np.diag([0.] * valid + [0.25] * (dim - valid))
        reject[:valid, :valid] += 1 / (4 * dim)
        for cycle in range(5):
            block = names[cycle * period:(cycle + 1) * period]
            components[block, cycle] = 1 / np.sqrt(period)
            for u, v in zip(block, block[1:] + block[:1]):
                edge = np.zeros(dim)
                edge[u], edge[v] = 1, -1
                reject += np.outer(edge, edge) / (8 * dim ** 2)
        projector = components @ (np.eye(5) - np.ones((5, 5)) / 5) @ components.T
        assert np.linalg.norm(reject @ projector) < 1e-12
        residual = reject - (np.eye(dim) - projector) / (4 * dim ** 2 * period ** 2)
        assert np.linalg.eigvalsh(residual)[0] >= -1e-12
        for u in names:
            assert reject[u, u] == float(Fraction(1, 4 * dim) + Fraction(1, 4 * dim ** 2))
        assert reject[valid, valid] == 0.25
        assert Fraction(1, 8 * dim ** 2 * period ** 2) == Fraction(1, 2 ** (4 * n + 9))

    for bits in (4, 8, 12, 16):
        t = sp.symbols('t')
        den = 1 + bits ** 2 * (t - bits // 2) ** 2
        totals = []
        for parity in (0, 1):
            weights = range(parity, bits + 1, 2)
            den_sum = sum(comb(bits, i) * int(den.subs(t, i)) for i in weights)
            ratio_sum = sum(Fraction(comb(bits, i), int(den.subs(t, i))) for i in weights)
            totals.append((den_sum, ratio_sum))
        assert totals[0][0] == totals[1][0] and totals[0][1] > totals[1][1]
        assert 2 * comb(bits, bits // 2) * (bits + 1) >= 2 ** (bits + 1)

    n = 600
    tests, degree, witness_bits = 2 ** (n // 6), n ** 3, n ** 8
    assert 4 * tests * degree + 1 <= 2 ** n and tests > witness_bits
    assert (40 * tests) ** 2 * (4 * tests * degree + 1) <= 2 ** n
    print("Cycle preparation energy, affine thresholds and the two rational parity averages checked.")


def check_cycle_congruences():
    for bits in range(81):
        limit = 2 * bits + 4
        powers = []
        for prime in sp.primerange(2, limit + 1):
            power = prime
            while power * prime <= limit:
                power *= prime
            powers.append(power)
        modulus = prod(powers)
        central = comb(limit, limit // 2)
        assert modulus % central == 0 and central > 2 ** bits
        if bits <= 16:
            squarefree_limit = 16 * (bits + 1) ** 2
            assert prod(sp.primerange(2, squarefree_limit + 1)) > 2 ** bits
        if bits <= 8:
            for value in range(-2 ** bits, 2 ** bits + 1):
                assert all(value % power == 0 for power in powers) == (value == 0)

    # Build each physical table. Its labels are permuted before checking cycles.
    for period in (2, 4, 8):
        labels = list(range(5 * period))
        Random(121 + period).shuffle(labels)
        for parity_encoding in (False, True):
            slots = period // 2 if parity_encoding else period
            for choices in product((0, 1), repeat=slots):
                table = [-1] * len(labels)
                for layer in range(period):
                    for h in range(5):
                        head_h = h
                        if choices[layer % slots]:
                            if parity_encoding:
                                head_h = -h if layer < slots else 1 - h
                            else:
                                head_h = h + 1
                        tail = labels[5 * layer + h]
                        table[tail] = labels[5 * ((layer + 1) % period) + head_h % 5]
                yes = sum(choices) % (2 if parity_encoding else 5) == 0
                assert cycle_lengths(table) == ([period] * 5 if yes else [5 * period])

    # Independently check the support obstruction by row reduction over finite fields.
    from sympy.polys.matrices import DomainMatrix
    for prime, weight_mod in ((2, 5), (3, 5), (5, 2), (7, 5)):
        for slots in range(2, 8):
            monomials = [s for d in range((slots - 1) // 2 + 1)
                         for s in combinations(range(slots), d)]
            data = [[int(all(word[i] for i in support)) for support in monomials]
                    for word in product((0, 1), repeat=slots) if sum(word) % weight_mod]
            matrix = DomainMatrix.from_list(data, sp.GF(prime))
            assert matrix.rank() == len(monomials)
    print("The exact congruence normalization, both cycle restrictions and the single-characteristic support bound checked.")


def check_cycle_density():
    # Degree-d threshold rows, including ties and label-dependent coefficients.
    for slots in (4, 8, 12):
        masks = range(1 << slots)
        half = 1 << (slots - 1)
        for degree in range(1, min(5, slots)):
            cutoff = (slots - degree - 1) // 2
            deficit = half - sum(comb(slots, j) for j in range(cutoff + 1))
            assert deficit ** 2 * (2 * slots) <= (2 * (degree + 1) * half) ** 2
            center = slots // 2
            scores = [
                [prod(mask.bit_count() - center + i for i in range(degree)) for mask in masks],
                [sum((-1) ** j * (j + 2) * int(mask & support == support)
                     for j, support in enumerate((1 << i) - 1 for i in range(degree + 1)))
                 + (mask >> (slots - 1)) for mask in masks],
            ]
            for values in scores:
                for threshold in set(values):
                    difference = sum((-1) ** mask.bit_count() for mask in masks
                                     if values[mask] >= threshold)
                    assert abs(difference) <= deficit

    # Exact random conjugation for two named vertices, via their ordered preimages.
    period, slots = 8, 4
    histograms = [[], []]
    for choice in product((0, 1), repeat=slots):
        successor = []
        for j, h in product(range(period), range(5)):
            moved = (-h if j < slots else 1 - h) if choice[j % slots] else h
            successor.append(5 * ((j + 1) % period) + moved % 5)
        histogram = Counter(2 * int(successor[u] == v) - int(successor[v] == u)
                            for u, v in permutations(range(5 * period), 2))
        histograms[sum(choice) % 2].append(histogram)
    for parity, group in enumerate(histograms):
        step = 1 if parity else 5
        canonical = [(u + step) % (5 * period) for u in range(5 * period)]
        direct = Counter(2 * int(canonical[u] == v) - int(canonical[v] == u)
                         for u, v in permutations(range(5 * period), 2))
        assert all(histogram == direct for histogram in group)

    # Check the comparison of rare modular events with integer counts on both halves.
    slots = 12
    half = 1 << (slots - 1)
    for prime, degree in ((3, 1), (5, 1), (3, 2)):
        cutoff = slots // 2 - 1 - (prime - 1) * degree
        dimension = sum(comb(slots, j) for j in range(cutoff + 1))
        for seed in range(4):
            counts = [0, 0]
            for mask in range(1 << slots):
                value = sum((seed + j) * (1 if mask & (1 << j) else 0) for j in range(slots))
                if degree == 2:
                    value += (mask & (mask >> 1)).bit_count()
                if (value - seed) % prime == 0:
                    counts[mask.bit_count() % 2] += 1
            assert half * counts[1] >= dimension * counts[0]

    # The weighted-prime step follows by multiplying pointwise divisors and
    # comparing divisibility counts. Weight polynomials permit exact binomial sums.
    slots = 2048
    primes = (3, 5, 7, 11)
    center = slots // 2
    yes_zeros = comb(slots, center)
    for prime in primes:
        cutoff = center - prime
        dimension = sum(comb(slots, j) for j in range(cutoff + 1))
        no_divisible = sum(comb(slots, weight) for weight in range(1, slots, 2)
                           if (weight - center) % prime == 0)
        assert 2 * dimension >= 1 << (slots - 1)
        assert 2 * no_divisible >= yes_zeros
    for weight in range(1, slots, 2):
        value = abs(weight - center)
        assert prod(p for p in primes if value % p == 0) <= value <= center
    limit = 64
    outputs = [max(p ** i for i in range(1, 7) if p ** i <= limit) for p in primes]
    for p in primes:
        power = p
        while power <= limit:
            assert sum(out % power == 0 for out in outputs) == 1
            power *= p
    assert 0 not in outputs
    print("Parity threshold deficit, conjugation averages, odd-prime density and scalar divisibility marginals checked.")


def check_common_cycle_slice():
    def table(rotations, reflections):
        maps = ([(1, 1 if bit else 0) for bit in rotations]
                + [(-1, 0) if bit else (1, 0) for bit in reflections]
                + [(-1, 1) if bit else (1, 0) for bit in reflections])
        return [5 * ((i + 1) % len(maps)) + (slope * h + shift) % 5
                for i, (slope, shift) in enumerate(maps) for h in range(5)]

    def score(successor, k, m, u, v):
        period = k + 2 * m
        x = [successor[5 * j] == 5 * ((j + 1) % period) + 1 for j in range(k)]
        y = [successor[5 * j + 1] == 5 * ((j + 1) % period) + 4 for j in range(k, k + m)]
        errors = sum(a != b for a, b in zip(successor, table(x, y)))
        return (k + 1) * (m + 1) * errors + sum(x) - u + (k + 1) * (sum(y) - v)

    # Actual permutations on 80 vertices; also perturb inputs outside the slice.
    k, m = 8, 4
    u, v = 5 * (k // 10), m // 2
    zeros = 0
    for x in product((0, 1), repeat=k):
        for y in product((0, 1), repeat=m):
            successor = table(x, y)
            g = score(successor, k, m, u, v)
            yes = (sum(x) + sum(y) % 2) % 5 == 0
            assert cycle_lengths(successor) == ([16] * 5 if yes else [80])
            assert (g == 0) == (sum(x) == u and sum(y) == v)
            zeros += g == 0
            if g == 0:
                assert yes
                for a, b in ((0, 1), (10, 47), (70, 79)):
                    changed = successor.copy()
                    changed[a], changed[b] = changed[b], changed[a]
                    assert score(changed, k, m, u, v) > 0
    assert zeros == comb(k, u) * comb(m, v)

    # A single physical NO center for each odd radius. Average the endpoint
    # counts of the label-dependent event P(0)=1 over its ordered preimages.
    parity_bits = 4
    center_bits = [1, 0, 0, 0]
    center = table([], center_bits)
    for radius in (1, 3):
        endpoints = []
        for positions in combinations(range(parity_bits), radius):
            bits = [bit ^ (j in positions) for j, bit in enumerate(center_bits)]
            successor = table([], bits)
            endpoints.append(tuple(successor))
            assert sum(a != b for a, b in zip(center, successor)) == 8 * radius
            assert cycle_lengths(successor) == [8] * 5
        assert len(set(endpoints)) == comb(parity_bits, radius)
        counts = [sum(p[a] == b for p in endpoints) for a, b in permutations(range(len(center)), 2)]
        mean = Fraction(sum(counts), len(counts))
        assert mean == Fraction(len(endpoints), len(center) - 1) and max(counts) >= mean

    for n in range(4, 13):
        m = 2 ** (n - 2)
        k, v = 2 * m, m // 2
        u = 5 * (k // 10)
        for modulus in range(1, k - u + 1):
            s, t = ((u + modulus, v) if modulus % 5 else
                    (u + (-k - 1) % modulus, v + 1))
            g = s - u + (k + 1) * (t - v)
            assert 0 <= s <= k and 0 <= t <= m
            assert (s + t % 2) % 5 and g != 0 and g % modulus == 0
        for r in range(1, isqrt(m // 4) + 1, 2):
            a = r // 2
            good = comb(v + 1, a + 1) * comb(m - v - 1, a)
            assert 2 * (r + 1) * good >= comb(m, r)
            if m <= 64:
                positive = set(range(v + 1))
                enumerated = sum(len(positive.intersection(cut)) == a + 1
                                 for cut in combinations(range(m), r))
                assert enumerated == good
    print("Common-center edge counts, canonical mixed-slice zeros, simultaneous modulus collisions and local fractions checked.")


def check_dihedral_slice():
    group = list(product((-1, 1), range(5)))
    rng = Random(712)
    for n in (2, 4, 5):
        period, precision = 2 ** n, n + 4
        ring = 2 ** precision
        parity_lift = [
            sum(comb(2 * precision - 1, h) * z ** h * (1 - z) ** (2 * precision - 1 - h)
                for h in range(precision, 2 * precision)) for z in range(period + 1)
        ]
        words = (product(group, repeat=period) if n == 2 else
                 (tuple(rng.choice(group) for _ in range(period)) for _ in range(200)))
        for word in words:
            image = list(range(5))
            for multiplier, shift in word:
                image = [(multiplier * h + shift) % 5 for h in image]
            counts = [sum(multiplier < 0 for multiplier, _ in word[i + 1:]) for i in range(period)]
            direct = sum(shift * (-1) ** k for (_, shift), k in zip(word, counts))
            lifted = sum(shift * (1 - 2 * parity_lift[k]) for (_, shift), k in zip(word, counts))
            recovered = (lifted + ring // 2) % ring - ring // 2
            assert direct == recovered and recovered % 5 == image[0]
            if prod(multiplier for multiplier, _ in word) == 1:
                assert (recovered % 5 == 0) == (image == list(range(5)))
    print("Affine return maps and exact signed-suffix residue verifier checked for every four-letter dihedral word.")


def cycle_lengths(successor):
    unseen = set(range(len(successor)))
    lengths = []
    while unseen:
        point = next(iter(unseen))
        length = 0
        while point in unseen:
            unseen.remove(point)
            length += 1
            point = successor[point]
        lengths.append(length)
    return sorted(lengths)


def check_cycle_moments():
    # Compare the full edge-monomial distributions of two small conjugacy classes.
    classes = ([6], [3, 3])
    perms = [[], []]
    histograms = [[Counter() for _ in range(4)] for _ in classes]
    for successor in permutations(range(6)):
        lengths = cycle_lengths(successor)
        if lengths in classes:
            idx = classes.index(lengths)
            perms[idx].append(successor)
            for j in range(4):
                histograms[idx][j].update(combinations(enumerate(successor), j))
    for j in range(3):
        assert set(histograms[0][j]) == set(histograms[1][j])
        assert all(histograms[0][j][edges]*len(perms[1]) == count*len(perms[0])
                   for edges, count in histograms[1][j].items())
    short_cycle = ((0, 1), (1, 2), (2, 0))
    assert histograms[0][3][short_cycle] == 0 < histograms[1][3][short_cycle]

    # At the actual ratio of five to one, embed each possible small path shape.
    n, d = 4, 20
    shapes = ((1,), (2,), (1, 1), (3,), (2, 1), (1, 1, 1))
    for shape in shapes:
        counts = []
        for period in (n, d):
            count = 0
            for starts in product(range(d), repeat=len(shape)):
                vertices = [start//period*period+(start+j) % period
                            for start, length in zip(starts, shape)
                            for j in range(length+1)]
                count += len(vertices) == len(set(vertices))
            counts.append(count)
        assert counts[0] == counts[1]

        vertex_count = sum(shape)+len(shape)
        eligible = 0
        for initial_layers in product(range(n), repeat=len(shape)):
            slots = Counter((layer+j) % n for layer, length in zip(initial_layers, shape)
                            for j in range(length+1))
            state_choices = 1
            for load in slots.values():
                state_choices *= perm(5, load)
            eligible += state_choices
        prob = Fraction(eligible, perm(d, vertex_count))
        assert prob <= Fraction(5, d-2*sum(shape))**sum(shape)

    # Check the layered adjacency reduction and the degree cutoff on the hidden increments.
    for n in (2, 3, 4, 5):
        projections = [[Counter() for _ in range(n)] for _ in range(2)]
        levels = [Counter(), Counter()]
        for increments in product(range(5), repeat=n):
            b = sum(increments) % 5
            if b > 1:
                continue
            successor = [5*((i+1) % n)+(s+increments[i]) % 5
                         for i, s in product(range(n), range(5))]
            assert cycle_lengths(successor) == ([n]*5 if b == 0 else [5*n])
            levels[b][sum(increments)] += 1
            for j in range(n):
                projections[b][j][increments[:j]+increments[j+1:]] += 1
        assert projections[0] == projections[1]
        assert all(set(hist.values()) == {1} for hist in projections[0])
        assert max(levels[0].values())*(4*n+1) >= sum(levels[0].values())
        assert set(levels[0]).isdisjoint(levels[1])
    print("Long-cycle orbit moments, their first cycle obstruction, sparse path counts and hidden increments checked.")


def check_cycle_filters():
    z, u = sp.symbols("z u", positive=True)
    ratio = (z+1)/(z-1)
    assert sp.factor((ratio+1/ratio)/2-(z**2+1)/(z**2-1)) == 0
    assert sp.factor(sp.diff(sp.log((1+u)/(1-u)), u)-2/(1-u**2)) == 0
    for k in range(6):
        for bound in range(2, 24):
            endpoint = sp.chebyshevt(k, sp.Rational(bound+1, bound-1))
            assert endpoint >= 1
            for value in range(1, bound+1):
                argument = sp.Rational(bound+1-2*value, bound-1)
                assert abs(sp.chebyshevt(k, argument)) <= 1

    # Enumerate independent component embeddings, then impose the observed disjointness.
    cycles, period = 2, 5
    d = cycles*period
    shape = (2, 1, 0)
    marked = (1, 1, 0)
    targets = (0, 2, 4)
    fixed_hits = injective = compatible = 0
    for starts in product(range(d), repeat=len(shape)):
        vertices = [(start//period, (start+j) % period)
                    for start, length in zip(starts, shape) for j in range(length+1)]
        offsets = [(start//period, (target-start-shift) % period)
                   for start, shift, target in zip(starts, marked, targets)]
        fixed_hits += all(offset == (0, 2)[cycle] for cycle, offset in offsets)
        if len(set(vertices)) == len(vertices):
            injective += 1
            compatible += all(c != c2 or a == a2
                              for (c, a), (c2, a2) in combinations(offsets, 2))
    assert fixed_hits == cycles**len(shape)
    assert Fraction(compatible, injective) <= Fraction(period**cycles * fixed_hits, injective)
    for n in range(3, 151):
        length = 2**n
        for queries in (1, 2, n, n*n):
            k = isqrt(length)//(10*(queries+1))
            if k < 2:
                continue
            t = k*queries
            named = 2*t+k
            assert k*(t+1) <= length
            assert 25*named*named <= length
            assert named*(named-1) < 5*length

    # A fixed collection of relabeled edit pairs suffices to check every two-entry screen here.
    period, d = 2, 10
    single = [(i+1) % d for i in range(d)]
    five = [i//period*period+(i+1) % period for i in range(d)]
    assert cycle_lengths(single) == [d] and cycle_lengths(five) == [period]*5
    changes = [(i, v) for i in range(d) if single[i] != five[i] for v in (single[i], five[i])]
    assert len(set(changes)) == 10 and all(i != j for i, j in changes)
    rng = Random(5557)
    renamed = []
    for _ in range(100):
        labels = list(range(d))
        rng.shuffle(labels)
        renamed.append({(labels[i], labels[j]) for i, j in changes})
    entries = [(i, j) for i in range(d) for j in range(d) if i != j]
    for first, second in combinations(entries, 2):
        assert any(first not in table and second not in table for table in renamed)
    print("Cycle score filters, marked path embeddings, layer spacing and every two-edge screen checked.")


def check_cycle_stabilizers():
    identity = tuple(range(5))

    def odd(order):
        return sum(left > right for left, right in combinations(order, 2)) % 2

    def compose(left, right):
        return tuple(left[point] for point in right)

    def invert(order):
        return tuple(order.index(point) for point in range(len(order)))

    group = [p for p in permutations(identity) if not odd(p)]
    assert group[0] == identity and len(group) == 60
    commutators = {compose(compose(g, h), compose(invert(g), invert(h)))
                   for g, h in product(group, repeat=2)}
    three_cycles = [g for g in group if cycle_lengths(g) == [1, 1, 3]]
    assert len(three_cycles) == 20 and set(three_cycles) <= commutators

    # One diagonal factor and one independent factor, then just a cyclic subgroup.
    generator = three_cycles[0]
    cyclic_ids = [group.index(p) for p in (identity, generator, compose(generator, generator))]
    for last in (range(60), cyclic_ids):
        subgroup = [(i, i, j) for i in range(60) for j in last]
        forward = [{g[i] for g in subgroup if not any(g[:i])} for i in range(3)]
        reverse = [{g[i] for g in subgroup if not any(g[i+1:])} for i in range(3)]
        for kernels in (forward, reverse):
            assert len(subgroup) == len(kernels[0])*len(kernels[1])*len(kernels[2])
        for i in range(3):
            isolated = {g[i] for g in subgroup if not any(g[:i]+g[i+1:])}
            assert len(forward[i]) < 60 or len(reverse[i]) < 60 or len(isolated) == 60

    # Reverse conjugator parity by swapping two labels outside a named monomial.
    successor = (1, 2, 3, 0, 5, 6, 7, 4)
    records = [Counter(), Counter()]
    for suffix in permutations(range(2, 8)):
        relabel = (0, 1, *suffix)
        edges = [(relabel[i], relabel[j]) for i, j in enumerate(successor)]
        records[odd(suffix)].update(tuple(sorted(pair)) for pair in combinations(edges, 2))
    assert records[0] == records[1]
    print("Disjoint alternating-group factors, both coordinate orders and parity of anchored relabelings checked.")


def check_anchored_cycle_splice():
    period = 32
    dimension = 5*period
    five = tuple(i//period*period+(i+1) % period for i in range(dimension))
    one = list(five)
    tails = [i*period+period//2 for i in range(5)]
    for j, tail in enumerate(tails):
        one[tail] = five[tails[(j+1) % len(tails)]]
    assert cycle_lengths(five) == [period]*5
    assert cycle_lengths(one) == [dimension]

    def embedding_count(pattern, anchors, successor):
        free_sources = sorted({u for u, _ in pattern}-set(anchors))
        count = 0
        for images in permutations(range(dimension), len(free_sources)):
            mapping = dict(zip(anchors, anchors))
            mapping.update(zip(free_sources, images))
            compatible = True
            for u, v in pattern:
                image_v = successor[mapping[u]]
                if mapping.setdefault(v, image_v) != image_v:
                    compatible = False
                    break
            if compatible and len(set(mapping.values())) == len(mapping):
                count += 1
        return count

    for anchors in ((0, 1), (0, period+1)):
        a, b = anchors
        p, q, r, s = range(4, 8)
        patterns = [((a, b),), ((a, p), (p, b)), ((p, a), (q, b)), ((p, a), (p, b)),
                    ((p, q), (r, s)), ((p, q), (q, p)), ((a, p), (p, q), (q, r)),
                    ((p, a), (a, q), (q, b)), ((a, b), (b, p), (q, r))]
        for pattern in patterns:
            assert embedding_count(pattern, anchors, five) == embedding_count(pattern, anchors, one)
        for successor in (five, one):
            inverse = tuple(successor.index(i) for i in range(dimension))
            for anchor in anchors:
                ball = {anchor}
                for _ in range(3):
                    ball |= {successor[i] for i in ball} | {inverse[i] for i in ball}
                assert ball.isdisjoint(tails)
    print("Anchored edge embeddings of the spliced five-cycle and one-cycle tables agree in the finite checks.")


def check_symmetric_cycle_verifier():
    variables = sp.symbols("a:5")
    mean = sum(variables)/5
    assert sp.expand(sum((a-b)**2 for a, b in product(variables, repeat=2))
                     -10*sum((a-mean)**2 for a in variables)) == 0
    for n in range(1, 5):
        period = 2**n
        dimension, padded = 5*period, 8*period
        assert Fraction(1, 4*padded*padded*dimension*dimension) >= Fraction(1, 2**(4*n+14))
        for cycles in (1, 5):
            length = dimension//cycles
            matrix = np.zeros((padded, padded))
            matrix[:dimension, :dimension] = 1/(4*padded)
            matrix[dimension:, dimension:] = np.eye(padded-dimension)/4
            for u in range(dimension):
                v = (u//length)*length+(u+1) % length
                difference = np.zeros(padded)
                difference[u], difference[v] = 1, -1
                matrix += np.outer(difference, difference)/(8*padded*padded)
            eigenvalues = np.linalg.eigvalsh(matrix)
            if cycles == 1:
                assert eigenvalues[0] > 1/(4*padded*padded*dimension*dimension)
            else:
                assert max(abs(eigenvalues[:4])) < 1e-12
                assert eigenvalues[4] > 1/(4*padded*padded*dimension*dimension)
    print("One-query symmetric cycle verifier, endpoint-free energy bound and promised nullspaces checked.")


def check_exact_cycle_cover():
    rng = Random(5557)
    for period, degree in ((2, 1), (4, 1), (4, 2), (4, 3), (8, 3), (8, 5), (8, 7)):
        dimension = 5*period
        size = (period+degree-1)//degree
        five = tuple(i//period*period+(i+1) % period for i in range(dimension))
        single = tuple((i+1) % dimension for i in range(dimension))

        def missed_anchors(anchors, successor):
            misses = 0
            for vertex in anchors:
                for _ in range(degree):
                    vertex = successor[vertex]
                    if vertex in anchors:
                        break
                else:
                    misses += 1
            return misses

        yes_sets = 0
        total_sets = 0
        for subset in combinations(range(dimension), size):
            anchors = set(subset)
            yes_sets += missed_anchors(anchors, five) == 0
            assert missed_anchors(anchors, single) > 0
            total_sets += 1
        assert yes_sets > 0 and total_sets == comb(dimension, size)
        assert 1 <= size <= dimension//4 and (size-1)*degree < period <= size*degree

        # Compute the same polynomial as a sum of all walks through the complement.
        for _ in range(12):
            anchors = sorted(rng.sample(range(dimension), size))
            unmarked = sorted(set(range(dimension))-set(anchors))
            for successor in (five, single):
                adjacency = np.eye(dimension, dtype=int)[list(successor)]
                inside = adjacency[np.ix_(unmarked, unmarked)]
                entrance = adjacency[np.ix_(anchors, unmarked)]
                tally = (entrance @ np.linalg.matrix_power(inside, degree-1)).sum()
                assert tally == missed_anchors(set(anchors), successor)

        # Cut at an anchor itself when its following gap is long. Only relations
        # between anchors need to survive. The neighbor of that anchor can change.
        for _ in range(40):
            anchors = set(rng.sample(range(dimension), size-1))
            tails = []
            for start in range(0, dimension, period):
                marked = sorted(v for v in anchors if start <= v < start+period)
                if not marked:
                    tails.append(start)
                    continue
                after = marked[1:]+[marked[0]+period]
                tails.append(next(a for a, b in zip(marked, after) if b-a > degree))
            spliced = list(five)
            for j, tail in enumerate(tails):
                spliced[tail] = five[tails[(j+1) % len(tails)]]
            assert cycle_lengths(spliced) == [dimension]
            for anchor in anchors:
                old = new = anchor
                for _ in range(degree):
                    old, new = five[old], spliced[new]
                    assert (old if old in anchors else None) == (new if new in anchors else None)

    # At N=2 the five cycles are matchings. Count all distinct degree-one success sets.
    def matchings(labels):
        if not labels:
            yield ()
            return
        first, *rest = labels
        for other in rest:
            for pairing in matchings([v for v in rest if v != other]):
                yield ((first, other),)+pairing

    edges = list(combinations(range(10), 2))
    successful = {edge: set() for edge in edges}
    for index, pairs in enumerate(matchings(range(10))):
        for edge in pairs:
            successful[edge].add(index)
    assert len({frozenset(row) for row in successful.values()}) == comb(10, 2)
    assert all(len(row) == 105 for row in successful.values())
    print("Sharp closed-cover count, anchored gap splices and exact walk-score expansion checked.")


def check_cycle_edits():
    # Enumerate both directions of the five-tail operation on one fixed five-cycle table.
    period, dimension = 2, 10
    five = tuple(i ^ 1 for i in range(dimension))
    joined = set()
    for phases in product(range(period), repeat=5):
        for suffix in permutations(range(1, 5)):
            blocks = (0, *suffix)
            tails = [period*j+phases[j] for j in blocks]
            successor = list(five)
            for a, b in zip(tails, tails[1:]+tails[:1]):
                successor[a] = five[b]
            joined.add(tuple(successor))
    assert len(joined) == 24*period**5
    for successor in joined:
        order = [0]
        while successor[order[-1]] != 0:
            order.append(successor[order[-1]])
        assert len(order) == dimension
        splits = []
        for phase in range(period):
            tails = order[phase::period]
            split = list(successor)
            for i, v in enumerate(tails):
                split[v] = successor[tails[i-1]]
            assert cycle_lengths(split) == [period]*5
            splits.append(tuple(split))
        assert five in splits and len(set(splits)) == period
        assert sum(a != b for a, b in zip(*splits)) == 10
    for period in (2, 4, 8):
        for bits in product((0, 1), repeat=period):
            successor = [5*((i+1) % period)+(a+(i == period-1)-bits[i]) % 5
                         for i, a in product(range(period), range(5))]
            assert cycle_lengths(successor) == ([period]*5 if sum(bits) % 5 == 1 else [5*period])

    # Digit tallies separate every pair of nearby permutations. Perturbing any
    # unchanged contribution to the genuine score leaves the local reply unchanged.
    dimension = 5
    tables = list(permutations(range(dimension)))
    for radius in (2, 3):
        widths = [((dimension**2)**h).bit_length() for h in range(1, radius+1)]
        def digits(u, v):
            edge_id = 1+u*dimension+v
            return tuple((edge_id**h >> j) & 1 for h, width in enumerate(widths, 1) for j in range(width))
        names = [list(map(digits, range(dimension), table)) for table in tables]
        tallies = [tuple(map(sum, zip(*rows))) for rows in names]
        for i, j in combinations(range(len(tables)), 2):
            changed = [u for u in range(dimension) if tables[i][u] != tables[j][u]]
            delta = tuple(b-a for a, b in zip(tallies[i], tallies[j]))
            assert max(map(abs, delta)) <= len(changed)
            if len(changed) > radius:
                continue
            assert any(delta)
            local = [sum(names[j][u][k]-names[i][u][k] for u in changed) for k in range(len(delta))]
            assert tuple(local) == delta
            mask = prod(ell**2-value**2 for value in delta for ell in range(1, radius+1))
            assert mask == 0 and mask**2*(i+j+1)+sum(x*x for x in delta) == sum(x*x for x in local)
    print("Five-tail changes, simultaneous modular edits and numerical score isolation checked.")


def check_cycle_interpolation():
    rng = Random(105557)

    def compose(left, right):
        return tuple(left[v] for v in right)

    def inverse(order):
        return tuple(order.index(i) for i in range(len(order)))

    def reflections(permutation):
        left, right, visited = [], [], set()
        for v in range(len(permutation)):
            if v in visited:
                continue
            points = []
            while v not in visited:
                visited.add(v)
                points.append(v)
                v = permutation[v]
            for j, a in enumerate(points):
                for offset, pairs in ((1, left), (0, right)):
                    other = (offset-j) % len(points)
                    if j < other:
                        pairs.append((a, points[other]))
        return left, right

    for dimension, degree in ((10, 1), (12, 2)):
        base = tuple(rng.sample(range(dimension), dimension))
        # A long cycle keeps more switch positions than the interpolation cutoff.
        change = tuple((i+1) % dimension for i in range(dimension))
        left, right = reflections(change)
        switches = [(0, a, b) for a, b in left]+[(1, a, b) for a, b in right]
        count = len(switches)

        def partial(indices):
            factors = [list(range(dimension)), list(range(dimension))]
            for index in indices:
                side, a, b = switches[index]
                factors[side][a], factors[side][b] = b, a
            return compose(*factors)

        def score(p):
            linear = sum((i+1)*v*v for i, v in enumerate(p))
            return linear if degree == 1 else linear*linear-linear+3

        assert partial(range(count)) == change
        for conjugate, cutoff in ((False, 2*degree), (True, 4*degree)):
            total = 0
            for j in range(min(cutoff, count)+1):
                coefficient = sum((-1)**(r-j)*comb(count-j, r-j) for r in range(j, min(cutoff, count)+1))
                for indices in combinations(range(count), j):
                    g = partial(indices)
                    assert sum(i != v for i, v in enumerate(g)) <= 2*j
                    edited = compose(compose(g, base), inverse(g)) if conjugate else compose(base, g)
                    total += coefficient*score(edited)
            target = compose(compose(change, base), inverse(change)) if conjugate else compose(base, change)
            assert total == score(target)

    # Check the location of the dense-row refinement on the exactly enumerable class.
    mean = Fraction(0)
    labels = list(range(10))
    # A uniform random relabeling sends the fixed four labels to a uniform four-set.
    for selected in combinations(labels, 4):
        subset = set(selected)
        mean += sum((v ^ 1) in subset for v in subset)
    assert mean/comb(10, 4) == Fraction(4*3, 9)
    a, dim = sp.symbols("a dim", positive=True)
    lam = a/(4*dim)
    assert sp.simplify(2*dim*lam**2-lam*a+a**2/(8*dim)) == 0
    print("Two-involution interpolation, short conjugated scores and the dense-level tail calculation checked.")

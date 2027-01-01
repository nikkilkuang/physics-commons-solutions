"""Finite checks for the accepting-set and local-history arguments."""
from collections import Counter, defaultdict, deque
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial, prod
from random import Random

import sympy as sp


IDENTITY = tuple(range(5))


def check_position_coefficients():
    """Compare gap weighting and univariate coefficient extraction with direct decisions."""
    for word in product(range(2), repeat=5):
        for width in (1, 2):
            for gaps in product(range(3), repeat=width):
                if sum(gaps) > 2:
                    continue
                direct = Counter()
                for indices in combinations(range(len(word)), width):
                    previous = (-1,) + indices[:-1]
                    weight = prod(comb(i - prev - 1, e)
                                  for i, prev, e in zip(indices, previous, gaps))
                    direct[tuple(word[i] for i in indices)] += weight
                marked_slots = [j + sum(gaps[:j + 1]) for j in range(width)]
                wildcard = Counter()
                for indices in combinations(range(len(word)), width + sum(gaps)):
                    wildcard[tuple(word[indices[j]] for j in marked_slots)] += 1
                assert wildcard == direct

    def multiply(left, right):
        answer = Counter()
        for i, a in left.items():
            for j, b in right.items():
                answer[i + j] += a * b
        return answer

    # Check a two-address adaptive machine and one dummy probe. Its random
    # tape is r, its first address is r AND w, and its second address is the
    # first reply. Acceptance requires the second reply to be zero.
    r, pin, first, d1, d2, d3, accept, witness = sp.symbols(
        'r pin first d1 d2 d3 accept witness')
    i0, i1, i2, e0, e1, e2 = sp.symbols('i0 i1 i2 e0 e1 e2')
    bits = (r, pin, first, d1, d2, d3, accept)
    residuals = (pin - witness, r - first - d1, pin - first - d2,
                 1 - r - pin + first - d3, i0 - first, i1 - e0, i2,
                 accept + e1 - 1, accept - 1)
    # Every residual has absolute value less than eight on binary arguments.
    packed = sp.expand(sum(8**j * eq for j, eq in enumerate(residuals)))
    constant = int(packed.subs({v: 0 for v in packed.free_symbols}))
    binomials = Counter({0: 1})
    for variable in bits:
        binomials = multiply(binomials, Counter([0, int(packed.coeff(variable))]))
    for word in product(range(2), repeat=2):
        counts = binomials
        for address, reply in ((i0, e0), (i1, e1), (i2, e2)):
            b, c = int(packed.coeff(address)), int(packed.coeff(reply))
            counts = multiply(counts, Counter(b * i + c * word[i] for i in range(2)))
        for w in range(2):
            target = -constant - int(packed.coeff(witness)) * w
            expected = sum(word[word[coin & w]] == 0 for coin in range(2))
            assert counts[target] == expected
            assert (counts[target] > 1) == (expected == 2)

    # Direct multiplications over Laurent polynomials include collisions,
    # negative exponents, and repeated terms within a single factor.
    factors = [Counter([-2, 0, 1]), Counter([0, 0, 1]), Counter([-1, 2])]
    total = Counter({0: 1})
    packaged = Counter()
    m, bound = len(factors), 6
    stride = 2 * (m + 1) * bound + 1
    shifts = [stride * (m + 1)**h for h in range(m)]
    for shift, factor in zip(shifts, factors):
        total = multiply(total, factor)
        for exponent, number in factor.items():
            packaged[shift + exponent] += number
    power = Counter({0: 1})
    for _ in factors:
        power = multiply(power, packaged)
    for target in range(-bound, bound + 1):
        assert power[target + sum(shifts)] == factorial(m) * total[target]

    length = 4
    c = 2 * length + 1
    for x, y in product(product(range(2), repeat=length), repeat=2):
        left = Counter(i + c * bit for i, bit in enumerate(x))
        right = Counter(length - 1 - j + c * bit for j, bit in enumerate(y))
        counts = multiply(left, right)
        assert counts[2 * c + length - 1] == sum(a * b for a, b in zip(x, y))
        for period in (2, 3, 5):
            def reduce_exponents(poly):
                bins = Counter()
                for exponent, coefficient in poly.items():
                    bins[exponent % period] += coefficient
                return bins
            cyclic = multiply(reduce_exponents(left), reduce_exponents(right))
            assert reduce_exponents(cyclic) == reduce_exponents(counts)
    for period in (2, 3):
        assert Counter(i % period for i in (0, 5)) == Counter(i % period for i in (2, 3))
    print("Positional word criterion: wildcard counts, adaptive tableau coefficients, factorial tags, inner products and cyclic histograms passed.")


def check_matrix_challenges():
    """Test deletion, local recovery and calibration on finite challenge cubes."""
    def parity(value):
        return value.bit_count() % 2

    def project_and_check(width, section, answer):
        cube = range(1 << width)
        assert section and all(parity(y & answer) == 0 for y in section)
        forgotten = 0
        projected = set(section)
        for _ in range(width + 1):
            sparse = []
            for i in range(width):
                bit = 1 << i
                if forgotten & bit:
                    continue
                neighbors = sum((z ^ bit) in projected for z in projected)
                image_size = len({z & ~bit for z in projected})
                assert 2 * image_size == 2 * len(projected) - neighbors
                if 2 * neighbors < len(projected):
                    sparse.append(bit)
            if not sparse:
                break
            forgotten |= sparse[0]
            projected = {y & ~forgotten for y in section}
        assert set(projected) == {y & ~forgotten for y in section}
        lifts = [min(y for y in section if y & ~forgotten == z)
                 for z in sorted(projected)]
        delta = Fraction(len(section), len(cube))
        assert Fraction(len(lifts), len(cube)) >= delta**3
        allowed_offsets = [offset for offset in cube if offset & ~forgotten == 0]
        for i in range(width):
            bit = 1 << i
            if not forgotten & bit:
                partners = {(y, h) for y in lifts for h in allowed_offsets
                            if (y ^ bit ^ h) in section}
                assert 2 * len({y for y, h in partners}) >= len(lifts)
                assert {parity(answer & h) for y, h in partners} == {bool(answer & bit)}
        return lifts, forgotten

    for width in range(1, 4):
        cube = range(1 << width)
        for answer in cube:
            kernel = [y for y in cube if not parity(y & answer)]
            for code in range(1, 1 << len(kernel)):
                section = {y for j, y in enumerate(kernel) if code >> j & 1}
                lifts, forgotten = project_and_check(width, section, answer)
                coverage = {y: sum(1 << i for i in range(width)
                                   if not forgotten >> i & 1
                                   and ((y ^ (1 << i)) & ~forgotten)
                                   in {z & ~forgotten for z in section}) for y in lifts}
                m = (2 * width - 1).bit_length()
                counts = Counter({forgotten: 1})
                for _ in range(m):
                    extended = Counter()
                    for mask, amount in counts.items():
                        for hit in coverage.values():
                            extended[mask | hit] += amount
                    counts = extended
                assert 2 * counts[(1 << width) - 1] >= len(lifts)**m

    width = 4
    data_width = width - 1
    cube = range(1 << width)
    offset = data_width**2 + 1
    for p, c, v in product(range(1 << data_width), range(1 << data_width), range(2)):
        covers = set()
        dense_levels = False
        for a, j in product(range(0, data_width + 1, 2), repeat=2):
            values = {y: ((p & y).bit_count() - a)**2
                      if (y >> data_width) == v else offset + ((c & y).bit_count() - j)**2
                      for y in cube}
            true_level = {y for y in cube if values[y] == 0}
            other_level = {y for y in cube if values[y] == offset}
            covers.update(true_level)
            if 4 * (data_width + 1) * min(len(true_level), len(other_level)) >= len(cube):
                project_and_check(width, true_level, p)
                project_and_check(width, other_level, c)
                dense_levels = True
        assert dense_levels
        assert covers == {y for y in cube if y >> data_width == v and not parity(p & y)}

    x = sp.symbols('x:3')
    y = sp.symbols('y:3')
    terms = [((-1)**j) * (j+1) * prod(mon)
             for size in range(5)
             for j, mon in enumerate(combinations(x+y, size))]
    score = sum(terms)
    weight = sum(abs(value) for value in sp.Poly(score, *x, *y).coeffs())
    slices = [score.subs(dict(zip(y, bits))) for bits in product(range(2), repeat=3)]
    for first, second in product(slices, repeat=2):
        difference = sp.Poly(first-second, *x)
        assert difference.is_zero or difference.total_degree() <= 3
        assert sum(abs(v) for v in difference.coeffs()) <= weight

    for dimension in range(1, 6):
        size = 1 << dimension
        for complement in (0, (1 << (dimension-1)), size-1):
            # Each column evaluates one product of the chosen raw coordinates.
            table = [[int((point ^ complement) & subset == subset)
                      for subset in range(size)] for point in range(size)]
            pivots = {}
            for row in table:
                vector = sum(entry << i for i, entry in enumerate(row))
                while vector and vector.bit_length() in pivots:
                    vector ^= pivots[vector.bit_length()]
                if vector:
                    pivots[vector.bit_length()] = vector
            assert len(pivots) == size
    for block_width, blocks in product(range(1, 9), range(1, 40)):
        degree = (2*block_width*blocks + 1).bit_length()
        if blocks >= degree:
            assert 2*block_width*blocks + 1 - 2**degree < 0
    for bound in range(1, 9):
        for original, value, guess in product(range(-2, 3), range(bound+1), range(bound+1)):
            assert ((bound+1)*original + value - guess == 0) == (original == 0 and value == guess)
    print("Matrix parity challenges: cube projections, both level decoders, data-degree loss and binary box ranks passed.")


def check_matrix_calibration():
    def row_product(mask, matrix):
        v = 0
        for i, row in enumerate(matrix):
            if mask >> i & 1:
                v ^= row
        return v

    for r in (2, 3):
        rows = range(1 << r)
        matrices = list(product(rows, repeat=r))
        for b in rows:
            z = [mask for mask in rows if (mask & b).bit_count() % 2]
            if not z:
                continue
            # Put the additive mask in every selected row of a matrix.
            # Each output pattern occurs once at each fixed shifted matrix.
            for mask in z:
                laws = defaultdict(Counter)
                for original in matrices:
                    pattern = row_product(b, original)
                    for t in rows:
                        shifted = tuple(row ^ (t if mask >> i & 1 else 0)
                                        for i, row in enumerate(original))
                        assert pattern == row_product(b, shifted) ^ t
                        laws[shifted][pattern] += 1
                assert len(laws) == len(matrices)
                assert all(len(histogram) == len(rows) and max(histogram.values()) == 1
                           for histogram in laws.values())

    r, s = 8, 4
    cube = range(1 << r)
    alpha, beta, q, z = (1 << (s+i) for i in range(4))
    cap = (s+1)**2 + 1
    for p, v in product(range(1 << s), range(2)):
        answer = p | q
        zero_union = set()
        dense = False
        for a in range(0, s+2, 2):
            scores = {}
            for y in cube:
                if bool(y & z) == bool(v):
                    scores[y] = ((p & y).bit_count() + bool(y & q) - a)**2
                else:
                    scores[y] = cap + bool(y & q) * (1 - bool(y & alpha and y & beta))
            zeros = {y for y in cube if scores[y] == 0}
            dense |= 4 * (s+2) * len(zeros) >= len(cube)
            zero_union.update(zeros)
            decoy = {y for y in cube if scores[y] == cap}
            assert Fraction(len(decoy), len(cube)) == Fraction(5, 16)
            assert all(y ^ z not in decoy for y in decoy)
            projected = {y & ~z for y in decoy}
            assert Fraction(sum(y ^ q in projected for y in projected),
                            len(projected)) == Fraction(2, 5)
            references = {(alpha | beta), alpha, beta}
            references = {y | (0 if v else z) for y in references}
            assert references <= decoy and not any(y & q for y in references)
            for i in range(r-2):
                bit = 1 << i
                assert any(scores[y ^ bit] == scores[y ^ bit ^ q] == scores[y]
                           for y in references)
        assert dense
        assert zero_union == {y for y in cube if bool(y & z) == bool(v)
                              and (y & answer).bit_count() % 2 == 0}
        compatible = [y for y in cube if (y & (z|q)) == (answer & (z|q))]
        for checks in ([], [z, z], [0b11011, 0b1000111], [1, 2, 4, 8, alpha]):
            survivors = [y for y in compatible
                         if all(((y ^ answer) & h).bit_count() % 2 == 0 for h in checks)]
            assert len(survivors) >= 1 << (r-2-len(checks))

    xs = sp.symbols('c:4')
    w, v, y = sp.symbols('w v y')
    prefix = prod(xs)
    comparison = sp.expand((prefix*w+y) - prefix*v)
    assert sp.Poly(comparison.subs({w: 1, v: 0}) - comparison.subs({w: 0, v: 0}),
                   *xs).total_degree() == len(xs)
    for bits, challenge in product(product(range(2), repeat=len(xs)), range(2)):
        value = prod(bits)
        scores = [value*c+challenge for c in range(2)]
        reference = [value*c for c in range(2)]
        assert (min(scores) == 0) == any(all(a <= b for b in reference) for a in scores)
    scaled = (sum(xs)-1)**2 - 100*(sum(xs)-2)**2
    assert sp.Poly(scaled, *xs).coeff_monomial(xs[0]*xs[1]) == -198
    print("Calibration tests: masked patterns, all free labels at one level, linear checks and witness comparisons passed.")


def check_full_label_comparisons():
    for width in (2, 3, 4):
        labels = range(1 << width)
        profiles = defaultdict(set)
        for p, c, u in product(labels, repeat=3):
            target = p ^ u
            def score(v):
                mismatch = p ^ u ^ v
                return mismatch.bit_count() + (mismatch & c).bit_count()
            costs = [score(v) for v in labels]
            assert costs[target] == 0 and costs.count(0) == 1
            assert [v for v in labels if all(v == z or costs[v] < costs[z] for z in labels)] == [target]
            margins = tuple(costs[target ^ (1 << j)] for j in range(width))
            assert margins == tuple(1 + ((c >> j) & 1) for j in range(width))
            profiles[p, u].add(margins)
        assert all(len(profiles[p, u]) == len(labels) for p, u in product(labels, repeat=2))

    for width in (1, 2, 3, 4):
        labels = range(1 << width)
        costs = [((0, 1), (1, 5)), ((5, 1), (1, 0))]
        def cost(w, u, v):
            return costs[w][u & 1][v & 1] + 2*((u ^ v) >> 1).bit_count()
        for u, v in product(labels, repeat=2):
            assert any(cost(w, u, v) == 0 for w in range(2)) == (u == v)
        for u, w in product(labels, range(2)):
            other = u ^ 1
            assert cost(w, u, other) + cost(w, other, u) == 2
            assert cost(w, u, u) + cost(w, other, other) == 5

    x, y = sp.symbols('x y')
    u, v = sp.symbols('u v')
    variables = (x,y,u,v)
    mixed_score = sum((rank+1)*prod(term) for length in range(4)
                      for rank, term in enumerate(combinations(variables, length)))
    def at(label1, label2):
        return mixed_score.subs({u: label1, v: label2})
    difference = at(0, 0) + at(1, 1) - at(1, 0) - at(0, 1)
    assert sp.Poly(difference, x, y).total_degree() == 1
    for width in range(2, 7):
        t = width // 2
        choices = [sum(1 << j for j in subset) for subset in combinations(range(width), t)]
        assert len(choices)*(width+1) >= 1 << width
        assigned = [int(mask % 3 != 0) for mask in choices]
        for rival, wanted in zip(choices, assigned):
            observed = sum(c for mask, c in zip(choices, assigned) if mask & rival == mask)
            assert observed == wanted
    print("Full-label comparisons: winning predictions, independent margins, wrong exchange and coefficient lookup passed.")


def check_aligned_exchanges():
    for dimension in (2, 4):
        s = 1 << dimension
        radius = (s - (1 << (dimension//2))) // 2
        allbits = (1 << s) - 1
        masks = [sum(((ell & i).bit_count() % 2) << i for i in range(s))
                 for ell in range(s)]
        centers = masks + [mask ^ allbits for mask in masks]
        words = range(1 << s) if dimension == 2 else range(0, 1 << s, 3)
        for word in words:
            values = [s - 2*(word ^ mask).bit_count() for mask in masks]
            assert sum(value**2 for value in values) == s*s
            assert min((word ^ c).bit_count() for c in centers) <= radius
        rng = Random(dimension)
        trials = (product(range(1 << s), range(1 << s)) if dimension == 2
                  else ((rng.randrange(1 << s), allbits ^ rng.choice([0, 1, 3, 7]))
                        for _ in range(200)))
        p = allbits // 3
        for u, difference in trials:
            t = difference.bit_count()
            if t <= 2*radius:
                continue
            for c, claimed in product(centers, range(radius+1)):
                def cost(row, column):
                    error = (row ^ p ^ column).bit_count()
                    deviation = (row ^ c).bit_count() - claimed
                    return (s-error)**2 * deviation**2 + error
                true = cost(u, u^p) + cost(u^difference, u^difference^p)
                false = cost(u, u^difference^p) + cost(u^difference, u^p)
                deviations = ((u ^ c).bit_count()-claimed)**2
                deviations += ((u ^ difference ^ c).bit_count()-claimed)**2
                assert true-false == t*((2*s-t)*deviations-2) > 0
        if dimension == 2:
            for check in range(1 << s):
                kernel = [h for h in range(1 << s) if (h & check).bit_count() % 2 == 0]
                assert max(h.bit_count() for h in kernel) > 2*radius
    s, t, potential = sp.symbols('s t potential')
    assert sp.expand((s**2-(s-t)**2)*potential-2*t
                     - t*((2*s-t)*potential-2)) == 0
    print("Aligned graph exchanges: affine covers, kernel directions and strict preference for the false matching passed.")


def check_calibration_filters():
    for s in (4, 5, 6):
        labels = range(1 << s)
        k = 2
        shift = 2*s+3
        for p in range(1 << (s-1)):
            target = p << 1
            scores = [s+1 if v & 1 else (v ^ target).bit_count() for v in labels]
            multiplier = [1 + ((v >> 1) ^ p) % ((1 << k)-1) for v in labels]
            assert [v for v in labels if scores[v] == 0] == [target]
            hist = Counter(multiplier[v]*(scores[v]-shift) for v in labels if v & 1)
            assert 0 not in hist and max(hist.values()) >= 1 << (s-1-k)
            assert multiplier[target]*(scores[target]-shift) == -multiplier[target]*shift

    for r in (2, 3):
        vectors = range(1 << r)
        def apply(matrix, vector):
            return sum((((row & vector).bit_count() % 2) << i) for i, row in enumerate(matrix))
        for matrix in product(vectors, repeat=r):
            images = [apply(matrix, vector) for vector in vectors]
            if len(set(images)) != len(vectors):
                continue
            inverse_action = dict(zip(images, vectors))
            b = sum(((inverse_action[1 << j] & 1) << j) for j in range(r))
            for u in vectors:
                z = apply(matrix, u)
                assert (b & z).bit_count() % 2 == u & 1
                for d in range(r):
                    if u.bit_count() <= 2*d:
                        continue
                    ball = [v for v in vectors if v.bit_count() <= d]
                    for column, tag in product(ball, range(2)):
                        shifted = apply(matrix, column) ^ (z if tag else 0)
                        decoded = inverse_action[shifted]
                        assert decoded == column ^ (u if tag else 0)
                        assert (decoded.bit_count() > d) == bool(tag)
    xs = sp.symbols('k:7')
    for width in range(1, len(xs)+1):
        parity_poly = sp.Poly((1-prod(1-2*x for x in xs[:width]))/2, *xs[:width])
        assert parity_poly.coeff_monomial(prod(xs[:width])) == (-2)**(width-1)
        for mask in range(1 << width):
            values = {x: (mask >> i) & 1 for i, x in enumerate(xs[:width])}
            assert parity_poly.as_expr().subs(values) == mask.bit_count() % 2
    print("Calibration filters: false multiplier levels, invertible-matrix masks and parity substitution degrees passed.")


def check_layered_permutation_masks():
    """Verify the masked graph and the distinction between all and a few rivals."""
    row_values = range(4)
    pad_matrices = list(product(row_values, repeat=2))
    for actions in product(permutations(range(2)), repeat=2):
        first, second = actions
        for z in range(4):
            active = (z >> second[first[0]]) & 1
            seen = Counter()
            for left, middle, right in product(pad_matrices, repeat=3):
                b1 = tuple(left[i] ^ middle[first[i]] for i in range(2))
                b2 = tuple(middle[i] ^ right[second[i]] for i in range(2))
                for t in row_values:
                    last = tuple(right[i] ^ (t if z & (1 << i) else 0) for i in range(2))
                    path_value = b1[0] ^ b2[first[0]] ^ last[second[first[0]]]
                    assert path_value == left[0] ^ (t if active else 0)
                    # For each observation count the private reference label in the false case,
                    # or the private perturbation in the true case.
                    hidden = left[0] if active else t
                    seen[b1, b2, last, hidden] += 1
            assert len(seen) == len(pad_matrices)**3 * len(row_values)
            assert set(seen.values()) == {1}

    a, b, k0, k1, k2, z, t = sp.symbols('a b k0 k1 k2 z t', commutative=False)
    symbolic = k0 + a*k1 + a*(k1 + b*k2) + a*b*(k2 + z*t)
    coefficients = sp.expand(symbolic - k0 - a*b*z*t).as_coefficients_dict()
    assert all(int(coefficient) % 2 == 0 for coefficient in coefficients.values())
    for order in permutations(range(3)):
        for row, mask, complement in product(range(3), range(8), (0, 1)):
            affine = complement + (1 - 2*complement)*sum(
                int(order[row] == j) * ((mask >> j) & 1) for j in range(3))
            assert affine == complement ^ ((mask >> order[row]) & 1)

    for scores in product(range(3), repeat=8):
        for tail in (range(4), range(4, 8)):
            winners = [v for v in tail if all(scores[v] < scores[y] for y in tail if y != v)]
            assert len(winners) <= 1
    assert Fraction(2**10, 4**11) < 1
    labels = range(8)
    for truth, candidate in permutations(labels, 2):
        wrong_rivals = set(labels) - {truth, candidate}
        for rivals in combinations(wrong_rivals, 2):
            selected = 0
            for rival in rivals:
                difference = rival ^ candidate
                selected |= difference & -difference
            def filtered_cost(v):
                weight = 1 + 4*int(bool((v ^ candidate) & selected))
                return (v ^ truth).bit_count() * weight
            assert filtered_cost(truth) == 0
            assert all(filtered_cost(candidate) < filtered_cost(v) for v in rivals)
    print("Layered permutation masks: telescoping, exact conditional counts, affine entries and rival filters passed.")


def check_rival_minimum_rows():
    """Compare strict minima with direct nonzero-row tests on complete small tables."""
    # Two address groups of one bit each give four row addresses.
    for cells in product((0, 1), repeat=8):
        tallies = [sum(2*bit - 1 for bit in cells[2*i:2*i+2]) for i in range(4)]
        costs = []
        for label in product((0, 1), repeat=4):
            first, second = label[:2], label[2:]
            tally = sum(tallies[2*i+j]*first[i]*second[j]
                        for i, j in product(range(2), repeat=2))
            group_penalty = (sum(first)-1)**2 + (sum(second)-1)**2
            costs.append(1 + sum(label)*(group_penalty + tally**2))
        assert costs[0] == 1
        assert all(value > 1 for value in costs[1:]) == all(tallies)
        assert sum(value == 1 for value in costs[1:]) == tallies.count(0)

    for row in product((0, 1), repeat=3):
        size = 12
        action = list(range(size))
        for j, bit in enumerate(row):
            left = 6+2*j
            if bit:
                action[left], action[left+1] = action[left+1], action[left]
        assert sorted(action) == list(range(size))
        assert [int(action[6+2*j] == 7+2*j) for j in range(3)] == list(row)
        assert set(action[:6]) == set(range(6))

    h = sp.symbols('h0:4')
    x = sp.symbols('x0:4')
    selector = sp.Symbol('selector')
    tally = sum((2*x[2*i+j]-1)*h[i]*h[2+j] for i, j in product(range(2), repeat=2))
    cost = 1 + sum(h)*((sum(h[:2])-1)**2+(sum(h[2:])-1)**2+tally**2)
    assert sp.Poly((1-selector)*cost, *h, *x, selector).total_degree() == 8
    for exponent in range(13, 40):
        n = 1 << exponent
        groups = (n+16*exponent-1)//(16*exponent)
        assert 2*groups+4 < n//(2*(exponent+1))
    print("Rival minima: one-hot address scores, active permutation slices, joint degree and disjointness parameters passed.")


def check_paired_witness_masks():
    """Check the two-witness minimum, linear cancellation and the common moment span."""
    for width in (1, 2, 3):
        labels = range(1 << width)
        all_bits = (1 << width) - 1
        for true_mask in labels:
            def edge_cost(u, v, witness):
                if v != u ^ true_mask:
                    return 1 + ((v + 3*witness) % 4)
                return 0 if witness == (u & 1) else 9
            for witnesses in combinations(range(3), 2):
                lowest = [min(edge_cost(0, q, left) + edge_cost(all_bits, q ^ all_bits, right)
                              for left, right in permutations(witnesses)) for q in labels]
                winners = [q for q in labels if all(lowest[q] < lowest[p] for p in labels if p != q)]
                assert len(winners) <= 1
                if witnesses == (0, 1):
                    assert lowest[true_mask] == 0 and winners == [true_mask]

    base, cu, cv, cw, x, y, q, rival, wa, wb = sp.symbols('base cu cv cw x y q rival wa wb')
    def score(u, v, w):
        return base*x**4 + x**3*(cu*u+cv*v+cw*w) + x**2*y + y**2*v*w + x*y*u*v
    candidate = score(0, q, wa) + score(1, 1-q, wb)
    for left, right in ((wa, wb), (wb, wa)):
        difference = candidate - score(0, rival, left) - score(1, 1-rival, right)
        assert sp.Poly(sp.expand(difference), x, y).total_degree() <= 2

    vertices = list(product((0,1), repeat=3))
    # Positive equal weights suffice for a finite check of the range claim.
    for support in combinations(vertices, 3):
        rows = sp.Matrix([(1, *x) for x in support])
        gram = rows.T*rows
        assert gram.rank() == rows.rank()
        rank = rows.rank()
        contained = [x for x in vertices if rows.col_join(sp.Matrix([[1,*x]])).rank() == rank]
        assert len(contained) <= 2**rank
    for k in range(1, 40):
        assert comb(2*k, k) >= 2**k
    print("Paired-witness masks: strict minima, cancellation for both assignments and the quadratic moment span passed.")


def check_table_mask_profiles():
    """Enumerate row/witness profiles, strict winners, and matched data-degree cancellation."""
    label_width = 2
    rows = 1 << label_width
    tables = list(product((0, 1), repeat=rows))
    coordinates = range(label_width + 2)
    subsets = [group for size in range(len(coordinates) + 1)
               for group in combinations(coordinates, size)]

    def all_moments(table, assignment):
        actions = [(*(index >> bit & 1 for bit in range(label_width)),
                    table[index], assignment[index]) for index in range(rows)]
        return tuple(sum(prod(action[j] for j in group) for action in actions)
                     for group in subsets)

    moments = {(table, assignment): all_moments(table, assignment)
               for table in tables for assignment in tables}
    for order in range(label_width + 2):
        count = sum(len(group) <= order for group in subsets)
        profiles = defaultdict(list)
        for pair, totals in moments.items():
            profiles[totals[:count]].append(pair)
        assert len(profiles) <= (rows+1)**count
        if order >= label_width+1:
            assert all(len({table for table, _ in pairs}) == 1 for pairs in profiles.values())
        for truth in tables:
            def cost(table, witnesses):
                return sum(1+(i+witnesses[i]) % 3 if table[i] != truth[i]
                           else 4*(witnesses[i] != (i & 1)) for i in range(rows))
            strict_tables = set()
            for pairs in profiles.values():
                best = min(cost(*pair) for pair in pairs)
                tied = {table for table, ws in pairs if cost(table, ws) == best}
                if len(tied) == 1:
                    strict_tables.update(tied)
            assert truth in strict_tables and len(strict_tables) <= len(profiles)

    even = (1, 0, 0, 1)
    odd = tuple(1-value for value in even)
    both_witnesses = (0,)*rows
    difference = tuple(b-a for a, b in zip(moments[even, both_witnesses],
                                          moments[odd, both_witnesses]))
    assert all(value == 0 for group, value in zip(subsets, difference) if len(group) <= 2)
    x, y = sp.symbols('x y')
    symbolic = sum(value*(j+1)*(x-2*y)**(5-len(group))
                   for j, (group, value) in enumerate(zip(subsets, difference)))
    assert sp.Poly(symbolic, x, y).total_degree() == 2
    print("Addressed mask tables: honest and strict profile winners, matched joint moments, symbolic degree loss and address recovery passed.")


def check_calibrated_table_decisions():
    """Check coefficient substitution on an addressed graph and exposure of pad slopes."""
    index_bits = 2
    width = 8  # two index bits, mode, three original witness bits, two bits for u-1
    rows = 1 << index_bits
    count = 1 << width
    scale = 1 << (2*width + 8)

    def transform(values, inverse=False):
        result = values.copy()
        for bit in range(width):
            for mask in range(count):
                if mask & (1 << bit):
                    other = result[mask ^ (1 << bit)]
                    result[mask] += other if inverse else -other
        return result

    def payoff(table, explicit, defect, action):
        index = action % rows
        mode = (action >> 2) & 1
        witness = (action >> 3) & 7
        claim = 1 + (action >> 6)
        cost = 1 - ((table >> index) & 1) + (witness != index)*(1 + (witness == 7))
        original = (1-mode)*defect*(1-2*cost)
        low = mode*(2*((explicit >> index) & 1)-1-2*defect) - (1-mode)*(defect-claim)**2
        return original + scale*low, original

    def prediction(values):
        return sum((any(values[action] > 0 for action in range(i, count, rows)) << i)
                   for i in range(rows))

    references = []
    for explicit in range(1 << rows):
        values = [payoff(explicit, explicit, 0, action)[0] for action in range(count)]
        assert prediction(values) == explicit
        coefficients = transform(values)
        assert transform(coefficients, inverse=True) == values
        assert all(v == 0 for j, v in enumerate(coefficients) if j.bit_count() > 3)
        references.append(coefficients)
    saw_high = False
    for table in range(1 << rows):
        values, original = map(list, zip(*(payoff(table, 5, 2, action) for action in range(count))))
        assert prediction(values) == table
        coefficients = transform(values)
        original_coefficients = transform(original)
        assert sum(map(abs, original_coefficients)) < scale
        for j in range(count):
            if j.bit_count() > 3:
                assert coefficients[j] == original_coefficients[j]
                saw_high |= coefficients[j] != 0
        for proposed, calibration in enumerate(references):
            merged = [old if j.bit_count() > 3 else new
                      for j, (old, new) in enumerate(zip(coefficients, calibration))]
            assert prediction(transform(merged, inverse=True)) == proposed
    assert saw_high

    shifted = defaultdict(Counter)
    disclosed = defaultdict(set)
    for k0, k1, k2, k3, t in product((0,1), repeat=5):
        # The false source uses identity, the true source swaps the two points, and z=(1,0).
        false_view = (k0 ^ k2, k1 ^ k3, k2 ^ t, k3)
        true_view = (k0 ^ k3, k1 ^ k2, k2 ^ t, k3)
        delta = tuple(a-b for a, b in zip(true_view, false_view))
        shifted[false_view][k0] += 1
        disclosed[false_view, delta].add(k0)
        assert (true_view[0] ^ true_view[3]) == k0
    assert all(freq[0] == freq[1] for freq in shifted.values())
    assert all(len(candidates) == 1 for candidates in disclosed.values())
    print("Alternating coefficient calibration: full Boolean transforms, every spurious table at a matched genuine calibration, and exposed affine mask differences passed.")


def check_repeated_graph_masks():
    """Check the masked additive fields and the joint degree of a restored address."""
    def rowswap(matrix, switch):
        return ((matrix & 3) << 2 | matrix >> 2) if switch else matrix

    def column(matrix, index):
        return ((matrix >> index) & 1) + 2*((matrix >> (index+2)) & 1)

    def outer(bits, row):
        return (row if bits & 1 else 0) | ((row << 2) if bits & 2 else 0)

    old_field, terminal = 1 | (3 << 2), 2 << 2
    attained = set()
    for switch, index in product(range(2), repeat=2):
        truth = ((old_field ^ rowswap(terminal, switch)) >> index) & 1
        attained.add(truth)
        for first, move, end in product(range(16), repeat=3):
            references = []
            for challenge in range(4):
                final_pad = end ^ outer(column(terminal, index), challenge)
                mid_pad = move ^ rowswap(final_pad, switch)
                first_pad = first ^ mid_pad ^ outer(column(old_field, index), challenge)
                assert first == first_pad ^ mid_pad ^ outer(column(old_field, index), challenge)
                assert move == mid_pad ^ rowswap(final_pad, switch)
                assert end == final_pad ^ outer(column(terminal, index), challenge)
                reference = first_pad & 3
                actual = (first ^ move ^ rowswap(end, switch)) & 3
                assert actual == reference ^ (challenge if truth else 0)
                references.append(reference)
            assert len(set(references)) == (4 if truth else 1)
    assert attained == {0, 1}

    rng = Random(5557)
    for layers, fields in product((2, 3), (0, 1, 3)):
        for _ in range(80):
            index, challenge = rng.randrange(2), rng.randrange(4)
            switches = [rng.randrange(2) for _ in range(layers)]
            base = [[rng.randrange(16) for _ in range(fields)] for _ in switches]
            terminal, end_pad = rng.randrange(16), rng.randrange(16)
            pads = [[rng.randrange(16) for _ in range(fields+1)] for _ in switches]
            old_output = terminal
            new_output = end_pad ^ outer(column(terminal, index), challenge)
            next_pad = end_pad
            for switch, src, local in reversed(list(zip(switches, base, pads))):
                old_output = rowswap(old_output, switch)
                new_output = rowswap(new_output, switch) ^ local[-1] ^ rowswap(next_pad, switch)
                for j, matrix in enumerate(src):
                    old_output ^= matrix
                    new_output ^= local[j] ^ local[j+1] ^ outer(column(matrix, index), challenge)
                next_pad = local[0]
            truth = (old_output >> index) & 1
            assert (new_output & 3) == (pads[0][0] & 3) ^ (challenge if truth else 0)

    x, y, low, high = sp.symbols('x y low high')
    p = sp.symbols('p0:4')
    selector = ((1-low)*(1-high), low*(1-high), (1-low)*high, low*high)
    atom = x*y*sum(value*mask for value, mask in zip(p, selector))
    assert sp.Poly(atom, x, y, low, high, *p).total_degree() == 5
    assert all(sp.expand(sp.diff(atom, x, y, value)-mask) == 0 for value, mask in zip(p, selector))
    for code, expected in ((list(product((0,1), repeat=3)), 3),
                           ([tuple(int(i == j) for j in range(4)) for i in range(4)], 1)):
        for order in range(len(code[0])+1):
            subsets = [group for size in range(order+1) for group in combinations(range(len(code[0])), size)]
            evaluation = sp.Matrix([[prod(word[j] for j in group) for group in subsets] for word in code])
            if evaluation.rank() == len(code):
                assert order == expected and len(subsets) >= len(code)
                break
        else:
            raise AssertionError("The index code never spans the point indicators")
    print("Repeated graph masks: backward pad bijection, conditional output table, multiple additive fields, and restored numerical address degree passed.")


def check_restored_signs():
    """Check the lookup obstruction on the binary index and the new tally-witness test."""
    index = sp.symbols('i0:3')
    signs = list(product((-1, 1), repeat=3))
    opposite = sp.Matrix([prod(point) for point in signs])
    features = [group for size in range(3) for group in combinations(range(3), size)]
    evaluation = sp.Matrix([[prod(point[j] for j in group) for group in features] for point in signs])
    assert evaluation.rank() == 7 and evaluation.T*opposite == sp.zeros(7, 1)
    data = sp.symbols('x0:4')
    # Restrict the table to p_i = x_0 times parity of the address signs.
    symbolic = prod(data)*prod(index)
    for degree in range(7):
        assert sum(prod(sign)*prod(sign[j] for j in range(degree))
                   for sign in product((-1, 1), repeat=7)) == 0
    assert sp.Poly(symbolic, *data, *index).total_degree() == 7

    for group_width in (1, 2):
        groups = [[0], [1]] if group_width == 1 else [[0, 1]]
        choices = [list(range(1 << (1 << len(group)))) for group in groups]
        for address, table, tally in product(range(4), range(16), range(4)):
            any_pass = False
            for selection in product(*choices):
                bad = sum((word.bit_count()-1)**2 for word in selection)
                for group, word in zip(groups, selection):
                    for slot, bit in enumerate(group):
                        subtotal = sum((word >> v) & 1 for v in range(1 << len(group)) if v >> slot & 1)
                        bad += (((address >> bit) & 1)-subtotal)**2
                lookup = 0
                for j in range(4):
                    active = True
                    for group, word in zip(groups, selection):
                        local = sum(((j >> bit) & 1) << slot for slot, bit in enumerate(group))
                        active &= bool((word >> local) & 1)
                    lookup += active*((table >> j) & 1)
                for claim in range(4):
                    z = 1-(claim & 1)
                    score = 1-(tally-claim)**2-(lookup+z-2*lookup*z)-6*bad
                    if score > 0:
                        assert not bad and claim == tally
                        any_pass = True
            assert any_pass == bool((tally+((table >> address) & 1)) & 1)
    print("Restored signs: the address annihilator, parity orthogonality and all valid and invalid grouped selector/tally claims passed.")


def check_auxiliary_graph_route():
    for data_width in range(2, 10):
        for players in range(2, 8):
            label_width = (data_width - (players-1).bit_length()) // 2
            if label_width < 2:
                continue
            domain_width = (players-1)*data_width
            for cost in range(1, label_width-1):
                encoding = cost*(1 << domain_width)
                encoding += (players-1) * (1 << (label_width+cost+(players-2)*data_width))
                assert encoding < label_width*(1 << domain_width)
                for address_width in range(domain_width):
                    assert (1 << (address_width+1))-1 < encoding

    for entries in range(2, 9):
        for cutoff in range(1, entries+2):
            for weight in range(entries+1):
                partial = sum(comb(weight, h)*(-2)**(h-1)
                              for h in range(1, min(cutoff, weight)+1))
                assert partial % 2**cutoff == weight % 2
    width = 3
    labels = list(product(range(2), repeat=width))
    truth_tables = set()
    for auxiliary in labels:
        values = [tuple(s ^ x ^ z for s, x, z in zip(auxiliary, a, b))
                  for a in labels for b in labels]
        assert set(values) == set(labels)
        truth_tables.add(tuple(values))
    assert len(truth_tables) == 2**width

    prime, dimension = 3, 3
    vectors = list(product(range(prime), repeat=dimension))
    nonzero = [a for a in vectors if any(a)]
    values = {a: [sum(s*t for s, t in zip(a, x)) % prime for x in vectors]
              for a in nonzero}
    assert all(set(Counter(row).values()) == {prime**(dimension-1)}
               for row in values.values())
    for indices in combinations(range(len(vectors)), dimension):
        assert any(len({row[i] for i in indices}) == 1 for row in values.values())
    print("Auxiliary graph description counts, parity-bit graph scores and first-vector completion sizes passed.")


def check_adaptive_counting():
    for width, depth in ((2, 1), (1, 2)):
        node_count = 2**(depth+1)-1
        for bits in product(range(2), repeat=width*node_count):
            weights = [sum(bits[i*width:(i+1)*width]) for i in range(node_count)]
            node = 0
            for _ in range(depth):
                node = 2*node + 1 + (weights[node] % 2)
            actual = weights[node] % 2
            positive = []
            for claims in product(range(width+1), repeat=depth+1):
                node, score = 0, 1
                for weight in claims:
                    score -= (weights[node]-weight)**2
                    node = 2*node + 1 + (weight % 2)
                if claims[-1] % 2 and score > 0:
                    positive.append(claims)
            assert len(positive) == actual

    for width in range(2, 8):
        for degree in range(width):
            # Orthogonality of the symmetric power moments to full parity.
            assert sum((-1)**j * comb(width, j)*j**degree
                       for j in range(width+1)) == 0
    for suffix in permutations(range(5)):
        for left, right in combinations(range(5), 2):
            assert not (suffix[left] == 0 and suffix[right] == 0)

    allowed = tuple(range(-5, 6, 2))
    for rows in product(allowed, repeat=3):
        actual_counts = Counter(rows)
        negative_count = sum(tally < 0 for tally in rows)
        assert (sum(abs(t) for t in rows)-sum(rows)) // 2 % 2 == negative_count % 2
        assert (prod(rows) < 0) == bool(negative_count % 2)
        honest = False
        for size in (1, 2):
            raw = [sum(t**h for t in rows) for h in range(2*size+1)]
            for values in combinations(allowed, size):
                for counts in product(range(1, 4), repeat=size):
                    if sum(counts) != len(rows):
                        continue
                    supplied = [sum(c * v**h for c, v in zip(counts, values))
                                for h in range(2*size+1)]
                    if supplied == raw:
                        assert actual_counts == dict(zip(values, counts))
                        honest = True
        assert honest == (len(actual_counts) <= 2)
    x, u, v = sp.symbols("x u v")
    squared = sp.Poly((x-u)**2*(x-v)**2, x)
    assert squared.degree() == 4 and squared.eval(u) == squared.eval(v) == 0
    print("Adaptive tree transcripts, parity orthogonality, shared suffixes and signed row moments passed.")


def check_nonzero_row_sketches():
    # Independent equal moments in several residue classes from binary parity.
    positive = [2*(6*h+c) for h in range(8) if h.bit_count() % 2
                for c in (0, 1, 2)]
    other = [2*(6*h+c) for h in range(8) if not h.bit_count() % 2
             for c in (0, 1, 2)]
    assert min(positive) > min(other) == 0 and len(positive) == len(other)
    for modulus in (1, 2, 3):
        for residue in range(modulus):
            for power in range(3):
                def moment(values):
                    return sum(v**power for v in values if v % modulus == residue)
                assert moment(positive) == moment(other)

    a, b = (2, 2, 8), (6, 6, 0)
    s, rows = len(a), 4

    def queries(tallies):
        first = [lambda v: v] * rows
        reply = sum(tallies)
        second = [lambda v, i=i: (1 + (reply//2) % 2 + int(i == rows-1))*v + i
                  for i in range(rows)]
        return [first, second]

    def replies(tallies):
        return tuple(sum(f(v) for f, v in zip(query, tallies))
                     for query in queries(tallies))

    def potential(f):
        out = [0]
        for old, new in zip(a, b):
            out.append(out[-1] + f(new) - f(old))
        assert out[-1] == 0
        return out[:-1]

    def group_label(indices):
        tallies = [a[j] for j in indices]
        sums = [sum(potential(f)[j] for f, j in zip(query, indices))
                for query in queries(tallies)]
        return sum(indices), replies(tallies), tuple(sums)

    collisions = 0
    for u in product(range(s), repeat=rows):
        for steps in product((0, 1), repeat=rows):
            if not any(steps):
                continue
            v = tuple((j+h) % s for j, h in zip(u, steps))
            if group_label(u) == group_label(v):
                switched = [b[j] if h else a[j] for j, h in zip(u, steps)]
                assert sum(steps) == s*sum(h and j == s-1 for h, j in zip(steps, u))
                assert 0 in switched and replies(switched) == replies([a[j] for j in u])
                collisions += 1
    assert collisions > 0
    shift = sp.Matrix(s, s, lambda i, j: int((i+1) % s == j))
    kernel = sp.kronecker_product(sp.eye(s)-shift, sp.eye(s)-shift)
    assert kernel.rank() == (s-1)**2
    for mask in range(1 << (s*s)):
        subset = [i for i in range(s*s) if mask & (1 << i)]
        if all(kernel[i, j] == 0 for i in subset for j in subset if i != j):
            assert kernel.extract(subset, subset) == sp.eye(len(subset))
            assert len(subset) <= (s-1)**2

    a0, b0 = (1, 1, 4), (3, 3, 0)
    def switch_sum(order):
        index = [0, 1]
        increment = 0
        for i in order:
            j = index[i]
            increment += (b0[j]-a0[j])*a0[index[1-i]]
            index[i] = (j+1) % 3
        return increment
    assert [switch_sum(order) for order in [(0, 1), (1, 0)]] == [4, 10]

    t, v = sp.symbols('t v')
    x, y = t/2-1, v/2-1
    scaled = sp.Poly(16*((x*(x-1))**2 + (y*(y-1))**2 + (x*y)**2), t, v)
    assert scaled.total_degree() == 4 and all(c.is_Integer for c in scaled.coeffs())
    for ti, vi in product(range(-8, 9, 2), repeat=2):
        assert (scaled.eval({t: ti, v: vi}) == 0) == ((ti, vi) in {(2, 2), (2, 4), (4, 2)})
    mask = (1 << 4) - 1
    for left in range(mask+1):
        assert left & (mask ^ left) == 0
        for other_left in range(left):
            assert (left & (mask ^ other_left)) or (other_left & (mask ^ left))
    for columns in (2, 4, 6, 8):
        passing = set()
        for bits in product((0, 1), repeat=columns):
            score = 2-bits[0]-bits[1]+sum((1-bits[j])*(1-bits[j+1])
                                           for j in range(2, columns, 2))
            if not score:
                passing.add(2*sum(bits)-columns)
        assert passing == set(range(2, columns+1, 2))
    print("Cyclic tally potentials, tensor rank, mixed-score zero rectangles and raw row realizations passed.")


def check_mixed_tally_helpers():
    def penalty(main, helpers):
        digits = [v//2-1 for v in helpers]
        encoded = sum(bit << j for j, bit in enumerate(digits))
        return (main//2-1-encoded)**2 + sum((bit*(bit-1))**2 for bit in digits)

    def encode(main, n):
        return [main] + [2+2*((main//2-1) >> j & 1) for j in range(n)]

    for n in (2, 3):
        columns = 1 << n
        values = range(-columns, columns+1, 2)
        passing = {(main, *helpers) for main in values for helpers in product(values, repeat=n)
                   if not penalty(main, helpers)}
        assert passing == {tuple(encode(main, n)) for main in range(2, columns+1, 2)}
        alphabet = {2, 4, 8} if n == 3 else {2, 4}
        passing_on_grid = sum(set(row) <= alphabet for row in passing)
        assert passing_on_grid <= len(alphabet)**n

    formal = sp.symbols('t h0 h1 h2')
    digits = [v/2-1 for v in formal[1:]]
    expression = (formal[0]/2-1-sum(2**j*v for j, v in enumerate(digits)))**2
    expression += sum((v*(v-1))**2 for v in digits)
    poly = sp.Poly(16*expression, *formal)
    assert poly.total_degree() == 4 and all(c.is_Integer for c in poly.coeffs())

    n = 5
    a, b = (2, 8, 14), (6, 18, 0)
    assert sum(a) == sum(b)
    groups = (1 << n)//(n+1)
    first = [encode(a[j % 3], n) for j in range(groups)]
    second = [encode(a[(j+1) % 3], n) if j < 3 else group
              for j, group in enumerate(first)]
    switched = [[b[j], *group[1:]] if j < 3 else group
                for j, group in enumerate(first)]

    def transcript(table):
        reply = sum((c+1)*(1+int(i >= 3))*v
                    for i, row in enumerate(table) for c, v in enumerate(row))
        next_reply = sum((c+1+((reply//2+c) % 5))*(2+int(i >= 3))*v
                         for i, row in enumerate(table) for c, v in enumerate(row))
        return reply, next_reply

    assert all(not penalty(row[0], row[1:]) for row in first + second)
    assert any(row[0] == 0 for row in switched)
    assert any(penalty(row[0], row[1:]) for row in switched)
    assert transcript(first) == transcript(second) == transcript(switched)
    print("Binary tally helpers, a bad switched table and the independent-grid capture bound passed.")


def check_distinguished_word_point():
    length = 7
    size = 1 << length
    positive = [z for z in range(size) if z.bit_count() % 2]
    features = [u for u in range(size) if u.bit_count() <= 3]
    signs = sp.Matrix([[(-1)**((z & u).bit_count()) for u in features] for z in positive])
    assert signs.T * signs == len(positive) * sp.eye(len(features))
    assert Fraction(17, 16)**8 < 2

    def word(z, cuts):
        return (z | size) ^ cuts ^ (cuts << 1)

    for z in [0, *positive]:
        exponents = [word(z, cuts) for cuts in range(size)]
        assert len(set(exponents)) == size
        assert all(x.bit_count() % 2 == (z.bit_count() + 1) % 2 for x in exponents)
    alpha = Fraction(comb(8, 4), 128)
    assert Fraction(sum(word(z, 0).bit_count() == 4 for z in positive), len(positive)) == alpha
    rng = Random(725557)
    for _ in range(12):
        masks = [(rng.randrange(length), rng.randrange(4)) for _ in range(length)]
        scores = []
        for z in range(size):
            cuts = 0
            for i, (slot, table) in enumerate(masks):
                entry = (z >> slot) & 1
                cuts |= ((table >> entry) & 1) << i
            scores.append(word(z, cuts).bit_count() - 4)
        coefficients = scores.copy()
        for i in range(length):
            for z in range(size):
                if z & (1 << i):
                    coefficients[z] -= coefficients[z ^ (1 << i)]
        assert all(u.bit_count() <= 3 for u, a in enumerate(coefficients) if a)
        assert scores[0] % 2 == 1
        assert all(scores[z] != 0 for z in range(size) if z.bit_count() % 2 == 0)

    # Exact joint law of one random mask at three points at distance two.
    points = (0, 3, 5)
    counts = Counter()
    for a, b in product(range(3), repeat=2):
        indices = [((z >> a) & 1) + 2*((z >> b) & 1) for z in points]
        for table in range(16):
            counts[tuple((table >> i) & 1 for i in indices)] += 1
    total = sum(counts.values())
    bits = list(product(range(2), repeat=3))
    tv = sum(abs(Fraction(counts[y], total)-Fraction(1, 8)) for y in bits)/2
    assert tv <= comb(3, 2)*Fraction(1, 3)**2
    assert all(sum(counts[y] for y in bits if y[i]) * 2 == total for i in range(3))
    centered = sp.Matrix([[sp.Rational(y[i]*2-1, 2) for i in range(3)] for y in bits])
    cov = centered.T * sp.diag(*(sp.Rational(counts[y], total) for y in bits)) * centered
    assert cov.trace()**2 <= cov.rank() * sum(x**2 for x in cov)

    for x, y in combinations(range(1, 16), 2):
        pairs = Counter((((a & x).bit_count() % 2), ((a & y).bit_count() % 2)) for a in range(16))
        assert set(pairs.values()) == {4} and len(pairs) == 4
    for monomial in range(15):
        assert sum((x & monomial) == monomial for x in range(1, 16)) % 2 == (monomial == 0)
    x, y = sp.symbols("x y")
    assert sp.expand(x*x-y*y-2*y*(x-y)) == sp.expand((x-y)**2)
    primes = (3, 5, 7, 11, 13)
    s = 3
    tallies = [2 * prod(picks) for picks in combinations(primes, s)]
    assert all(0 < value <= 2**12 and value % 2 == 0 for value in tallies)
    for width in range(1, s+1):
        for picks in combinations(primes, width):
            assert any(all(value % p == 0 for p in picks) for value in tallies)
    fixed = (3, 7, 5)
    trials = list(product(primes, repeat=len(fixed)))
    count = sum(all(a != b for a, b in zip(fixed, trial)) for trial in trials)
    assert Fraction(count, len(trials)) == Fraction(len(primes)-1, len(primes))**len(fixed)
    print("Distinguished word point, coset evaluation rank, masked tally degree and joint sampling law passed.")


def check_private_word_sections():
    """Enumerate the integer refinements with uneven seed residues."""
    prime = 97
    seed_range = 1 << prime.bit_length()
    words = list(product(range(2), repeat=3))
    levels = Counter()
    original_mass = 0
    tallies = {}
    for word in words:
        tallies[word] = []
        for raw in range(seed_range):
            t = raw % prime
            tally = sum(letter * pow(t, i, prime) for i, letter in enumerate(word))
            residue = 0
            for letter in reversed(word):
                residue = (residue*t + letter) % prime
            assert tally % prime == residue
            tallies[word].append(tally)
            for response in range(seed_range):
                if (sum(word) + raw + response) % 2 == 0:
                    levels[tally - response % prime] += 1
                    original_mass += 1

    b, mass = levels.most_common(1)[0]
    assert mass * (3+1) * prime >= original_mass
    sections = {}
    for word in words:
        sections[word] = {(raw, response) for raw, tally in enumerate(tallies[word])
                          for response in range(seed_range)
                          if (sum(word)+raw+response) % 2 == 0
                          and tally - response % prime == b}
    assert sum(map(len, sections.values())) == mass
    for first, second in combinations(words, 2):
        roots = {t for t in range(prime)
                 if (tallies[first][t]-tallies[second][t]) % prime == 0}
        assert len(roots) < len(first)
        intersection = sections[first] & sections[second]
        assert all(raw % prime in roots for raw, _ in intersection)
        assert len(intersection)*prime**2 <= 4*(len(first)-1)*seed_range**2
    large = [word for word in words if 2*len(words)*len(sections[word]) >= mass]
    assert 2*len(large)*seed_range**2 >= mass
    assert all(not sections[word] <= sections[other]
               for word in large for other in words if other != word)
    print("Integer checkpoint refinements, residue-root intersections and private-word identification checked.")


def check_dual_scores():
    """Check reference subtraction, the overlap winner, and the rank calculation."""
    s, v, v0 = sp.symbols("s v v0")
    assert sp.expand((s-v)**2 - (s-v0)**2) == -2*s*v + 2*s*v0 + v**2 - v0**2
    x1, x2, x3, w, b = sp.symbols("x1 x2 x3 w b")
    score = x1*x2*x3 + b*x1*x2 + w*x2*x3 + b*w*x1
    assert sp.Poly(score, x1, x2, x3, w, b).total_degree() == 3
    for label, witness in product((0, 1), repeat=2):
        centered = score.subs({b: label, w: witness}) - score.subs({b: 0, w: 0})
        assert not centered or sp.Poly(centered, x1, x2, x3).total_degree() <= 2

    for m in range(1, 7):
        for row, col in product(range(2**m), repeat=2):
            tally = (row & col).bit_count()
            scores = [j*j-2*j*tally for j in range(m+1)]
            assert [j for j, value in enumerate(scores) if value == min(scores)] == [tally]

    actions = ((0, 0), (0, 1), (1, 2), (1, 3))
    k = len(actions)+1
    total = sp.zeros(7, 6)
    scores = []
    for label, index in actions:
        left = [(i*(index+1)+index) % 5-2 for i in range(7)]
        right = [(j*(3-index)+2*index) % 7-3 for j in range(6)]
        scores.append([[a+b for b in right] for a in left])
        term = sp.Matrix([sp.Integer(k)**(-a) for a in left]) * sp.Matrix(
            [sp.Integer(k)**(-b) for b in right]).T
        assert term.rank() == 1
        total += (-1)**label * term
    assert total.rank() <= len(actions)
    unique_label, same_label_ties = set(), 0
    for row, col in product(range(7), range(6)):
        values = [score[row][col] for score in scores]
        winners = [actions[i][0] for i, value in enumerate(values) if value == min(values)]
        if len(set(winners)) == 1:
            unique_label.add(winners[0])
            same_label_ties += len(winners) > 1
            assert sp.sign(total[row, col]) == (-1)**winners[0]
    assert unique_label == {0, 1} and same_label_ties
    print("Joint reference subtraction, every small overlap winner and the signed rank-one sum passed.")


def check_dual_profiles():
    """Compute attainable tally profiles and all proper residue histograms directly."""
    flips = ((0, 0), (5, 6), (3, 2), (7, 1))
    weights = (1, 2, 5, 3)

    def tallies(row, col):
        return tuple(((row ^ r) & (col ^ c)).bit_count() for r, c in flips)

    profiles = {tallies(row, col) for row, col in product(range(8), repeat=2)}
    for bit in (1, 2, 4):
        coefficients = [tallies(bit, bit)[j]-tallies(bit, 0)[j]
                        -tallies(0, bit)[j]+tallies(0, 0)[j] for j in range(len(flips))]
        assert {abs(a) for a in coefficients} == {1}

        def weighted_coefficient(profile):
            return sum(c*a*v for c, a, v in zip(weights, coefficients, profile))

        mixed = (weighted_coefficient(tallies(bit, bit))-weighted_coefficient(tallies(bit, 0))
                 -weighted_coefficient(tallies(0, bit))+weighted_coefficient(tallies(0, 0)))
        assert mixed == sum(c*a*a for c, a in zip(weights, coefficients))
        assert len({weighted_coefficient(p) for p in profiles}) > 1

    moduli = (4, 9, 5, 7)
    h = len(moduli)
    modulus = prod(moduli)
    indices = range(h)
    reference = {}
    for target in range(2**h):
        scores = [sum(modulus//q for j, q in enumerate(moduli) if (z ^ target) >> j & 1)
                  for z in range(2**h)]
        assert [z for z, score in enumerate(scores) if score == 0] == [target]
        assert [z for z, score in enumerate(scores) if not score % modulus] == [target]
        for size in range(h):
            for subset in combinations(indices, size):
                for label in (0, 1):
                    histogram = Counter(tuple(score % moduli[j] for j in subset)
                                        for z, score in enumerate(scores)
                                        if z.bit_count() % 2 == label)
                    assert len(histogram) == 2**size
                    assert set(histogram.values()) == {2**(h-size-1)}
                    assert histogram == reference.setdefault((label, subset), histogram)
    print("Positive-weight profile coefficients and both labels' complete proper-subset residue histograms passed.")


def check_singleton_levels():
    """Check the rival counts, the public tally, and the dense tagged reduction."""
    x, y, z, u, v = sp.symbols("x y z u v")
    public = sp.Symbol("b")
    score = x*y*z + x*y*public + (x+1)*public**2
    diff = sp.Poly(score.subs(public, v)-score.subs(public, u), x, y, z)
    assert diff.total_degree() == 2
    assert Fraction(60, 4**4) < 1
    assert all(sum(1-d*d for d in differences) == 0
               for differences in ((1, 1, 1, 1), (0, 0, 0, 2)))
    flag = sp.Poly((1-x)*(1-y)*(1-z), x, y, z)
    assert flag.total_degree() == 3 and flag.coeff_monomial(x*y*z) == -1
    assert all(flag.eval(dict(zip((x, y, z), bits))) == int(sum(bits) == 0)
               for bits in product(range(2), repeat=3))

    words = list(product(range(3), repeat=3))
    prime = 7
    tallies = [{word: sum(a * pow(r, i, prime) for i, a in enumerate(word))
                for word in words} for r in range(prime)]
    for target in words:
        for rivals in combinations([v for v in words if v != target], 2):
            bad_roots = {r for r, values in enumerate(tallies)
                         if any((values[target] - values[v]) % prime == 0 for v in rivals)}
            assert len(bad_roots) <= 4
            assert any(all(values[target] != values[v] for v in rivals) for values in tallies)
        for r, values in enumerate(tallies):
            transitions = {(0, False)}
            for i, old in enumerate(target):
                transitions = {(total + choice*pow(r, i, prime), changed or choice != old)
                               for total, changed in transitions for choice in range(3)}
            assert ((values[target], True) in transitions) == any(
                values[target] == values[v] for v in words if v != target)
    for t in range(59, 140):
        assert 2**t > 2*t*t
        assert sp.nextprime(t) <= 2*t*t

    # Use a balanced bit of a four-letter alphabet and enumerate every
    # subset of the two-bit witnesses as the accepting set of the predicate.
    labels = list(product(range(4), repeat=4))
    distinguished = (0,)*4
    for accepting_mask in range(16):
        levels = []
        for b in labels:
            tag, a, c, _ = (symbol % 2 for symbol in b)
            witness = 2*a + c
            discrepancy = 0 if accepting_mask & (1 << witness) else 3
            rank = 1 + (discrepancy**2 if tag else sum(symbol != 0 for symbol in b))
            if rank == 1 and b != distinguished:
                levels.append(b)
        assert len(levels) == accepting_mask.bit_count() * len(labels)//8
    print("Singleton degree, all fixed rival pairs, tally recovery and dense tagged complements checked.")


def check_adaptive_rival_tallies():
    """Enumerate numerical-reply transcripts over a small independent array."""
    field = 3
    labels = list(product(range(field), repeat=2))
    target = (0, 0)
    paths = {b: tuple(r*field + (b[0]+b[1]*r) % field for r in range(field)) for b in labels}
    for a, b in combinations(labels, 2):
        assert len(set(paths[a]) & set(paths[b])) <= 1
    initial, second = defaultdict(Counter), defaultdict(Counter)
    for array in product(range(field), repeat=field**2):
        target_value = sum(array[i] for i in paths[target])
        probe_index = field + (target_value+1) % field
        probe_value = array[probe_index]
        first = labels[1 + (target_value+probe_value) % (len(labels)-1)]
        assert set(paths[first]) - set(paths[target]) - {probe_index}
        first_value = sum(array[i] for i in paths[first])
        first_transcript = (target_value, probe_value, first)
        initial[first_transcript][first_value == target_value] += 1
        used = {probe_index, *paths[target], *paths[first]}
        choices = [b for b in labels if set(paths[b])-used]
        next_label = choices[(first_value+probe_value) % len(choices)]
        next_value = sum(array[i] for i in paths[next_label])
        next_transcript = (*first_transcript, first_value, next_label)
        second[next_transcript][next_value == target_value] += 1
    for transcripts in (initial, second):
        assert sum(row.total() for row in transcripts.values()) == field**(field**2)
        assert all(field*row[True] <= row.total() for row in transcripts.values())
    print("All 19,683 small private arrays satisfy the conditional collision bound at both adaptive queries.")


def check_fixed_rival_targets():
    """Check the binary recoding symmetry separately from the transcript count."""
    t = sp.Symbol("t")
    modulus = sp.Poly(t**3 + t + 1, t, modulus=2)
    assert modulus.is_irreducible
    polys = [sp.Poly(sum(t**i for i in range(3) if value & (1 << i)), t, modulus=2)
             for value in range(8)]
    mul = [[polys.index((a*b) % modulus) for b in polys] for a in polys]
    labels = 60
    k = labels.bit_length()-1
    cube = 1 << k
    evaluations = []
    for code in range(labels):
        field_values = []
        for r in range(8):
            value = 0
            for i in reversed(range(k+1)):
                value = mul[r][value] ^ ((code >> i) & 1)
            field_values.append(value)
        evaluations.append(field_values)
    for a, b in combinations(evaluations, 2):
        assert sum(x == y for x, y in zip(a, b)) <= k
    assert all(min(rank, (rank+cube) % labels) < cube for rank in range(labels))

    rng = Random(5557)
    array = [[rng.randrange(4) for _ in range(8)] for _ in range(8)]
    original = [sum(row[v] for row, v in zip(array, values)) for values in evaluations[:cube]]
    for mask in range(cube):
        shifted = [[row[c ^ evaluations[mask][r]] for c in range(8)] for r, row in enumerate(array)]
        values = [sum(row[v] for row, v in zip(shifted, path)) for path in evaluations[:cube]]
        assert values == [original[i ^ mask] for i in range(cube)]

    for data in product(range(2), repeat=4):
        for target, claim in product(range(2), range(4)):
            tally = data[target] + data[2]
            score = 1+(tally-claim)**2 if data[3] else sum(data)+int(target != 0)
            assert (score == 0) == (sum(data) == 0 and target == 0)
    for n in (64, 96, 128):
        h = 1 << ((n//8).bit_length()-1)
        assert (1 << (2*h))*n*n + n < 2**(n-1)-1
        worst_m = 2**n-2
        failure = Fraction(1, 8) + 4*worst_m*(Fraction(n**3, 2**(n*n)) + Fraction(1, 60**n))
        assert failure + Fraction(1, 60) < 1
    print("Fixed-target binary recoding, every field translation, globally active markers and trial bounds checked.")


def check_addressed_columns():
    """Compare the doubled lookup to polynomial coefficients and to actual bits."""
    variable = sp.Symbol("z")
    for players, alphabet in ((2, 2), (3, 4), (4, 4)):
        inputs = players - 1
        pairs = list(product(range(alphabet), repeat=2))
        zero_count = 0
        for choices in product(pairs, repeat=inputs):
            direct_support = 0
            for term in product(*choices):
                direct_support ^= 1 << sum(term)
            coefficients = 1
            for first, second in choices:
                coefficients = (coefficients << first) ^ (coefficients << second)
            assert coefficients == direct_support
            assert (coefficients == 0) == any(a == b for a, b in choices)
            zero_count += coefficients == 0
            if (players, alphabet) == (3, 4):
                width = inputs * (alphabet - 1) + 1
                sign_sum = sum((-1)**((table & direct_support).bit_count())
                               for table in range(1 << width))
                assert sign_sum == (1 << width if coefficients == 0 else 0)
        assert Fraction(zero_count, len(pairs)**inputs) == 1 - Fraction(alphabet-1, alphabet)**inputs
    sample = [(1, 4), (2, 5), (0, 2)]
    poly = sp.Poly(prod(variable**a + variable**b for a, b in sample), variable, modulus=2)
    occurrences = Counter(map(sum, product(*sample)))
    assert all(int(poly.nth(i)) % 2 == occurrences[i] % 2 for i in range(poly.degree()+1))

    rng = Random(5557)
    for players in range(2, 65):
        inputs = players - 1
        alphabet = 1 << (2*inputs - 1).bit_length()
        mask = (1 << (inputs * (alphabet - 1)).bit_length()) - 1
        values = [rng.randrange(alphabet) for _ in range(inputs)]
        expected = sum(values)
        while len(values) >= 3:
            size = len(values)
            compressed = []
            for i in range(0, size-2, 3):
                a, b, c = values[i:i+3]
                compressed.extend((a ^ b ^ c, (((a & b) | (a & c) | (b & c)) << 1) & mask))
            compressed.extend(values[3*(size//3):])
            assert 5*len(compressed) <= 4*size
            assert sum(compressed) & mask == expected
            values = compressed
        assert sum(values) & mask == expected
    print("Addressed-column mixed differences, last-row sign averages and carry-save address sums passed.")

    # A genuine common shift with seven or eight ones per digit.
    original = [31] * 8 + [0] * 8
    shifted = [511] * 7 + [255] + [0] * 8
    modulus = 512
    shifts = [(u-x) % modulus for u, x in zip(shifted, original)]
    assert sum(shifts) % modulus == 0
    counts = [sum((u >> j) & 1 for u in shifted) for j in range(9)]
    assert set(counts) == {7, 8}
    address = sum(original)
    assert sum(c << j for j, c in enumerate(counts)) % modulus == address
    table = [rng.randrange(2) for _ in range(16*31+1)] + [0] * 15
    table[address] = 1
    assert len(table) == modulus

    # For P=2 the counts in {7,8} are specified by their parities.
    # A degree-nine function of the data rows has zero order-sixteen difference.
    # The proper-subset expansion checks the missing-player protocol independently.
    def lookup(digit_parities):
        decoded = sum((8-((digit_parities >> j) & 1)) << j for j in range(9))
        return table[decoded % modulus]

    parities = [0]
    for row in shifted:
        parities += [value ^ row for value in parities]
    result = 0
    for value in parities[:-1]:
        result ^= lookup(value)
    assert result == lookup(parities[-1]) == table[address]
    for a in range(6):
        power = 1 << a
        for tally in range(55):
            for target in range(power):
                match = prod(1 ^ ((target >> i) & 1) ^ (comb(tally, 1 << i) % 2)
                             for i in range(a))
                assert match == (tally % power == target)
    for players in range(2, 7):
        for subset_size in range(1, players):
            for subset in combinations(range(players), subset_size):
                for bits in product((0, 1), repeat=subset_size):
                    free = dict(zip(subset, bits))
                    data_sum = sum(free.get(i, 0) for i in range(players-1))
                    if players-1 in free:
                        selected = free[players-1] if data_sum == subset_size-1 else 0
                    else:
                        selected = int(data_sum == subset_size)
                    assert selected == prod(bits)
    print("Shifted lookup reconstruction, binary tally indicators and proper-subset protocol passed.")


def check_subgroup_scores():
    """Compare the score decoder to multiplication of actual five-letter permutations."""
    rotation = (1, 2, 0, 3, 4)
    reflection = (1, 0, 2, 4, 3)
    coordinates = list(product(range(3), range(2)))
    letters = {}
    for a, b in coordinates:
        letters[a, b] = ordered_product([rotation]*a + [reflection]*b)
    assert len(set(letters.values())) == 6
    assert all(even(g) for g in letters.values())
    for (a, b), (c, e) in product(coordinates, repeat=2):
        assert compose(letters[a, b], letters[c, e]) == letters[(a + (-1)**b*c) % 3, (b+e) % 2]
    for length in range(1, 6):
        precision = (4*length).bit_length()
        modulus = 1 << precision
        def lift(tally):
            return sum(comb(2*precision-1, h)*tally**h*(1-tally)**(2*precision-1-h)
                       for h in range(precision, 2*precision))
        lifts = [lift(j) for j in range(length+1)]
        accepted_levels = Counter()
        for word in product(coordinates, repeat=length):
            flips = actual = encoded = 0
            for a, b in word:
                actual += a*(-1)**flips
                encoded += a*(1-2*lifts[flips])
                flips += b
            recovered = (encoded+modulus//2) % modulus - modulus//2
            assert recovered == actual
            identity = ordered_product(letters[g] for g in word) == IDENTITY
            assert identity == (flips % 2 == 0 and recovered % 3 == 0)
            if identity:
                accepted_levels[flips, encoded] += 1
        assert sum(accepted_levels.values()) == 6**(length-1)
        assert max(accepted_levels.values()) * len(accepted_levels) >= 6**(length-1)
    print("All words through length five on the six-element subgroup passed the lifted-tally identity test.")


def compose(left, right):
    """Apply left first, as in the word-problem encoding."""
    return tuple(right[i] for i in left)


def check_permutation_calibration():
    """Check the reference law, the addressed commutator and the key switch."""
    def inv(p):
        return tuple(p.index(i) for i in range(len(p)))

    def word(*entries):
        p = tuple(range(len(entries[0])))
        for entry in entries:
            p = compose(p, entry)
        return p

    group = tuple(permutations(range(3)))
    for first, second in product(group, repeat=2):
        p = word(first, second)
        conjugates = {word(inv(k), inv(p), k) for k in group}
        conditional = defaultdict(Counter)
        for k0, k1, k2 in product(group, repeat=3):
            data = word(inv(k0), first, k1), word(inv(k1), second, k2)
            conditional[data][word(inv(k0), k2)] += 1
        assert len(conditional) == len(group)**2
        for data, observed in conditional.items():
            expected = {word(c, *data) for c in conjugates}
            assert set(observed) == expected
            assert set(observed.values()) == {len(group) // len(expected)}

        lifted = tuple(4*p[v] + t for v in range(3) for t in range(4))
        for i, j in product(range(3), repeat=2):
            h = tuple(4*v + (3-t if v == i and t in (1, 2) else t)
                      for v in range(3) for t in range(4))
            g = tuple(4*v + (5-t if v != j and t in (2, 3) else t)
                      for v in range(3) for t in range(4))
            swap = word(inv(lifted), h, lifted)
            result = word(swap, g, swap, g)
            moved = {u for u in range(12) if result[u] != u}
            expected = set() if p[i] == j else {4*p[i] + t for t in (1, 2, 3)}
            assert moved == expected and word(result, result, result) == tuple(range(12))

    # Count disjoint cycles directly by cycle decomposition, independently
    # of the ordered-list formula. Extra fixed points are included.
    for n in range(3, 9):
        counts = Counter()
        for p in permutations(range(n)):
            if word(p, p, p) == tuple(range(n)):
                counts[sum(i != j for i, j in enumerate(p)) // 3] += 1
        for k, count in counts.items():
            expected = prod(range(n-3*k+1, n+1)) // (3**k * prod(range(1, k+1)))
            assert count == expected

    cycle = (1, 2, 0, 3)
    identity = tuple(range(4))
    all_four = tuple(permutations(range(4)))
    for first in all_four:
        if first[0] == 1:
            continue
        for second in all_four:
            p = word(first, second)
            for new_first in all_four:
                key = int(new_first[0] == 1)
                tau = cycle if key else identity
                new_second = word(inv(new_first), tau, p)
                assert word(inv(tau), new_first, new_second) == p
                claimed_p = word(new_first, new_second)
                for i, j in product(range(4), repeat=2):
                    hybrid = []
                    for s in (0, 1):
                        value = 2*int(p[(cycle if s else identity)[i]] == j)-1
                        old_score = value-4*s
                        coefficient_change = -4*key + 8*s*key
                        hybrid.append(old_score+coefficient_change)
                    assert (max(hybrid) > 0) == (claimed_p[i] == j)
    print("Permutation calibration: all two-layer S3 mask laws, tagged commutators, small cycle classes and genuine key switches passed.")


def check_selective_calibration():
    """Reconstruct the data-degree split of (147) from its truth table."""
    markers = 6
    key_width = 2
    bit_count = markers + key_width
    cube = range(1 << bit_count)
    all_markers = (1 << markers)-1

    def genuine_key(data):
        return data >> markers if data & all_markers == all_markers else 0

    def split(values):
        coefficients = list(values)
        for bit in range(bit_count):
            for mask in cube:
                if (mask >> bit) & 1:
                    coefficients[mask] -= coefficients[mask ^ (1 << bit)]
        low = [c if m.bit_count() <= markers else 0 for m, c in enumerate(coefficients)]
        high = [c-l for c, l in zip(coefficients, low)]
        for bit in range(bit_count):
            for mask in cube:
                if (mask >> bit) & 1:
                    low[mask] += low[mask ^ (1 << bit)]
                    high[mask] += high[mask ^ (1 << bit)]
        return low, high

    parts = [split([(s ^ genuine_key(a)).bit_count() for a in cube])
             for s in range(1 << key_width)]
    width = 2*bit_count
    target_cycle = tuple(range(1, width)) + (0,)
    tau = [tuple(range(width))]
    for start in range(1, 1 << key_width):
        t = list(range(width))
        t[0], t[start], t[start+1] = start, start+1, 0
        tau.append(tuple(t))
    for tested in cube:
        actual_key = genuine_key(tested)
        inv_tau = tuple(tau[actual_key].index(i) for i in range(width))
        first = tuple(i ^ ((tested >> (i // 2)) & 1) for i in range(width))
        p = compose(first, target_cycle)
        for supplied in range(1 << key_width):
            alternative = all_markers | (supplied << markers)
            distance = [low[tested]+high[alternative] for low, high in parts]
            assert distance == [(s ^ supplied).bit_count() for s in range(1 << key_width)]
            expected = compose(compose(tau[supplied], inv_tau), p)
            for i in range(width):
                # Invalid circuits incur an integer penalty and cannot pass
                # a bounded +/-1 terminal score. Evaluate every zero-penalty s.
                passing = {p[inv_tau[tau[s][i]]] for s, d in enumerate(distance) if d == 0}
                assert passing == {expected[i]}
    for x, y, h, v, reported in product(range(2), repeat=5):
        penalty = (h-x*y)**2 + (v-(1-h))**2 + (reported-v)**2
        assert (penalty == 0) == (h == x*y and v == 1-h and reported == v)

    for width in range(3, 9):
        cycle = (1, 2, 0) + tuple(range(3, width))
        for t in range(1, width):
            sets = [frozenset(s) for s in combinations(range(width), t)]
            moved = sum(frozenset(cycle[i] for i in s) != s for s in sets)
            assert moved == 3*comb(width-2, t-1)
        for t in range(1, 4):
            tuples_moved = sum(tuple(cycle[i] for i in u) != u
                               for u in product(range(width), repeat=t))
            assert tuples_moved == width**t-(width-3)**t
    print("Selective calibration: Boolean data-degree split, switchable product graphs, gate penalties and tuple/subset cycle counts passed.")


def check_masked_endpoint_lists():
    """Verify the conditional reference law, packing and disjoint edit test."""
    group = tuple(permutations(range(3)))
    inverse_map = {g: tuple(g.index(i) for i in range(3)) for g in group}
    for first, second in product(group, repeat=2):
        actual = compose(first, second)
        for start in range(3):
            for query in range(3):
                observed = defaultdict(Counter)
                for a, b, c in product(group, repeat=3):
                    x = compose(compose(inverse_map[a], first), b)
                    y = compose(compose(inverse_map[b], second), c)
                    observed[a[start], x, y][c[query]] += 1
                assert len(observed) == 3*len(group)**2
                for (shifted_start, x, y), counts in observed.items():
                    end = y[x[shifted_start]]
                    if actual[start] == query:
                        assert counts == {end: 2}
                    else:
                        assert counts == {v: 1 for v in range(3) if v != end}

    def distance(x, y):
        return sum(a != b for a, b in zip(x, y))

    rng = Random(5557)
    for alph in (2, 3):
        k = 5
        false_cube = list(product(range(alph), repeat=k))
        volume = 1+k*(alph-1)
        for _ in range(4):
            coefficients = [rng.randint(-4, 4) for _ in range(k)]
            scores = {v: sum(a*b for a, b in zip(v, coefficients))**2 % 17
                      for v in false_cube}
            peaks = [v for v in false_cube if all(scores[v] > scores[u]
                     for u in false_cube if 1 <= distance(v, u) <= 2)]
            assert all(distance(a, b) > 2 for a, b in combinations(peaks, 2))
            union = {u for u in false_cube if any(distance(u, p) <= 1 for p in peaks)}
            assert len(union) == volume*len(peaks) <= len(false_cube)
        zero = (0,)*k
        for h in range(k):
            rival = zero[:h] + (1,) + zero[h+1:]
            for z in false_cube:
                if z != rival and z[h] == rival[h]:
                    assert distance(z, zero) > distance(rival, zero)
    # The recurrence factor in two comparisons with reversed arguments is two.
    a, b = sp.symbols("endpoint_a endpoint_b")
    assert sp.expand((a-b)-(b-a)) == 2*a-2*b
    print("Masked endpoint lists: all S3 conditional reference laws, disjoint local-maximum balls and the identity-word edit obstruction passed.")


def ordered_product(word):
    result = IDENTITY
    for letter in word:
        result = compose(result, letter)
    return result


def inverse(g):
    return tuple(g.index(i) for i in IDENTITY)


def even(g):
    return sum(x > y for x, y in combinations(g, 2)) % 2 == 0


def check_neutral_padding():
    """Check hidden positions, fixed negative subsequences and degree after restriction."""
    for length in range(1, 10):
        for active in range(1, length + 1):
            hist = sp.zeros(length, active)
            for slots in combinations(range(length), active):
                for rank, position in enumerate(slots):
                    hist[position, rank] += 1
            for i, j in product(range(length), range(active)):
                expected = comb(i, j) * comb(length - i - 1, active - j - 1)
                assert hist[i, j] == expected
            assert hist[:active, :].det() > 0

    length, prefix_length = 5, 3
    group = tuple(p + ((3, 4) if even(p) else (4, 3)) for p in permutations(range(3)))
    assert group[0] == IDENTITY and all(even(g) for g in group)
    accepted = []
    for z in product(group, repeat=length):
        if ordered_product(z) == IDENTITY:
            accepted.append(z)
    prefix_counts = Counter(z[:prefix_length] for z in accepted)
    assert len(prefix_counts) == len(group) ** prefix_length
    assert set(prefix_counts.values()) == {len(group) ** (length - 1 - prefix_length)}
    successful = [z for z in accepted if z[0] in group[:3]]
    candidates = [(group[1],), (group[2], group[1]), (group[2], group[1], group[2])]
    compatible = set()
    for subsequence in candidates:
        assert ordered_product(subsequence) != IDENTITY
        prefixes = set()
        for slots in combinations(range(length), len(subsequence)):
            z = [IDENTITY] * length
            for position, symbol in zip(slots, subsequence):
                z[position] = symbol
            prefixes.add(tuple(z[:prefix_length]))
            for rank, position in enumerate(slots):
                assert sum(g != IDENTITY for g in z[:position]) == rank
        assert len(prefixes) <= 2 ** prefix_length
        compatible.update(prefixes)
    alpha = Fraction(len(successful), len(accepted))
    assert len(candidates) * Fraction(2, len(group)) ** prefix_length <= alpha / 2
    remaining = Counter(z[:prefix_length] for z in successful if z[:prefix_length] not in compatible)
    chosen, mass = remaining.most_common(1)[0]
    assert 2 * sum(remaining.values()) >= len(successful)
    assert Fraction(mass, len(accepted)) >= alpha / (2 * len(group) ** prefix_length)
    assert all(sum(a != b for a, b in zip(chosen, v)) >= 1 for v in compatible)

    for size in range(2, 9):
        lower_up = sp.zeros(1, 0)
        for degree in range(size // 2):
            lower = list(combinations(range(size), degree))
            upper = list(combinations(range(size), degree + 1))
            up = sp.Matrix([[int(set(a).issubset(b)) for a in lower] for b in upper])
            assert up.T * up - lower_up * lower_up.T == (size - 2 * degree) * sp.eye(len(lower))
            lower_up = up
    for size, degree, t in ((6, 0, 3), (6, 1, 2), (8, 2, 2), (10, 2, 3)):
        masks = tuple(sum(1 << i for i in indices) for indices in combinations(range(size), degree))
        values = []
        for x in range(1 << size):
            original = sum((-1) ** j * (j + 1) for j, mask in enumerate(masks) if x & mask == mask)
            transformed = original * (1 + comb(x.bit_count(), t))
            assert (original == 0) == (transformed == 0)
            values.append(transformed)
        for i in range(size):
            for x in range(1 << size):
                if x & (1 << i):
                    values[x] -= values[x ^ (1 << i)]
        assert max(x.bit_count() for x, coeff in enumerate(values) if coeff) == degree + t
    n, u = sp.symbols("n u")
    assert sp.expand(n**2 / 4 - u * (n - u) - (n - 2 * u)**2 / 4) == 0
    print("Neutral padding, prefix exclusion, up/down identities and exact restricted degrees checked.")


def check_checkpoint_sections():
    """Compare the contraction formula with exact scalar products over free checkpoints."""
    from math import log2

    import numpy as np

    rng = Random(5557)
    for m, lengths in ((4, (1, 2, 3, 4)), (5, (1, 2))):
        group = [g for g in permutations(range(m)) if even(g)]
        count = len(group)
        r = m - 1
        indices = {g: i for i, g in enumerate(group)}
        mul = np.array([[indices[compose(g, h)] for h in group] for g in group])
        inv = [indices[tuple(g.index(j) for j in range(m))] for g in group]
        char = [sum(j == h for j, h in enumerate(g)) - 1 for g in group]
        cent = max(int(np.count_nonzero(mul[h] == mul[:, h])) for h in range(1, count))
        assert cent == {4: 4, 5: 5}[m]
        # Twice the entry at the unit vector (e_0-e_1)/sqrt(2).
        col = (1, -1) + (0,) * (m-2)
        entry = np.array([col[g[0]]-col[g[1]] for g in group])
        assert max(abs(x) for x in char[1:]) == 1
        for s in lengths:
            zwords = np.indices((count,)*s).reshape(s, -1)
            if m == 4 and s == 2:
                examples = list(product(range(count), repeat=s))
            else:
                examples = [(0,)*s] + [tuple(rng.randrange(count) for _ in range(s))
                                         for _ in range(10)]
                examples.append((next(i for i in range(1, count) if abs(entry[i]) == 2),)
                                + (0,)*(s-1))
            endpoints = []
            for a in examples:
                endpoint = np.zeros(count**s, dtype=int)
                for letter, z in zip(a, zwords, strict=True):
                    endpoint = mul[mul[endpoint, letter], z]
                endpoints.append(endpoint)
            values = entry[np.array(endpoints)]
            gram = values @ values.T
            for i, a in enumerate(examples):
                for j, b in enumerate(examples):
                    rel = [mul[u, inv[v]] for u, v in zip(a, b, strict=True)]
                    actual = Fraction(r * int(gram[i, j]), 4 * count**s)
                    expected = Fraction(int(entry[rel[0]]) * prod(char[h] for h in rel[1:]),
                                        2 * r**(s-1))
                    assert actual == expected
                    assert abs(actual) <= Fraction(1, r**max(0, sum(u != v for u, v in zip(a,b))-1))
            for _ in range(8):
                chosen = rng.sample(range(len(examples)), rng.randrange(1, min(6, len(examples))))
                common = int(np.count_nonzero(np.all(np.array([endpoints[j] for j in chosen]) == 0,
                                                     axis=0)))
                if common:
                    choices = {examples[j] for j in chosen}
                    branch = {next(k for k in range(s) if a[k] != b[k])
                              for a, b in combinations(choices, 2)}
                    assert s-1 not in branch
                    assert len({tuple(a[k] for k in sorted(branch)) for a in choices}) == len(choices)
                    assert Fraction(common, count**(s-1)) <= Fraction(cent, count)**len(branch)
            if (m,s) != (4,2):
                continue
            # Every nonempty section inside the identity pair's relation.
            # Row differences at the first differing letter impose a centralizer condition.
            all_results = np.array(endpoints)
            permitted = np.flatnonzero(endpoints[0] == 0)
            for mask in range(1, 1 << len(permitted)):
                t = [word for j, word in enumerate(permitted) if (mask >> j) & 1]
                rows = np.flatnonzero(np.all(all_results[:, t] == 0, axis=1))
                assert len({examples[j][0] for j in rows}) == len(rows)
                assert len(t) <= (cent if len(rows) > 1 else count)
            # A uniform independent data tag shortens the first-coordinate domain.
            # Aggregate accepted triples by endpoint and entire resulting zero set.
            joint = Counter()
            compatible = {}
            for a_index, endpoints_for_a in enumerate(endpoints):
                for tag in range(count):
                    accepted = tuple(np.flatnonzero((endpoints_for_a == 0) & (zwords[0] < tag)))
                    if accepted:
                        joint[a_index, accepted] += len(accepted)
                        if accepted not in compatible:
                            matches = sum(np.all(e[list(accepted)] == 0) for e in endpoints)
                            compatible[accepted] = matches
                            assert int(matches)*len(accepted)*r**(2*s) <= count**(2*s)
            total = sum(joint.values())
            mass = total / (len(examples)*count**(s+1))
            by_data, by_section = Counter(), Counter()
            for (a_index, section), weight in joint.items():
                by_data[a_index] += weight
                by_section[section] += weight
            info = sum((weight/total) * log2(weight*total/(by_data[a_index]*by_section[section]))
                       for (a_index, section), weight in joint.items())
            assert info >= 2*s*log2(r) + log2(mass) - 1e-12
    print("Checkpoint overlaps, first-difference centralizers, all 4095 A4 two-slot sections and size-biased entropy passed.")


def check_local_checkpoint_lists():
    """Enumerate conditional endpoint laws for adaptive private data probes."""
    group = [g for g in permutations(range(4)) if even(g)]
    indices = {g: i for i, g in enumerate(group)}
    mul = [[indices[compose(g, h)] for h in group] for g in group]
    count = len(group)
    outcomes = {}
    covered = set()
    for reply in range(4):
        for data in product(range(count), repeat=4):
            endpoints = (mul[data[0]][data[1]], mul[data[2]][data[3]])
            first_slot = 2 * (reply % 2)
            first = data[first_slot]
            second_slot = (first_slot+1) if (first+reply) % 3 else (first_slot+2) % 4
            second = data[second_slot]
            key = (reply, first_slot, first, second_slot, second)
            outcomes.setdefault(key, Counter())[endpoints] += 1
            predicted = (mul[first][second], reply)
            if first_slot == 2:
                predicted = tuple(reversed(predicted))
            following = ((predicted[0]+1) % count, predicted[1])
            if endpoints in (predicted, following):
                covered.add(data)
    for (_, i, _, j, _), posterior in outcomes.items():
        complete = int(i//2 == j//2 and i != j)
        assert len(posterior) == count**(2-complete)
        assert len(set(posterior.values())) == 1
    assert Fraction(len(covered), count**4) <= Fraction(4*2, count)
    print("Adaptive local-checkpoint lists passed on every four-letter A4 data word and four predicted replies.")


def check_checkpoint_phase():
    """Direct small-matrix check of the invariant projection and the phase descent."""
    import numpy as np

    rng = Random(5557)
    for m in (4, 5):
        group = [g for g in permutations(range(m)) if even(g)]
        r = m-1
        basis, _ = np.linalg.qr(np.eye(m)[:, :r] - np.eye(m)[:, [-1]])
        rho = np.array([basis.T @ np.eye(m)[list(g)] @ basis for g in group])
        doubled = np.array([np.kron(a, a) for a in rho])
        boundary = np.eye(r).reshape(-1) / np.sqrt(r)
        fixed = np.outer(boundary, boundary)
        assert np.max(np.abs(doubled.mean(axis=0) - fixed)) < 1e-13
        trace = np.trace(rho, axis1=1, axis2=2)
        assert abs(np.mean(trace**2)-1) < 1e-13 and np.mean(np.abs(trace)) <= 1+1e-13
        for _ in range(40):
            x,y,z,zp,w,wp = [rng.randrange(len(group)) for _ in range(6)]
            left = np.kron(rho[z], rho[zp])
            right = np.kron(rho[w], rho[wp])
            matrix = doubled[x] @ left @ doubled[y] @ right
            base = fixed @ left @ fixed @ right
            diff_x = (doubled[x]-fixed) @ left @ doubled[y] @ right
            diff_y = fixed @ left @ (doubled[y]-fixed) @ right
            assert np.max(np.abs(matrix-base-diff_x-diff_y)) < 1e-13
            assert abs(boundary @ left @ boundary - np.trace(rho[z] @ rho[zp].T)/r) < 1e-13
            expected = (rho[x] @ rho[z] @ rho[y] @ rho[w])[0,0]
            expected *= (rho[x] @ rho[zp] @ rho[y] @ rho[wp])[0,0]
            assert abs(matrix[0,0]-expected) < 1e-13
        if m == 4:
            size = len(group)
            phase_values = np.empty((size**2, size**2), dtype=complex)
            for i, (x,y) in enumerate(product(range(size), repeat=2)):
                for j, (z,w) in enumerate(product(range(size), repeat=2)):
                    p = (x+y)**2 + (x+2*y)*z*w + 2*x*y*w
                    entry = (rho[x] @ rho[z] @ rho[y] @ rho[w])[0,0]
                    phase_values[i,j] = np.exp(2j*np.pi*(p % 13)/13) * entry
            c = abs(phase_values.mean())**2
            doubled_mean = np.mean(abs(phase_values.mean(axis=1))**2)
            direct = (phase_values.T @ phase_values.conj()).mean()/size**2
            assert c <= doubled_mean+1e-13 and abs(direct-doubled_mean) < 1e-13
    print("Checkpoint phase descent passed tensor projection, telescoping and direct doubled-mean checks.")


def check_shared_moments():
    """Integer histograms after share averaging and in the matched-moment obstruction."""
    from math import lcm

    group = [g for g in permutations(range(4)) if even(g)]
    moments = defaultdict(lambda: [0]*4)
    for word in product(group, repeat=3):
        out = compose(compose(word[0], word[1]), word[2])
        score = sum(g == group[0] for g in word)
        for j in range(4):
            moments[out][j] += score**j
    assert len({tuple(row[:3]) for row in moments.values()}) == 1
    assert len({row[3] for row in moments.values()}) > 1

    for d in range(1, 21):
        nodes = [0,1] + [16*j*j for j in range(1,d+1)]
        lagrange = [Fraction(1, prod(x-y for y in nodes if x != y)) for x in nodes]
        masses = [c/lagrange[0] for c in lagrange]
        for j in range(1, d+1):
            assert abs(masses[j+1]) == Fraction(2*comb(2*d,d-j), (16*j*j-1)*comb(2*d,d))
        b = comb(2*d,d)*lcm(*range(1,4*d+2))
        assert b.bit_length() <= 18*d+5
        assert all((b*c).denominator == 1 for c in masses)
        plus = [max(0, int(b*c)) for c in masses]
        minus = [max(0, -int(b*c)) for c in masses]
        n = sum(plus)
        assert n == sum(minus) and 2*n <= 3*plus[0] and minus[0] == 0
        sample_group = 1
        while sample_group < n:
            sample_group *= len(group)
        for total in (1 << (n-1).bit_length(), sample_group):
            mult = total//n
            lhist, rhist = [[mult*a for a in h] for h in (plus,minus)]
            lhist[1] += total-mult*n
            rhist[1] += total-mult*n
            assert 3*lhist[0] >= total and rhist[0] == 0
            for j in range(d+1):
                assert sum((a-bb)*x**j for a, bb, x in zip(lhist, rhist, nodes, strict=True)) == 0
    print("Three-share product moments and 20 exact integer matched-moment pairs passed on finite sample spaces.")


def check_checkpoint_seeds():
    """Trace shifts in the binary tower and a singleton-state product estimate."""
    from functools import cache

    import numpy as np

    @cache
    def multiply(degree, x, y):
        if degree == 1:
            return x & y
        half = degree//2
        mask = (1 << half)-1
        xl, xh = x & mask, x >> half
        yl, yh = y & mask, y >> half
        top = multiply(half, xh, yh)
        lo = multiply(half, xl, yl) ^ multiply(half, 1 << (half-1), top)
        hi = multiply(half, xl, yh) ^ multiply(half, xh, yl) ^ top
        return lo | (hi << half)

    for degree in (1, 2, 4, 8):
        for x in range(1 << degree):
            conjugate = x
            absolute_trace = 0
            for _ in range(degree):
                absolute_trace ^= conjugate
                conjugate = multiply(degree, conjugate, conjugate)
            assert conjugate == x and absolute_trace == x >> (degree-1)
            if x:
                assert sum(multiply(degree, x, y) == 1 for y in range(1 << degree)) == 1

    b = 6
    degree = 4
    size = 1 << b
    shifts = Counter()
    for x,y in product(range(1 << degree), repeat=2):
        power, shift = 1, 0
        for j in range(b):
            shift |= (multiply(degree, y, power) >> (degree-1)) << j
            power = multiply(degree, power, x)
        shifts[shift] += 1
    lam = Fraction(b-1, 1 << degree)
    for c in range(1,size):
        walsh = sum((-1)**((c&t).bit_count())*v for t,v in shifts.items())
        assert Fraction(abs(walsh), 1 << (2*degree)) <= lam

    group = [g for g in permutations(range(4)) if even(g)]
    idx = {g: i for i,g in enumerate(group)}
    mul = np.array([[idx[compose(g,h)] for h in group] for g in group])
    g = len(group)
    seeded = np.zeros((g,g), dtype=int)
    for v in range(size):
        for t, freq in shifts.items():
            seeded[v % g, (v^t) % g] += freq
    denominator = int(seeded.sum())
    base_error = sum(abs(Fraction(sum(v % g == x for v in range(size)),size) - Fraction(1,g))
                     for x in range(g))
    x,y = np.indices((g,g))
    tests = np.array([mul[mul[mul[a,x],bval],y] == 0 for a,bval in product(range(g), repeat=2)])
    rng = Random(5557)
    for _ in range(150):
        rows = rng.sample(range(g*g), rng.randint(1,9))
        accepts = np.all(tests[rows],axis=0)
        direct = Fraction(int((seeded*accepts).sum()),denominator)
        uniform = Fraction(int(accepts.sum()),g*g)
        assert abs(direct-uniform) <= 2*base_error+lam
    print("Binary tower traces, all shift characters and seeded simultaneous endpoint tests passed.")


def check_single_run_certificates():
    """Try every proposed run product and both local twists in the actual A5 table."""
    group = [g for g in permutations(range(5)) if even(g)]
    idx = {g: i for i,g in enumerate(group)}
    mul = [[idx[compose(g,h)] for h in group] for g in group]
    inv = [idx[inverse(g)] for g in group]
    twists = [idx[(1,2,0,3,4)], idx[(3,1,2,4,0)]]
    assert [i for i in range(len(group)) if all(mul[i][t]==mul[t][i] for t in twists)] == [0]
    rng = Random(5557)
    for length in range(2,7):
        for _ in range(7):
            a = [rng.randrange(len(group)) for _ in range(length)]
            for i in range(length):
                def product_with(z):
                    state = 0
                    for aj,zj in zip(a,z,strict=True):
                        state = mul[mul[state][aj]][zj]
                    return state

                z = [0]*length
                z[-1] = inv[product_with(z)]
                assert product_with(z) == 0
                for h in range(len(group)):
                    answers = []
                    for t in twists:
                        changed = z.copy()
                        changed[i-1] = mul[z[i-1]][t]
                        changed[i] = mul[mul[mul[inv[h]][inv[t]]][h]][z[i]]
                        answers.append(product_with(changed) == 0)
                    assert all(answers) == (h == a[i])
    for bound in range(1,8):
        base = 1 << (2*bound+1).bit_length()
        for scores in product(range(-bound,bound+1),repeat=3):
            assert (sum(base**j*v for j,v in enumerate(scores)) == 0) == (scores == (0,0,0))
    print("Three-completion certificates passed every proposed A5 value, cyclic boundary runs and signed digit packing.")


def check_checkpoint_calibration():
    from math import factorial

    for table in product(range(3), repeat=4):
        for x, z in product(range(2), repeat=2):
            refined = [table[2*x+z] + 3*(x != label) for label in range(2)]
            assert (min(refined) == 0) == (table[2*x+z] == 0)
        for label, anchor in product(range(2), repeat=2):
            offsets = [table[2*x+anchor] + 3*(x != label) for x in range(2)]
            for x, z in product(range(2), repeat=2):
                value = table[2*x+z] + 3*(x != label)
                assert value - offsets[x] + max(offsets) > 0

    group = [g for g in permutations(range(5)) if even(g)]
    h = (1, 0, 3, 2, 4)
    sign = {g: 1 if g < compose(g, h) else -1 for g in group}
    assert all(sign[compose(inverse(g), h)] == -sign[inverse(g)] for g in group)
    variable = sp.Symbol("b")
    for length in (3, 7):
        size = 1 << length
        for degree in range(2, length+1):
            supports = [s for s in range(size) if s.bit_count() == degree]
            fourier_sum = [sum((-1)**((t & s).bit_count()) for s in supports)
                           for t in range(size)]
            target = (degree+1) % (length+1)
            marker = sp.Poly((variable-target)**2 * (1+variable)**(degree-2), variable)
            assert marker.LC() == 1 and marker.degree() == degree
            for tally in range(length+1):
                masks = [s for s in range(size) if s.bit_count() == tally]
                weights = [1+(s % 11) for s in masks]
                mass = sum(weights)
                values = [sum(weight * ((t ^ s).bit_count()-target)**2
                              * (1+(t ^ s).bit_count())**(degree-2)
                              for s, weight in zip(masks, weights, strict=True)) for t in range(size)]
                coefficient = sum(a*b for a,b in zip(values, fourier_sum, strict=True))
                expected_mask_sum = sum((-1)**((masks[0] & s).bit_count()) for s in supports)
                assert expected_mask_sum % 2 == 1
                assert Fraction(coefficient, size*mass) == (
                    Fraction((-1)**degree*factorial(degree), 2**degree)*expected_mask_sum)
                bound = 19
                scale = 2**(degree+2)*(length+1)**degree*(bound+1)
                assert abs(Fraction(scale*coefficient, size*mass)) - len(supports)*bound > len(supports)
    print("Every small calibration rejected, and exact Fourier sums on every 3- and 7-slot mask slice retained top degree.")


def check_induced_checkpoints():
    """Test the mixed-difference graph, its corner obstruction and the target randomization."""
    group = list(permutations(range(3)))
    multiply = [[group.index(tuple(h[i] for i in g)) for h in group] for g in group]
    size = len(group)
    rng = Random(5557)
    for _ in range(120):
        target = rng.randrange(size)
        score = [[0 if z == multiply[target][y] and rng.randrange(4) != 0
                  else rng.randint(1, 3) for z in range(size)] for y in range(size)]
        difference = [[score[y][z] - score[y][0] - score[0][z] + score[0][0]
                       for z in range(size)] for y in range(size)]
        levels = defaultdict(list)
        for y in range(size):
            matched = multiply[target][y]
            if score[y][matched] == 0:
                levels[score[y][0], score[0][matched]-score[0][0]].append(y)
        for (row_level, col_level), rows in levels.items():
            for y, other in product(rows, repeat=2):
                assert (difference[y][multiply[target][other]] == -row_level-col_level) == (y == other)

        value = rng.randint(-2, 2)
        edge = [[cell == value for cell in row] for row in difference]
        sets = []
        for b in range(size):
            best = set()
            for mask in range(1 << size):
                if mask.bit_count() <= len(best):
                    continue
                selected = {i for i in range(size) if (mask >> i) & 1}
                if all(edge[y][multiply[b][other]] == (y == other) for y, other in product(selected, repeat=2)):
                    best = selected
            sets.append(best)
        assert all(y not in sets[multiply[b][k]] or multiply[k][y] not in sets[b]
                   for b in range(size) for y in sets[b] for k in range(1, size))

    group = [g for g in permutations(range(5)) if even(g)]
    classes = {frozenset(ordered_product([inverse(h), g, h]) for h in group)
               for g in group if g != IDENTITY}
    assert sorted(map(len, classes)) == [12, 12, 15, 20]
    for conjugates in classes:
        counts = {IDENTITY: 1}
        for _ in range(59):
            after = Counter()
            for g, mass in counts.items():
                after[g] += 60*mass
                for h in conjugates:
                    after[compose(g, h)] += (60//len(conjugates))*mass
            counts = after
        assert len(counts) == 60 and min(counts.values()) >= 1 and sum(counts.values()) == 120**59
        total = 120**59
        for a in group:
            weights = [Fraction(counts[compose(a, inverse(u))], total) for u in group]
            assert sum(weights) == 1 and max(weights) == Fraction(max(counts.values()), total)

    for r in range(1, 5):
        labels = 1 << r
        for translated_target_bits in range(labels):
            rows = [(j, translated_target_bits ^ j) for j in range(labels)]
            assert all((left[0] == (right[1] ^ translated_target_bits)) == (left == right)
                       for left, right in product(rows, repeat=2))
    print("Mixed-difference induced matchings, noncommuting corners, every A5 conjugate walk and false small certificates passed.")

    # Two-element group, four time sites, one enable bit and two copies per state.
    # Enumerate the diagonal sets directly, without imposing a history in the search.
    for word in product(range(2), repeat=3):
        def raw(left, right):
            time_left, time_right = (left >> 2) & 3, (right >> 2) & 3
            work_left, work_right = (left >> 1) & 1, (right >> 1) & 1
            conflict = time_left == time_right and work_left != work_right
            if abs(time_left-time_right) == 1:
                conflict = (work_left ^ work_right) != word[min(time_left, time_right)]
            invalid = work_left == 1 and time_left in (0, 3)
            enabled = (left >> 4) & (right >> 4)
            return 1 + enabled*(1 + (not conflict)*((left ^ right).bit_count()+invalid))

        edges = [[raw(i,j)-raw(i,0)-raw(0,j)+raw(0,0) == 1 for j in range(32)] for i in range(32)]
        loops = [i for i in range(32) if edges[i][i]]
        maximum = 0
        for mask in range(1 << len(loops)):
            if mask.bit_count() <= maximum:
                continue
            chosen = [vertex for j,vertex in enumerate(loops) if (mask >> j) & 1]
            if all(not edges[a][b] and not edges[b][a] for a,b in combinations(chosen, 2)):
                maximum = len(chosen)
        assert maximum <= 8 and (maximum == 8) == (sum(word) % 2 == 0)
    print("Degree-one graph decoder checked by exhausting all diagonal subsets on the three-letter binary word instances.")


def commutator_word(x, y, a, b):
    word = []
    for p, q in zip(x, y, strict=True):
        word.extend((a if p else IDENTITY, b if q else IDENTITY,
                     inverse(a) if p else IDENTITY, inverse(b) if q else IDENTITY))
    return word


def moments(word, degree):
    result = defaultdict(lambda: [0] * (degree + 1))
    for i, letter in enumerate(word, 1):
        for r in range(degree + 1):
            result[letter][r] += i**r
    return dict(result)


def deck_by_enumeration(word, degree):
    return Counter(pattern for j in range(degree + 1) for pattern in combinations(word, j))


def deck_by_recurrence(word, degree):
    levels = [Counter({(): 1})] + [Counter() for _ in range(degree)]
    for letter in word:
        for j in reversed(range(degree)):
            for pattern, count in levels[j].items():
                levels[j + 1][pattern + (letter,)] += count
    return sum(levels, Counter())


def check_accepting_sets():
    group = [g for g in permutations(IDENTITY) if even(g)]
    assert len(group) == 60
    half = set(group[:30])
    for g in group:
        assert sum(compose(g, h) in half for h in group) == 30
        assert sum(compose(inverse(h), g) in half for h in group) == 30
    for m in range(1, 9):
        counts = Counter(sum(bits) for bits in product((0, 1), repeat=m))
        assert (m + 1)*counts[m//2] >= 2**m
        assert sum(v for s, v in counts.items() if s % 2 != (m//2) % 2) == 2**(m-1)
    for word in ((group[3], group[8], inverse(compose(group[3], group[8]))),
                 (group[3], group[8], group[11])):
        total = ordered_product(word)
        images = set()
        for h, j in product(group, repeat=2):
            image = (compose(word[0], h), ordered_product((inverse(h), word[1], j)),
                     compose(inverse(j), word[2]))
            assert ordered_product(image) == total
            images.add(image)
        assert len(images) == len(group)**2
    a, b = (1, 2, 0, 3, 4), (0, 1, 3, 4, 2)
    c = ordered_product((a, b, inverse(a), inverse(b)))
    assert sum(x != i for i, x in enumerate(c)) == 3
    realizations = {}
    for relabel in permutations(IDENTITY):
        def conjugate(g):
            return ordered_product((inverse(relabel), g, relabel))
        realizations[conjugate(c)] = (conjugate(a), conjugate(b))
    assert len(realizations) == 20
    representations = {IDENTITY: []}
    waiting = deque([IDENTITY])
    while waiting:
        g = waiting.popleft()
        for cycle in realizations:
            value = compose(g, cycle)
            if value not in representations:
                representations[value] = representations[g] + [cycle]
                waiting.append(value)
    assert set(representations) == set(group)
    slots = [c for decomposition in representations.values() for c in decomposition]
    x, alt, y = (0, 1), (1, 0), (1, 0)
    templates = {c: (commutator_word(x, y, *ab), commutator_word(alt, y, *ab))
                 for c, ab in realizations.items()}
    for c, (off, on) in templates.items():
        assert ordered_product(off) == IDENTITY and ordered_product(on) == c
        assert Counter(off) == Counter(on)
    counts = None
    for g, decomposition in representations.items():
        cursor = 0
        word = []
        for c in slots:
            take = cursor < len(decomposition) and decomposition[cursor] == c
            word.extend(templates[c][int(take)])
            cursor += int(take)
        assert cursor == len(decomposition) and ordered_product(word) == g
        if counts is None:
            counts = Counter(word)
        assert Counter(word) == counts
    # For k=1,2 the binary moment collisions are small enough to enumerate
    # every scattered pattern in the fully substituted words.
    cases = [(1, (1, 4), 4, ('ab', 'ba')), (2, (1, 4, 6, 7), 8, ('0110', '1001'))]
    for k, ones, length, inner in cases:
        left = tuple(int(i in ones) for i in range(1, length + 1))
        right = tuple(1-t for t in left)
        assert moments(left, k) == moments(right, k)
        assert deck_by_enumeration(inner[0], k) == deck_by_enumeration(inner[1], k)
        marker = tuple(int(i == 0) for i in range(length))
        wg = [commutator_word(t, marker, a, b) for t in (left, right)]
        assert moments(wg[0], k) == moments(wg[1], k)
        assert {ordered_product(w) for w in wg} == {IDENTITY, ordered_product((a,b,inverse(a),inverse(b)))}
        inflated = [''.join(inner[t] for t in outer) for outer in (left, right)]
        decks = [deck_by_enumeration(w, 2*k+1) for w in inflated]
        assert decks[0] == decks[1]
        for w, deck in zip(inflated, decks, strict=True):
            assert deck_by_recurrence(w, 2*k+1) == deck
        for u in range(k + 1):
            for v in range(k + 1 - u):
                weights = [comb(i, u)*comb(length-1-i, v) for i in range(length)]
                assert sum(t*w for t, w in zip(left, weights)) == sum(t*w for t, w in zip(right, weights))
    for k in range(25):
        t = 16*(k+2)**4
        assert 2**(k+1)*t**((k+1)*(k+2)//2) < 2**t
    print("A5 translation orbits, 60 products with a common letter tally, moment collisions and direct subsequence counts passed.")


def check_prefix_decoder():
    # Every deterministic adaptive transcript is among these fixed bit masks
    # and values. Tabulate completions without using the independence formula.
    for blocks, budget in ((2, 2), (3, 1), (4, 1)):
        width = 2*budget
        n = width*blocks
        for positions in combinations(range(n), blocks*budget):
            completions = defaultdict(Counter)
            for word in product((0, 1), repeat=n):
                fixed = tuple(word[i] for i in positions)
                endpoints = tuple(sum(word[:width*j]) % 2 for j in range(1, blocks+1))
                completions[fixed][endpoints] += 1
            for counts in completions.values():
                assert max(counts.values())*2**((blocks+1)//2) <= sum(counts.values())
    print("Conditional prefix-parity success bound checked on all maximal probe masks for three block sizes.")


def check_row_orbits():
    # Count actual raw row strings for the monomial probabilities, separately
    # from the symbolic formulas in terms of the first two row moments.
    columns = 14
    good = (1, 4, 6, 7)
    bad = (2, 3, 5, 8)
    row_counts = Counter()
    for word in range(2**columns):
        weight = word.bit_count()
        for mask in (0, 1 << 2, (1 << 2) | (1 << 9)):
            if word & mask == mask:
                row_counts[weight, mask] += 1

    def raw_average(weights, masks):
        totals = [prod(Fraction(row_counts[w, mask], row_counts[w, 0])
                       for w, mask in zip(rows, masks, strict=True))
                  for rows in permutations(weights, len(masks))]
        return sum(totals)/len(totals)

    assert max(good) == columns//2 and max(bad) == columns//2 + 1
    for masks in ((1 << 2,), ((1 << 2) | (1 << 9),), (1 << 2, 1 << 2)):
        assert raw_average(good, masks) == raw_average(bad, masks)
    s, s2, first, second = sp.symbols("s s2 first second")
    assert sp.expand((first+second)**2 - (first**2+second**2)) == 2*first*second
    for weights in (good, bad):
        size = len(weights)
        sums = {s: sum(weights), s2: sum(w*w for w in weights)}
        distinct_rows = ((s**2-s2)/(size*(size-1)*columns**2)).subs(sums)
        one_row = ((s2-s)/(size*columns*(columns-1))).subs(sums)
        assert distinct_rows == raw_average(weights, (1 << 2, 1 << 2))
        assert one_row == raw_average(weights, ((1 << 2) | (1 << 9),))

    # Good rows are nonempty. Match every pair of exceptional row weights on
    # the bad side, remove the pairs, and recompute the remaining moments.
    allowed, empty_row = (1, 2, 4, 7), (0, 3, 5, 6)
    duplicate = allowed*2
    longer_good = allowed + duplicate
    longer_bad = empty_row + duplicate
    for exception in combinations(range(len(longer_good)), 2):
        good_rest, bad_rest = list(longer_good), list(longer_bad)
        for index in exception:
            weight = longer_good[index]
            good_rest.remove(weight)
            bad_rest.remove(weight)
        assert min(good_rest) > 0 and min(bad_rest) == 0
        for power in range(3):
            assert sum(w**power for w in good_rest) == sum(w**power for w in bad_rest)
    print("Raw row-orbit averages, symmetric degree-two identities and exceptional-row matching passed.")


def check_row_slices():
    # On a three-dimensional face, any quadratic nonzero at the bad corner
    # must have substantial biased support. Enumerate signed coefficients.
    faces = list(range(8))
    monomials = [mask for mask in faces if mask.bit_count() <= 2]
    entries = [[int(point & mask == mask) for mask in monomials] for point in faces]
    largest = Fraction(0)
    for coeffs in product((-1, 0, 1), repeat=len(monomials)):
        if sum(coeffs) == 0:  # Evaluation at the all-ones corner.
            continue
        mass = sum(3**(3-point.bit_count()) for point, values in enumerate(entries[:-1])
                   if sum(c*t for c, t in zip(coeffs, values, strict=True)) == 0)
        largest = max(largest, Fraction(mass, 4**3-1))
    assert largest == Fraction(20, 21)

    m_sym = sp.symbols("m", positive=True, integer=True)
    second_moment = 3*m_sym/16 + (m_sym/4)**2
    assert sp.expand(16*second_moment-8*m_sym*(m_sym/4)+m_sym**2) == 3*m_sym
    for rows in (4, 8, 16):
        width = rows//2+1
        cutoff = 9*width**2
        row_costs = Counter()
        for point in range(2**width-1):
            tally = point.bit_count()
            row_costs[(4*tally-width)**2] += 3**(width-tally)
        denominator = 4**width-1
        assert sum(row_costs.values()) == denominator
        assert sum(s*p for s, p in row_costs.items()) + cutoff == 3*width*4**width
        totals = Counter({0: 1})
        for _ in range(rows):
            updated = Counter()
            for s, p in totals.items():
                for t, q in row_costs.items():
                    updated[s+t] += p*q
            totals = updated
        total_mass = denominator**rows
        good_levels = [p for s, p in totals.items() if s < cutoff]
        assert sum(totals.values()) == total_mass
        assert sum(good_levels)*3 > total_mass
        assert max(good_levels)*27*width**2 >= total_mass
        if rows == 4:
            # Check soundness separately on every full 4-by-4 bit matrix.
            for words in product(range(2**rows), repeat=rows):
                weights = [word.bit_count() for word in words]
                if max(weights) >= width:
                    assert sum((4*w-width)**2 for w in weights) >= cutoff
            direct = Counter()
            for words in product(range(2**width-1), repeat=rows):
                weights = [word.bit_count() for word in words]
                direct[sum((4*w-width)**2 for w in weights)] += 3**(rows*width-sum(weights))
            assert direct == totals
    print("One-row quadratic support, whole-matrix soundness and exact product-distribution level masses passed.")


def check_modular_histograms():
    # Multiples of twelve share their residues at all moduli through four.
    # The shift puts exactly the largest element above the majority boundary.
    good = [45+12*j for j in (0, 3, 5, 6)]
    bad = [45+12*j for j in (1, 2, 4, 7)]
    assert max(good+[128]) == 128 and max(bad+[128]) == 129
    for modulus in range(1, 5):
        for residue in range(modulus):
            for degree in range(3):
                def moment(weights):
                    return sum(k**degree for k in weights+[128]*252 if k % modulus == residue)
                assert moment(good) == moment(bad)
    z = sp.symbols("z")
    difference = sum(z**k for k in good)-sum(z**k for k in bad)
    assert sp.expand(difference-z**45*prod(1-z**k for k in (12, 24, 48))) == 0
    for modulus in (8, 27, 125, 8*27*125):
        for point in range(modulus):
            delta = sum(pow(point, k, modulus) for k in good)-sum(pow(point, k, modulus) for k in bad)
            assert delta % modulus == 0
    for point in range(13**3):
        if pow(point, 4, 13) == 1:
            assert sum(pow(point, k, 13**3) for k in good) % 13**3 == (
                sum(pow(point, k, 13**3) for k in bad) % 13**3)
    for prime in (3, 5, 7):
        for point in range(2, prime):
            for width in range(1, 8):
                coefficient = sum((-1)**(width-mask.bit_count())*pow(point, mask.bit_count(), prime)
                                  for mask in range(2**width))
                assert coefficient % prime == pow(point-1, width, prime) != 0
    print("Opposite row maxima, residue moments, histogram congruences at all sampled moduli and full-row coefficient passed.")


def check_modular_lifting_limit():
    z = sp.symbols("z")
    for d in range(8):
        width = d+1
        weights = [(-1)**mask.bit_count() for mask in range(2**width)]
        assert sum(v for v in weights if v > 0) == 2**d
        for monomial in range(2**width-1):
            assert sum(v for mask, v in enumerate(weights) if mask & monomial == monomial) == 0
        for prime in (2, 3, 5, 7):
            grouped = [sum(v for mask, v in enumerate(weights) if mask.bit_count() % prime == a)
                       for a in range(prime)]
            remainder = sp.Poly(sp.rem((1-z)**width, z**prime-1, z), z)
            assert grouped == [remainder.nth(a) for a in range(prime)]
            assert 0 < max(abs(x) for x in grouped) <= 2**d

    # Compute the exact modular degree of the true symmetric indicator from
    # finite differences, without using the alternating-residue lower bound.
    width = 45
    for prime, k in product((2, 3, 5, 7), range(1, 5)):
        values = [int(t % prime == 0) for t in range(width+1)]
        coefficients = []
        while values:
            coefficients.append(values[0] % prime**k)
            values = [b-a for a, b in zip(values, values[1:])]
        d = max(i for i, c in enumerate(coefficients) if c)
        assert width >= d+prime and prime**k <= 2**d
        if prime == 2:
            assert d == k
    print("Signed-sample support, all modular alternating differences and exact small lifting degrees passed.")


def check_rw_witness():
    for m, k, r in ((1, 2, 2), (2, 1, 3), (2, 2, 2), (3, 2, 2)):
        masses = Counter()
        for word in range(2**(m*k*r)):
            rows = [[(word >> ((i*k+j)*r)) & (2**r-1) for j in range(k)] for i in range(m)]
            parities = sum(all(col.bit_count() % 2 for col in row) for row in rows) % 2
            score = sum(all((col >> a) & 1 for col, a in zip(row, indices, strict=True))
                        for row in rows for indices in product(range(r), repeat=k))
            assert parities == score % 2
            masses[score] += 1
        total = sum(masses.values())
        bias = Fraction(sum((-1)**v*t for v, t in masses.items()), total)
        assert bias == (1-Fraction(2, 2**k))**m
        for level in (s for s in masses if s % 2):
            correlation = Fraction(sum((-1)**(s % 2 + int(s == level))*t for s, t in masses.items()), total)
            assert correlation == bias + Fraction(2*masses[level], total)
    print("Razborov–Wigderson parity, integer tally and exact one-level correlations checked on small tables.")


def check_block_argument():
    group = [g for g in permutations(IDENTITY) if even(g)]
    representation = {g: sp.eye(5)[list(g), :] for g in group}
    projection = sp.eye(5) - sp.ones(5)/5
    vector = sp.Matrix([1, sp.I, 2-sp.I, -3, 0])
    assert sum(vector) == 0
    covariance = sum((r*vector*vector.H*r.H for r in representation.values()), sp.zeros(5))
    assert sp.simplify(covariance/len(group) - vector.dot(vector.conjugate())*projection/4) == sp.zeros(5)

    # Directly enumerate a one-sided zero level on two independent letters.
    # Compare its group-product matrices at every fourth-root frequency
    # with the independently computed product of the two local averages.
    first, middle = group[5], group[17]
    last = inverse(compose(first, middle))
    totals = Counter((int(g != first) + 2*int(h != last), ordered_product((g, middle, h)))
                     for g, h in product(group, repeat=2))
    assert totals[0, IDENTITY] == 1 and sum(count for (score, _), count in totals.items() if score == 0) == 1
    filtered = sp.zeros(5)
    for t in range(4):
        direct = sum((count * sp.I**(t*score) * representation[p]
                      for (score, p), count in totals.items()), sp.zeros(5))
        left = sum((sp.I**(t*int(g != first)) * representation[g] for g in group), sp.zeros(5))
        right = sum((sp.I**(2*t*int(g != last)) * representation[g] for g in group), sp.zeros(5))
        assert sp.simplify(direct - left*representation[middle]*right) == sp.zeros(5)
        filtered += direct
    assert sp.simplify(filtered/4) == sp.eye(5)

    a, b = (1, 0, 3, 2, 4), (1, 2, 0, 3, 4)
    c = ordered_product((a, b, inverse(a), inverse(b)))
    assert c != IDENTITY and compose(c, c) == IDENTITY
    for x, y in product(product((0, 1), repeat=4), repeat=2):
        tally = sum(i*j for i, j in zip(x, y, strict=True))
        assert ordered_product(commutator_word(x, y, a, b)) == (c if tally % 2 else IDENTITY)
    for k in range(1, 5):
        phases = sp.Matrix(2**k, 2**k, lambda x, y: (-1)**((int(x)&int(y)).bit_count()))
        assert phases*phases.T == 2**k*sp.eye(2**k)
    for k in range(1, 4):
        choices = range(2**k)
        for row_mask in range(1, 1 << len(choices)):
            rows = [x for x in choices if row_mask & (1 << x)]
            columns = [y for y in choices if all((x & y).bit_count() % 2 == 0 for x in rows)]
            assert len(rows)*len(columns) <= 2**k
    k = 8
    counts = Counter((x & y).bit_count() for x, y in product(range(2**k), repeat=2))
    assert counts[k//4] == max(counts.values()) and counts[k//4]*(k+1) >= 4**k
    print("Exact A5 covariance, Fourier filtering, commutator levels and inner-product phase matrices passed.")


def check_row_bound():
    for b, w in product(range(1, 6), range(5)):
        def numerator(t):
            return prod((t + 2**j)**(2*(w+1)) for j in range(b+1))

        for t in range(1, 2**b+1):
            positive, negative = numerator(t), numerator(-t)
            approximation = Fraction(positive, positive + negative)
            assert approximation >= 1 - Fraction(1, 9**(w+1))
            assert 2**w * (1-approximation) < Fraction(1, 2)
    # Clear denominators before sign testing, and compare to direct OR.
    for w in range(3):
        b = 3
        for scores in product((-2, 0, 1, 3), repeat=2**w):
            shifted = [2*t - 1 for t in scores]
            def a(t):
                return prod((t + 2**j)**(2*(w+1)) for j in range(b+1))
            numerators = [a(t) for t in shifted]
            denominators = [a(t) + a(-t) for t in shifted]
            total = prod(denominators)
            score = 2*sum(num*(total//den) for num, den in zip(numerators,denominators)) - total
            assert score and (score > 0) == any(t > 0 for t in scores)
    x = sp.Poly(sp.Symbol('x'))
    def symbolic_a(t):
        return ((t+1)*(t+2))**4
    p, q = 2*x-1, 2*x*x-1
    first, second = symbolic_a(p), symbolic_a(q)
    d1, d2 = first+symbolic_a(-p), second+symbolic_a(-q)
    combined = 2*(first*d2 + second*d1) - d1*d2
    assert combined.degree() <= 2**2*2*2*2
    # Exact full-cube sums against every squarefree monomial.
    for n in range(1, 8):
        for mask in range(2**n):
            mixed = sum((-1)**bits.bit_count() for bits in range(2**n) if bits & mask == mask)
            assert mixed == ((-1)**n if mask == 2**n-1 else 0)
    for ell in range(1, 8):
        for r in range(ell+1):
            bins = [range(i*2**r, (i+1)*2**r) for i in range(2**(ell-r))]
            for tally in range(2**ell+1):
                hits = [i for i, interval in enumerate(bins)
                        if 1-prod(tally-v for v in interval if v % 2)**2 > 0]
                assert hits == ([tally//2**r] if tally % 2 else [])
    print("Rational amplification, denominator clearing, parity orthogonality and all small count-bin witnesses passed.")


def check_group_corners():
    group = [tuple(p) + (3, 4) for p in permutations(range(3))]
    for word in product(group, repeat=4):
        prefixes = [ordered_product(word[:j]) for j in range(1, 4)]
        undo = inverse(ordered_product(word))
        for missing in range(4):
            completions = [word[:missing] + (g,) + word[missing+1:] for g in group]
            honest, = [v for v in completions if ordered_product(v) == IDENTITY]
            predicted = prefixes[:missing] + [compose(undo, q) for q in prefixes[missing:]]
            assert predicted == [ordered_product(honest[:j]) for j in range(1, 4)]

        if IDENTITY not in word[:-1]:
            continue
        # Collect each group-algebra term by the first player it omits.
        messages = [0] * 4
        for mask in range(15):
            coeff = Counter({IDENTITY: 1})
            for i, g in enumerate(word):
                if (mask >> i) & 1:
                    after = Counter()
                    for a, value in coeff.items():
                        after[compose(a, g)] += value
                        after[a] -= value
                    coeff = after
            owner = next(i for i in range(4) if not (mask >> i) & 1)
            messages[owner] += coeff[IDENTITY]
        assert sum(messages) == int(ordered_product(word) == IDENTITY)

    # One common shift must hit all three columns among the first three rows.
    for entries in product(range(2), repeat=9):
        def hits(h):
            return all(any(entries[3*i+j] ^ h[i] ^ h[i+1] == 0 for i in range(3))
                       for j in range(3))
        assert any(hits((0,)+v) for v in product(range(2), repeat=3))
    print("Noncommuting prefix corners, proper-subset messages and simultaneous coordinate shifts passed.")


def check_tree_tallies():
    u, v = sp.symbols("u v")
    assert sp.expand((u**2+v**2-1) - (2*u*v-1) - (u-v)**2) == 0
    yes, no = (1,), (0,)
    for _ in range(2):
        yes, no = yes+yes+no+no, yes+no+no+yes

    def conflicts(i, j):
        for shift in (2, 0):
            a, b = (i >> shift) & 3, (j >> shift) & 3
            if a//2 != b//2:
                return True
            if a % 2 != b % 2:
                return False
        return False

    def counts(table):
        ones = [i for i, bit in enumerate(table) if bit]
        return [sum(all(not conflicts(i, j) for i, j in combinations(subset, 2))
                    for subset in combinations(ones, r)) for r in range(5)]

    assert [a-b for a, b in zip(counts(yes), counts(no), strict=True)] == [0, 0, 0, 0, 1]

    children = [bits for bits in product(range(2), repeat=4) if sum(bits) == 2]
    def output(bits):
        return bits[0]*bits[1]+bits[2]*bits[3]
    for leaves in product(children, repeat=4):
        values = [output(block) for block in leaves]
        if sum(values) == 2:
            first_column = sum(sum(block[:2]) for block in leaves[:2])
            assert output(values) == (1+first_column) % 2
    def dual(bits):
        if len(bits) == 1:
            return bits, (1-bits[0],)
        pa, na = dual(bits[:len(bits)//2])
        pb, nb = dual(bits[len(bits)//2:])
        return pa+nb+na+pb, pa+pb+na+nb

    def constant(height, value):
        if height == 0:
            return (value,)
        live = constant(height-1, value)
        dead = (0,) * (4**(height-1))
        return live+live+dead+dead

    def unique_support(table):
        if len(table) == 1:
            return {0} if table[0] else None
        span = len(table)//4
        children = [unique_support(table[i:i+span]) for i in range(0, len(table), span)]
        active = [i for i in (0, 2) if all(children[j] is not None for j in (i, i+1))]
        assert len(active) <= 1
        if not active:
            return None
        i, = active
        return {j*span+loc for j in (i, i+1) for loc in children[j]}

    def row_and_column(index):
        high, low = divmod(index, 4)
        return 2 * (high % 2) + low % 2, 2 * (high // 2) + low // 2

    def addressed_counts(table):
        ones = [i for i, bit in enumerate(table) if bit]
        result = Counter()
        for count in range(5):
            for subset in combinations(ones, count):
                if all(not conflicts(i, j) for i, j in combinations(subset, 2)):
                    result[frozenset(row_and_column(i)[0] for i in subset)] += 1
        return result

    yes_counts, no_counts = addressed_counts(yes), addressed_counts(no)
    for count in range(5):
        for rows in combinations(range(4), count):
            key = frozenset(rows)
            assert yes_counts[key] > 0
            assert yes_counts[key] - no_counts[key] == int(count == 4)

    table = (1, 1, 1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 0, 0)
    target = unique_support(table)
    extras = sorted({i for i, bit in enumerate(table) if bit} - target)
    assert len(target) == 4 and len(extras) > 2
    successes = []
    ones = sorted(target | set(extras))
    for mask in range(1 << len(ones)):
        kept = {i for j, i in enumerate(ones) if mask & (1 << j)}
        actual = unique_support(tuple(int(i in kept) for i in range(16)))
        assert (actual is not None) == (target <= kept)
        if actual is not None and set(extras[:2]) <= kept:
            successes.append(kept)
    assert len(successes) * 4 == 2 ** len(extras)
    assert set.intersection(*successes) == target | set(extras[:2])
    answers = dict(row_and_column(i) for i in target)
    for reports in product(product(range(4), repeat=2), repeat=2):
        masked = tuple(bit * int(all(row_and_column(i)[0] != row or row_and_column(i)[1] == col
                                     for row, col in reports)) for i, bit in enumerate(table))
        assert (unique_support(masked) is not None) == all(answers[row] == col for row, col in reports)
    assert Fraction(16, 15)**16 > 2 and Fraction(3, 4) / Fraction(7, 8) == Fraction(6, 7)
    for size, sample in ((16, 1), (48, 3), (128, 8)):
        assert Fraction(comb(15 * size // 16, sample), comb(size, sample)) >= Fraction(7, 8)**sample

    for bits in product(range(2), repeat=4):
        for markers in product(range(2), repeat=4):
            data, lifted, missing = [], 0, 0
            for j in range(2):
                chunk = bits[2*j:2*j+2]
                parity, complement = dual(chunk)
                one = constant(1, 1)
                block = list(parity + one + complement + one)
                y_even, y_odd = markers[2*j:2*j+2]
                block[3*len(one)], block[len(one)] = y_even, y_odd
                data.append(tuple(block))
                weight = sum(chunk)
                lift = 3 * weight**2 - 2 * weight**3
                lifted += (1 - y_even) * (1 - lift) + (1 - y_odd) * lift
                missing += 1 - (y_odd if weight % 2 else y_even)
            tree = data[0] + data[1] + (0,) * (2*len(data[0]))
            assert lifted % 4 == missing
            assert (unique_support(tree) is not None) == (missing == 0)
    print("Tree erasure intersections, batch reports, addressed proper-row counts and the marked parity verifier passed.")

    for height in range(1, 4):
        for bits in product(range(2), repeat=2**height):
            parity, complement = dual(bits)
            flag = constant(height, 1)
            table = parity + flag + complement + flag
            winning = unique_support(table)
            assert winning is not None and len(winning) == 2**(height+1)
            assert (len(parity) in winning) == bool(sum(bits) % 2)

    # Enumerate every fixing of up to four raw input bits for two independent four-bit parities.
    for q in range(5):
        for probed in combinations(range(8), q):
            counts = Counter()
            for bits in product(range(2), repeat=8):
                answers = tuple(bits[j] for j in probed)
                parities = (sum(bits[:4]) % 2, sum(bits[4:]) % 2)
                counts[answers, parities] += 1
            assert max(counts.values()) * 2**(2-q//4) <= 2**(8-q)
    print("Compatible-subset counts, balanced-tree parity, unique-proof sentinels and local probing bounds passed.")


def check_single_prime_obstruction():
    def rank_mod(rows, p):
        pivot = 0
        for col in range(len(rows[0])):
            j = next((j for j in range(pivot, len(rows)) if rows[j][col] % p), None)
            if j is None:
                continue
            rows[pivot], rows[j] = rows[j], rows[pivot]
            inv = pow(rows[pivot][col] % p, -1, p)
            row = [(v*inv) % p for v in rows[pivot]]
            rows[pivot] = row
            for j in range(pivot+1, len(rows)):
                t = rows[j][col] % p
                if t:
                    rows[j] = [(a-t*b) % p for a, b in zip(rows[j], row, strict=True)]
            pivot += 1
        return pivot

    # Vanishing at every forbidden weight leaves no low-degree coefficient vector.
    for p, q in ((2, 3), (3, 2), (5, 2)):
        for r in range(1, 9):
            mons = [t for t in range(1 << r) if 2*t.bit_count() < r]
            rows = [[int((x & t) == t) for t in mons]
                    for x in range(1 << r) if x.bit_count() % q]
            assert rank_mod(rows, p) == len(mons)

    # Direct Boolean Mobius inversion recovers the degree of divisibility of signed scores.
    r = 7
    for p, exponent in ((2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (5, 1)):
        m = p**exponent
        for d in (1, 2):
            mons = [t for t in range(1 << r) if t.bit_count() <= d]
            for b in (-9, -1, 0, 5):
                weights = [((7*t+3) % 17)-8 for t in mons]
                scores = [b+sum(v for v, t in zip(weights, mons, strict=True) if (x & t) == t)
                          for x in range(1 << r)]
                coeffs = [int(s % m == 0) for s in scores]
                for i in range(r):
                    for x in range(1 << r):
                        if x & (1 << i):
                            coeffs[x] = (coeffs[x]-coeffs[x ^ (1 << i)]) % p
                assert all(t.bit_count() <= d*(m-1) for t, v in enumerate(coeffs) if v)

    twists = [g for g in permutations(IDENTITY) if even(g)]
    h = [IDENTITY, twists[9], twists[17], twists[33], twists[48], IDENTITY]
    for generator in ((1, 0, 3, 2, 4), (1, 2, 0, 3, 4)):
        for x in product(range(2), repeat=5):
            word = [ordered_product((inverse(h[i]), generator if x[i] else IDENTITY, h[i+1]))
                    for i in range(5)]
            assert ordered_product(word) == ordered_product([generator]*sum(x))
    print("Single-prime support obstruction checked by modular rank, signed divisibility degrees and translated products.")


def check_gip_summaries():
    # Score accumulation by a cyclic cursor and independent residue registers.
    terms = ((5, ((0, 1), (2, 0))), (-9, ((1, 0),)), (7, ()), (3, ((0, 1), (1, 0), (3, 1))))
    q, t = 32, 4
    for bits in product(range(2), repeat=4):
        actual = sum(c for c, literals in terms if all(bits[i] == v for i, v in literals))
        lamps = [0] * t
        cursor = 0
        for c, literals in terms:
            for i, v in literals:
                cursor = (cursor + (bits[i] != v)) % t
            lamps[cursor] = (lamps[cursor]+c) % q
            for i, v in reversed(literals):
                cursor = (cursor - (bits[i] != v)) % t
            assert cursor == 0
        assert lamps[0] == actual % q and (lamps[0] == 0) == (actual == 0)

    # A small part of a partition must be hidden by every letter, in the sense
    # that no letter can see the entire part. Try general row dependency families.
    for k in range(2, 6):
        rows = (1 << k)-1
        for d in range(1, k):
            parts = [sum(1 << j for j in range(i, k, d)) for i in range(d)]
            for family in combinations(range(1, rows), 3):
                unions = {0}
                for _ in range(d):
                    unions = {x | s for x in unions for s in family}
                if rows not in unions:
                    assert any(all(part & ~s for s in family) for part in parts)
            assert k-(k+d-1)//d >= d-1

    # Recover GIP by the parity of the proper-subset expansion using a missing pattern.
    k, m = 3, 3
    for cols in product(range(1 << k), repeat=m):
        lower = (1 << (k-1))-1
        z = next(v for v in range(lower+1) if all((c & lower) != v for c in cols))
        expected = sum(c == (1 << k)-1 for c in cols) % 2
        messages = [0]*k
        for subset in range((1 << k)-1):
            if not (subset & (1 << (k-1))) or z & ~subset:
                continue
            owner = next(i for i in range(k) if not (subset & (1 << i)))
            messages[owner] ^= sum((c & subset) == subset for c in cols) % 2
        assert sum(messages) % 2 == expected
    print("Cyclic score registers, arbitrary row-dependency partitions and missing-pattern GIP messages passed.")


def check_simultaneous_modular_rows():
    rows = 4
    precision = 3
    choices = range(-6, 7)

    def scaled(p, j, tally):
        power = tally ** (p - 1)
        scale = p ** (j * (p - 1))
        return sum(comb(2 * precision - 1, h) * power ** h
                   * (scale - power) ** (2 * precision - 1 - h)
                   for h in range(precision, 2 * precision))

    t = sp.Symbol("t")
    for prime in (2, 3, 5):
        degree = (2 * precision - 1) * (prime - 1)
        power = t ** (prime - 1)
        lifted = sp.Poly(sum(comb(2 * precision - 1, h) * power ** h
                             * (1 - power) ** (2 * precision - 1 - h)
                             for h in range(precision, 2 * precision)), t)
        assert sum(abs(a) for a in lifted.all_coeffs()) <= 3 ** (2 * precision - 1)
        for level, value in product(range(4), choices):
            by_coefficients = sum(int(a) * prime ** (level * (degree - e)) * value ** e
                                  for (e,), a in lifted.terms())
            assert by_coefficients == scaled(prime, level, value)
            if value % prime ** level == 0:
                assert by_coefficients // prime ** (level * degree) % prime ** precision == int(
                    value % prime ** (level + 1) != 0)

    for moduli in [(1, 4, 3, 6), (8, 9, 10, 1), (4, 4, 4, 4), (12, 18, 6, 2)]:
        tests = []
        for prime in (2, 3, 5):
            for level in range(max(moduli).bit_length()):
                indices = [i for i in range(rows) if moduli[i] % prime ** (level + 1) == 0]
                if indices:
                    divisor = prime ** (level * (2 * precision - 1) * (prime - 1) + precision)
                    residues = {s: scaled(prime, level, s) % divisor for s in choices}
                    tests.append((indices, divisor, residues))
        for tallies in product(choices, repeat=rows):
            actual = all(sum(residues[tallies[i]] for i in indices) % divisor == 0
                         for indices, divisor, residues in tests)
            assert actual == all(s % m == 0 for s, m in zip(tallies, moduli))
    for p, bit in product((3, 5, 7), range(1, 5)):
        gap = 2 ** bit
        values = [(i // gap) % 2 for i in range(gap + 1)]
        while len(values) > 1:
            values = [b - a for a, b in zip(values, values[1:])]
        assert values == [1]
        for degree in range(gap):
            assert sum((-1) ** (gap - i) * comb(gap, i) * (p * i) ** degree
                       for i in range(gap + 1)) == 0
    for prime in (2, 3, 5):
        zeros = [z for z in product(range(prime), repeat=4)
                 if (z[0] * z[1] + z[2] * z[3]) % prime == 0
                 and (z[0] + 2 * z[1] + 3 * z[2] + z[3]) % prime == 0]
        assert len(zeros) >= prime and len(zeros) % prime == 0
        assert (0, 0, 0, 0) in zeros
    print("Simultaneous modular rows, binomial lifts, quotient differences and joint field-transcript collisions checked exactly.")


def check_two_party_word_scores():
    # One-line permutations with symbols numbered 0 through 4.
    g = (1, 2, 0, 3, 4)
    h = {2: (1, 3, 2, 0, 4), 3: (3, 1, 2, 4, 0)}
    c = {p: ordered_product((g, v, inverse(g), inverse(v))) for p, v in h.items()}
    assert c[2] == (1, 0, 3, 2, 4) and c[3] == (4, 1, 0, 3, 2)

    def segment(p, x, y):
        terms = []
        for u, v in product(range(1,p), repeat=2):
            first = g if x == u else IDENTITY
            second = h[p] if y == v else IDENTITY
            terms.extend([first, second, inverse(first), inverse(second)] * (u*v))
        return tuple(terms)

    parts = {(p,x,y): segment(p,x,y) for p in (2,3) for x,y in product(range(p), repeat=2)}
    for (p,x,y), word in parts.items():
        assert ordered_product(word) == ordered_product([c[p]] * (x*y))
        for u in range(1,p):
            before_x = 4*sum(i*j for i in range(1,u) for j in range(1,p))
            before_y = 4*sum(j for j in range(1,u))
            assert (word[before_x] == g) == (x == u)
            assert (word[before_y+1] == h[p]) == (y == u)
    length = 2
    kinds = {p: list(product(range(p), repeat=length)) for p in (2,3)}
    for p in (2,3):
        for x, y in product(kinds[p], repeat=2):
            tally = sum(a*b for a,b in zip(x,y))
            word = [letter for a,b in zip(x,y) for letter in parts[p,a,b]]
            assert ordered_product(word) == ordered_product([c[p]]*(tally % p))
    for two, three in product(range(length+1), range(4*length+1)):
        for s2,s3 in product(range(2), range(3)):
            total = ordered_product([c[2]]*((two-s2) % 2) + [c[3]]*((three-s3) % 3))
            valid = [(a,b) for a,b in product(range(s2,length+1,2),range(s3,4*length+1,3))
                     if (two-a)+(length+1)*(three-b) == 0]
            assert bool(valid) == (total == IDENTITY)
            assert all((a,b) == (two,three) for a,b in valid)
    assert sum(len(parts[p,0,0]) for p in (2,3))*length+2 == 40*length+2
    assert Fraction(5,4096)<Fraction(1,512)

    # Both character sections over a field with sixth roots of unity.
    for q,omega in ((2,6),(3,2)):
        vectors=list(product(range(q), repeat=2))
        char = sp.Matrix([[pow(omega,sum(u*v for u,v in zip(x,y)),7)
                          for y in vectors] for x in vectors])
        for i,x in enumerate(vectors):
            for j,y in enumerate(vectors):
                tally = sum(u*v for u,v in zip(x,y))
                sections = sum(pow(omega,s,7)*(tally % q == s) for s in range(q))
                assert char[i,j] == sections % 7
        assert char.det() % 7 != 0
    # In characteristic two, encode 1, omega, omega^2 in F4 by the
    # nonzero binary pairs 1, 2, 3, so addition is bitwise XOR.
    roots = (1, 2, 3)
    vectors = list(product(range(3), repeat=2))
    for x,y in product(vectors, repeat=2):
        inner = 0
        for v in vectors:
            dot = sum((j-k)*b for j,k,b in zip(x,y,v))
            inner ^= roots[dot % 3]
        assert inner == int(x == y)
    print("Mixed two- and three-cycle word templates, local digit probes, exact claims and character sections passed.")


def check_prime_witness_order():
    from math import gcd, lcm

    for p in (2,3,5):
        for active in product((0,1), repeat=3):
            zeros = sum(sum(a*v for a,v in zip(weights,active)) % p == 0
                        for weights in product(range(p),repeat=3))
            assert zeros == (p**2 if any(active) else p**3)
    primes = (2,3,5,7,11,13,17,19,23,29,31)
    length = 24
    a,b = 12,12
    for t,s in product(range(length+1),range(4*length+1)):
        if t % 2 == 0 and s % 3 == 0:
            continue
        score = (t-a)+(length+1)*(s-b)
        assert score != 0
        divisors = [p for p in primes if score % p == 0]
        assert prod(divisors) <= abs(score) and len(divisors) <= abs(score).bit_length()
    q = lcm(*range(1,18))
    group = [u for u in permutations(range(5)) if even(u)]
    lookup = {u:j for j,u in enumerate(permutations(range(5)))}
    def stat(word):
        return sum((i+1)*lookup[x] for i,x in enumerate(word)) - 34
    for bit in (0,1):
        laws = defaultdict(Counter)
        scores = []
        for x,y in product(group, repeat=2):
            raw=stat((x,y))
            flag=int((lookup[x] & 1) != bit)
            val=q*raw*raw+flag
            assert (val==0)==(raw==0 and flag==0)
            scores.append(val)
            replies=tuple(val%m for m in range(1,18))
            assert replies==tuple(flag%m for m in range(1,18))
            laws[compose(x,y)][replies]+=1
        assert len(laws)==60 and len({tuple(sorted(d.items())) for d in laws.values()})==1
        assert gcd(gcd(*scores),q)==1
    rng = Random(5557)
    for width in (2,4,8):
        all_bits = (1 << width)-1
        for _ in range(64):
            rows = [rng.randrange(all_bits+1) for _ in range(width)]
            owned = [rng.randrange(all_bits+1) for _ in rows]
            balanced = sum((row & left).bit_count() + (row & (all_bits^left)).bit_count() == width//2
                           for row,left in zip(rows,owned))
            assert (1-balanced>0) == all(row.bit_count() != width//2 for row in rows)
            for i in range(width):
                if owned[0] & (1 << i):
                    assert ((rows[0] & owned[0]).bit_count() ^
                            ((rows[0] ^ (1 << i)) & owned[0]).bit_count()) & 1
    print("Finite-field rejection, prime divisors, and masked residue laws on every two-letter A5 endpoint passed.")



def check_product_projections():
    """Independently enumerate the cyclic helpers and check A5 history completions."""
    from itertools import accumulate
    from math import ceil, log2

    def cyclic_history_errors(word, left, right):
        helpers = left + right
        pairs = tuple(zip(helpers[::2], helpers[1::2]))
        given = tuple(pair[0] for pair in pairs)
        required = tuple(accumulate(word, lambda a, b: a ^ b))
        # Check the local recurrence used by the score, then compare zero events
        # with an independent calculation of the full prefix sequence.
        prev = 0
        mismatch = 0
        for value, letter in zip(given, word):
            mismatch += (prev ^ letter) != value
            prev = value
        errors = mismatch + sum(a != b for a,b in pairs) + prev
        assert (errors == 0) == (given == required and not required[-1] and
                                  all(a == b for a,b in pairs))
        return errors

    cyclic = tuple(product(range(2), repeat=4))
    projections = [set() for _ in range(3)]
    positive = {w for w in cyclic if sum(w) % 2 == 0}
    good_sets = []
    for triple in product(cyclic, repeat=3):
        factors = [cyclic_history_errors(triple[i],triple[(i+1)%3],triple[(i+2)%3])
                   for i in range(3)]
        accepts = prod(factors) == 0
        if accepts:
            assert all(w in positive for w in triple)
            for i,w in enumerate(triple):
                projections[i].add(w)
        if all(w in positive for w in triple):
            good_sets.append((triple, accepts))
    assert projections == [positive]*3
    assert sum(accepts for _,accepts in good_sets) <= 3*len(positive)

    # All lifted-tally levels, including the sparse helper union, are sound.
    def lift(t, a):
        return sum(comb(2*a-1,h)*t**h*(1-t)**(2*a-1-h) for h in range(a,2*a))
    for k in (3, 12, 24):
        a = ceil(log2(k+1))
        assert all((lift(t,a)-t%2) % (1 << a) == 0 for t in range(17))
    a = 2
    counts = Counter(sum(lift(sum(w),a) for w in triple) for triple,_ in good_sets)
    dense_v, count = max(counts.items(),key=lambda item:item[1])
    assert dense_v % (1 << a) == 0 and count*len(counts) >= len(good_sets)
    for v in counts:
        for triple in product(cyclic,repeat=3):
            marked = sum(lift(sum(w),a) for w in triple) == v
            assert not marked or all(w in positive for w in triple)

    # For arbitrary full-group data the two helpers are determined locally and
    # have identity product; generate them independently by explicit prefixes.
    group = [g for g in permutations(IDENTITY) if even(g)]
    rng = Random(555762)
    for length in (2,4,8):
        for _ in range(40):
            data = [rng.choice(group) for _ in range(length-1)]
            data.append(inverse(ordered_product(data)))
            prefix = [ordered_product(data[:i+1]) for i in range(length)]
            helpers = [g for state in prefix for g in (state,inverse(state))]
            assert ordered_product(helpers[:length]) == ordered_product(helpers[length:]) == IDENTITY
            previous = IDENTITY
            for letter, state, undo in zip(data,helpers[::2],helpers[1::2]):
                assert compose(previous,letter) == state and compose(state,undo) == IDENTITY
                previous = state
            assert previous == IDENTITY
    print("Conjunction projection: exhaustive cyclic helper zeros, all small lifted levels and A5 prefix certificates passed.")


def check_product_colors():
    """Test evaluation independence and the tail count used for graph sections."""
    from itertools import combinations_with_replacement
    from math import factorial

    # Exact binary rank by elimination on packed rows.
    def rank(rows):
        pivots = {}
        for row in rows:
            while row and row.bit_length() in pivots:
                row ^= pivots[row.bit_length()]
            if row:
                pivots[row.bit_length()] = row
        return len(pivots)
    for m,d in ((3,1),(4,2),(4,3)):
        monomials = [mask for mask in range(1<<m) if mask.bit_count() <= d]
        evals = [sum(int((x & term) == term) << i for i,term in enumerate(monomials))
                 for x in range(1<<m)]
        t = 1<<d
        assert all(rank(rows) == t for rows in combinations(evals,t))

    for size in (2,3,4):
        for t in (2,4,6):
            # Count ordered tuples by their histograms, independently of the
            # slot-label upper bound in the proof.
            surviving = 0
            for sample in combinations_with_replacement(range(size),t):
                counts = Counter(sample).values()
                if min(counts) >= 2:
                    surviving += factorial(t)//prod(factorial(x) for x in counts)
            assert surviving <= size**(t//2)*t**t
    # Compare exponents in the tree union and moment bound with integer
    # arithmetic; use the binary exponent instead of building a giant table.
    for n in (11,14,18):
        word_length = 1<<n
        k = 3*word_length
        q, s = n+1, 2*n
        b = s+n*n+2
        d = q+3*n+10
        assert d+b <= (word_length-3)//6
        assert 3*(k.bit_length()+b+8*k*word_length*(1<<q)*((8*word_length).bit_length()+2)) < word_length*(1<<d)
    print("Completion colors: exact binary interpolation ranks, centered tuple counts and tree-union exponents passed.")


def check_factorization_route():
    """Compare cut reconstruction and the tour graph with direct word products."""
    group = [g for g in permutations(IDENTITY) if even(g)]
    involution = (1, 0, 3, 2, 4)
    three_cycle = (1, 2, 0, 3, 4)
    assert compose(involution, three_cycle) != compose(three_cycle, involution)

    # Every pair of nested boundary sets on four letters, with unary padding.
    for letters in product((IDENTITY, involution, three_cycle), repeat=4):
        for cut_heights in product(range(3), repeat=3):
            intervals = {(i, i + 1) for i in range(4)}
            values = {(i, i + 1): letter for i, letter in enumerate(letters)}
            for level in (1, 2, 3):
                cuts = [0, *(i for i, height in enumerate(cut_heights, 1)
                             if height >= level), 4]
                parents = set(zip(cuts, cuts[1:]))
                new_values = {}
                for i, j in parents:
                    children = sorted((u, v) for u, v in intervals if i <= u < v <= j)
                    assert children and children[0][0] == i and children[-1][1] == j
                    valid = all(child in values for child in children)
                    valid &= len(children) <= 2 or all(values.get(child) == IDENTITY
                                                       for child in children)
                    options = {values[i, j]} if (i, j) in values else set()
                    options.update(compose(values[i, s], values[s, j]) for s in range(i + 1, j)
                                   if (i, s) in values and (s, j) in values)
                    if all(values.get(child) == IDENTITY for child in children):
                        options.add(IDENTITY)
                    expected = {ordered_product(letters[i:j])} if valid else set()
                    assert options == expected
                    if options:
                        new_values[i, j] = options.pop()
                values, intervals = new_values, parents

    # Construct the short-return edges using only consecutive padded letters.
    # Independently predict them from the regular action of the raw letters.
    q = len(group)
    tour = [compose(inverse(g), h) for g, h in zip(group, group[1:])]
    assert q == 60 and group[0] == IDENTITY
    for first in group:
        word = [first, three_cycle, inverse(compose(first, three_cycle))]
        for raw in (word, [word[1], word[0], word[2]]):
            padded = [edge for x in raw for edge in (*tour, compose(inverse(group[-1]), x))]
            assert ordered_product(padded) == ordered_product(raw)
            scanned = {}
            for i in range(len(padded)):
                state = IDENTITY
                for j in range(i + 1, min(i + 2*q - 1, len(padded)) + 1):
                    state = compose(state, padded[j - 1])
                    if state == IDENTITY:
                        scanned[i] = j
                        break
            predicted = {}
            for i, x in enumerate(raw[:-1]):
                for s, h in enumerate(group):
                    t = group.index(compose(inverse(x), h))
                    predicted[i*q + s] = (i + 1)*q + t
            predicted[(len(raw) - 1)*q + group.index(raw[-1])] = len(padded)
            assert scanned == predicted and len(set(scanned.values())) == len(scanned)
            position = 0
            while position in scanned:
                position = scanned[position]
            assert (position == len(padded)) == (ordered_product(raw) == IDENTITY)

    # Count rare missing windows on an endpoint-conditioned cyclic word.
    length = 12
    for window in (8, 10, 12):
        misses = 0
        for free_letters in product((0, 1), repeat=length - 1):
            states = [0]
            for bit in (*free_letters, sum(free_letters) % 2):
                states.append(states[-1] ^ bit)
            misses += any(len(set(states[i:i + window])) < 2
                          for i in range(len(states) - window + 1))
        assert Fraction(misses, 2**(length - 1)) <= Fraction(2*(length + 1), 2**(window - 2))
    print("Factorization attempt: nested cut certificates, local A5 return edges and endpoint-conditioned windows checked.")


def check_composed_mask_scores():
    """Check the two proposed composition requirements on the parity scores."""
    length = 5
    signs = list(product((-1, 1), repeat=length))
    masks = signs[:9] + signs[-4:]
    even_inputs = [x for x in signs if prod(x) == 1]

    def weight(word):
        return (len(word) - sum(word)) // 2

    scores = {}
    for x in signs:
        total = 0
        for index, mask in enumerate(masks):
            second = tuple(a * b for a, b in zip(mask, x))
            assert (weight(second) % 2 == weight(mask) % 2) == (prod(x) == 1)
            # Vary the two fixed claims over masks independently of the input.
            u, v = index % 3, (index % 3) + 2
            total += (weight(mask) - u)**2 + (weight(second) - v)**2
        scores[x] = Fraction(total, len(masks))
    for i, j in combinations(range(length), 2):
        target = Fraction(sum(s[i] * s[j] for s in masks), 2 * len(masks))
        for domain in (signs, even_inputs):
            coefficient = sum(scores[x] * x[i] * x[j] for x in domain) / len(domain)
            assert coefficient == target

    # Enumerate sign sums of distinct nonsingular integer bases. Their
    # distributions need not coincide. Compare the largest joint atom with
    # the independent constant-term bound from the cosine powers.
    columns = [(1, 1, 1), (1, -1, 1), (-1, 1, 1), (1, 1, -1)]
    for count in (2, 4, 6, 8):
        masses = Counter({(0, 0, 0): 1})
        for i in range(count):
            basis = [v for j, v in enumerate(columns) if j != i % len(columns)]
            assert sp.Matrix(basis).det() != 0
            for column in basis:
                new_masses = Counter()
                for position, mass in masses.items():
                    for sign in (-1, 1):
                        new_masses[tuple(a + sign*b for a, b in zip(position, column))] += mass
                masses = new_masses
        assert sum(masses.values()) == 2**(3*count)
        assert max(masses.values()) <= comb(count, count//2)**3
    z = sp.Symbol('z')
    coefficient = sp.Poly((1 + z)**32, z).nth(16)
    assert Fraction(int(coefficient), 2**32) == Fraction(comb(32, 16), 2**32) < Fraction(1, 6)
    for width in range(21):
        k = 2*(width + 2)
        assert 2**(width + 1) * Fraction(2, 3)**k < 1
    print("Composition attempt: mask-score coefficients on both domains, independent basis atom bounds and witness-union cost checked.")

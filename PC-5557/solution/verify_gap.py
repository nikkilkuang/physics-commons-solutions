"""Exact finite checks for support thinning, bounded-polynomial slicing and the gap bound."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, prod
from random import Random

import mpmath as mp
import sympy as sp

from verify_word import IDENTITY, compose, even, inverse


def check_coefficient_normalization():
    def bit_term(coefficient, digit):
        return ((coefficient > 0) - (coefficient < 0)) * ((abs(coefficient) >> digit) & 1)

    def evaluate(poly, point):
        return sum(c for mask, c in poly.items() if (point & mask) == mask)

    def square(poly):
        result = Counter()
        for left, a in poly.items():
            for right, b in poly.items():
                result[left | right] += a*b
        return result

    rng = Random(505557)
    # Include negative coefficients, empty rows, repeated products after
    # multilinearization, and level vectors whose binary-weighted sum is zero.
    for trial in range(45):
        poly = {mask: rng.randint(-7, 7) for mask in rng.sample(range(16), 4)}
        if trial == 0:
            poly = {0: 3, 1: -3, 2: -1, 3: 1}
        if trial == 1:
            poly = {}
        k = max(1, len(poly))
        digits = [{mask: bit_term(c, j) for mask, c in poly.items()} for j in range(3)]
        residue_rows = [{mask: c % p for mask, c in poly.items()} for p in (5, 7, 11)]
        assert 5*7*11 > 7*k
        observed = Counter()
        for x in range(16):
            value = evaluate(poly, x)
            level = tuple(evaluate(row, x) for row in digits)
            assert value == sum((1 << j)*v for j, v in enumerate(level))
            assert (value == 0) == all(evaluate(row, x) % p == 0
                                       for row, p in zip(residue_rows, (5, 7, 11)))
            if value == 0:
                observed[level] += 1
        if observed:
            assert max(observed.values()) * (2*k+1)**3 >= sum(observed.values())
        accepted = set()
        for v in product(range(-k, k+1), repeat=3):
            if v[0] + 2*v[1] + 4*v[2] != 0:
                continue
            score = Counter()
            for row, claim in zip(digits, v):
                shifted = Counter(row)
                shifted[0] -= claim
                score.update(square(shifted))
            assert sum(abs(c) for c in score.values()) <= 12*k*k
            for x in range(16):
                e = evaluate(score, x)
                assert e == sum((evaluate(row, x)-claim)**2 for row, claim in zip(digits, v))
                if e == 0:
                    assert x not in accepted
                    accepted.add(x)
        assert accepted == {x for x in range(16) if evaluate(poly, x) == 0}

    # Independently expand a score with nonsymmetric low-degree terms. Test
    # every monomial of highest degree after both squarings and digit splitting.
    m, t = 9, 2
    tally = Counter({sum(1 << i for i in subset): 1 for subset in combinations(range(m), t)})
    tally[0] -= 7
    refined = square(tally)
    refined.update(square({0: -3, 1: 5, 2: -1}))
    height = max(abs(c).bit_length() for c in refined.values())
    normalized = Counter()
    for j in range(height):
        row = Counter({mask: bit_term(c, j) for mask, c in refined.items()})
        row[0] -= j-2
        normalized.update(square(row))
    top = comb(2*t, t).bit_count()*comb(4*t, 2*t)
    assert {mask: c for mask, c in normalized.items() if mask.bit_count() >= 4*t and c} == {
        sum(1 << i for i in subset): top for subset in combinations(range(m), 4*t)}

    # Compute the grouped alternating difference directly from the digit
    # sums, using a separate binomial-basis expansion on words of fixed weight.
    for t in (1, 2, 3):
        order = 4*t
        values = [(comb(z, t)-5)**2 for z in range(2*t+1)]
        coeffs = []
        while values:
            coeffs.append(values[0])
            values = [b-a for a, b in zip(values, values[1:])]
        for stretch in (1, 2, 3):
            for background in (0, 2):
                endpoint_values = []
                for z in range(order+1):
                    weight = stretch*z + background
                    sums = [sum(bit_term(c, j)*comb(weight, k) for k, c in enumerate(coeffs))
                            for j in range(max(abs(c).bit_length() for c in coeffs))]
                    endpoint_values.append(sum((s-j)**2 for j, s in enumerate(sums)))
                delta = sum((-1)**(order-z)*comb(order, z)*v for z, v in enumerate(endpoint_values))
                assert delta == comb(2*t, t).bit_count()*comb(order, 2*t)*stretch**order

    z = sp.symbols('z')
    for size in range(1, 22):
        difference = sum((-1)**(size-k)*comb(size, k)*Fraction(k, k+1) for k in range(size+1))
        assert difference == Fraction((-1)**(size+1), size+1) == -sp.integrate((z-1)**size, (z, 0, 1))
        if size >= 2:
            density = Fraction(2, size)
            expectation = sum(comb(size, k)*density**k*(1-density)**(size-k)*Fraction(k, k+1)
                              for k in range(size+1))
            assert expectation >= (1-(1-density)**size)/2 > Fraction(1, 4)
    print('Coefficient normalization: digit and residue levels, weight, grouped differences and rescaling passed.')


def check_uniform_coefficient_rows():
    def poly_value(poly, x):
        return sum(value for mask, value in poly.items() if x & mask == mask)

    # An adaptive tree may repeat an address. Guess transcripts and prune
    # inconsistent replies, expand negative factors, and compare with running
    # the original program on every truth table (including the constant term).
    def walk(seed, read):
        first = read(seed % 5)
        second = read((seed + 3*first) % 5)
        last = read((2*seed + second) % 5)
        return (1 if last else -1) * (first + 2*second - 1)

    poly = Counter({0: -2})
    for seed, reply in product(range(13), product((0, 1), repeat=3)):
        seen = []
        def guessed(address):
            seen.append(address)
            return reply[len(seen)-1]
        sign = walk(seed, guessed)
        observed = dict(zip(seen, reply))
        if any(observed[pos] != b for pos, b in zip(seen, reply)):
            continue
        positives = sum(1 << i for i, b in observed.items() if b)
        negatives = [a for a, b in observed.items() if not b]
        for pick in range(1 << len(negatives)):
            support = positives | sum((1 << a) for j, a in enumerate(negatives) if pick & (1 << j))
            poly[support] += sign*(-1)**pick.bit_count()

    def lift(y, a):
        return sum(comb(2*a-1, h)*y**h*(1-y)**(2*a-1-h) for h in range(a, 2*a))

    masks = [u for u in range(32) if u.bit_count() <= 3]
    for x in range(32):
        actual = sum(walk(seed, lambda pos: (x >> pos) & 1) for seed in range(13))-2
        assert poly_value(poly, x) == actual
        for p in (2, 3, 5, 7):
            a = len(masks).bit_length()+1
            assert p**a > len(masks)
            counts = []
            for j in range(p):
                tally = sum(1 for s in masks if s & x == s and poly[s] % p == j)
                z = sum(lift(1-(poly[s]-j)**(p-1), a) for s in masks if s & x == s)
                assert z % p**a == tally
                counts.append(tally)
            assert sum(j*c for j, c in enumerate(counts)) % p == actual % p
        signs = {m: (poly[m] > 0)-(poly[m] < 0) for m in masks}
        offset = sum(comb(x.bit_count(), j) for j in range(4))
        unsigned = sum(int(signs[m] >= 0)+int(signs[m] == 1) for m in masks if m & x == m)
        assert poly_value(signs, x)+offset == unsigned

    # Four hidden coefficient paths select a sign or a flag-orthogonal zero.
    # Explicitly average the coefficient Gram matrix and contract two more
    # independent bit-lookup environments. The observable has zero diagonals.
    size = 2
    seeds = ((1, 0, -1, 1), (0, -1, 0, 1), (-1, 1, -1, 1), (0, 0, 1, -1))
    def raw_gram(entries):
        env = sp.zeros(2*size, 2*size*size)
        for a, b in product(range(size), repeat=2):
            pos = size*a+b
            env[a, 2*pos] = 1
            value = entries[pos]
            env[size+b, 2*pos+(value == 0)] = value if value else 1
        return env*env.T
    average = sum((raw_gram(row) for row in seeds), sp.zeros(4))/len(seeds)
    supports = ((0, 1), (2,), (), (1, 3))
    for x in range(16):
        state = average/(2*size**2)
        for step in range(2):
            factors = [(x >> s[step]) & 1 if step < len(s) else 1 for s in supports]
            state = state.multiply_elementwise(raw_gram(factors)/size)
        answer = (sum(state[:size, size:]) + sum(state[size:, :size]))/size
        score = sum(sum(row[i] for row in seeds)*prod((x >> p) & 1 for p in s)
                    for i, s in enumerate(supports))
        assert answer == sp.Rational(score, len(seeds)*size**5)

    for labels, degree in ((4, 2), (6, 3), (7, 4)):
        copies = 2*labels+1
        supports = list(combinations(range(labels), degree))
        matrix = sp.Matrix([[sum(prod((copies if i in a else 0)*(copies if i in b else 0) for i in s)
                                 for s in supports) for b in supports] for a in supports])
        assert matrix == copies**(2*degree)*sp.eye(len(supports)) and matrix.rank() == len(supports)
        assert copies**(2*degree) > len(supports)/2
    z = sp.Symbol('z')
    for n in (2, 5, 8):
        # At the zero array this particular score distinguishes the witness's
        # claimed exact weight zero from every weight one with quadratic bias.
        f = sum(comb(n, k)*z**k*(1-z)**(n-k)*(1-sp.Rational(k*k, n*n)) for k in range(n+1))
        assert sp.degree(sp.expand(f), z) <= 2 and sp.diff(f, z).subs(z, 0) == -sp.Rational(1, n)
    print('Uniform coefficient rows: adaptive aggregation, unit residue tallies, signed index channels and numerical-rank obstruction passed.')


def check_support_thinning():
    rng = Random(5557)
    phases = (1, 1j, -1, -1j)
    # One addressed column and complex unit cylinder factors. All operations before
    # division are Gaussian integers; the last row is its whole table.
    for rows, alphabet in ((2, 3), (3, 2), (3, 3)):
        width = (rows-1)*(alphabet-1)+1
        universe = list(product(*(list(range(alphabet)) for _ in range(rows-1)), range(1 << width)))
        tables = [{point[:i]+point[i+1:]: rng.choice(phases) for point in universe} for i in range(rows)]
        correlation = sum((-1)**((point[-1] >> sum(point[:-1])) & 1)
                          * prod(tables[i][point[:i]+point[i+1:]] for i in range(rows))
                          for point in universe)
        correlation_squared = Fraction(round(abs(correlation)**2), len(universe)**2)
        collision = 1-Fraction(alphabet-1, alphabet)**(rows-1)
        assert correlation_squared**(2**(rows-2)) <= collision

    for size in range(6, 23):
        live = max(2, size//3)
        for degree in range(1, min(7, size)+1):
            for threshold in range(1, min(degree, live)+1):
                exact = sum(comb(degree, j)*comb(size-degree, live-j)
                            for j in range(threshold, min(degree, live)+1))
                probability = Fraction(exact, comb(size, live))
                bound = comb(degree, threshold)*Fraction(live, size)**threshold
                assert probability <= bound
                if size == 9:
                    hits = sum(len(set(j).intersection(range(degree))) >= threshold
                               for j in combinations(range(size), live))
                    assert hits == exact
    a = sp.symbols('a', real=True)
    assert sp.expand(a*(1-a) + (a-sp.Rational(1, 2))**2) == sp.Rational(1, 4)
    print('Complex cylinder phases, live-set hitting probabilities and the support exponent passed.')


def check_anchored_restriction():
    length, alphabet, degree, scale = 5, 3, 3, 12
    words = list(product(range(alphabet), repeat=length))
    masks = list(range(1 << length))
    layers = [[u for u in masks if u.bit_count() == k] for k in range(length+1)]
    def numerator(w):
        return (3 + 2*(w[0] == w[2]) + 3*(w[1] == 2)*(w[2] == 1)*(w[4] == 0)
                - 2*(w[0] == 2)*(w[3] != 1) + (w[1] == 0))
    assert all(0 <= numerator(w) <= scale for w in words)
    for base in ((0, 0, 0, 0, 0), (0, 1, 2, 0, 2), (2, 2, 2, 2, 2)):
        coefficients = {}
        maxima = {u: 0 for u in masks}
        for alt in words:
            values = [numerator(tuple(alt[i] if (u >> i) & 1 else base[i] for i in range(length)))
                      for u in masks]
            mobius = list(values)
            for i in range(length):
                for u in masks:
                    if (u >> i) & 1:
                        mobius[u] -= mobius[u ^ (1 << i)]
            for u in masks:
                key = (u, tuple(alt[i] for i in range(length) if (u >> i) & 1))
                if key in coefficients:
                    assert coefficients[key] == mobius[u]
                coefficients[key] = mobius[u]
                maxima[u] = max(maxima[u], abs(mobius[u]))
                assert sum(mobius[v] for v in masks if v & u == v) == values[u]
                if u.bit_count() > degree:
                    assert mobius[u] == 0
            # Top Walsh coefficients after the affine substitution, independently of interpolation.
            for k in range(degree+1):
                part = [sum(mobius[v] for v in layers[k] if v & u == v) for u in masks]
                for v in layers[k]:
                    walsh_sum = sum(value*(-1)**((v & ~u).bit_count()) for u, value in enumerate(part))
                    assert Fraction(walsh_sum, len(masks)) == Fraction(mobius[v], 2**k)
        for k in range(1, degree+1):
            l2 = sum(c*c for (u, _), c in coefficients.items() if u.bit_count() == k)
            assert l2 <= scale**2 * alphabet**k * (8*degree**3)**(2*k)
            assert sum(maxima[u] for u in layers[k])**2 <= comb(length, k)*l2
        live_masks = layers[3]
        for threshold in (1, 2, 3, 4):
            errors = []
            for live in live_masks:
                tail_sets = [v for v in masks if v & live == v and v.bit_count() >= threshold]
                def tail(alt):
                    return sum(coefficients[v, tuple(alt[i] for i in range(length) if v >> i & 1)]
                               for v in tail_sets)
                errors.append(max(abs(tail(alt)) for alt in words))
            expectation_bound = sum(Fraction(3, length)**k * sum(maxima[u] for u in layers[k])
                                    for k in range(threshold, degree+1))
            assert Fraction(sum(errors), len(errors)) <= expectation_bound

    # T_j derivative at cos(v), computed symbolically for samples and the endpoint.
    x = sp.Symbol('x')
    for j in range(1, 10):
        derivative = sp.diff(sp.chebyshevt(j, x), x)
        assert derivative.subs(x, 1) == j*j
        assert max(abs(derivative.subs(x, sp.Rational(i, 12))) for i in range(-12, 13)) <= j*j
    a = sp.symbols('a', real=True)
    assert sp.expand(a*(sp.Rational(1, 2)-a)+(a-sp.Rational(1, 4))**2) == sp.Rational(1, 16)
    print('Multiletter anchored coefficients, Walsh top levels, uniform slice tails and the gap exponent passed.')


def check_slice_density_and_threshold():
    group = [g for g in permutations(IDENTITY) if even(g)]
    fiber = [(x, y, inverse(compose(x, y))) for x, y in product(group, repeat=2)]
    for stride in (3, 13, 41):
        accepted = fiber[::stride]
        alpha = Fraction(len(accepted), len(fiber))
        for outside_size in (0, 1, 2):
            for outside in combinations(range(3), outside_size):
                def record(word):
                    return tuple(word[i] for i in outside)
                whole = Counter(record(w) for w in fiber)
                selected = Counter(record(w) for w in accepted)
                thin_mass = sum(v for key, v in selected.items() if Fraction(v, whole[key]) < alpha/2)
                assert 2*thin_mass <= len(accepted)

    mp.mp.dps = 50
    for gap, s in ((mp.mpf(1)/8, mp.mpf(1)/4), (mp.mpf(1)/32, 0), (mp.mpf(1)/2, mp.mpf(1)/2)):
        knots = [s+gap/4, s+3*gap/4, mp.mpf(5)/4, mp.mpf(7)/4]
        jumps = [2/gap, -2/gap, -2, 2]
        for j in (1, -2, 5):
            frequency = 2*mp.pi*j/4
            analytic = -sum(d*mp.exp(-1j*frequency*z) for z, d in zip(knots, jumps, strict=True))/(4*frequency**2)
            direct = (mp.quad(lambda z: (z-knots[0])*2/gap*mp.exp(-1j*frequency*z), knots[:2])
                      + mp.quad(lambda z: mp.exp(-1j*frequency*z), knots[1:3])
                      + mp.quad(lambda z: 2*(knots[3]-z)*mp.exp(-1j*frequency*z), knots[2:]))/4
            assert abs(analytic-direct) < mp.mpf('1e-42')
            assert abs(direct) <= 8/(mp.pi**2*gap*j*j)
        assert 1+32/(mp.pi**2*gap) <= 5/gap
    print('Size-biased identity slices and smooth-threshold Fourier coefficients passed independent checks.')


def check_stabilizer_gap():
    from verify_word import ordered_product

    r = (1, 2, 0, 3, 4)
    k1 = (1, 0, 3, 2, 4)
    k2 = (2, 3, 0, 1, 4)
    klein = [IDENTITY, k1, k2, compose(k1, k2)]
    powers = [IDENTITY, r, compose(r, r)]
    letters = {(a, b): compose(g, powers[b]) for a, g in enumerate(klein) for b in range(3)}
    assert set(letters.values()) == {g for g in permutations(IDENTITY) if even(g) and g[4] == 4}
    action = [[klein.index(ordered_product([p, g, inverse(p)])) for g in klein] for p in powers]
    for (a, b), (c, d) in product(letters, repeat=2):
        assert compose(letters[a, b], letters[c, d]) == letters[a ^ action[b][c], (b+d) % 3]

    for k in range(1, 9):
        nonzero = set()
        for bits in product(range(2), repeat=k):
            word = [k1 if bits[0] else IDENTITY]
            for bit in bits[1:]:
                gate = r if bit else IDENTITY
                word = word + [gate] + [inverse(v) for v in reversed(word)] + [inverse(gate)]
            assert len(word) == 3*2**(k-1) - 2
            result = ordered_product(word)
            assert (result != IDENTITY) == all(bits)
            if result != IDENTITY:
                nonzero.add(result)
        assert len(nonzero) == 1 and nonzero <= set(klein[1:])

    for length in range(1, 5):
        h = (length-1).bit_length() + 1
        def lift(v):
            return sum(comb(2*h-1, j) * v**j * (1-v)**(2*h-1-j) for j in range(h, 2*h))
        selectors = {(t, j): lift(1-(t-j)**2) for t in range(2*length+1) for j in range(3)}
        for (t, j), value in selectors.items():
            assert value % 3**h == int(t % 3 == j)
        for word in product(letters, repeat=length):
            prefix = 0
            scores = [0, 0]
            true_counts = [0, 0]
            for a, b in word:
                for bit in range(2):
                    true_counts[bit] += (action[prefix % 3][a] >> bit) & 1
                    scores[bit] += sum(selectors[prefix, j] * ((action[j][a] >> bit) & 1)
                                       for j in range(3))
                prefix += b
            counts = [z % 3**h for z in scores]
            assert counts == true_counts
            identity = ordered_product(letters[v] for v in word) == IDENTITY
            assert identity == (prefix % 3 == 0 and all(v % 2 == 0 for v in counts))

    n = sp.symbols("n")
    assert sp.expand(n/4 * n/12) == n**2/48
    print("The A4 commutator columns, semidirect multiplication and exact lifted verifier passed.")


def check_local_labels_and_deletion():
    from verify_word import ordered_product

    group = [g for g in permutations(IDENTITY) if even(g)]
    for start, end in product(range(5), repeat=2):
        # One unrevealed letter with fixed prefix/suffix, then two independent intervals.
        for before, after in ((group[0], group[-1]), (group[3], group[10])):
            hits = sum(ordered_product([before, g, after])[start] == end for g in group)
            assert hits * 5 == len(group)
    for blocks in range(4, 129):
        incomplete = blocks - (blocks+1)//4
        tested = (blocks+1)//2
        exceptions = blocks//16
        assert incomplete >= tested
        tail = sum(Fraction(comb(tested, j)*4**j, 5**tested) for j in range(exceptions+1))
        bound = Fraction(2**tested, 5**(tested-exceptions))
        assert tail <= bound and bound**3 <= Fraction(1, 2**blocks)
    assert 5**21 > 2**40

    for b in (IDENTITY, group[13]):
        wrong = 0
        for second, last in product(group, repeat=2):
            required = inverse(compose(second, last))
            # Use the exact endpoint indicator as the old score on these three letters.
            def new_score(first):
                old = int(first != required)
                return (1 + 3*int(first != IDENTITY)) * (old**2 + int(second != b))
            scores = [new_score(first) for first in group]
            assert (min(scores) == 0) == (second == b)
            best = group[scores.index(min(scores))]
            assert scores.count(min(scores)) == 1
            wrong += best != required
        assert Fraction(wrong, len(group)**2) >= 1-Fraction(2, 60)
    print("Unseen-interval label probabilities, exception bounds and failure of the deletion rule passed.")


def check_word_history_matchings():
    from verify_word import ordered_product

    group = [g for g in permutations(IDENTITY) if even(g)]
    index = {g: i for i, g in enumerate(group)}
    example = [group[7], group[23], group[38], group[4]]
    cases = [example, example[:-1]+[inverse(ordered_product(example[:-1]))]]
    rng = Random(321)
    assert (ordered_product(cases[0]) == IDENTITY) != (ordered_product(cases[1]) == IDENTITY)
    for word in cases:
        length, width = len(word), 256
        sites = 2*length
        vector = [[rng.randrange(-5, 6) for _ in range(width)] for _ in range(sites)]
        def edge(j):
            letter = word[j-1] if j <= length else IDENTITY
            return [index[compose(g, letter)] for g in group] + list(range(len(group), width))
        numerator = 0
        for j in range(1, sites):
            step = edge(j)
            numerator += sum((vector[j-1][g] - vector[j][step[g]])**2 for g in range(width))
        for parity in range(2):
            abort_pair = {sites-1, 0} if parity else set()
            relabeled = [[0]*width for _ in range(sites)]
            for site, row in enumerate(vector):
                if site in abort_pair:
                    continue
                new = (site-parity) % sites
                if new % 2:
                    step = edge(site)
                    relabeled[new] = [row[step[g]] for g in range(width)]
                else:
                    relabeled[new] = row[:]
            numerator -= sum((relabeled[i][g] - relabeled[i+1][g])**2
                             for i in range(0, sites, 2) for g in range(width))
        assert numerator == 0

    # In the transported group basis the two endpoint coefficients are bits.
    # On NO at least one endpoint penalizes each basis label. Sylvester's
    # criterion is checked with exact leading minors of the shifted tridiagonal.
    for sites in (4, 6, 8, 12, 16):
        for first, last in ((1, 0), (0, 1), (1, 1)):
            diag = [sp.Integer(1)]*sites
            diag[0] = sp.Rational(1, 2) + first
            diag[-1] = sp.Rational(1, 2) + last
            prev, cur = sp.Integer(1), diag[0]-sp.Rational(1, 2*sites**2)
            assert cur > 0
            for value in diag[1:]:
                prev, cur = cur, (value-sp.Rational(1, 2*sites**2))*cur-prev/4
                assert cur > 0
    print("Both coherent edge matchings and exact path-minor checks passed for the explicit quantum gap.")

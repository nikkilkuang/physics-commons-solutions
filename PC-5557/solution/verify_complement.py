"""Finite bit reductions and the disjointness restriction in complement-criterion.md."""
from fractions import Fraction
from itertools import combinations, product
from math import comb, log2, prod
from random import Random

import sympy as sp


def check_complement_reductions():
    def sign(term, extra):
        return term if term else (1 if extra == 0 else -1)

    for raw in product((-1, 0, 1), repeat=3):
        assert sum(sign(term, e) for term in raw for e in (0, 1)) == 2*sum(raw)
    rng = Random(7331)
    for n in range(3):
        m = 1 << n
        side = 4*m*m
        matrices = range(1 << (m*m)) if n < 2 else (rng.randrange(1 << (m*m)) for _ in range(32))
        for matrix in matrices:
            def entry(i, j):
                return 2*((matrix >> (i*m+j)) & 1)-1
            tallies = [sum(entry(i, j) for j in range(m)) for i in range(m)]
            sums1, sums2 = [], []
            for row in range(side):
                i = row >> (n+2)
                a = 1+((row >> 2) & (m-1))
                row1, row2 = 0, 0
                for col in range(side):
                    mode = col >> (2*n+1)
                    j = (col >> (n+1)) & (m-1)
                    k = (col >> 1) & (m-1)
                    term1 = -int(j < a) if mode else entry(i, j)
                    term2 = -entry(i, j)*entry(i, k) if mode else int(j == k == 0)
                    row1 += sign(term1, (col >> n) & 1)
                    row2 += sign(term2, col & 1)
                assert row1 == 2*m*(tallies[i]-a)
                assert row2 == 2*(1-tallies[i]**2)
                sums1.append(row1)
                sums2.append(row2)
            assert all(sums1) == (max(tallies) <= 0)
            assert (max(sums2) <= 0) == all(tallies)
    for k in range(2, 6):
        m = 16
        for bits in product((0, 1), repeat=k):
            row = [1-x for x in bits] + [1]*(m//2) + [0]*(m//2-k)
            assert len(row) == m and 2*sum(row)-m == 2*(k-sum(bits))
    print("Both direct complement bit maps, signed zero padding and the disjointness row encoding passed.")


def check_biased_disjointness():
    for means in [(Fraction(1, 8),)*2, (Fraction(1, 12),)*3,
                  (Fraction(1, 3), Fraction(1, 2), Fraction(3, 4))]:
        k = len(means)
        h = 1 << (k-1)
        doubled = Fraction(0)
        for copies in product((0, 1), repeat=2*(k-1)):
            weight = prod(p if b else 1-p for p, pair in zip(means, zip(copies[::2], copies[1::2]))
                          for b in pair)
            inner = Fraction(0)
            for last in (0, 1):
                phase = 1
                for sides in product((0, 1), repeat=k-1):
                    event = last * prod(copies[2*i+s] for i, s in enumerate(sides))
                    phase *= 1-2*event
                inner += (means[-1] if last else 1-means[-1])*phase
            doubled += weight*abs(inner)
        loss = (1-abs(1-2*means[-1]))*prod(2*p*(1-p) for p in means[:-1])
        assert doubled == 1-loss

        # Exhaust all per-player predicate choices on a single coordinate.
        points = list(product((0, 1), repeat=k))
        full = (1 << len(points))-1
        cylinders = {full}
        for i in range(k):
            local_rules = []
            for truth in range(1 << h):
                current = 0
                for index, point in enumerate(points):
                    seen = point[:i]+point[i+1:]
                    address = sum(bit << j for j, bit in enumerate(seen))
                    if (truth >> address) & 1:
                        current |= 1 << index
                local_rules.append(current)
            cylinders = {left & right for left in cylinders for right in local_rules}
        weights = [prod(p if b else 1-p for b, p in zip(point, means))*(1-2*prod(point))
                   for point in points]
        for support in cylinders:
            corr = sum(value for index, value in enumerate(weights) if support & (1 << index))
            assert abs(corr)**h <= doubled
    for k in range(2, 7):
        h = 1 << (k-1)
        for means in product(map(Fraction, ('1/5', '1/2', '4/5')), repeat=k):
            a = prod(means)
            loss = (1-abs(1-2*means[-1]))*prod(2*p*(1-p) for p in means[:-1])
            assert 0 <= loss <= Fraction(1, h)
            assert loss/h <= 2*a*prod(1-p for p in means[:-1])
            if (1-a)**h > 1-loss:
                assert prod(1-p for p in means[:-1]) > Fraction(1, 4)
        p = Fraction(1, 4*k)
        assert 2*(1-p)**(k-1) - 1/(1-p**k) >= Fraction(1, 6)
    for n in (64, 129, 300, 1024, 4096):
        k = int(n/(2*log2(n+2)))
        assert (4*k)**k <= 2**(3*n//4)
    print("Biased cylinder differencing, disjoint mass and the independent-entry limitation passed.")


def check_disjoint_masks():
    # Expand one even-count indicator on independent named bits symbolically.
    zz = sp.symbols('z:5')
    lhs = (1+prod(1-2*z for z in zz))/2
    rhs = 1+sum((-1)**len(J)*2**(len(J)-1)*prod(J) for size in range(1, len(zz)+1)
                for J in combinations(zz, size))
    assert sp.expand(lhs-rhs) == 0

    def truncated(all_counts, n):
        max_degree = n+len(all_counts)
        terms = [1]+[0]*max_degree
        for count in all_counts:
            factor = [1]+[(-1)**e*2**(e-1)*comb(count, e)
                          for e in range(1, min(count, max_degree)+1)]
            terms = [sum(terms[d-e]*factor[e] for e in range(min(d, len(factor)-1)+1))
                     for d in range(max_degree+1)]
        return sum(terms)

    for n in (1, 2, 3):
        modulus = 1 << (n+1)
        for counts in product(range(5), repeat=n+1):
            assert truncated(counts, n) % modulus == int(all(v % 2 == 0 for v in counts))
        m = 1 << n
        t = m//2
        assert comb(2*t-1, t) % 2
        for e in range(1, t):
            assert comb(2*t-1-e, t-1) % 2 == 0
    for k in range(1, 7):
        for nz in range(1, 1 << k):
            odd = sum((mask & nz).bit_count() % 2 for mask in range(1 << k))
            assert 2*odd == 1 << k
    # Directly sum the degree-three evaluation vectors of the balanced rows.
    t = 4
    points = [sum(1 << b for b in row) for row in combinations(range(2*t-1), t)]
    for J in range(1 << (2*t)):
        if J.bit_count() < t:
            assert sum(x & J == J for x in points) % 2 == int(J == 0)
    print("Truncated parity masks certify disjointness and the balanced-slice parity obstruction passed.")


def check_local_row_rank():
    for m in (2, 4, 6, 8):
        middle = m // 2
        levels = [[x for x in range(1 << m) if x.bit_count() == k] for k in range(m+1)]
        previous = None
        for k in range(middle):
            up = sp.Matrix([[int(x & y == x) for x in levels[k]] for y in levels[k+1]])
            gram = up.T * up
            if previous is not None:
                gram -= previous * previous.T
            assert gram == (m-2*k) * sp.eye(len(levels[k]))
            previous = up
            inclusion = sp.Matrix([[int(x & y == x) for x in levels[k]] for y in levels[middle]])
            assert inclusion.to_DM().rank() == comb(m, k)
        tests = [
            (1, lambda x: x.bit_count() - middle - 1),
            (1, lambda x: 3*(x & 1) - ((x >> 1) & 1)),
            (2, lambda x: (x.bit_count()-middle-1) * (1-(x & 1))),
            (2, lambda x: (x.bit_count()-middle-1) * (x.bit_count()-middle-2)),
        ]
        for degree, f in tests:
            ell = middle - degree - 1
            if ell < 0:
                continue
            y_count = sum(f(x) != 0 for x in levels[middle])
            for positive_only in (True, False):
                points = (x for x in range(1 << m) if (x.bit_count() > middle if positive_only
                                                         else x.bit_count() != middle))
                x_count = sum(f(x) != 0 for x in points)
                assert x_count * len(levels[middle]) >= y_count * comb(m, ell)
    for n in range(8, 15):
        m = 1 << n
        t = m // 2
        a = n
        ratio = prod(Fraction(t-j, t+j+1) for j in range(a))
        assert ratio >= 1 - Fraction(a*a, t+1) >= Fraction(1, 2)
    print("Middle-slice inclusion ranks, support transfer on both row domains and binomial estimates passed.")


def check_local_row_marking():
    # A witness checks T_i T_{i+1} = 4 on the cycle of four rows.
    r, m, b = 4, 4, 2
    good = [x for x in range(1 << m) if 2*x.bit_count() != m]
    tallies = [2*x.bit_count()-m for x in good]
    weights = {t: Fraction(tallies.count(t), len(tallies)) for t in set(tallies)}
    edges = [(i, (i+1) % r) for i in range(r)]
    mark_chance = Fraction(1, 2*b)
    mean_z = high_chance = Fraction(0)
    joint_pass = actual_pass = Fraction(0)
    for mask in range(1 << r):
        marks = [i for i in range(r) if mask & (1 << i)]
        unmarked = [i for i in range(r) if i not in marks]
        mask_mass = mark_chance**len(marks) * (1-mark_chance)**len(unmarked)
        neighbors = {i: [next(j for j in edge if j != i) for edge in edges if i in edge
                         and next(j for j in edge if j != i) in unmarked] for i in marks}
        # With a balanced replacement the residual of every retained edge equals -4.
        z = sum(bool(others) for others in neighbors.values())
        mean_z += mask_mass * z
        high = z >= Fraction(r, 8*b)
        high_chance += mask_mass * high
        for unmarked_values in product(weights, repeat=len(unmarked)):
            fixed = dict(zip(unmarked, unmarked_values))
            fixed_mass = prod(weights[t] for t in unmarked_values)
            individual = []
            for i, others in neighbors.items():
                atom = sum(p for t, p in weights.items() if all(t*fixed[j] == 4 for j in others))
                assert atom <= 1-Fraction(bool(others), 16*2)
                individual.append(atom)
            actual = Fraction(0)
            for rest in product(weights, repeat=len(marks)):
                assignment = fixed | dict(zip(marks, rest))
                if all(assignment[i]*assignment[j] == 4 for i, j in edges):
                    actual += prod(weights[t] for t in rest)
            assert actual <= prod(individual)
            actual_pass += mask_mass * fixed_mass * actual
            joint_pass += mask_mass * fixed_mass * actual * high
    assert mean_z >= Fraction(r, 4*b) and high_chance >= Fraction(1, 8*b)
    assert joint_pass >= actual_pass / (8*b) > 0
    print("Exact mask averaging, balanced substitutions and conditional product bounds on four rows passed.")


def check_hidden_tally_rows():
    # Symbolic arithmetization at one group, followed by exhaustive checks on raw layouts.
    bits = sp.symbols('a:6')
    total = sp.Symbol('T')
    digits = [bits[j] + bits[j+3] for j in range(3)]
    score = sum((d*(d-1))**2 for d in digits) + (total-2-2*sum((1 << j)*d
                                                               for j, d in enumerate(digits)))**2
    assert sp.Poly(score, total, *bits).total_degree() == 4
    evaluate = sp.lambdify((total, *bits), score, 'math')
    for values in product((0, 1), repeat=6):
        counts = [values[j]+values[j+3] for j in range(3)]
        for t in range(-8, 9, 2):
            assert (evaluate(t, *values) == 0) == (max(counts) <= 1 and
                    t == 2+2*sum((1 << j)*v for j, v in enumerate(counts)))
    m, n, helpers = 8, 3, 4
    balanced = [x for x in range(1 << m) if 2*x.bit_count() == m]
    positive = [x for x in range(1 << m) if 2*x.bit_count() > m]

    def layout(data):
        mask = (1 << n)-1
        return data | ((mask ^ data) << n) | (((1 << (m//2 + 1-n))-1) << (2*n))

    def group(main, label):
        code = main.bit_count() - m//2 - 1
        rows = [layout(code if j == label else 0) for j in range(helpers)]
        assert all(2*x.bit_count()-m == 2 for x in rows)
        sums = [sum((x >> j) & 1 for x in rows) for j in range(n)]
        assert max(sums) <= 1 and sum((1 << j)*v for j, v in enumerate(sums)) == code
        return rows

    # Different clauses depend on different helper labels. Test the OR of violations.
    clauses = [
        ({0}, lambda x, rows: x.bit_count()-5-((rows[0] & 7))),
        ({1}, lambda x, rows: (x & 1)-((rows[1] >> 1) & 1)),
        ({2}, lambda x, rows: (x >> 2 & 1)+(rows[2] & 1)-1),
    ]
    baseline = [layout(0)] * helpers
    ell = m//2-2-1  # Degree of each clause is one.
    for count in range(1, len(clauses)+1):
        for selection in combinations(clauses, count):
            beta = Fraction(sum(any(test(x, baseline) for _, test in selection) for x in balanced),
                            len(balanced))
            retained_bad = actual_good = Fraction(0)
            for label in range(helpers):
                retained = [test for support, test in selection if label not in support]
                y = sum(any(test(x, baseline) for test in retained) for x in balanced)
                x_count = sum(any(test(x, baseline) for test in retained) for x in positive)
                assert x_count * len(balanced) >= y * comb(m, ell)
                retained_bad += Fraction(y, len(balanced)*helpers)
                covered = sum(any(test(x, group(x, label)) for _, test in selection) for x in positive)
                assert covered >= x_count
                actual_good += Fraction(covered, len(positive)*helpers)
            assert retained_bad >= (1-Fraction(1, helpers))*beta
            assert actual_good >= Fraction(comb(m, ell), len(positive)) * retained_bad
    print("Quartic residuals, hidden-helper raw layouts and the grouped support-transfer bound passed.")


def check_joint_degree_cutoff():
    def dominated(a, b):
        return all(x <= y for x, y in zip(a, b))

    for m, r in ((2, 2), (2, 3), (4, 2)):
        t = m//2
        grades = list(product(range(t+1), repeat=r))
        points = list(product([x for x in range(1 << m) if x.bit_count() <= t], repeat=r))
        row_degrees = [tuple(x.bit_count() for x in table) for table in points]
        good = [i for i, deg in enumerate(row_degrees) if max(deg) < t]
        bad = [i for i, deg in enumerate(row_degrees) if max(deg) == t]
        monomials = sp.Matrix([[int(all(x & y == y for x, y in zip(table, term))) for term in points]
                               for table in points])
        needed = {frozenset(g for g in grades if dominated(g, cut)) for cut in grades}
        needed.update(frozenset(g for g in grades if sum(g) <= cap) for cap in range(r*t+1))

        def ranks(cut):
            columns = [i for i, g in enumerate(row_degrees) if g in cut]
            rank_good = monomials.extract(good, columns).to_DM().rank()
            rank_bad = monomials.extract(bad, columns).to_DM().rank()
            dimension = len(columns)
            increments = sum(prod(comb(m, j-1) for j in g) for g in cut if min(g) >= 1)
            assert increments == dimension-rank_bad
            boundary = sum(prod(comb(m, j) for j in g) for g in cut if max(g) == t)
            assert boundary == dimension-rank_good
            return rank_good, increments, boundary

        cached = {}
        for cut in needed:
            for d in (1, 2):
                enlarged = frozenset(v for v in grades if any(sum(max(0, y-x)
                                         for x, y in zip(u, v)) <= d for u in cut))
                for domain in (cut, enlarged):
                    if domain not in cached:
                        cached[domain] = ranks(domain)
                rank_good, inc, boundary = cached[cut]
                estimate = len(good)-rank_good+inc+cached[enlarged][2]-boundary
                assert estimate*(1+(r+d-1)//d) >= len(good)
                # Check (90) for two actual sound squared discrepancies at raw degree two.
                if d == 2:
                    for target in (0, max(0, t-1)):
                        zeros = sum(all(v == target for v in g) for g in row_degrees)
                        assert estimate >= zeros
    print("Joint degree-cutoff dimensions and the transport obstruction checked using exact raw evaluation ranks.")


def check_moment_radius():
    # The first four positions have a short null move for two moments.
    indices = (1, 2, 3, 4)
    delta = (1, -1, -1, 1)
    for k in range(2):
        assert sum(i**k * step for i, step in zip(indices, delta)) == 0
    for width in (1, 2, 3):
        for positions in combinations(range(1, 7), width):
            vandermonde = sp.Matrix([[i**k for i in positions] for k in range(width)])
            assert vandermonde.det() == prod(v-u for u, v in combinations(positions, 2))
    m = 4
    weights = {z: comb(m, m//2+z) for z in range(-2, 3)}
    good_tallies = (-2, -1, 1, 2)
    same_moments = {}
    for z in product(weights, repeat=4):
        claim = (sum(z), sum(i*v for i, v in zip(indices, z)))
        if all(z):
            same_moments.setdefault(claim, [0, False])[0] += prod(weights[v] for v in z)
        else:
            same_moments.setdefault(claim, [0, False])[1] = True
    usable = 0
    for z in product(good_tallies, repeat=4):
        moved = tuple(v+u for v, u in zip(z, delta))
        if z[0] == -1 and all(v in weights for v in moved):
            mass = prod(weights[v] for v in z)
            usable += mass
            claim = (sum(z), sum(i*v for i, v in zip(indices, z)))
            assert moved[0] == 0 and (sum(moved), sum(i*v for i, v in zip(indices, moved))) == claim
            assert same_moments[claim][1]
    bound = sum(mass for mass, has_bad in same_moments.values() if has_bad)
    assert bound >= usable > 0
    for h in range(1, 30):
        length = 16*(h+2)**4
        assert length > h+(h*(h+1)//2)*length.bit_length()
    for count in (1, 3, 9, 32):
        for bits in (1, 4, 24):
            size = 16*(count+bits+2)**3
            assert size > count*(1+2*size*(1 << bits)).bit_length()
    print("Global moment levels, the row-change radius, and the signed subset-collision budgets passed.")


def check_scaled_torus_rows():
    def distance(x):
        frac = x % 1
        return min(frac, 1-frac)

    for m in (2, 4, 6, 8, 10):
        t = m//2
        balanced = [x for x in range(1 << m) if x.bit_count() == t]
        coefficients = [sum((-1)**((x & mask).bit_count()) for x in balanced)
                        for mask in range(1 << m)]
        assert sum(map(abs, coefficients)) == comb(m, t) * (1 << t)
        for k in range(m+1):
            level = [a for i, a in enumerate(coefficients) if i.bit_count() == k]
            assert len(set(level)) == 1
            factor = 0 if k % 2 else (-1)**(k//2) * comb(t, k//2)
            assert sum(level) == comb(m, t) * factor

    for m in (2, 4):
        r = m
        # Mobius inversion of the exact middle indicator, with an integer
        # asymmetric lift and a small common bias surviving quantization.
        t = m//2
        denom = 64*r*r
        numerators = []
        for mask in range(1 << m):
            k = mask.bit_count()
            value = 0 if k < t else (-1)**(k-t) * comb(k, t) * (denom//(2*r))
            value += denom*(mask == 1) + int(mask == 0)
            numerators.append(value % denom)
        evaluated = []
        for x in range(1 << m):
            raw = sum(a for mask, a in enumerate(numerators) if x & mask == mask)
            bal = x.bit_count() == t
            assert distance(Fraction(raw, denom) - Fraction(bal, 2*r)) == Fraction(1, denom)
            evaluated.append(raw)
        for rows in product(range(1 << m), repeat=r):
            residue = sum(evaluated[x] for x in rows) % denom
            guess_accepts = 4*r*min(residue, denom-residue) < denom
            assert guess_accepts == all(x.bit_count() != t for x in rows)
    for ell in range(1, 32):
        m = 1 << (100*(ell+1)**2-1).bit_length()
        for actual in range(ell+1):
            terms = [actual + m//2-w == m//2 for w in range((ell+1)//2, ell+1)]
            assert sum(terms) == (2*actual >= ell)
        assert 20*ell*(ell+1) < 32*m
    print("Scaled torus comparison, majority padding, integer lifts and exact middle-slice Walsh masses passed.")


def check_reciprocal_residues():
    z, a = sp.symbols("z a")
    for bound in range(1, 5):
        for q in range(1, bound+1):
            series = sum((-a*z*z)**j for j in range(q))
            assert sp.expand((1+a*z*z)*series - 1 + (-a*z*z)**q) == 0

        # At these small widths a complete alternating binary partition
        # supplies independent integer moment matches through degree 2Q.
        width = 2*bound + 1
        m = r = (1 << (width+1))
        good = [j for j in range(1 << width) if j.bit_count() % 2]
        bad = [j for j in range(1 << width) if j.bit_count() % 2 == 0]
        good += [1]*(r-len(good))
        bad += [1]*(r-len(bad))
        assert max(good+bad) < m//2 and 0 not in good and bad.count(0) == 1
        for k in range(2*bound+1):
            assert sum(v**k for v in good) == sum(v**k for v in bad)
        parameter = 8*r+2
        def real_sum(values):
            return sum((Fraction(1, 1+parameter*v*v) for v in values), Fraction(0))
        assert real_sum(good) < Fraction(1,8) and real_sum(bad) >= 1
        for q in range(1, bound+1):
            modulus = 1 << q
            for weight in (0, 2, 14, parameter):
                def residue(values):
                    return sum(pow(1+weight*v*v, -1, modulus) for v in values) % modulus
                assert residue(good) == residue(bad)
    print("Opposite row decisions with separated real reciprocal sums and coincident dyadic residues passed.")


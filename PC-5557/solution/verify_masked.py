"""Exact finite checks of the masked-word calibration arguments."""
from fractions import Fraction
from itertools import product

import sympy as sp


def check_shared_labels():
    r, k = 4, 3
    lists = tuple(product(range(r), repeat=k))
    endpoint = (0, 1, 2)
    false_refs = [z for z in lists if all(a != b for a, b in zip(z, endpoint))]
    first = (0, 2, 1)
    for second in lists:
        active = [i for i in range(k) if (second[i]-first[i]) % r == r//2]
        orbit_keys = {tuple(x % (r//2) if i in active else x
                            for i, x in enumerate(z)) for z in false_refs}
        assert Fraction(len(orbit_keys), len(false_refs)) == Fraction(r, 2*(r-1))**len(active)
        for z in lists:
            for choice in product((0, 1), repeat=len(active)):
                other = list(z)
                for i, bit in zip(active, choice):
                    other[i] = (other[i]+bit*r//2) % r
                for i in range(k):
                    assert sorted(((u[i]+z[i]) % r for u in (first, second))) == sorted(
                        ((u[i]+other[i]) % r for u in (first, second)))

    # For one coordinate with five shares, reproduce every degree-two
    # character evaluation from each of the two parity fibers.
    chars = [s for s in range(32) if s.bit_count() <= 2]

    def value(s, x):
        return (-1)**((s & x).bit_count())

    for x0 in range(32):
        for answer in (0, 1):
            points = [x for x in range(32) if x.bit_count() % 2 == answer]
            weights = [sum(value(s, x0)*value(s, x) for s in chars) for x in points]
            for s in chars:
                total = sum(w*value(s, x) for x, w in zip(points, weights))
                assert total == len(points)*value(s, x0)
    print("Shared labels: conditional orbit sizes, matched symbol moments and the signed parity-fiber interpolation passed.")


def check_universal_calibration():
    # A local cylinder test for each missing coordinate of a triple of bits.
    triples = tuple(product(range(2), repeat=3))
    for tables in product(range(16), repeat=3):
        accepted = {(a, b, z) for a, b, z in triples
                    if tables[0] >> (2*b+z) & tables[1] >> (2*a+z)
                    & tables[2] >> (2*a+b) & 1}
        if all(a ^ b == z for a, b, z in accepted):
            proj = {(a, b) for a, b, _ in accepted}
            assert not any((a ^ 1, b) in proj and (a, b ^ 1) in proj for a, b in proj)

    x0, x1, x2, t, f = sp.symbols("x0 x1 x2 t f")
    markers = (x0, x1, x2)
    expr = sp.Poly(x0*x1*x2*(f+2*(3-x0-x1-x2)-t)**2, *markers)
    reduced = sum(coeff*sp.prod(x for x, power in zip(markers, exps) if power)
                  for exps, coeff in expr.terms())
    assert sp.expand(reduced - x0*x1*x2*(f-t)**2) == 0

    # Nonconstant core scores may disagree arbitrarily with the alternative
    # starts. The high part must dominate even then.
    r, k, scale = 3, 2, 32
    lists = tuple(product(range(r), repeat=k))

    def dist(a, b):
        return sum(x != y for x, y in zip(a, b))

    for actual in lists:
        for target in lists:
            for y in lists:
                for witness, t_value in product(range(2), (1, 2)):
                    all_comparisons = True
                    for edit in lists:
                        if edit == (0, 0):
                            continue
                        rival = tuple((x+d) % r for x, d in zip(y, edit))
                        delta_core = (1+witness)*(dist(rival, actual)-dist(y, actual))
                        delta = dist(rival, target)-dist(y, target)
                        all_comparisons &= delta_core + scale*t_value**2*delta > 0
                        max_wrong_contribution = scale*t_value**2*k
                        assert delta_core-max_wrong_contribution+scale*5*k+10 > 0
                    assert all_comparisons == (y == target)
    print("Universal calibration: all binary cylinder intersections, the Boolean marker identity and every small hybrid endpoint graph passed.")


def check_common_lower_datum():
    from itertools import permutations

    alphabet_size = 6
    signatures = [tuple(1 if (symbol-start) % alphabet_size < alphabet_size//2 else -1
                        for start in range(alphabet_size)) for symbol in range(alphabet_size)]
    assert len(set(signatures)) == alphabet_size
    assert all(sum(column) == 0 for column in zip(*signatures))
    for b in (1, 3, 5):
        for ratios in product((-1, 1), repeat=b+1):
            checks = [sp.prod(ratios[:j]+ratios[j+1:]) for j in range(b+1)]
            assert all(value == 1 for value in checks) == all(ratio == 1 for ratio in ratios)

    # The orthogonal projection is computed from evaluations of the score on
    # the whole Boolean cube, independently of its construction by levels.
    b = 3
    cube = tuple(product((-1, 1), repeat=6))
    characters = [tuple(sp.prod(point[i] for i in range(6) if mask >> i & 1)
                        for point in cube) for mask in range(64)]
    for claims in product((-1, 1), repeat=4):
        scores = []
        for point in cube:
            marks, (x, y) = point[:4], point[4:]
            levels = (2+claims[1], x*(2-claims[3])+y*claims[0], 3*x*y*claims[2])
            padded = sum(value*sp.prod(marks[i]*claims[i] for i in range(b-s))
                         for s, value in enumerate(levels))
            if marks == claims:
                assert padded == sum(levels)
            scores.append(padded)
        for mask, character in enumerate(characters):
            if mask.bit_count() != b:
                assert sum(v*h for v, h in zip(scores, character)) == 0

    # A single free letter suffices for *all* the masked copies of a word.
    group = tuple(permutations(range(3)))
    identity = group[0]
    changes = ((group[1], identity, group[2], group[3]),
               (group[4], group[5], group[1], identity))
    for start, prefix, suffix, target in product(range(3), group, group, range(3)):
        middle = next(p for p in group if suffix[p[prefix[start]]] == target)
        for masks in changes:
            shifted = masks[0][start]
            for old_mask, layer, new_mask in zip(masks, (prefix, middle, suffix), masks[1:]):
                shifted = new_mask[layer[old_mask.index(shifted)]]
            assert shifted == masks[-1][target]
    print("Common lower datum: odd omitted-marker checks, exact whole-cube degree projections and simultaneous endpoint edits passed.")

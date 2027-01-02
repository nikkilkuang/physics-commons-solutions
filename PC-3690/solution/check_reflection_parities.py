"""Verify the fifteen reflection root boxes directly from their parity lattices."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import json

from flint import arb, ctx, fmpq, fmpq_mat, fmpz_mat

DATA = Path(__file__).resolve().parent / "data"
PIVOT = DATA / "pivot_charts"
GRID = 1 << 48
AXES = list(combinations(range(4), 2))


def constraints(parity):
    # The fifth log is minus the sum of the first four.  k is the exact
    # index of the section of the parity lattice in the coordinate prefix.
    length = fmpq(19, 16)
    binary = 3 * length**2 / 4
    squared_floors = [1, length, binary, binary, length, 1]
    rows, rhs, monomials = [], [], {}
    for prefix, scalar in product(range(5), (0, 1)):
        ix = [int(i < prefix) for i in range(4)] + [scalar]
        r = sum(ix)
        if r in (0, 5):
            continue
        idx = 2 if any(a and b for a, b in zip(parity, ix)) else 1
        linear = tuple(value - scalar for value in ix[:4])
        power = squared_floors[r]**5 * fmpq(4)**r / idx**10
        rows.append(linear)
        rhs.append(int((arb(power).log() * GRID / 5).floor().unique_fmpz()))
        monomials[sum(v << i for i, v in enumerate(ix))] = power
    for i in range(3):
        rows.append(tuple(int(j == i + 1) - int(j == i) for j in range(4)))
        rhs.append(int((arb(fmpq(3, 4)).log() * GRID).floor().unique_fmpz()))
    return tuple(rows), rhs, monomials


@lru_cache(None)
def active_sets(rows):
    bases = []
    for active in combinations(range(len(rows)), 4):
        mat = fmpq_mat([list(rows[i]) for i in active])
        if mat.det():
            bases.append((active, mat.inv()))
    return bases


def rational_vertices(rows, rhs):
    vertices = set()
    for active, inverse in active_sets(rows):
        point = (inverse * fmpq_mat([[rhs[i]] for i in active])).entries()
        if all(sum(a * x for a, x in zip(row, point)) >= b for row, b in zip(rows, rhs)):
            vertices.add(tuple(point) + (-sum(point),))
    return sorted(vertices)


def parity_for(matrix):
    basis = fmpz_mat(matrix)
    assert abs(basis.det()) == 2
    var = list(product((0, 1), repeat=4))
    valid = [(*p, 1) for p in var
             if all((sum(p[i] * basis[i, j] for i in range(4)) + basis[4, j]) % 2 == 0
                    for j in range(5))]
    assert len(valid) == 1 and any(valid[0][:4])
    return valid[0]


def check():
    ctx.prec = 180
    chart, = json.loads((DATA / "real_factors_10.json").read_text())
    ledger = json.loads((PIVOT / "radius300_input_checks/complete.json").read_text())
    b = fmpq_mat(ledger["chart_proof"]["centering"])
    involution = fmpq_mat(ledger["chart_proof"]["reflection"])
    reflection = fmpq_mat([[int(i == j) * (1 if i != 4 else -1)
                            for j in range(5)] for i in range(5)])
    assert b * involution == reflection * b
    assert parity_for(ledger["chart_proof"]["centering"]) == (1, 0, 0, 0, 1)
    assert chart["groups"] == [[0, 1, 2, 3], [4]]
    assert chart["axes"] == [list(a) for a in AXES] and chart["blocks"] == [[[1]]] * 5
    assert chart["representatives"] == list(range(15))
    seen, result = set(), []
    for j, matrix in enumerate(chart["orbit"]):
        parity = parity_for(matrix)
        assert parity not in seen
        seen.add(parity)
        rows, rhs, powers = constraints(parity)
        vertices = rational_vertices(rows, rhs)
        assert vertices
        lows = [(arb(min(v[i] for v in vertices)) / GRID).exp() for i in range(5)]
        highs = [(arb(max(v[i] for v in vertices)) / GRID).exp() for i in range(5)]
        folder = PIVOT / f"10_0_{j}_all_cert/tube_300"
        with (folder / "input.txt").open() as file:
            header = file.readline().split()
            ns, nm = map(int, header[:2])
            assert ns == 6 and nm == len(powers)
            lo, hi = [list(map(float, file.readline().split())) for _ in range(2)]
            assert all(arb(lo[i]) <= lows[i] and highs[i] <= arb(hi[i]) for i in range(5))
            assert [tuple(map(int, file.readline().split())) for _ in AXES] == AXES
            assert lo[5:] == [0 if k == i+1 else -.5 for i, k in AXES] and hi[5:] == [.5]*6
            used = set()
            for _ in range(nm):
                mask, val = file.readline().split()
                v = Fraction.from_float(float(val))
                assert v > 0 and fmpq(v.numerator, v.denominator)**5 <= powers[int(mask)]
                assert int(mask) not in used
                used.add(int(mask))
            assert used == powers.keys()
        result.append(dict(chart=j, parity=list(parity[:4]), vertices=len(vertices),
                           outer_pivots=[[str(a), str(b)] for a, b in zip(lows, highs)]))
    assert seen == {(*p, 1) for p in product((0, 1), repeat=4) if any(p)}
    doc = dict(charts=result, total_vertices=sum(r["vertices"] for r in result),
               coordinate_intervals=15*11, exact_product_tests=15*8, log_grid=GRID)
    (PIVOT / "radius300_input_checks/parities.json").write_text(json.dumps(doc, indent=2) + "\n")
    print({k:v for k,v in doc.items() if k != "charts"})


if __name__ == "__main__":
    check()

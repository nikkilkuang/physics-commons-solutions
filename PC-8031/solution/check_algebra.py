"""Exact checks of the Fourier and Gaussian identities used in the manuscript."""
from itertools import combinations, product

import sympy as sp


def nonempty_subsets(size):
    return [s for k in range(1, size + 1) for s in combinations(range(size), k)]


def sign_average(polynomial, signs):
    # Polynomial character expectation on independent symmetric signs.
    return sum(c for exponents, c in sp.Poly(polynomial, *signs).terms()
               if all(exponent % 2 == 0 for exponent in exponents))


def check_signed_clause():
    slots = range(3)
    sets = nonempty_subsets(3)
    e, x, y = (sp.symbols(f"{name}:3") for name in ("e", "x", "y"))
    c = dict(zip(sets, sp.symbols("c:7"), strict=True))
    def polynomial(v):
        return sum(c[s] * sp.prod(e[k] * v[k] for k in s) for s in sets)
    for j in slots:
        linear = c[(j,)] * e[j]
        dx = sp.diff(polynomial(x), x[j]) - linear
        dy = sp.diff(polynomial(y), y[j])
        diagonal = sum(c[s]**2 * sp.prod(x[k] * y[k] for k in s if k != j)
                       for s in sets if j in s and len(s) >= 2)
        assert sp.expand(sign_average(linear * dx, e)) == 0
        assert sp.expand(sign_average(linear * dy, e) - c[(j,)]**2) == 0
        assert sp.expand(sign_average(dx * dy, e) - diagonal) == 0
    # Independently enumerate the truth table and Fourier transform for 3-SAT.
    signs = list(product([-1, 1], repeat=3))
    f = lambda v: int(1 in v)
    coef = {s: sum(f(v) * sp.prod(v[k] for k in s) for v in signs) / sp.Integer(8)
            for s in [(), *sets]}
    assert coef[()] == sp.Rational(7, 8)
    assert [sum(coef[s]**2 for s in sets if len(s) == k) for k in [1, 2, 3]] == [
        sp.Rational(3, 64), sp.Rational(3, 64), sp.Rational(1, 64)]
    # Fixed-n covariance of all ordered coefficient labels, including repeats.
    labels = [(s, i) for s in sets for i in product(range(2), repeat=len(s))]
    rows = []
    for ix in product(range(2), repeat=3):
        for v in signs:
            rows.append([coef[s] * sp.prod(v[k] for k in s)
                         * int(tuple(ix[k] for k in s) == i) for s, i in labels])
    mat = sp.Matrix(rows)
    cov = 2 * mat.T * mat / len(rows)
    expected = sp.diag(*(sp.Integer(2)**(1 - len(s)) * coef[s]**2 for s, _ in labels))
    assert cov == expected
    print(f"3-SAT mean 7/8, weights (3,3,1)/64; {len(labels)} coefficient labels checked")


def check_handoff():
    # Columns are the independent anchor, seed, and four query increments.
    anchor, delta = sp.symbols("anchor delta", positive=True)
    cov = sp.diag(anchor, *([delta] * 5))
    b = sp.Matrix([[1, 0, *[int(k < j) for k in range(4)]] for j in range(5)])
    assert b * cov * b.T == sp.Matrix(5, 5, lambda i, j: anchor + min(i, j) * delta)
    seed = sp.Matrix([[0, 1, 0, 0, 0, 0]])
    drivers = sp.Matrix.vstack(seed, *(b[j, :] - b[j - 1, :] for j in range(1, 4)))
    assert drivers * cov * drivers.T == delta * sp.eye(4)
    gap = b[4, :] - b[0, :] - sp.ones(1, 4) * drivers
    assert (gap * cov * gap.T)[0] == 2 * delta
    print("Equal-variance handoff: exact driver covariance and terminal variance 2*delta")


if __name__ == "__main__":
    check_signed_clause()
    check_handoff()

"""Exact BCDS propeller, Figure 4 pair 7_1.  Run with Python and SymPy."""
from collections import deque
import sympy as sp

# BCDS, section 4 and Table 2; a fixed symbol is a boundary side.
POINT = [[(0, 1), (2, 5)], [(0, 2), (4, 3)], [(0, 4), (1, 6)]]
LINE = [[(0, 4), (2, 3)], [(0, 1), (4, 6)], [(0, 2), (1, 5)]]


def involutions(n, pair_lists):
    permutations = []
    for pairs in pair_lists:
        p = list(range(n))
        for i, j in pairs:
            assert i != j and p[i] == i and p[j] == j
            p[i], p[j] = j, i
        permutations.append(p)
    return permutations


def matrices(permutations, dirichlet):
    mats = []
    for p in permutations:
        a = sp.zeros(len(p))
        for i, j in enumerate(p):
            a[j, i] = -1 if dirichlet and i == j else 1
        mats.append(a)
    return mats


def intertwiner_basis(source, target):
    """Propagate signed entries on simultaneous orbits of row/column pairs."""
    n = source[0].rows
    def moves(mats):
        result = []
        for a in mats:
            action = []
            for j in range(n):
                [(i, sign)] = [(i, a[i, j]) for i in range(n) if a[i, j]]
                action.append((i, sign))
            result.append(action)
        return result
    a, b = moves(source), moves(target)
    unseen = {(i, j) for i in range(n) for j in range(n)}
    basis = []
    while unseen:
        root = min(unseen)
        signs = {root: 1}
        queue = deque([root])
        consistent = True
        while queue:
            i, j = queue.popleft()
            for ap, bp in zip(a, b, strict=True):
                row, sy = bp[i]
                col, sx = ap[j]
                s = signs[i, j] * sx * sy
                if (row, col) in signs:
                    consistent &= s == signs[row, col]
                else:
                    signs[row, col] = s
                    queue.append((row, col))
        unseen.difference_update(signs)
        if consistent:
            t = sp.zeros(n)
            for (i, j), s in signs.items():
                t[i, j] = s
            basis.append(t)
    return basis


def solve():
    a = matrices(involutions(7, POINT), True)
    b = matrices(involutions(7, LINE), True)
    basis = intertwiner_basis(a, b)
    assert len(basis) == 2
    t = min(basis, key=lambda m: sum(bool(x) for x in m))
    assert t.det() != 0 and all(t*x == y*t for x, y in zip(a, b))
    # An independent linear-equation check uses vec(T) in column-major order.
    eye = sp.eye(7)
    system = sp.Matrix.vstack(*(sp.kronecker_product(x.T, eye)
                               - sp.kronecker_product(eye, y)
                               for x, y in zip(a, b)))
    assert all(system * s.vec() == sp.zeros(147, 1) for s in basis)
    assert system.rank() == 47
    print('dimension', len(basis), 'linear-system rank', system.rank())
    print('T =', t.tolist())
    print('det(T) =', t.det(), 'Gram eigenvalues =', (t.T*t).eigenvals())


if __name__ == '__main__':
    solve()

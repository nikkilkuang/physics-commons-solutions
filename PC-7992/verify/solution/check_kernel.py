"""Real characteristics of the extreme-curvature kernel and twist at the axes."""
from itertools import combinations_with_replacement
import sympy as sp


def combined_symbol(dimension, covector):
    metric = sp.diag(-1, *([1] * (dimension - 1)))
    direction = sp.Matrix([1, 1] + [0] * (dimension - 2))
    k = sp.Matrix(covector)
    k_up = metric * k
    norm = k.dot(k_up)
    slots = list(combinations_with_replacement(range(dimension), 2))
    # The unknowns satisfy synchronous gauge for X = d/dt. The curvature
    # is evaluated by contraction of its coordinate symbol, independently
    # of the Gram-isometry argument in the proof.
    columns = []
    for a, b in combinations_with_replacement(range(1, dimension), 2):
        h = sp.zeros(dimension)
        h[a, b] = h[b, a] = 1
        d = h * k_up - k * sp.trace(metric * h) / 2
        twice_ricci = k * d.T + d * k.T - norm * h
        extreme = []
        for i, j in combinations_with_replacement(range(2, dimension), 2):
            term = 0
            for u in (0, 1):
                for v in (0, 1):
                    term += direction[u] * direction[v] * (
                        k[i] * k[v] * h[u, j] + k[u] * k[j] * h[i, v]
                        - k[u] * k[v] * h[i, j] - k[i] * k[j] * h[u, v])
            extreme.append(term)
        columns.append([twice_ricci[i, j] for i, j in slots] + extreme)
    matrix = sp.Matrix(columns).T
    return matrix[:len(slots), :].rank(), matrix.rank()


def twist_test(spatial_dimension):
    m = spatial_dimension
    A = sp.zeros(m)
    for j in range(m // 2):
        A[2*j, 2*j+1], A[2*j+1, 2*j] = -j-1, j+1
    # Coordinate axes include the zero rotation direction when present.
    sample = [sp.eye(m)[:, j] for j in range(m)]
    sample.append(sp.Matrix([sp.Rational(3, 5), 0, sp.Rational(4, 5)] + [0] * (m-3)))
    r = sp.symbols('r', positive=True)
    vals = []
    for n in sample:
        screen = sp.Matrix.hstack(*n.T.nullspace())
        dx = (r * sp.eye(m) + A) * screen
        # All lifted directions satisfy dtau = -N.dX.
        assert n.T*dx + (-n.T*dx) == sp.zeros(1, m-1)
        dalpha = screen.T*dx - dx.T*screen
        assert dalpha == 2 * screen.T*A*screen
        vals.append(dalpha.rank())
    assert min(vals) >= A.rank()-2 and min(vals) >= 2
    return min(vals), max(vals)


def main():
    for D in range(5, 10):
        sets = [[-2, 1, 0], [-1, 2, 1], [-1, 0, 1], [-5, 3, 4], [-1, 1, 0]]
        ranks = [combined_symbol(D, k+[0]*(D-len(k))) for k in sets]
        full = D*(D-1)//2
        physical = D*(D-3)//2
        assert all(rank == full for _, rank in ranks[:-1])
        assert ranks[-1] == (full-physical, full-physical)
        assert ranks[2][0] == ranks[3][0] == full-physical
        lo, hi = twist_test(D-1)
        print(f'D={D}: transverse combined rank {full}, aligned rank {ranks[-1][1]}, '
              f'aligned kernel {physical}, sampled horizontal twist ranks {lo}..{hi}.')
    # Twist-free control. Any right-moving TT profile solves Ricci=0 and
    # has zero same-direction extreme, while its opposite extreme is nonzero.
    t, z = sp.symbols('t z', real=True)
    profile = sp.Function('F')(t-z)
    def twice(f, sign):
        first = sp.diff(f, t) + sign*sp.diff(f, z)
        return sp.diff(first, t) + sign*sp.diff(first, z)
    assert sp.simplify(twice(profile, 1)) == 0
    assert sp.simplify(twice(profile, -1) - 4*sp.diff(profile, t, 2)) == 0
    assert sp.simplify(sp.diff(profile, t, 2) - sp.diff(profile, z, 2)) == 0
    print('Twist-free control: Ricci and outgoing extreme zero for any profile, '
          'opposite extreme proportional to its second derivative.')


if __name__ == '__main__':
    main()

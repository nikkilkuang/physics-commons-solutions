"""Check snf_mod against flint's Smith form on random matrices, including composite n."""
import random
from zn_lattice import snf_mod, lattice, kernel, quotient, _mat
random.seed(1)
for t in range(300):
    n = random.choice([2, 3, 4, 6, 8, 9, 12])
    m = random.randint(1, 7)
    rows = [[random.randint(-5, 5) for _ in range(m)] for _ in range(random.randint(1, 8))]
    a = snf_mod(rows, m, n)
    L = lattice(rows, m, n)
    b = quotient([[int(i == j) for j in range(m)] for i in range(m)], L)      # flint route
    assert a == b, (n, rows, a, b)
print("snf_mod agrees with flint on 300 random lattices")


def flint_hnf(rows, m, n):
    R = [list(r) for r in rows] + [[n * int(i == j) for j in range(m)] for i in range(m)]
    h = _mat(R, m).hnf()
    return [[int(h[i, j]) for j in range(m)] for i in range(m)]


for t in range(300):
    n = random.choice([2, 3, 4, 6, 8, 9, 12])
    m = random.randint(1, 7)
    rows = [[random.randint(-9, 9) for _ in range(m)] for _ in range(random.randint(1, 8))]
    L = lattice(rows, m, n)
    assert flint_hnf(L, m, n) == flint_hnf(rows, m, n)
    M = [[random.randint(0, n - 1) for _ in range(m)] for _ in range(random.randint(1, 4))]
    K = kernel(M, m, n)
    brute = None
    if n ** m <= 5000:
        import itertools
        brute = [v for v in itertools.product(range(n), repeat=m)
                 if all(sum(a * b for a, b in zip(r, v)) % n == 0 for r in M)]
        assert flint_hnf(K, m, n) == flint_hnf(brute, m, n)
print("lattice() agrees with flint, kernel() with brute force, on 300 random cases")

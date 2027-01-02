"""Two algebraic facts used in Section 8 (other ends).

(1) Section 8.6: if A2^2 = A0^2 = 0 and C = I - A2 - A0 + A2 A0, then (I + A2 + A0) C = I + S with S = -A0 A2 + A0 A2 A0
    (sympy, non-commuting symbols).
(2) (8.14): for square holomorphic E(z) with det E not identically 0 and holomorphic A(z), B(z), the residue of A(z) E(z)^{-1} B(z) at
    z = 0 has rank <= order of the zero of det E at 0.  Tested in exact rational arithmetic for E = U diag(z^k_i) W with random
    polynomial matrices U, W, A, B (U(0), W(0) invertible), with multiplication by a further holomorphic function m(z), m(0) != 0.
    For generic data the rank must be the largest possible one, min(size, order), so the bound is attained.
"""
import random

import sympy as sp

A2, A0 = sp.symbols('A2 A0', commutative=False)
C, S = 1 - A2 - A0 + A2 * A0, -A0 * A2 + A0 * A2 * A0
d = sp.expand((1 + A2 + A0) * C - (1 + S)).subs({A2 ** 2: 0, A0 ** 2: 0})
print('(I + A2 + A0) C - (I + S) =', sp.expand(d))
assert sp.expand(d) == 0

random.seed(3)
R = lambda: sp.Rational(random.randint(-5, 5), random.randint(1, 3))
N = 6                                                   # truncation order of the power series (larger than every sum of the k_i)


def rnd(p, q, inv=False):
    while True:
        M = [sp.Matrix(p, q, lambda i, j: R()) for _ in range(N)]
        if not inv or M[0].det() != 0:
            return M


def mul(X, Y):
    return [sum((X[i] * Y[k - i] for i in range(k + 1)), sp.zeros(X[0].rows, Y[0].cols)) for k in range(N)]


def inverse(X):
    Y = [X[0].inv()]
    for k in range(1, N):
        Y.append(-Y[0] * sum((X[i] * Y[k - i] for i in range(1, k + 1)), sp.zeros(X[0].rows, X[0].rows)))
    return Y


cases = [(0, 1, 2), (1, 1, 1), (0, 0, 3), (2, 2, 0), (1, 3, 0), (0, 0, 1)]
for ks in cases:
    for size in (2, 5):
        U, W, A, B, m = rnd(3, 3, True), rnd(3, 3, True), rnd(size, 3), rnd(3, size), rnd(1, 1, True)
        L, Q = mul([c[0, 0] * sp.eye(size) for c in m], mul(A, inverse(W))), mul(inverse(U), B)
        res = sp.zeros(size, size)                      # residue of sum_i z^{-k_i} (L e_i)(e_i^T Q)
        for i, k in enumerate(ks):
            for j in range(k):
                res += L[j][:, i] * Q[k - 1 - j][i, :]
        r = res.rank()
        assert r <= sum(ks)
        assert r == min(size, sum(ks))
        print(f'exponents {ks}, block size {size}: rank of the residue {r} <= order of the zero {sum(ks)}')
print('OK')

"""Theorem 3 in the scaling form k = r e^{S0}, S0 -> oo:  M_n(r) = lim e^{(n-1)S0} Tr rho_R^n = sum_{pi in NC(n)}
r^{1-|pi|} prod_B w_{|B|} a_{|B|},  a_m = int x^{m-1} dnu(x).
The weights are consistent iff (M_1, M_2, ...) is a Stieltjes moment sequence for arbitrarily large r, i.e.
both Hankel matrices (M_{i+j+1}) and (M_{i+j+2}) are >= 0.  Exact rational arithmetic.
Part A: listed weights, several r and two choices of nu.   Part B: scan of all integer weights -1 <= w_m <= 3,
        m = 2..N, for r -> oo, where M_n = w_n a_n.
Part C: random real weights w_m = int q^{m-1} domega(q): always consistent (Theorem 3d, 'if').
"""

import itertools, random
from fractions import Fraction as Fr
from math import comb


def moments(kappa, N):  # sum over NC(n) of prod kappa_{|B|}: m_n = sum_s kappa_s [z^{n-s}] M(z)^s
    m = [Fr(1)]
    for n in range(1, N + 1):
        t = Fr(0)
        poly = [Fr(1)] + [Fr(0)] * n
        for s in range(1, n + 1):
            poly = [
                sum((poly[i] * m[j - i] for i in range(j + 1) if j - i < len(m)), Fr(0)) for j in range(n - s + 1)
            ] + [Fr(0)] * s
            t += kappa[s] * poly[n - s]
        m.append(t)
    return m


def M(r, wa, N):
    m = moments([None] + [x / r for x in wa[:N]], N)
    return [r * x for x in m[1:]]  # wa[m-1] = w_m a_m;  returns M_1..M_N


def psd(H):  # exact test by symmetric elimination
    H = [row[:] for row in H]
    n = len(H)
    for i in range(n):
        if H[i][i] < 0:
            return False
        if H[i][i] == 0:
            if any(H[i][j] != 0 for j in range(i, n)):
                return False
            continue
        for j in range(i + 1, n):
            f = H[j][i] / H[i][i]
            for k in range(i, n):
                H[j][k] -= f * H[i][k]
    return True


def first_violation(
    M,
):  # smallest n such that M_1..M_n violates the Stieltjes conditions, None if there is no violation
    for n in range(2, len(M) + 1):
        o = n % 2
        k = (n - 1) // 2 if o else n // 2 - 1
        if not psd([[M[i + j + (0 if o else 1)] for j in range(k + 1)] for i in range(k + 1)]):
            return n
    return None


N = 12
catalan = [Fr(comb(2 * j, j), j + 1) for j in range(N)]
nus = {'one energy': [Fr(1)] * N, 'two energies': [(Fr(1, 3) ** j + 2 * Fr(5, 4) ** j) / 3 for j in range(N)]}
W = {
    'w = 1': [1] * N,
    'Hawking only': [1] + [0] * (N - 1),
    'w_m = 2^(m-1)': [2**j for j in range(N)],
    'Catalan 1,1,2,5,14': catalan,
    'w_m = 2^(m-2), w_1 = 1': [1] + [Fr(2) ** (j - 1) for j in range(1, N)],
    'w_m = 1/2 for m >= 2': [1] + [Fr(1, 2)] * (N - 1),
    'w_2 = 0, rest 1': [1, 0] + [1] * (N - 2),
    'w_3 = 0, rest 1': [1, 1, 0] + [1] * (N - 3),
    'w_m = 0 for m > 5': [1] * 5 + [0] * (N - 5),
    'signs (-1)^(m-1)': [(-1) ** j for j in range(N)],
    'w_4 = 2, rest 1': [1, 1, 1, 2] + [1] * (N - 4),
}
print(
    'Part A: smallest n for which M_1..M_n violates positivity (- : none up to n = %d), r = 1/2, 1, 3, 10, 100, 10^6'
    % N
)
for name, nu in nus.items():
    for k, w in W.items():
        print(
            '  %-13s %-24s %s'
            % (
                name,
                k,
                '  '.join(
                    str(first_violation(M(r, [Fr(a) * b for a, b in zip(w, nu)], N)) or '-').rjust(2)
                    for r in (Fr(1, 2), Fr(1), Fr(3), Fr(10), Fr(100), Fr(10**6))
                ),
            )
        )
print(
    'Part B: integer weights -1 <= w_m <= 3, r -> oo (the last weight w_m is bounded only by the next order, so the list shows w_2..w_{m-1})'
)
for name, nu in nus.items():
    surv = [[1]]
    for m in range(2, N + 1):
        surv = [
            w + [x]
            for w in surv
            for x in (-1, 0, 1, 2, 3)
            if first_violation([Fr(a) * b for a, b in zip(w + [x], nu)]) is None
        ]
        pre = sorted(set(tuple(w[1:-1]) for w in surv))
        print('  %-13s M_1..M_%-2d: (w_2..w_%d) must be one of %s' % (name, m, m - 1, pre)) if m > 2 else None
random.seed(1)
bad = 0
for _ in range(60):
    q = [Fr(random.randint(0, 40), 10) for _ in range(3)]
    p = [random.randint(1, 9) for _ in range(3)]
    w = [sum(a * b**j for a, b in zip(p, q)) / Fr(sum(p)) for j in range(N)]
    for nu in nus.values():
        bad += sum(
            first_violation(M(r, [a * b for a, b in zip(w, nu)], N)) is not None for r in (Fr(1, 3), Fr(2), Fr(50))
        )
print('Part C: 60 random laws omega with 3 atoms, 2 choices of nu, r = 1/3, 2, 50: %d violations' % bad)

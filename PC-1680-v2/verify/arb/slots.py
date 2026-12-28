"""Linear maps on the 15 independent slots of symmetric tensors and on covectors.  Physical components U = f for an even number of meridional slots and
U = i f for exactly one meridional slot (f real or complex amplitude).  f = L v, v = amplitude used in the comparison, L = integers/10^9 (ring_finite_basis.txt)."""
import os
from flint import arb, arb_mat
PAIRS = [(a, b) for a in range(5) for b in range(a, 5)]; SLOT = {}
for n, (a, b) in enumerate(PAIRS): SLOT[a, b] = SLOT[b, a] = n
MIX = [(a < 3) != (b < 3) for a, b in PAIRS]
HERE = os.path.dirname(os.path.abspath(__file__))
def basis(path=os.path.join(HERE, "ring_finite_basis.txt")):
    rows = [[int(z) for z in L.split()] for L in open(path) if L.strip()]; assert len(rows) == 15 and all(len(r) == 15 for r in rows)
    return arb_mat([[arb(z)/10**9 for z in r] for r in rows])
L = basis(); LI = L.inv()
def zeros(n): return [[arb(0)]*n for _ in range(n)]
def sym_map(a, p, kind):
    """matrix of f -> (X h + h X^T) amplitudes for the elementary matrix X = E_ap ((X h)_ab = X[a,p] h_pb);
    kind 'spin': M = -2i (S x 1 + 1 x S), factor +2 on mixed input, -2 on unmixed input (S reverses the parity);  kind 'conn': factor 1 (X preserves the parity)"""
    M = zeros(15)
    for n, (i, j) in enumerate(PAIRS):
        for (r, s) in ((i, j), (j, i)):                    # h_rs -> X[r,p] h_ps
            if r == a:
                m = SLOT[p, s]; f = arb(1) if kind == 'conn' else arb(2 if MIX[m] else -2); M[n][m] = M[n][m]+f
    return arb_mat(M)
def conj(M): return LI*M*L
SPIN = {(a, p): conj(sym_map(a, p, 'spin')) for a in range(5) for p in range(5) if (a < 3) != (p < 3)}
CONN = {(a, p): conj(sym_map(a, p, 'conn')) for a in range(5) for p in range(5) if (a < 3) == (p < 3)}
def cov_map(a, p, kind):
    M = zeros(5); M[a][p] = arb(1) if kind == 'conn' else arb(2 if p > 2 else -2); return arb_mat(M)      # input slot p meridional <=> mixed
CSPIN = {(a, p): cov_map(a, p, 'spin') for a in range(5) for p in range(5) if (a < 3) != (p < 3)}
CCONN = {(a, p): cov_map(a, p, 'conn') for a in range(5) for p in range(5) if (a < 3) == (p < 3)}
I15, I5 = arb_mat([[1 if i == j else 0 for j in range(15)] for i in range(15)]), arb_mat([[1 if i == j else 0 for j in range(5)] for i in range(5)])
def zeroth_sym(dV, X):
    """15x15 ball matrix of Z0 in the amplitudes f (not yet conjugated with L)"""
    M = zeros(15)
    for n, (i, j) in enumerate(PAIRS):
        for p in range(5):
            for q in range(5):
                if (i, p, j, q) in X: M[n][SLOT[p, q]] += X[i, p, j, q]
        for p in (0, 1):
            if i > 2: M[n][SLOT[3+p, j]] += dV[i-3][p]
            if j > 2: M[n][SLOT[i, 3+p]] += dV[j-3][p]
    return arb_mat(M)
def zeroth_cov(dV): 
    M = zeros(5)
    for i in (0, 1):
        for p in (0, 1): M[3+i][3+p] = dV[i][p]
    return arb_mat(M)
def gram_sym(Q):
    """Gram matrix of |h|^2 = Q^ac Q^bd h_ab conj(h_cd) on the slots (Q: 5x5 list, block diagonal)"""
    M = zeros(15)
    for n, (a, b) in enumerate(PAIRS):
        for m, (c, d) in enumerate(PAIRS):
            s = arb(0)
            for (a1, b1) in ({(a, b), (b, a)}):
                for (c1, d1) in ({(c, d), (d, c)}): s += Q[a1][c1]*Q[b1][d1]
            M[n][m] = s
    return arb_mat(M)

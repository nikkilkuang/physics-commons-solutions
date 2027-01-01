"""Appendix A.1: complete spectrum of the ladder operator W_phi psi = phi psi + psi phi + 2 phi o psi (lambda = 1, diagonal removed) in a moving background, in exact rational arithmetic.
Replicas: x_0, ..., x_N and k copies Q_j of every step j = 1..N; phi(t_a,t_b) is an arbitrary two-time function, p_j = phi(t_j,t_{j-1}).
The fields are decomposed under the permutations of the copies:
  A    fields that depend on the kinds of the two replicas only
  B_j  psi(Q_j^al,c) = u_al f(c), sum u = 0, and psi(Q_j^al,Q_j^be) = (u_al+u_be) f_j                (k-1 of them for every solution f)
  C_ij psi(Q_i^al,Q_j^be) = M with zero row and column sums: eigenvalue 2 phi(t_i,t_{j-1}) - p_i - p_j
  D_j  psi(Q_j^al,Q_j^be) with zero row sums: eigenvalue 0
Test 1 (integer k): the product of the characteristic polynomials of the sectors is that of the full matrix.
Test 2 (k = -1, zero row sums): eigenvalues, multiplicities, dimensions of the kernels of W, W^2, W^3.
Test 3 (k = -1): the steps of the proof: reduction by groups of equivalent replicas with total number 0.
Test 4 (k = -1): null fields D_j and dual fields E_i: two-time functions are isotropic; (eta,E_i) = eta(t_i,t_{i-1}) for every two-time function eta; W E_i = 4 sum_j Phi_ij D_j, with Phi of the recursion (A.4).
usage: dyn_loops_spectrum.py [Nmax]        needs python-flint"""
import sys, time, random, itertools
from flint import fmpq_mat, fmpq, fmpq_poly
def types(N): return [('x', i) for i in range(N+1)]+[('Q', j) for j in range(1, N+1)]
def ov(phi, a, b):
    """overlap of two different replicas of kinds a, b"""
    f = lambda i, j: phi[max(i, j), min(i, j)]
    if a[0] == 'x' and b[0] == 'x': return f(a[1], b[1])
    if a[0] == 'Q' and b[0] == 'Q': i, j = max(a[1], b[1]), min(a[1], b[1]); return f(i, j-1)
    if a[0] == 'Q': a, b = b, a
    i, j = a[1], b[1]; return f(i, j-1) if i >= j else f(j, i)
def zeros(n, m): return [[fmpq(0)]*m for _ in range(n)]
def sectorA(phi, N, k):
    """matrix of W on the fields of sector A, and the matrix of the row sums"""
    T = types(N); m = {t: (1 if t[0] == 'x' else k) for t in T}; idx = {}
    for i, a in enumerate(T):
        for b in T[i:]:
            if a != b or a[0] == 'Q': idx[(a, b)] = len(idx)
    key = lambda a, b: idx[(a, b)] if (a, b) in idx else idx[(b, a)]; n = len(idx); M = zeros(n, n); O = lambda a, b: ov(phi, a, b)
    for (a, b), r in idx.items():
        if a != b:
            for c in T:
                if c != a and c != b: M[r][key(c, b)] += m[c]*O(a, c); M[r][key(a, c)] += m[c]*O(c, b)
            if a[0] == 'Q': M[r][r] += (k-1)*O(a, a); M[r][key(a, a)] += (k-1)*O(a, b)
            if b[0] == 'Q': M[r][r] += (k-1)*O(b, b); M[r][key(b, b)] += (k-1)*O(a, b)
            M[r][r] += 2*O(a, b)
        else:
            for c in T:
                if c != a: M[r][key(c, a)] += 2*m[c]*O(a, c)
            M[r][r] += 2*(k-2)*O(a, a)+2*O(a, a)
    R = zeros(len(T), n)
    for i, a in enumerate(T):
        for c in T:
            if c != a: R[i][key(a, c)] += m[c]
        if a[0] == 'Q': R[i][key(a, a)] += k-1
    return M, R, idx
def sectorB(phi, N, k, j):
    q = ('Q', j); T = [t for t in types(N) if t != q]; m = {t: (1 if t[0] == 'x' else k) for t in T}; n = len(T)+1; M = zeros(n, n); O = lambda a, b: ov(phi, a, b); p = O(q, q)
    for r, c in enumerate(T):
        M[r][r] += 2*O(q, c)-p
        for s, b in enumerate(T):
            if b != c: M[r][s] += m[b]*O(b, c)
            elif b[0] == 'Q': M[r][s] += (k-1)*O(b, b)
        M[r][n-1] += (k-2)*O(q, c)
    for s, b in enumerate(T): M[n-1][s] += m[b]*O(q, b)
    M[n-1][n-1] += (k-2)*p
    return M, [[fmpq(m[b]) for b in T]+[fmpq(k-2)]]
def full(phi, N, k):
    """brute force for integer k: all pairs of replicas"""
    reps = [('x', i) for i in range(N+1)]+[('Q', j) for j in range(1, N+1) for _ in range(k)]; n = len(reps); ix = {p: i for i, p in enumerate(itertools.combinations(range(n), 2))}
    key = lambda a, b: ix[(a, b) if a < b else (b, a)]; O = lambda u, v: ov(phi, reps[u], reps[v]); M = zeros(len(ix), len(ix))
    for (a, b), r in ix.items():
        for c in range(n):
            if c not in (a, b): M[r][key(c, b)] += O(a, c); M[r][key(a, c)] += O(c, b)
        M[r][r] += 2*O(a, b)
    return M
def nullbasis(R):
    """basis of the kernel of R (columns) and its free coordinates"""
    R = fmpq_mat(R); E, rk = R.rref(); n = R.ncols(); piv = []; r = 0
    for c in range(n):
        if r < rk and E[r, c] != 0: piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]; K = zeros(n, len(free))
    for t, c in enumerate(free):
        K[c][t] = fmpq(1)
        for r, pc in enumerate(piv): K[pc][t] = -E[r, c]
    return fmpq_mat(K), free
def restrict(M, R):
    K, free = nullbasis(R); MK = fmpq_mat(M)*K; X = fmpq_mat([[MK[c, t] for t in range(K.ncols())] for c in free]); assert K*X == MK, 'fields with zero row sums are not invariant'; return X
def mult(P, val):
    m = 0; f = fmpq_poly([-val, 1])
    while P.degree() > 0 and P(val) == 0: P = P//f; m += 1
    return m, P
ker = lambda A: [A.nrows()-(A**q).rank() for q in (1, 2, 3)]
def randphi(N, rng):
    """arbitrary two-time function; samples with a vanishing m_ij or with two equal m_ij are drawn again (the statements assume m_ij != 0)"""
    while True:
        p = {(i, j): fmpq(rng.randint(-60, 60), rng.randint(1, 9)) for i in range(N+1) for j in range(i)}; g = [2*p[i, j-1]-p[i, i-1]-p[j, j-1] for i in range(1, N+1) for j in range(1, i)]
        if all(v != 0 for v in g) and len(set(map(str, g))) == len(g): return p
def one_index(phi, S, q, p):
    """operator (M f)_b = sum_{c != b} phi_bc f_c + (2 q_b - p) f_b - q_b sum_c f_c on functions of the replicas of the kinds S (list of (kind, number)); f depends on the kinds only"""
    n = len(S); M = zeros(n, n)
    for r, (b, nb) in enumerate(S):
        for s, (c, nc) in enumerate(S): M[r][s] += (nc if c != b else nc-1)*(ov(phi, b, c) if (c != b or b[0] == 'Q') else 0)-nc*q[b]
        M[r][r] += 2*q[b]-p
    return M
def dual(phi, N, k=-1):
    """null two-time functions D_j, their dual fields E_i in the generalized null space of W, and Phi, all from linear algebra; returns the list of checks"""
    M, R, idx = sectorA(phi, N, k); n = len(idx); m = lambda t: 1 if t[0] == 'x' else k; w = [None]*n; W = fmpq_mat(M)
    for (a, b), r in idx.items(): w[r] = fmpq(m(a)*m(b)) if a != b else fmpq(k*(k-1), 2)                       # weights of the bilinear form
    Kb, _ = nullbasis([r+[fmpq(-1)] for r in R]); K = fmpq_mat([[Kb[i, t] for t in range(Kb.ncols())] for i in range(n)]); X = W*(W*K); Z, _ = nullbasis([[X[i, t] for t in range(K.ncols())] for i in range(n)]); G = K*Z; nz = G.ncols()
    pairs = [(i, j) for i in range(N+1) for j in range(i)]; order = sorted(idx, key=lambda p: idx[p]); eta = [[ov({q: fmpq(int(q == p)) for q in pairs}, a, b) for a, b in order] for p in pairs]
    ip = lambda u, v: sum((w[r]*u[r]*v[r] for r in range(n)), fmpq(0)); iso = all(ip(a, b) == 0 for a in eta for b in eta); H = fmpq_mat([[e[r] for e in eta] for r in range(n)]); WH = W*H
    X, _ = nullbasis([[WH[r, s] for s in range(len(pairs))] for r in range(n)]); nd = X.ncols(); single = [pairs.index((i, i-1)) for i in range(1, N+1)]; D = H*X*fmpq_mat([[X[s, t] for t in range(nd)] for s in single]).inv()
    col = lambda A, i: [A[r, i] for r in range(n)]; aug = fmpq_mat([[ip(col(D, j), col(G, t)) for t in range(nz)]+[fmpq(int(i == j)) for i in range(N)] for j in range(N)]); E, rk = aug.rref(); C = zeros(nz, N); r = 0
    for c in range(nz):
        if r < rk and E[r, c] != 0:
            for i in range(N): C[c][i] = E[r, nz+i]
            r += 1
    E = G*fmpq_mat(C); WE = W*E; ev = all(ip(eta[s], col(E, i)) == int(pairs[s] == (i+1, i)) for s in range(len(pairs)) for i in range(N)); P = [[ip(col(E, i), col(WE, j))/4 for j in range(N)] for i in range(N)]
    we = all(WE[r, i] == 4*sum((P[i][j]*D[r, j] for j in range(N)), fmpq(0)) for r in range(n) for i in range(N))
    from dyn_loops_soft import soft; from fractions import Fraction as Fr; import numpy as np
    f = np.array([[Fr(int(phi[i, j].p), int(phi[i, j].q)) if i > j else Fr(0) for j in range(N+1)] for i in range(N+1)], dtype=object); P2 = soft(f, inv=lambda x: 1/x, zero=Fr(0))[1]
    rec = all(P[i][j] == fmpq(P2[i+1, j+1].numerator, P2[i+1, j+1].denominator) for i in range(N) for j in range(N))
    return dict(dimension_C=K.ncols() == 2*N*N, null_space_2N=nz == 2*N, N_null_functions=nd == N, isotropic=iso, single_step_values=ev, WE_equals_4PhiD=we, Phi_equals_recursion=rec)
if __name__ == '__main__':
    Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 6; rng = random.Random(7); t0 = time.time(); print('$ python3 dyn_loops_spectrum.py '+' '.join(sys.argv[1:]))
    for N, k in ((1, 3), (2, 3), (3, 3), (2, 4)):
        phi = randphi(N, rng); P = fmpq_mat(full(phi, N, k)).charpoly(); Q = fmpq_mat(sectorA(phi, N, k)[0]).charpoly()
        for j in range(1, N+1): Q *= fmpq_mat(sectorB(phi, N, k, j)[0]).charpoly()**(k-1)
        for i in range(1, N+1):
            for j in range(1, i): Q *= fmpq_poly([-(2*phi[i, j-1]-phi[i, i-1]-phi[j, j-1]), 1])**((k-1)**2)
        Q *= fmpq_poly([0, 1])**(N*k*(k-3)//2); print(f'  test 1, N={N}, k={k}, {P.degree()} pairs of replicas: characteristic polynomial = product of the sectors: {P == Q}', flush=True)
    for N in range(1, Nmax+1):
        phi = randphi(N, rng); g = {(i, j): 2*phi[i, j-1]-phi[i, i-1]-phi[j, j-1] for i in range(1, N+1) for j in range(1, i)}; A = restrict(*sectorA(phi, N, -1)[:2]); P = A.charpoly(); m0, P = mult(P, fmpq(0)); out = []
        for v in g.values(): m, P = mult(P, v); out.append(m)
        ok = m0 == 2*N-1 and all(m == 4 for m in out) and P.degree() == 0 and (ker(A) == [N, 2*N-1, 2*N-1] or N == 1); txt = f'  test 2, N={N}, k=-1: A: dimension {A.nrows()}, eigenvalue 0 {m0} times, each m_ij 4 times and nothing else: {ok}; dim ker W, W^2, W^3 = {ker(A)}'; okB = True
        for j in range(1, N+1):
            B = restrict(*sectorB(phi, N, -1, j)); P = B.charpoly(); m0, P = mult(P, fmpq(0)); out = []
            for i in range(1, N+1):
                if i != j: m, P = mult(P, g[max(i, j), min(i, j)]); out.append(m)
            okB &= m0 == 2 and all(m == 2 for m in out) and P.degree() == 0 and ker(B) == [2, 2, 2]
        print(txt+f'; every B_j: 0 twice without Jordan block, each m_ij with this j twice, nothing else: {okB}', flush=True)
    for N in range(2, Nmax+1):
        phi = randphi(N, rng); G = ('Q', N); S = [(t, 1 if t[0] == 'x' else -1) for t in types(N) if t not in (('x', N), ('Q', N))]; q = {t: ov(phi, G, t) for t, _ in S}; P = fmpq_mat(one_index(phi, S, q, phi[N, N-1])).charpoly(); out = []
        for j in range(1, N): m, P = mult(P, 2*phi[N, j-1]-phi[N, N-1]-phi[j, j-1]); out.append(m)
        m0, P = mult(P, fmpq(0)); print(f'  test 3, N={N}: operator on functions of one replica for the last group: m_Nj {out} times, 0 {m0} time, rest of degree {P.degree()}')
    for N in range(1, Nmax+1):
        c = dual(randphi(N, rng), N); print(f'  test 4, N={N}: '+', '.join(f'{a}: {b}' for a, b in c.items()), flush=True)
    print(f'  {time.time()-t0:.1f} s')

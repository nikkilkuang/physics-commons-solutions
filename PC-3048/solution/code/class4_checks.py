"""Loops of three-ladder vertices at lambda = 1 (Sec. 2.5).  Static replica theory, n -> 1; i,j,k = pairs of replicas, N = n(n-1)/2.
 1. identities for integer n, exact rationals:  sum_k V_ijk = U_ij,  U 1 = 2(n-1) 1,  U T = (4/n) 1 1^T,  T 1 = 1,  T = 1 - [U-(4/n) 1 1^T]/(n-2)  (projector on
    the critical modes);  at n = 1:  T = (-1,-3,-4) for pairs with both, one, no replica in common.
 2. all two-loop diagrams with one external leg built from V only (three topologies), every line either a ladder (T) or frozen (1 1^T): tensor factor continued to n = 1.
 3. the same for w1 != w2 (lambda != 1), where they do not vanish.
 4. V(T,T,A) = 0 for every n at lambda = 1, A = 1 - T (non-critical modes phi_ab = x_a+x_b, sum x = 0);  for the eight replica-symmetric cubic invariants
    V.1 = alpha 1 + beta U + gamma 1 1^T and V.1.1 = alpha 1 at n = 1."""
import itertools, sys; import numpy as np; from fractions import Fraction as Fr
def tensors(n):
    P = list(itertools.combinations(range(n), 2)); N = len(P); ix = {p: k for k, p in enumerate(P)}; E = np.zeros((N, n), np.int64)
    for k, (a, b) in enumerate(P): E[k, a] = E[k, b] = 1
    V1 = np.zeros((N, N, N), np.int64); V2 = V1.copy(); V2[range(N), range(N), range(N)] = 2
    for t in itertools.combinations(range(n), 3):
        for p in itertools.permutations([ix[q] for q in itertools.combinations(t, 2)]): V1[p] = 1
    return N, E@E.T, V1, V2
def identities(n):
    N, U, V1, V2 = tensors(n); one = np.ones(N, dtype=object); F = np.outer(one, one); I = np.eye(N, dtype=int).astype(object); Uo = U.astype(object)
    T = I-(Uo-F*Fr(4, n))*Fr(1, n-2); return [bool(np.all((V1+V2).sum(2) == U)), bool(np.all(Uo@one == 2*(n-1)*one)), bool(np.all(Uo@T == F*Fr(4, n))), bool(np.all(T@one == one)), bool(np.all(T@T == T))]
def noncritical(n):
    N, U, V1, V2 = tensors(n); one = np.ones(N, dtype=object); T = np.eye(N, dtype=int).astype(object)-(U.astype(object)-np.outer(one, one)*Fr(4, n))*Fr(1, n-2); d = 1
    Ti = np.array([[int(x*n*(n-2)) for x in row] for row in T]); Ai = n*(n-2)*np.eye(N, dtype=np.int64)-Ti; res = []
    for V in (V1+V2, 2*V1+V2): res.append(int(abs(np.einsum('abk,kc->abc', np.einsum('ajk,jb->abk', np.einsum('ijk,ia->ajk', V, Ti), Ti), Ai)).max()))
    return res                                                                                                    # lambda = 1, lambda = 1/2
def invariants(n):
    """symmetrised third derivatives of the replica-symmetric cubic invariants, contracted once and twice with the uniform field: (alpha, beta, gamma) of V.1 and V.1.1"""
    rng = np.random.default_rng(0); P = list(itertools.combinations(range(n), 2)); N = len(P); a, b = np.array(P).T
    def full(f): M = np.zeros((n, n), dtype=object); M[:] = 0; M[a, b] = f; M[b, a] = f; return M
    S = {'ab.ab.ab': lambda x, y, z: (x*y*z).sum(), 'ab.ab.ac': lambda x, y, z: ((x*y).sum(1)*z.sum(1)).sum(), 'ab.ab.cd': lambda x, y, z: (x*y).sum()*z.sum(), 'ab.bc.ca': lambda x, y, z: (x.dot(y)*z).sum(),
         'ca.ab.bd': lambda x, y, z: x.sum(0).dot(y).dot(z.sum(1)), 'ab.ac.ad': lambda x, y, z: (x.sum(1)*y.sum(1)*z.sum(1)).sum(), 'ab.ac.de': lambda x, y, z: (x.sum(1)*y.sum(1)).sum()*z.sum(), 'ab.cd.ef': lambda x, y, z: x.sum()*y.sum()*z.sum()}
    J = full(1); out = []
    for name, s in S.items():
        sym = lambda x, y, z: sum(s(*q) for q in itertools.permutations((x, y, z))); e = lambda k: full(np.array([int(i == k) for i in range(N)], dtype=object)); col = [sym(e(0), e(k), J) for k in range(N)]
        com = [len({a[0], b[0]} & {a[k], b[k]}) for k in range(N)]; v = {c: {col[k] for k in range(N) if com[k] == c} for c in (0, 1, 2)}; assert all(len(q) == 1 for q in v.values())
        g, bg, abg = (v[c].copy().pop() for c in (0, 1, 2)); be = bg-g; al = abg-2*be-g; out.append((name, al, be, g, sym(e(0), J, J)))
    return out
def lagrange(ns, v, x=1):
    s = Fr(0)
    for i, a in enumerate(ns):
        w = Fr(int(v[i]))
        for j, b in enumerate(ns):
            if i != j: w *= Fr(x-b, a-b)
        s += w
    return s
def at_one(ns, v): a, b = lagrange(ns, v), lagrange(ns[1:], v[1:]); assert a == b, 'polynomial degree too high for the values of n used'; return a
if __name__ == '__main__':
    print('identities for n = 3..8 (V.1=U, U.1=2(n-1)1, UT=(4/n)11^T, T.1=1, T^2=T):', [all(identities(n)) for n in range(3, 9)])
    A = 1-(np.array([2, 1, 0])-4)*Fr(1, -1)-np.array([0, 1, 1]); print('T at n = 1 for (both, one, none) common:', [str(x) for x in A], ' 1.1 = n(n-1)/2 = 0')
    print('max |V(T,T,A)| for n = 4..8, lambda = 1:', [noncritical(n)[0] for n in range(4, 9)], '; lambda = 1/2:', [noncritical(n)[1] for n in range(4, 9)])
    iv = [invariants(n) for n in range(4, 10)]; print('cubic invariants, V.1 = alpha 1 + beta U + gamma 11^T continued to n = 1 (alpha, beta, gamma; V.1.1):', '; '.join(f"{iv[0][k][0]}: "+', '.join(str(at_one(list(range(4, 10)), [v[k][q] for v in iv])) for q in (1, 2, 3, 4)) for k in range(8)))
    ns = list(range(4, 15)); lines = list(itertools.product('TF', repeat=4)); out = {}
    for n in ns:
        N, U, V1, V2 = tensors(n); M = {'T': np.where(U == 2, -1, np.where(U == 1, -3, -4)).astype(np.int64), 'F': np.ones((N, N), np.int64)}
        for lam, V in (('lambda=1', V1+V2), ('lambda=1/2', 2*V1+V2)):
            v0 = V[0]; VT = {x: np.einsum('abk,kc->abc', V, M[x], optimize=True) for x in 'TF'}                                # V with one dressed leg
            bub = {(x, y): np.einsum('aef,bef->ab', VT[x], np.einsum('bek,kf->bef', V, M[y], optimize=True), optimize=True) for x in 'TF' for y in 'TF'}   # two lines between two vertices
            tad = {x: np.einsum('aef,ef->a', V, M[x]) for x in 'TF'}
            out.setdefault((lam, '1 loop'), []).append([int(np.sum(v0*M[x])) for x in 'TF'])
            for name, f in {'self-energy inserted': lambda a, b, c, d: np.sum(v0*(M[a]@bub[c, d]@M[b])), 'tadpole on the loop': lambda a, b, c, d: np.sum(v0*(M[a]@np.einsum('abk,k->ab', V, M[c]@tad[d])@M[b])), 'two tadpoles': lambda a, b, c, d: (M[a]@tad[c])@v0@(M[b]@tad[d])}.items():
                out.setdefault((lam, '2 loops, '+name), []).append([int(f(*l)) for l in lines])
    for (lam, name), v in out.items():
        v = np.array(v, dtype=object); r = [at_one(ns, v[:, k]) for k in range(v.shape[1])]; tag = ['T', 'F'] if '1 loop' in name else [''.join(l) for l in lines]
        print(f'{lam:11s} {name:32s} all ladders: {str(r[0]):>6s};  with frozen lines, non-zero cases: {[(t, str(x)) for t, x in zip(tag[1:], r[1:]) if x != 0] or "none"}')

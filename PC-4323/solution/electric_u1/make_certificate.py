#!/usr/bin/env python3
"""How electric_u1/certificate.json was found. Not part of the proof: the proof of Lemma 16.4 is the exact verification by check20_electric_certificate.py.

usage: OMP_NUM_THREADS=8 python3 make_certificate.py new_certificate.json        (about 2 minutes with 4 threads, 1 GB; numpy, scipy, python-flint)
       python3 ../check20_electric_certificate.py new_certificate.json

Steps: (1) all products (defect)(defect)(monomial) of degree 11 and weight 1, and a basis of the vectors z that the local analysis allows;
(2) numerical solution of the semidefinite problem: maximise t such that P = sum z^+ G z, G - t >= 0 (own interior point method, stopped at t = 5e-7;
the maximum is about 8.9e-7); (3) rounding of the coefficients and of G, exact correction of G.
The result depends in its last digits on the processor and the libraries, so another run gives another certificate; check20 decides whether it is valid."""
import itertools, json, math, sys, time
from fractions import Fraction as Fr
import numpy as np
import scipy.linalg as sl
from scipy import sparse
from flint import fmpq, fmpq_mat, fmpz_mat, nmod_mat

M_, K_, S_, MU, L_, TARGET, EC, EG = 2, 2, Fr(17, 16), Fr(3), Fr(16), 5e-7, 20, 50         # powers of M and D, exponent of Q, parameters of D, smallest eigenvalue, binary digits
PRIME = 2**61 - 1
T0 = time.time()
say = lambda *x: print(*x, '[%.0f s]' % (time.time() - T0), flush=True)
fq = lambda x: fmpq(x.numerator, x.denominator)
fr = lambda x: Fr(int(x.p), int(x.q))
md = lambda x: x.numerator*pow(x.denominator, -1, PRIME) % PRIME

# ---------------------------------------------------------------- polynomials {(n, nb, a, ab, v, vb, r2, r4): coefficient}
ONE = (0,)*8
var = lambda i, e=1: {tuple(e if j == i else 0 for j in range(8)): Fr(1)}
flip = lambda k: (k[1], k[0], k[3], k[2], k[5], k[4], k[6], k[7])
can = lambda k: min(k, flip(k))                                                                # real polynomials: one representative of each pair of conjugate monomials


def add(*ps):
    r = {}
    for p in ps:
        for k, x in p.items():
            r[k] = r.get(k, 0) + x
    return {k: x for k, x in r.items() if x}


def sc(c, p): return {k: c*x for k, x in p.items()} if c else {}


def mul(*ps):
    r = {ONE: Fr(1)}
    for p in ps:
        t = {}
        for k, x in r.items():
            for l, y in p.items():
                q = tuple(map(int.__add__, k, l))
                t[q] = t.get(q, 0) + x*y
        r = {k: x for k, x in t.items() if x}
    return r


cj = lambda p: {flip(k): x for k, x in p.items()}
re = lambda p: sc(Fr(1, 2), add(p, cj(p)))
pw = lambda p, e: mul(*[p]*e)
H = Fr(1, 2)
n, nb, a, ab, v, vb = (var(i) for i in range(6))
c2, c4 = var(6, 2), var(7, 2)                                                                   # sigma, sigma^2
u = sc(H, add(v, sc(-1, a)))
ub = cj(u)
w = sc(H, add(mul(a, ub), sc(-1, mul(ab, u))))
rau, aa, uu = re(mul(a, ub)), mul(a, ab), mul(u, ub)
M = add(mul(v, vb), c2)
D = add(mul(v, vb), sc(MU, add(mul(a, vb), mul(ab, v))), sc(L_, add(aa, c2, c4)))
Phi = add(mul(c4, add(u, sc(H, a))), sc(-1, mul(c2, u)), sc(-1, mul(uu, a)), sc(2, mul(rau, a)), sc(-3, mul(aa, u)), sc(-1, mul(rau, u)))
Th = add(mul(v, add(c4, sc(-2, mul(ab, u)))), sc(-2, mul(c2, u)))
da, du = add(sc(2, n), mul(a, u), sc(-1, mul(a, a))), add(sc(-4, n), sc(-2, mul(a, u)), sc(-1, mul(u, u)))
dba, dbu = add(c4, sc(-1, c2), sc(-2, aa), sc(-1, rau)), add(sc(-H, c4), sc(-2, rau), sc(-1, uu))
dbn = add(sc(-1, mul(add(ab, sc(H, ub)), n)), sc(Fr(-3, 4), Phi), sc(-H, mul(w, u)), sc(Fr(3, 2), mul(w, a)))
DB = {0: dbn, 2: dba, 3: cj(da), 4: add(dba, sc(2, dbu)), 5: cj(add(da, sc(2, du))), 6: sc(-1, mul(ab, var(6))), 7: sc(-2, mul(ab, var(7)))}


def dbar(p):
    r = {}
    for k, x in p.items():
        for i, q in DB.items():
            if k[i]:
                t = list(k)
                t[i] -= 1
                for l, y in q.items():
                    e = tuple(map(int.__add__, t, l))
                    r[e] = r.get(e, 0) + k[i]*x*y
    return {k: x for k, x in r.items() if x}


DEF = {'n': (2, 2, n), 'T': (3, 1, Th), 'Tb': (3, -1, cj(Th)), 'F': (3, 1, Phi), 'Fb': (3, -1, cj(Phi)), 'w': (2, 0, w)}      # degree, weight
weight = lambda k: 2*(k[0] - k[1]) + k[2] - k[3] + k[4] - k[5]


def monos(deg):
    for e in itertools.product(range(deg + 1), repeat=5):
        if sum(e) <= deg:
            yield (0, 0) + e + (deg - sum(e),)


def indep(ps):
    """indices of a maximal independent subset (numerically, in the given order)"""
    keys = {}
    for p in ps:
        for k in p:
            keys.setdefault(k, len(keys))
    A = np.zeros((len(keys), len(ps)))
    for j, p in enumerate(ps):
        for k, x in p.items():
            A[keys[k], j] = float(x)
    A /= np.linalg.norm(A, axis=0)
    keep, Q = [], np.zeros((len(keys), 0))
    for j in range(A.shape[1]):
        y = A[:, j] - Q@(Q.T@A[:, j])
        y -= Q@(Q.T@y)
        if np.linalg.norm(y) > 1e-7:
            keep.append(j)
            Q = np.hstack([Q, (y/np.linalg.norm(y))[:, None]])
    return keep


# ---------------------------------------------------------------- currents and their divergences:  P(J) = P0(J) + s P1(J)
dM, dD = dbar(M), dbar(D)
W0, dQ = add(sc(3, ub), sc(5, ab)), add(dM, mul(add(sc(3, ab), sc(2, ub)), M))
f0 = add(mul(M, D, W0), sc(-M_, mul(D, dM)), sc(-K_, mul(M, dD)))
cur = []
names = list(DEF)
for i, x in enumerate(names):
    for y in names[i:]:
        if x == y == 'n':
            continue
        for q in monos(3 + 2*M_ + 2*K_ - DEF[x][0] - DEF[y][0]):
            if weight(q) == 1 - DEF[x][1] - DEF[y][1] and q[6] % 2 == q[7] % 2 == 0:
                cur.append(((x, y, q), mul(DEF[x][2], DEF[y][2], {q: Fr(1)})))
cur = [cur[i] for i in indep([p for _, p in cur])]
J = [mul(sc(-1, add(mul(n, vb), sc(Fr(3, 2), mul(w, v)))), pw(M, M_), pw(D, K_))] + [p for _, p in cur]
rhs = [add(re(add(mul(M, D, dbar(p)), mul(f0, p))), sc(S_, re(mul(D, dQ, p)))) for p in J]
say('currents', len(cur))

# ---------------------------------------------------------------- vectors z: degree 8, blocks by weight and parity of the powers of r2, r4; they must vanish to second order at v = r2 = n = 0
DZ = 2 + M_ + K_ + 2
blocks = {}
for x in names:
    for q in monos(DZ - DEF[x][0]):
        blocks.setdefault((DEF[x][1] + weight(q), q[6] % 2, q[7] % 2), []).append(({(x, q): Fr(1)}, mul(DEF[x][2], {q: Fr(1)})))


def comb(z, co):
    return tuple(add(*[sc(x, z[j][i]) for j, x in co.items()]) for i in (0, 1))


def vanish(z):
    """subspace on which the coefficients of too low order vanish (exact)"""
    oz = lambda k: k[0] + k[1] + k[4] + k[5]
    low = lambda k: (k[6] == 0 and oz(k) < M_) or oz(k) + k[6] < M_
    keys = {}
    for _, p in z:
        for k in p:
            if low(k):
                keys.setdefault(k, len(keys))
    if not keys:
        return z
    A = fmpq_mat(len(keys), len(z))
    for j, (_, p) in enumerate(z):
        for k, x in p.items():
            if k in keys:
                A[keys[k], j] = fq(x)
    R, rk = A.rref()
    piv = [next(j for j in range(len(z)) if R[i, j] != 0) for i in range(rk)]
    return [comb(z, {f: Fr(1), **{j: -fr(R[i, f]) for i, j in enumerate(piv) if R[i, f] != 0}}) for f in range(len(z)) if f not in piv]


def face(z):
    """P has a null direction at v = r2 = 0 (v = i, n = -a v/12); the vectors z must be orthogonal to it"""
    f = [sum((x*(k[4] - k[5] + Fr(k[1] - k[0], 12)) for k, x in p.items() if k[6] == 1 and k[7] == 0 and k[0] + k[1] + k[4] + k[5] == 1), Fr(0)) for _, p in z]
    if not any(f):
        return z
    j0 = min((j for j in range(len(z)) if f[j]), key=lambda j: (len(z[j][1]), -abs(f[j])))
    return [z[j] if not f[j] else comb(z, {j: Fr(1), j0: -f[j]/f[j0]}) for j in range(len(z)) if j != j0]


B = []
for key, z in sorted(blocks.items()):
    z = vanish([z[i] for i in indep([p for _, p in z])])
    if z and key[1:] == (1, 0):
        z = face(z)
    if z:
        B.append((key, z))
say('blocks', len(B), 'components', sum(len(z) for _, z in B), 'largest', max(len(z) for _, z in B))

# ---------------------------------------------------------------- linear equations: coefficient of every monomial of P - sum z^+ G z
rows, cols = {}, []                                                                            # cols: (block, i, j, {row: coefficient}), i <= j
for b, (_, z) in enumerate(B):
    for j in range(len(z)):
        zj = cj(z[j][1])
        for i in range(j + 1):
            r = {}
            for q, x in mul(z[i][1], zj).items():
                r[can(q)] = r.get(can(q), 0) + (x if i == j else 2*x)
            cols.append((b, i, j, {rows.setdefault(q, len(rows)): x for q, x in r.items() if x}))
R_ = []
for p in rhs:
    r = {}
    for q, x in p.items():
        r[can(q)] = r.get(can(q), 0) + x
    R_.append({rows.setdefault(q, len(rows)): x for q, x in r.items() if x})
rhs, nr = R_, len(rows)
say('equations', nr, 'matrix entries', len(cols))


# ---------------------------------------------------------------- interior point method (HKM direction, predictor-corrector):  min cost.f,  sum_b A_b(X_b) + F f = g,  X_b >= 0
def tri(N):
    j = np.repeat(np.arange(N), np.arange(1, N + 1))
    return np.concatenate([np.arange(k + 1) for k in range(N)]), j


class Blk:
    def __init__(self, A, N):
        self.N = N
        A = A.tocsr()
        self.rows = np.nonzero(np.diff(A.indptr))[0]
        C = A[self.rows].tocoo()
        i, j = tri(N)
        r, x, i, j = C.row, C.data*np.where(i == j, 1., np.sqrt(.5))[C.col], i[C.col], j[C.col]
        off = i != j
        self.full = sparse.csr_matrix((np.r_[x, x[off]], (np.r_[r, r[off]], np.r_[i*N + j, j[off]*N + i[off]])), shape=(len(self.rows), N*N))

    def op(self, Z): return self.full@((Z + Z.T)/2).ravel()
    def adj(self, y): return (self.full.T@y[self.rows]).reshape(self.N, self.N)

    def schur(self, X, Si):
        N, S = self.N, np.zeros((len(self.rows),)*2)
        for a0 in range(0, len(S), 400):
            T = np.matmul(np.matmul(X, self.full[a0:a0 + 400].toarray().reshape(-1, N, N)), Si)
            S[:, a0:a0 + 400] = self.full@((T + T.transpose(0, 2, 1))/2).reshape(len(T), N*N).T
        return (S + S.T)/2


def steplen(L, dX):
    W = sl.solve_triangular(L, dX, lower=True)
    W = sl.solve_triangular(L, W.T, lower=True)
    m = np.linalg.eigvalsh((W + W.T)/2)[0]
    return 1e10 if m >= 0 else -1/m


def ipm(As, Ns, F, g, cost, stop, maxit=80):
    bl = [Blk(A, N) for A, N in zip(As, Ns)]
    X, S, y, f = [10.*np.eye(N) for N in Ns], [np.eye(N) for N in Ns], np.zeros(len(g)), np.zeros(F.shape[1])
    for it in range(maxit):
        rp = g - F@f
        for b, x in zip(bl, X):
            rp[b.rows] -= b.op(x)
        rd, Rd = cost - F.T@y, [-s - b.adj(y) for b, s in zip(bl, S)]
        mu = sum((x*s).sum() for x, s in zip(X, S))/sum(Ns)
        ep = np.linalg.norm(rp)/(1 + np.linalg.norm(g))
        if ep < 1e-8 and stop(cost@f):
            return f, X, it
        Lx, Ls = [np.linalg.cholesky(x) for x in X], [np.linalg.cholesky(s) for s in S]
        Si = [sl.cho_solve((l, True), np.eye(len(l))) for l in Ls]
        A = np.zeros((len(g),)*2)
        for b, x, si in zip(bl, X, Si):
            A[np.ix_(b.rows, b.rows)] += b.schur(x, si)
        dg = np.sqrt(np.diag(A))
        As_ = A/dg[:, None]/dg
        As_[np.diag_indices(len(g))] += 1e-14
        cf = sl.cho_factor(As_, lower=True)
        sol = lambda r: (sl.cho_solve(cf, (r.T/dg).T).T/dg).T
        MF = sol(F)
        KK = F.T@MF
        kd = np.sqrt(np.diag(KK))
        kf = sl.lu_factor(KK/kd[:, None]/kd + 1e-14*np.eye(len(kd)))

        def direction(Rc):
            r1 = rp.copy()
            for b, x, si, R, rc in zip(bl, X, Si, Rd, Rc):
                r1[b.rows] += b.op(x@R@si - rc@si)
            dy, df = 0, 0
            for _ in range(3):                                                                  # with iterative refinement
                e1, e2 = r1 - A@(dy + np.zeros(len(g))) - F@(df + np.zeros(len(kd))), rd - F.T@(dy + np.zeros(len(g)))
                z = sol(e1)
                d2 = sl.lu_solve(kf, (F.T@z - e2)/kd)/kd
                df, dy = df + d2, dy + z - MF@d2
            dS = [R - b.adj(dy) for b, R in zip(bl, Rd)]
            dX = [(lambda d: (d + d.T)/2)(rc@si - x@ds@si) for x, si, rc, ds in zip(X, Si, Rc, dS)]
            return dy, df, dS, dX

        step = lambda fac, L, d: min(1., fac*min(steplen(l, q) for l, q in zip(L, d)))
        dy, df, dS, dX = direction([-x@s for x, s in zip(X, S)])
        ap, ad = step(.98, Lx, dX), step(.98, Ls, dS)
        mua = sum(((x + ap*dx)*(s + ad*ds)).sum() for x, dx, s, ds in zip(X, dX, S, dS))/sum(Ns)
        sg = min(1., max((mua/mu)**3 if mua > 0 else .5, 1e-6))
        if min(ap, ad) < .1:
            sg = max(sg, .3)
        dy, df, dS, dX = direction([sg*mu*np.eye(len(x)) - x@s - dx@ds for x, s, dx, ds in zip(X, S, dX, dS)])
        ap, ad = step(.97, Lx, dX), step(.97, Ls, dS)
        X, S, f, y = [x + ap*d for x, d in zip(X, dX)], [s + ad*d for s, d in zip(S, dS)], f + ap*df, y + ad*dy
    sys.exit('the interior point method did not reach the target')


# variables scaled: a, r2, r4 by 1/sqrt(l); z_i and the equations normalised
rt = 1/math.sqrt(float(L_))
key_of = {i: k for k, i in rows.items()}
rw = np.array([rt**(key_of[i][2] + key_of[i][3] + key_of[i][6] + key_of[i][7]) for i in range(nr)])
nm = [[math.sqrt(sum((float(x)*rt**(k[2] + k[3] + k[6] + k[7]))**2 for k, x in p.items())) for _, p in z] for _, z in B]
I, Jj, X_ = [], [], []
for c, (b, i, j, r) in enumerate(cols):
    f = (1. if i == j else math.sqrt(.5))/(nm[b][i]*nm[b][j])
    for q, x in r.items():
        I.append(q), Jj.append(c), X_.append(-float(x)*f*rw[q])
G = sparse.csr_matrix((X_, (I, Jj)), shape=(nr, len(cols)))
A = np.zeros((nr, len(rhs)))
for j, r in enumerate(rhs):
    for q, x in r.items():
        A[q, j] = float(x)*rw[q]
W = 1/np.sqrt(np.asarray(G.multiply(G).sum(1)).ravel() + (A**2).sum(1))
G, A = sparse.diags(W)@G, W[:, None]*A
cn = np.linalg.norm(A, axis=0)
A /= cn
KK = (G@G.T).toarray() + A@A.T
d = np.sqrt(np.diag(KK))
_, p, rk, _ = sl.lapack.dpstrf(KK/d[:, None]/d, lower=0, tol=1e-9)
ii = np.sort(p[:rk] - 1)
G, A = G[ii].tocsc(), A[ii]
As, Ns, gi, off = [], [], np.zeros(rk), 0
for _, z in B:
    N = len(z)
    As.append(G[:, off:off + N*(N + 1)//2])
    Ns.append(N)
    gi += np.asarray(G[:, off + np.cumsum(np.arange(1, N + 1)) - 1].sum(1)).ravel()
    off += N*(N + 1)//2
F = np.column_stack([gi, A[:, 1:]])
cost = np.zeros(F.shape[1])
cost[0] = -1
f, X, it = ipm(As, Ns, F, -A[:, 0]*cn[0], cost, lambda o: -o > TARGET)
c = np.r_[1., f[1:]/cn[1:]]
say('numerical solution: independent equations %d, iterations %d, t = %.3e, largest coefficient %.4g' % (rk, it, f[0], abs(c).max()))

# ---------------------------------------------------------------- exact: pivot entries of G (sparse columns first), condition on c
order = sorted(range(len(cols)), key=lambda q: (len(cols[q][3]), sum(abs(x) for x in cols[q][3].values()), max(x.denominator for x in cols[q][3].values())))


def rref(cs, N):
    A = nmod_mat(N, len(cs), PRIME)
    for j, r in enumerate(cs):
        for i, x in r.items():
            A[i, j] = md(x)
    R, rk = A.rref()
    piv, j = [], 0
    for i in range(rk):
        while int(R[i, j]) == 0:
            j += 1
        piv.append(j)
        j += 1
    return R, piv


_, pj = rref([cols[q][3] for q in order], nr)
piv = [order[j] for j in pj]
tr = [{} for _ in range(nr)]
for k, q in enumerate(piv):
    for i, x in cols[q][3].items():
        tr[i][k] = x
R, rp = rref(tr, len(piv))
ix = {r: i for i, r in enumerate(rp)}
say('rank of the quadratic part', len(piv), 'of', rk)
cd = [math.lcm(*[x.denominator for x in cols[q][3].values()]) for q in piv]
MI = fmpz_mat(len(piv), len(piv))
for j, q in enumerate(piv):
    for i, x in cols[q][3].items():
        if i in ix:
            MI[ix[i], j] = int(x*cd[j])
conds = []                                                                                     # linear functionals of the equations that vanish on all z z^+
for r0 in (r for r in range(nr) if r not in ix):
    val = [(md(q.get(r0, Fr(0))) - sum(int(R[ix[i], r0])*md(x) for i, x in q.items() if i in ix)) % PRIME for q in rhs]
    if any(val) and not any(all((val[i]*c0[j] - val[j]*c0[i]) % PRIME == 0 for i in range(len(val)) for j in (next(k for k, x in enumerate(c0) if x),)) for c0, _ in conds):
        conds.append((val, r0))
assert len(conds) == rk - len(piv) == 1
b = fmpz_mat(len(piv), 1)
for j, q in enumerate(piv):
    b[j, 0] = int(cols[q][3].get(conds[0][1], Fr(0))*cd[j])
y = MI.transpose().solve(b)
e = [q.get(conds[0][1], Fr(0)) - sum(fr(y[ix[i], 0])*x for i, x in q.items() if i in ix) for q in rhs]
C = [Fr(round(x*2**EC), 2**EC) for x in c]
C[0] = Fr(1)
sup = [i for i, x in enumerate(e) if x]
i0 = max(sup, key=lambda i: abs(e[i].denominator*0 + 1)*0 - i)                                 # the first coefficient that occurs in the condition is determined by the others
for i in sup:
    if i != i0:
        den = (e[i]/e[i0]).denominator
        C[i] = den*Fr(round(c[i]/den*2**EC), 2**EC)
C[i0] = -sum(e[i]*C[i] for i in sup if i != i0)/e[i0]
assert sum(x*y for x, y in zip(e, C)) == 0
say('condition on the coefficients:', ' '.join('%s*c%d' % (e[i]/e[i0], i) for i in sup), '= 0')

# ---------------------------------------------------------------- refinement of G, rounding, exact correction
de = [[-round(math.log2(x)) for x in q] for q in nm]                                           # z_i is multiplied by 2^de_i
Gn = [x + f[0]*np.eye(len(x)) for x in X]
Gn = [g/np.outer(np.array(q)*2.**np.array(d_), np.array(q)*2.**np.array(d_)) for g, q, d_ in zip(Gn, nm, de)]
b0 = [fmpq(0)]*nr
for q, x in zip(rhs, C):
    for i, y_ in q.items():
        b0[i] += fq(x)*fq(y_)
cq = [(b_, i, j, [(r, fq(x)*fmpq(2)**(de[b_][i] + de[b_][j])) for r, x in d_.items()]) for b_, i, j, d_ in cols]
As = sparse.csr_matrix(([float(fr(x))*(1. if i == j else math.sqrt(.5)) for b_, i, j, l in cq for _, x in l], ([r for q in cq for r, _ in q[3]], [k for k, q in enumerate(cq) for _ in q[3]])), shape=(nr, len(cols)))
rn = np.sqrt(np.asarray(As.multiply(As).sum(1)).ravel())
As = sparse.diags(1/rn)@As
ew, ev = np.linalg.eigh((As@As.T).toarray())
ev, ew = ev[:, ew > 1e-11*ew[-1]], ew[ew > 1e-11*ew[-1]]
q2 = lambda x: fmpq(round(float(x)*2**EG), 2**EG)
Gi = [[[q2(x) for x in r] for r in g] for g in Gn]


def residual():
    r = list(b0)
    for b_, i, j, l in cq:
        g = Gi[b_][i][j]
        if g:
            for q, x in l:
                r[q] -= x*g
    return r


for _ in range(3):
    r = residual()
    rf = np.array([float(fr(x)) for x in r])/rn
    say('residual %.2e' % np.linalg.norm(rf))
    dl = As.T@(ev@((ev.T@rf)/ew))
    for k, (b_, i, j, _) in enumerate(cq):
        x = q2(dl[k]*(1. if i == j else math.sqrt(.5)))
        Gi[b_][i][j] += x
        if i != j:
            Gi[b_][j][i] += x
r = residual()
L = math.lcm(*[int(r[i].q) for i in rp])
b = fmpz_mat(len(piv), 1)
for k, i in enumerate(rp):
    b[k, 0] = int((r[i]*L).p)
X = MI.solve(b)
mx = 0
for k, q in enumerate(piv):
    b_, i, j, _ = cols[q]
    x = X[k, 0]*cd[k]/L/fmpq(2)**(de[b_][i] + de[b_][j])
    Gi[b_][i][j] += x
    if i != j:
        Gi[b_][j][i] += x
    mx = max(mx, abs(float(fr(x))))
assert all(x == 0 for x in residual())
say('exact solution; last correction %.1e, smallest eigenvalue %.2e' % (mx, min(np.linalg.eigvalsh(np.array([[float(fr(x)) for x in r] for r in g]))[0] for g in Gi)))

# ---------------------------------------------------------------- output
txt = lambda x: str(x.numerator) if x.denominator == 1 else '%d/%d' % (x.numerator, x.denominator)


def ent(x):
    y = x*2**EG
    return str(y.numerator) if y.denominator == 1 else '%d/%d' % (x.numerator, x.denominator)


head = {"about": "Certificate for Lemma 16.4 (see solution.md, Section 16, and check20_electric_certificate.py). Variables: exponent lists are the powers of [a, abar, v, vbar, r2, r4] with v = a+2u, r2^2 = sigma = 1/psi^2, r4^2 = sigma^2. Defects: n, T = Theta, Tb = conj(Theta), F = Phi, Fb = conj(Phi), w. 'currents': [defect, defect, exponents, coefficient]. 'blocks': z = list of vectors, each a list of [defect, exponents, coefficient]; z_i is multiplied by 2^scale_i; G = lower triangle of the symmetric matrix, row by row; an integer k stands for k/2^50, p/q for itself.",
        "s": txt(S_), "m": M_, "k": K_, "mu": txt(MU), "l": txt(L_)}
with open(sys.argv[1] if len(sys.argv) > 1 else 'new_certificate.json', 'w') as fh:
    fh.write('{\n' + ''.join(' %s:%s,\n' % (json.dumps(k), json.dumps(x)) for k, x in head.items()))
    fh.write(' "currents":[\n' + ',\n'.join('  ' + json.dumps([x, y_, list(q[2:]), txt(c_)]) for ((x, y_, q), _), c_ in zip(cur, C[1:])) + '\n ],\n "blocks":[\n')
    fh.write(',\n'.join('  {"weight":%d,"parity":%s,"scale":%s,\n   "z":[\n' % (key[0], json.dumps(list(key[1:])), json.dumps(de[b_]))
                        + ',\n'.join('    ' + json.dumps([[nm_[0], list(nm_[1][2:]), txt(x)] for nm_, x in co.items()]) for co, _ in z) + '],\n   "G":[\n'
                        + ',\n'.join('    ' + json.dumps(' '.join(ent(fr(Gi[b_][i][j])) for j in range(i + 1))) for i in range(len(z))) + ']}' for b_, (key, z) in enumerate(B)) + '\n ]\n}\n')
say('written')

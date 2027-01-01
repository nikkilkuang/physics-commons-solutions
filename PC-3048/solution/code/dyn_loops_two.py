"""Sec. 2.5: loops of critical ladders without frozen insertion in the dynamics (lambda=1): two loops for uniform g, one loop for g that differs from site to site.

Replicas (dyn_loops.py): one at time 0 and, for every step i, P_i (multiplicity 1) and Q_i (multiplicity -1).  phi(i,P_j)=g(t_i-t_j), phi(i,Q_j)=g(t_i-t_(j-1)) for i>j.
Propagator in this background: (1/chi - W_phi) G = T, solved exactly for all pairs of replicas:
  G_ab,cd = A(a,b,c,d) + d_ac B(a;b,d) + d_ad B(a;b,c) + d_bc B(b;a,d) + d_bd B(b;a,c) + (d_ac d_bd + d_ad d_bc) C(a,b),   a!=b, c!=d.
Sums over replicas are done with a small tensor algebra (class DT): a tensor is a sum over the set partitions of its indices (which indices are the same replica),
with one array over types for each partition; a summed replica gives sum over types times multiplicity.
  L1 = 1/2 V_ab;jk G_jk,   L2 = 1/2 V_ab;jk (G Sigma G)_jk,  Sigma = 1/2 V G G V  (tadpoles on the loop are part of the background).
Right-hand side of (E): ... + J - T int chi F - T^2 int int chi^4 F2,  F = L1/chi, F2 = L2/chi^4 (equal masses), y = chi |dg/dln t|.
Printed: kappa = (2-F)/(2 y^2 |J|), kappa2 = F2/(20 y^2 |J|)  (J for unit slope): reduction of J in units of its value for y->0, where it is 2 T chi^3 and -20 T^2 chi^6.

python3 dyn_loops_two.py test                     explicit replicas (multiplicities 1,1,2,3) against the tensor algebra; two sites
python3 dyn_loops_two.py coeff                    coefficients at y->0, resolved by the momenta of the four lines
python3 dyn_loops_two.py hier                     ultrametric times: F=2, F2=0 for every background
python3 dyn_loops_two.py second                   order phi^2 at one loop for three coupled sites: only the bilinear form of J
python3 dyn_loops_two.py const N1,N2,.. y1,y2,..  constant slope, uniform lattice with N steps
python3 dyn_loops_two.py cub N1,N2,.. c1,c2,..    slope (1+l/l0)^-3, chi=c l0, at ln t = l0 = H_(N-1)
python3 dyn_loops_two.py sites N1,N2,..           one loop, slopes that differ between 2 or 4 coupled sites, all scales proportional to l0
N=24: 10 s and 0.5 GB, N=48: 3 min and 6 GB per value.  Stored output: dyn_loops_two.out"""
import itertools, sys, time
import numpy as np, scipy.linalg as sl
from scipy.special import digamma
from dyn_loops_log import chain, shapes, directJ
z2 = np.pi**2/6; ell = lambda x: digamma(x)+0.5772156649015329


# ------------------------------------------------------------------ tensors that are invariant under permutations inside each type
class DT:
    def __init__(s, ix, terms=()):
        s.ix = tuple(ix); s.t = {}
        for p, a in terms: s.add(p, a)

    def add(s, p, a):
        q = [tuple(sorted(b)) for b in p]; o = sorted(range(len(q)), key=lambda i: q[i]); k = tuple(q[i] for i in o); a = np.transpose(a, o) if len(o) > 1 else a
        s.t[k] = s.t[k]+a if k in s.t else a

    def rename(s, m): return DT([m.get(i, i) for i in s.ix], [([tuple(m.get(i, i) for i in b) for b in p], a) for p, a in s.t.items()])
    def scale(s, c): return DT(s.ix, [(p, c*a) for p, a in s.t.items()])
    def __add__(s, o): return DT(s.ix, list(s.t.items())+list(o.t.items()))


def contract(X, Y, summed, mu):
    """sum over the replica indices in 'summed' of X*Y"""
    S = set(summed); R = DT([i for i in list(X.ix)+[j for j in Y.ix if j not in X.ix] if i not in S]); M = len(mu)

    def diag(z, l):
        while len(set(l)) < len(l):
            k = next(k for k in l if l.count(k) > 1); w = [i for i, x in enumerate(l) if x == k][:2]; z = np.diagonal(z, axis1=w[0], axis2=w[1]); l = [x for i, x in enumerate(l) if i not in w]+[k]
        return z, l
    for p, a in X.t.items():
        for q, b in Y.t.items():
            J = [set(x) for x in p]
            for x in q:
                x = set(x); hit = [y for y in J if y & x]; J = [y for y in J if not (y & x)]+[x.union(*hit) if hit else x]
            lab = {i: k for k, B in enumerate(J) for i in B}; aa, la = diag(a, [lab[x[0]] for x in p]); bb, lb = diag(b, [lab[x[0]] for x in q]); su = [k for k, B in enumerate(J) if not (B-S)]
            for k in su:
                if k in la: sh = [1]*len(la); sh[la.index(k)] = -1; aa = aa*mu.reshape(sh)
                else: sh = [1]*len(lb); sh[lb.index(k)] = -1; bb = bb*mu.reshape(sh)
                if k not in lb: aa = aa.sum(la.index(k)); la = [x for x in la if x != k]
                elif k not in la: bb = bb.sum(lb.index(k)); lb = [x for x in lb if x != k]
            cs = [k for k in la if k in lb and k in su]; bat = [k for k in la if k in lb and k not in su]; fa = [k for k in la if k not in lb]; fb = [k for k in lb if k not in la]
            if not bat: c = np.tensordot(aa, bb, axes=([la.index(k) for k in cs], [lb.index(k) for k in cs])); lc = [k for k in la if k not in cs]+[k for k in lb if k not in cs]
            elif not cs: c = np.transpose(aa, [la.index(k) for k in bat+fa]).reshape([M]*len(bat+fa)+[1]*len(fb))*np.transpose(bb, [lb.index(k) for k in bat+fb]).reshape([M]*len(bat)+[1]*len(fa)+[M]*len(fb)); lc = bat+fa+fb
            else:
                A = np.transpose(aa, [la.index(k) for k in bat+fa+cs]).reshape([M]*len(bat)+[M**len(fa), M**len(cs)]); B = np.transpose(bb, [lb.index(k) for k in bat+cs+fb]).reshape([M]*len(bat)+[M**len(cs), M**len(fb)])
                c = np.matmul(A, B).reshape([M]*len(bat+fa+fb)); lc = bat+fa+fb
            R.add([tuple(J[k]-S) for k in lc], c)
    return R


def offdiag(M, pairs):
    """product of (1-delta_ab) over the pairs"""
    r = DT([i for p in pairs for i in p])
    for ch in itertools.product((0, 1), repeat=len(pairs)):
        bl = [b for c, p in zip(ch, pairs) for b in ([tuple(p)] if c else [(p[0],), (p[1],)])]; r.add(bl, np.full((M,)*len(bl), (-1.)**sum(ch)))
    return r


def fix(X, i, tau, M):
    """index i is the single replica of type tau"""
    R = DT([j for j in X.ix if j != i])
    for p, a in X.t.items():
        k = next(n for n, b in enumerate(p) if i in b); rest = tuple(j for j in p[k] if j != i)
        if rest: v = np.zeros(M); v[tau] = 1; sh = [1]*a.ndim; sh[k] = M; R.add([b if n != k else rest for n, b in enumerate(p)], a*v.reshape(sh))
        else: R.add([b for n, b in enumerate(p) if n != k], np.take(a, tau, axis=k))
    return R


# ------------------------------------------------------------------ propagator; sites x,z (one site: the uniform case)
def propagator(f, r, mu, X, p=0., src=(-4, 1, 1), tb=None):
    """X = 1/chi: S x S matrix; f: S x M x M, r: S x M: background between different replicas of types (tau,tau'), f[tau,tau]=r[tau].  src: source T = 1_pair + U - 4 at n=1.
    p (1-T) is added to 1/chi (1-T = -U + 4 1 1^T at n=1): it acts only on non-critical modes, absent in exact arithmetic, and keeps rounding errors small.
    Returns arrays [x,z,...] A (all sources, or only sources (c,tb)), B[c,y,d], C[c,d]"""
    S, M = r.shape; xs = np.arange(S); K = np.broadcast_to(X[None, None], (M, M, S, S)).copy(); K[:, :, xs, xs] += np.moveaxis(-2*f+r[:, :, None]+r[:, None, :], 0, -1); C = np.moveaxis(np.linalg.inv(K)*src[2], (2, 3), (0, 1)); B = np.empty((S, S, M, M, M))
    for c in range(M):
        K = np.zeros((S, M, S, M)); R = np.zeros((S, M, S, M))
        for y in range(M): K[:, y, :, y] += X
        for x in range(S):
            K[x, :, x, :] += np.diag(r[x]+r[x, c]-2*f[x, c])-(f[x]+p)*mu[None, :]; K[x, :, x, c] += 2*f[x, c]+2*p
            for z in range(S): R[x, :, z, :] = src[1]*(x == z)+C[x, z, c][None, :]*(f[x]+p)
        B[:, :, c] = np.transpose(np.linalg.solve(K.reshape(S*M, S*M), R.reshape(S*M, S*M)).reshape(S, M, S, M), (0, 2, 1, 3))
    a, b = np.triu_indices(M); Kn = len(a); I = np.arange(Kn); pos = np.empty((M, M), int); pos[a, b] = I; pos[b, a] = I; L = np.zeros((S*Kn, S*Kn)); rs = np.zeros((M, Kn))
    for z in range(M): np.add.at(rs, (np.arange(M), pos[np.arange(M), z]), mu[z])
    rs[np.arange(M), pos[np.arange(M), np.arange(M)]] -= 1; cc, dd = (a, b) if tb is None else (np.arange(M), np.full(M, tb)); R = np.empty((S, Kn, S, len(cc)))
    for x in range(S):
        Lx = -p*(rs[a]+rs[b]-2*(mu@rs)[None, :]) if p else np.zeros((Kn, Kn)); fm = f[x]*mu[None, :]
        for z in range(M): np.add.at(Lx, (I, pos[z, b]), -fm[a, z]); np.add.at(Lx, (I, pos[a, z]), -fm[b, z])
        Lx[I, I] += r[x][a]+r[x][b]-2*f[x][a, b]; np.add.at(Lx, (I, pos[a, a]), f[x][a, b]); np.add.at(Lx, (I, pos[b, b]), f[x][a, b]); L[x*Kn:(x+1)*Kn, x*Kn:(x+1)*Kn] += Lx
        for z in range(S):
            L[x*Kn+I, z*Kn+I] += X[x, z]; u = B[x, z][cc, :, dd].T; v = B[x, z][dd, :, cc].T; w = u+v
            R[x, :, z, :] = src[0]*(x == z)+f[x][a][:, cc]*u[b]+f[x][b][:, cc]*u[a]+f[x][a][:, dd]*v[b]+f[x][b][:, dd]*v[a]+(p*(w[a]+w[b]-2*(mu@w)[None, :]) if p else 0)
    F = sl.solve(L, R.reshape(S*Kn, -1), overwrite_a=True, overwrite_b=True, check_finite=False).reshape(S, Kn, S, len(cc))
    return F, B, C, pos


def full(F, B, C, pos, M):
    """tensor G (one site) with all exclusions a!=b, c!=d built in"""
    A = F[0, :, 0][pos.reshape(-1)][:, pos.reshape(-1)].reshape(M, M, M, M); B = B[0, 0]; C = C[0, 0]; g = DT('abcd', [(['a', 'b', 'c', 'd'], A), (['ac', 'b', 'd'], B), (['ad', 'b', 'c'], B), (['bc', 'a', 'd'], B), (['bd', 'a', 'c'], B), (['ac', 'bd'], C), (['ad', 'bc'], C)])
    return contract(g, offdiag(M, ['ab', 'cd']), '', np.ones(M)), abs(A-A.transpose(2, 3, 0, 1)).max()


def ren(G, s): return G.rename(dict(zip('abcd', s)))


def one_loop(F, B, C, pos, mu, ta, tb=0):
    """needs only the sources (c,tb); returns L1 at every site"""
    M = len(mu); w = mu.copy(); w[ta] = w[tb] = 0; c = np.arange(M)
    return np.array([w@(F[x, pos[ta, c], x, c]+B[x, x, c, ta, tb])+F[x, pos[ta, tb], x, ta]+B[x, x, ta, tb, tb]+B[x, x, tb, ta, ta]+C[x, x, ta, tb] for x in range(len(F))])


def two_loop(Gq, Gp, Gr, mu, ta, tb=0):
    """outer lines Gq (twice), inner lines Gp, Gr"""
    M = len(mu); S = DT('pqrs'); same = Gp is Gr
    for X, Y in ((Gp, Gr),) if same else ((Gp, Gr), (Gr, Gp)):
        Z = contract(ren(X, 'pxry'), ren(Y, 'xqys'), 'xy', mu); k = 1. if same else .5; S = S+Z.scale(k)+Z.rename({'r': 's', 's': 'r'}).scale(k); del Z
        S = S+contract(ren(X, 'pxrs'), ren(Y, 'xqrs'), 'x', mu).scale(2*k)+contract(ren(X, 'pqry'), ren(Y, 'pqys'), 'y', mu).scale(2*k)
    S = S+contract(ren(Gp, 'pqrs'), ren(Gr, 'pqrs'), '', mu).scale(2); f = lambda s, *q: [G := ren(Gq, s)]+[G := fix(G, i, t, M) for i, t in q]
    v = contract(contract(f('ACpq', ('A', ta))[-1], S, 'pq', mu), f('rsCB', ('B', tb))[-1], 'Crs', mu).t[()]; w = contract(contract(f('ABpq', ('A', ta), ('B', tb))[-1], S, 'pq', mu), f('rsAB', ('A', ta), ('B', tb))[-1], 'rs', mu).t[()]
    return float(v+w)/4


# ------------------------------------------------------------------ explicit replicas
def brute(f, types, X, ia, ib, src):
    n = len(types); P = [(a, b) for a in range(n) for b in range(a+1, n)]; N = len(P); ix = {p: k for k, p in enumerate(P)}; pr = lambda a, b: ix[(min(a, b), max(a, b))]; S = len(X); Q = np.kron(X, np.eye(N)); U = np.array([[len({a, b} & {c, d}) for c, d in P] for a, b in P])
    for x in range(S):
        ph = np.array([[0. if a == b else f[x][types[a], types[b]] for b in range(n)] for a in range(n)])
        for k, (a, b) in enumerate(P):
            Q[x*N+k, x*N+k] -= 2*ph[a, b]
            for y in range(n):
                if y not in (a, b): Q[x*N+k, x*N+pr(y, b)] -= ph[a, y]; Q[x*N+k, x*N+pr(a, y)] -= ph[y, b]
    G = np.linalg.solve(Q, np.kron(np.eye(S), src[2]*np.eye(N)+src[1]*U+src[0])); V = np.zeros((N, N, N)); V[range(N), range(N), range(N)] = 2
    for t in itertools.combinations(range(n), 3):
        for p in itertools.permutations([pr(t[0], t[1]), pr(t[1], t[2]), pr(t[0], t[2])]): V[p] = 1
    e = pr(ia, ib); g = [G[x*N:(x+1)*N, x*N:(x+1)*N] for x in range(S)]; one = [sum(q[pr(ia, c), pr(c, ib)] for c in range(n) if c not in (ia, ib))+q[e, e] for q in g]; two = .5*np.sum(V[e]*(g[0]@(.5*np.einsum('ipq,jrs,pr,qs->ij', V, V, g[0], g[0], optimize=True))@g[0].T)); return one, two


def test():
    rng = np.random.default_rng(1); mult = [1, 1, 2, 3]; types = [t for t, k in enumerate(mult) for _ in range(k)]; mu = np.array(mult, float); f = rng.normal(size=(2, 4, 4))*.2; f = f+np.swapaxes(f, 1, 2); r = np.array([np.diag(q) for q in f])
    q = propagator(f[:1], r[:1], mu, np.array([[3.]]), src=(0, 0, 1)); G = full(*q, 4)[0]; L1 = contract(fix(fix(ren(G, 'ACDB'), 'A', 1, 4), 'B', 0, 4), DT('CD', [(['CD'], np.ones(4))]), 'CD', mu).t[()]+fix(fix(fix(fix(ren(G, 'ABcd'), 'A', 1, 4), 'B', 0, 4), 'c', 1, 4), 'd', 0, 4).t[()]
    b = brute(f[:1], types, np.array([[3.]]), 1, 0, (0, 0, 1)); print('one site, random background: explicit replicas', b[0][0], b[1], '\n                              tensor algebra   ', float(L1), two_loop(G, G, G, mu, 1))
    X = np.array([[3., -.7], [-.7, 2.6]])
    for src in ((-4, 1, 1), (0, 0, 1)): print('two sites, one loop: explicit replicas', np.array(brute(f, types, X, 1, 0, src)[0]), ' this code', one_loop(*propagator(f, r, mu, X, src=src, tb=0), mu, 1))


def lattice(N, g): M, w, slot, phi, r = chain(np.arange(N+1.), g); return M, w, phi, r, abs(directJ(g, N))


def single(N, g, chi, p):
    M, w, phi, r, J = lattice(N, g); q = propagator(chi*phi[None], chi*r[None], w, np.eye(1), p=p); G, asym = full(*q, M); F1 = one_loop(q[0][:, :, :, q[3][np.arange(M), 0]], *q[1:], w, M-2)[0]; F2 = two_loop(G, G, G, w, M-2); return F1, F2, J, asym


def coeff():
    for N in (2, 3, 5):
        M, w, phi, r, J = lattice(N, lambda x: -ell(np.asarray(x, float))); rows = []; rhs = []; h = 2e-3
        for m in ((1, 1, 1), (1, 2, 1), (2, 1, 1), (1, 2, 3), (1.5, 1, 2), (1, 1, 3)):
            v = lambda y: two_loop(*[full(*propagator(y*phi[None], y*r[None], w, np.eye(1)*k), M)[0] for k in m], w, M-2)
            c = (16*(v(h)+v(-h))-v(2*h)-v(-2*h))/(24*h*h)/J; a, b, d = m; rows.append([1/(a**4*b*d), (1/b+1/d)/(a**3*b*d), (1/b**2+1/d**2)/(a**2*b*d), 1/(a*b*d)**2]); rhs.append(c)
            if N == 3: print(f'  masses {m}: F2 term of order phi^0 {v(0.):8.1e}, of order phi^2 divided by -J: {c:.6f}')
        s = np.linalg.lstsq(np.array(rows), np.array(rhs), rcond=None)[0]; print(f'N={N}: coefficients of chi_q^4 chi_p chi_r, chi_q^3 chi_p^2 chi_r (+ p<->r), chi_q^2 chi_p^3 chi_r (+ p<->r), chi_q^2 chi_p^2 chi_r^2:', np.round(s, 4)+0.)
    M2 = .242; k = .0903; I = 23/1728/np.pi**2/M2**3; print(f'd=3: int int (12 chi^3 chi^2 chi + 8 chi^2 chi^2 chi^2) = 23/(1728 pi^2 M^6) = {I:.4f} at M^2={M2}; square well: one loop {2*k/(32*np.pi*M2**1.5):.4f}, two loops {k*k*I:.5f}')
    x = np.linspace(1e-6, 60, 600001); Y = {1: np.exp(-x)/(4*np.pi*x), 2: np.exp(-x)/(8*np.pi), 3: np.exp(-x)*(1+x)/(32*np.pi)}; print('     check of the integral at M=1 in position space:', np.sum(4*np.pi*x*x*(12*Y[3]*Y[2]*Y[1]+8*Y[2]**3))*(x[1]-x[0]), 23/1728/np.pi**2)


def level(i, j, b):
    """number of the highest digit (base b) in which i and j differ"""
    k = l = 0
    while i or j:
        k += 1; l = k if i % b != j % b else l; i //= b; j //= b
    return l


def hier():
    """ultrametric times: g depends on the level of the smallest block that contains both times; P_c, Q_c as in the dynamics (Q_c branches off at the time c-1)"""
    rng = np.random.default_rng(3)
    for N, b in ((2, 2), (3, 2), (5, 2), (7, 2), (12, 2), (8, 3), (15, 4), (10, 99)):
        for G in (np.concatenate([[0.], -np.cumsum(rng.uniform(.2, 1.5, 12))]), np.concatenate([[0.], rng.normal(size=12)*.3])):
            M = 2*N+1; slot = (np.arange(M)+1)//2; early = slot.copy(); early[2::2] -= 1; w = np.ones(M); w[2::2] = -1; r = np.array([G[level(k, k-1, b)] if k else 0. for k in slot]); f = np.empty((M, M))
            for i in range(M):
                for j in range(M): a, c = (i, j) if slot[i] > slot[j] else (j, i); f[i, j] = r[i] if slot[i] == slot[j] else G[level(slot[a], early[c], b)]
            q = propagator(f[None], r[None], w, np.eye(1), p=30.); H = full(*q, M)[0]
            print(f'  {N:2d} times, blocks of {b:2d}, g = {np.round(G[1:4], 2)}..: row sums {abs(f@w-r).max():.0e}  F-2 = {one_loop(q[0][:, :, :, q[3][np.arange(M), 0]], *q[1:], w, M-2)[0]-2:8.1e}  F2 = {two_loop(H, H, H, w, M-2):8.1e}', flush=True)


def second():
    """order phi^2 for three coupled sites and arbitrary phi_s(t): L1_x = 2 chi_xx + 2 sum_st chi_xs chi_st chi_tx J[phi_s,phi_t] + O(phi^3), J[.,.] the bilinear form of J (sums over replicas);
    two loops for one site and arbitrary phi(t): F2 = -20 J + O(phi^3)"""
    rng = np.random.default_rng(5); X = np.array([[2., -.7, -.3], [-.7, 2.4, -.5], [-.3, -.5, 1.9]]); ch = np.linalg.inv(X); h = 1e-3
    for N in (2, 4, 6):
        tab = np.concatenate([np.zeros((3, 1)), rng.normal(size=(3, N+2))], 1); q = [lattice(N, lambda x, k=k: tab[k][np.rint(np.asarray(x, float)).astype(int)]) for k in range(3)]; w = q[0][1]; M = len(w); a, b = M-2, 0; f = np.array([z[2] for z in q]); r = np.array([z[3] for z in q]); wa = w.copy(); wa[a] -= 1; wb = w.copy(); wb[b] -= 1
        J = lambda s, t: -sum(wa[c]*r[s, a]*f[t, a, b] if c == a else wb[c]*f[s, a, b]*r[t, b] if c == b else w[c]*f[s, a, c]*f[t, c, b] for c in range(M))-f[s, a, b]*f[t, a, b]
        B = np.array([[(J(s, t)+J(t, s))/2 for t in range(3)] for s in range(3)]); L = lambda y: one_loop(*propagator(y*f, y*r, w, X, p=3., tb=0), w, a)
        T2 = lambda y: (lambda G: two_loop(G, G, G, w, a))(full(*propagator(y*f[:1], y*r[:1], w, np.eye(1)), M)[0]); k = 2e-3; T2v = [T2(j*k) for j in (-2, -1, 0, 1, 2)]
        print(f'  N={N}: two loops, one site: order 0 {T2v[2]:.0e}, order 1 {(T2v[3]-T2v[1])/(2*k):.0e}, order 2 divided by -J: {(16*(T2v[1]+T2v[3])-T2v[0]-T2v[4]-30*T2v[2])/(24*k*k)/-B[0, 0]:.5f}')
        print(f'  N={N}: order 0 minus 2 chi_xx {abs(L(0.)-2*np.diag(ch)).max():.0e}, order 1 {abs(L(h)-L(-h)).max()/(2*h):.0e}; order 2, numerical:', ((16*(L(h)+L(-h)-2*L(0.))-(L(2*h)+L(-2*h)-2*L(0.)))/(24*h*h)).round(5), ' formula:', np.array([2*sum(ch[x, s]*ch[s, t]*ch[t, x]*B[s, t] for s in range(3) for t in range(3)) for x in range(3)]).round(5))


CASES = {'two sites': ([[2., -1.], [-1., 2.5]], [1., 2.], [1., .4]), 'weakly coupled': ([[1.2, -.2], [-.2, 1.4]], [1., .2], [1., 2.]), 'ring of four': ([[3., -1, 0, -1], [-1, 3, -1, 0], [0, -1, 3, -1], [-1, 0, -1, 3.]], [1., 2., .5, 1.5], [1., .4, 1.5, .3])}
if __name__ == '__main__':
    m = sys.argv[1]; print('$ python3 dyn_loops_two.py', ' '.join(sys.argv[1:]), flush=True)
    if m in ('test', 'coeff', 'hier', 'second'): {'test': test, 'coeff': coeff, 'hier': hier, 'second': second}[m]()
    elif m in ('const', 'cub'):
        for N in [int(x) for x in sys.argv[2].split(',')]:
            for c in [float(x) for x in sys.argv[3].split(',')]:
                t0 = time.time(); L0 = ell(float(N)); chi = c if m == 'const' else c*L0; g = (lambda x: -ell(np.asarray(x, float))) if m == 'const' else (lambda x: -L0*shapes['cub'][0](ell(np.asarray(x, float))/L0))
                F1, F2, J, asym = single(N, g, chi, 3*chi); print(f'  N={N:3d} l0={L0:6.3f} chi={chi:7.3f}  F={F1:10.5f} F2={F2:10.6f}  kappa={(2-F1)/(2*chi**2*J):8.5f} kappa2={F2/(20*chi**2*J):9.6f}'+(f'  (2-F)/l0={(2-F1)/L0:7.4f} F2/l0={F2/L0:7.4f}' if m == 'cub' else f'  F2/y={F2/chi:8.4f}')+f'   asymmetry of G {asym:.0e}, {time.time()-t0:.0f} s', flush=True)
    elif m == 'sites':
        for name, (X, A, b) in CASES.items():
            print(f'  {name}: 1/chi = X/l0, slopes a (1+u/b)^-3 with a={A}, b={b}')
            for N in [int(x) for x in sys.argv[2].split(',')]:
                L0 = ell(float(N)); l = [lattice(N, lambda x, a=a, q=q: -L0*a*q/2*(1-1/(1+ell(np.asarray(x, float))/L0/q)**2)) for a, q in zip(A, b)]; Xl = np.array(X)/L0; ch = np.diag(np.linalg.inv(Xl)); w = l[0][1]
                D = 2*ch-one_loop(*propagator(np.array([q[2] for q in l]), np.array([q[3] for q in l]), w, Xl, p=3*max(A), tb=0), w, len(w)-2); print(f'    N={N:3d} l0={L0:6.3f}  (2 chi - L1)/l0^2 per site: '+' '.join(f'{q:8.5f}' for q in D/L0**2)+'   divided by 2 chi^3 |J|: '+' '.join(f'{d/(2*q[4]*c**3):7.3f}' for d, q, c in zip(D, l, ch)), flush=True)

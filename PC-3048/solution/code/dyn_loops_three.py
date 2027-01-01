"""Sec. 2.5: all-order statements about the loops without frozen insertion in the dynamics (lambda=1, uniform g), and their test at three loops.

Three loops (tadpoles on the loop are part of the background):  L3 = 1/2 V_ab;jk [G S G S G + G (S' + S'') G]_jk,  S = 1/2 V G G V,  S' = V G (G S G) V (one inner line of
the bubble dressed), S'' = 1/2 of the bubble with a vertex correction.  Right-hand side of (E): J - T chi F1 - T^2 chi^4 F2 - T^3 chi^7 F3.  Tensor algebra and propagator: dyn_loops_two.py.

python3 dyn_loops_three.py test            explicit replicas (multiplicities 1,1,2,2) against the tensor algebra
python3 dyn_loops_three.py second          order phi^2 for arbitrary phi(t): F3 = -280 (-J) + O(phi^3)
python3 dyn_loops_three.py modes N seed    large y: the double pole of the propagator is 4 sum_ij Phi_ij D_i D_j^T, one mode D_j per time step (seed 0: g = -ln t, else arbitrary g)
python3 dyn_loops_three.py sites N          the same for three coupled sites with different g: A_(x,ab),(z,cd) = 4 sum_x' chi_xx' chi_x'z sum_ij Phi^(x')_ij D^(x)_i(ab) D^(z)_j(cd)
python3 dyn_loops_three.py large N seed y1,y2,..   F1/y, F2, F3 for large y
Times: N=4 6 s, N=6 35 s per value of y.  Stored output: dyn_loops_three.out"""
import itertools, sys, time
import numpy as np
from dyn_loops_two import DT, contract, fix, full, lattice, one_loop, propagator, ell


def ind(G, s):
    """indices abcd renamed to the letters of s"""
    return DT(s, [([tuple(s['abcd'.index(i)] for i in b) for b in p], a) for p, a in G.t.items()])


def back(X, s='pqrs'): return DT('abcd', [([tuple('abcd'[s.index(i)] for i in b) for b in p], a) for p, a in X.t.items()])
def mul(X, Y, mu): return back(contract(ind(X, 'pquv'), ind(Y, 'uvrs'), 'uv', mu).scale(.5))
def tr(X, Y, mu): return float(contract(ind(X, 'pqrs'), ind(Y, 'rspq'), 'pqrs', mu).t[()])/4


def bubble(X, Y, mu):
    """1/2 V X Y V, symmetrised in X, Y"""
    S = DT('pqrs')
    for A, B in ((X, Y),) if X is Y else ((X, Y), (Y, X)):
        k = 1. if X is Y else .5; Z = contract(ind(A, 'pxry'), ind(B, 'xqys'), 'xy', mu); S = S+Z.scale(k)+Z.rename({'r': 's', 's': 'r'}).scale(k)
        S = S+contract(ind(A, 'pxrs'), ind(B, 'xqrs'), 'x', mu).scale(2*k)+contract(ind(A, 'pqry'), ind(B, 'pqys'), 'y', mu).scale(2*k)
    return back(S+contract(ind(X, 'pqrs'), ind(Y, 'pqrs'), '', mu).scale(2))


def loops23(G, mu, ta, tb=0):
    """L2 and the three parts of L3 at the external pair (ta,tb) of single replicas"""
    M = len(mu); A, B = (lambda s: fix(ind(G, s), 'A', ta, M)), (lambda s: fix(ind(G, s), 'B', tb, M))
    H = back(contract(A('pqAc'), B('cBrs'), 'c', mu)+contract(B('pqcB'), A('Acrs'), 'c', mu)+contract(fix(A('pqAB'), 'B', tb, M), fix(A('ABrs'), 'B', tb, M), '', mu).scale(2))      # G V_ab G
    S = bubble(G, G, mu); G1 = mul(mul(G, S, mu), G, mu); L2 = tr(S, H, mu)/2; ring = tr(mul(mul(S, G, mu), S, mu), H, mu)/2; dressed = tr(bubble(G1, G, mu), H, mu); T = DT('abcdef')
    for x, y, z in itertools.product((1, 0), repeat=3):                                                    # triangle; each vertex: one summed replica or the double line
        r3 = ('zf' if z else 'ef')+('ax' if x else 'ab'); r1 = ('xb' if x else 'ab')+('cy' if y else 'cd'); r2 = ('yd' if y else 'cd')+('ez' if z else 'ef')
        Z = contract(contract(ind(G, r1), ind(G, r2), 'y' if y else '', mu), ind(G, r3), ('x' if x else '')+('z' if z else ''), mu); T = T+DT('abcdef', list(Z.t.items()))
    U = contract(T, ind(G, 'xyab'), 'ab', mu); s = contract(contract(U, ind(G, 'yzcd'), 'cdy', mu), ind(H, 'zxef'), 'zxef', mu).t[()]+contract(contract(U, ind(G, 'xycd'), 'cd', mu), ind(H, 'xyef'), 'xyef', mu).t[()]
    return L2, (ring, dressed, float(s)/4)


def brute(f, types, X, ia, ib):
    """the same with explicit replicas; source T = 1"""
    n = len(types); P = [(a, b) for a in range(n) for b in range(a+1, n)]; N = len(P); ix = {p: k for k, p in enumerate(P)}; pr = lambda a, b: ix[(min(a, b), max(a, b))]
    V = np.zeros((N, N, N)); V[range(N), range(N), range(N)] = 2
    for t in itertools.combinations(range(n), 3):
        for p in itertools.permutations([pr(t[0], t[1]), pr(t[1], t[2]), pr(t[0], t[2])]): V[p] = 1
    ph = np.array([f[types[a], types[b]] for a, b in P]); G = np.linalg.inv(X*np.eye(N)-np.einsum('ijk,i->jk', V, ph)); bub = lambda A, B: np.einsum('ipq,jrs,pr,qs->ij', V, V, A, B, optimize=True)
    S = bub(G, G)/2; H = G@V[pr(ia, ib)]@G; VG = np.einsum('ipq,pr->irq', V, G, optimize=True); T = np.einsum('inm,jqn,lmq->ijl', VG, VG, VG, optimize=True); St = np.einsum('lmp,ma,pb,lc->abc', V, G, G, H, optimize=True)
    return np.trace(S@H)/2, (np.trace(S@G@S@H)/2, np.trace(bub(G@S@G, G)@H)/2, np.sum(T*St)/4)


def background(N, seed, slope=True):
    """g = -ln t for seed 0, otherwise arbitrary; second value: exact J at (t_N, 0)"""
    rng = np.random.default_rng(seed); tab = -ell(np.arange(1, N+3, dtype=float)) if seed == 0 else (-np.cumsum(rng.uniform(.3, 1.5, N+2)) if slope else rng.normal(size=N+2)); tab = np.concatenate([[0.], tab])
    M, w, phi, r, _ = lattice(N, lambda x: tab[np.rint(np.asarray(x, float)).astype(int)]); a, b = M-2, 0; wa = w.copy(); wa[a] -= 1; wb = w.copy(); wb[b] -= 1
    J = -sum(wa[c]*r[a]*phi[a, b] if c == a else wb[c]*phi[a, b]*r[b] if c == b else w[c]*phi[a, c]*phi[c, b] for c in range(M))-phi[a, b]**2; return M, w, phi, r, J


def F123(bg, y):
    M, w, phi, r, J = bg; q = propagator(y*phi[None], y*r[None], w, np.eye(1), p=3*y if y > .05 else 0.); G = full(*q, M)[0]; F1 = one_loop(q[0][:, :, :, q[3][np.arange(M), 0]], *q[1:], w, M-2)[0]; F2, p = loops23(G, w, M-2); return F1, F2, p


def modes(N, seed):
    M, w, phi, r, J = background(N, seed); Y = (1e3, 2e3); q = [propagator(y*phi[None], y*r[None], w, np.eye(1), p=3*y) for y in Y]; A, B, C = [(q[1][k]-q[0][k])/(Y[1]-Y[0]) for k in range(3)]; A, B, C, pos = A[0, :, 0], B[0, 0], C[0, 0], q[0][3]
    t = [0]+[k for j in range(1, N+1) for k in (2*j-1, 2*j, 2*j, 2*j)]; n = len(t); P = [(a, b) for a in range(n) for b in range(a+1, n)]                                         # explicit replicas, three copies Q_j
    g = lambda a, b, c, d: A[pos[t[a], t[b]], pos[t[c], t[d]]]+(a == c)*B[t[a], t[b], t[d]]+(a == d)*B[t[a], t[b], t[c]]+(b == c)*B[t[b], t[a], t[d]]+(b == d)*B[t[b], t[a], t[c]]+((a == c and b == d) or (a == d and b == c))*C[t[a], t[b]]
    G = np.array([[g(*p, *s) for s in P] for p in P]); cl = [[k for k, (a, b) in enumerate(P) if {t[a], t[b]} <= {2*j-1, 2*j, max(2*j-3, 0)}] for j in range(1, N+1)]
    Ph = np.array([[G[np.ix_(u, v)].mean() for v in cl] for u in cl])/4; D = np.linalg.solve(4*Ph, np.array([G[:, v].mean(1) for v in cl])).T; wt = np.array([w[t[a]]*w[t[b]] if t[a] != t[b] else 0. for a, b in P])
    print(f'  N={N}, g(1..N) = {np.round([phi[2*k-1, 0] for k in range(1, N+1)], 4)}: rank {np.linalg.matrix_rank(G, tol=1e-5*abs(G).max())}, |A - 4 sum Phi_ij D_i D_j| < {abs(D@(4*Ph)@D.T-G).max():.0e}, |sum_j D_j - 1| < {abs(D.sum(1)-1).max():.0e}'); print('  Phi_1j =', np.round(Ph[0], 4))
    # norm: pairs of different types with weights w w', pairs of copies of one type with w(w-1)/2 (Q: +1, P and x0: 0)
    ty = {}
    for k, (a, b) in enumerate(P): ty.setdefault((t[a], t[b]), k)
    nm = sum((w[a]*w[b] if a != b else w[a]*(w[a]-1)/2)*np.outer(D[k], D[k]) for (a, b), k in ty.items()); print(f'  (D_i,D_j), largest: {abs(nm).max():.0e};  D_j for the pair (x_N, x_0): {np.round(D[ty[(0, 2*N-1)]], 4)}', flush=True)


def sites(N):
    X = np.array([[2., -.7, -.3], [-.7, 2.4, -.5], [-.3, -.5, 1.9]]); S = 3; ch = np.linalg.inv(X); bg = [background(N, s) for s in range(3)]; M, w = bg[0][:2]; f = np.array([b[2] for b in bg]); r = np.array([b[3] for b in bg]); Y = (1e3, 2e3)
    lim = lambda f, r, X: (lambda q: [(q[1][k]-q[0][k])/(Y[1]-Y[0]) for k in range(3)]+[q[0][3]])([propagator(y*f, y*r, w, X, p=3*y) for y in Y]); t = [0]+[k for j in range(1, N+1) for k in (2*j-1, 2*j, 2*j, 2*j)]; n = len(t); P = [(a, b) for a in range(n) for b in range(a+1, n)]
    def mat(A, B, C, pos, x, z):
        A = A[x, :, z]; B = B[x, z]; C = C[x, z]; g = lambda a, b, c, d: A[pos[t[a], t[b]], pos[t[c], t[d]]]+(a == c)*B[t[a], t[b], t[d]]+(a == d)*B[t[a], t[b], t[c]]+(b == c)*B[t[b], t[a], t[d]]+(b == d)*B[t[b], t[a], t[c]]+((a == c and b == d) or (a == d and b == c))*C[t[a], t[b]]
        return np.array([[g(*p, *s) for s in P] for p in P])
    cl = [[k for k, (a, b) in enumerate(P) if {t[a], t[b]} <= {2*j-1, 2*j, max(2*j-3, 0)}] for j in range(1, N+1)]; Ph = []; D = []
    for x in range(S): G = mat(*lim(f[x:x+1], r[x:x+1], np.eye(1)), 0, 0); p = np.array([[G[np.ix_(u, v)].mean() for v in cl] for u in cl])/4; Ph.append(p); D.append(np.linalg.solve(4*p, np.array([G[:, v].mean(1) for v in cl])).T)
    L = lim(f, r, X); d = [(abs(G).max(), abs(G-sum(ch[x, k]*ch[k, z]*D[x]@(4*Ph[k])@D[z].T for k in range(S))).max()) for x in range(S) for z in range(S) for G in [mat(*L, x, z)]]; print(f'  N={N}, 3 x 3 pairs of sites: largest element {max(v[0] for v in d):.4f}, largest deviation from the formula {max(v[1] for v in d):.1e}', flush=True)


if __name__ == '__main__':
    A = sys.argv; m = A[1]; print('$ python3 dyn_loops_three.py', ' '.join(A[1:]), flush=True)
    if m == 'test':
        rng = np.random.default_rng(1); mult = [1, 1, 2, 2]; types = [t for t, k in enumerate(mult) for _ in range(k)]; mu = np.array(mult, float); f = rng.normal(size=(4, 4))*.2; f = f+f.T; q = propagator(f[None], np.diag(f).copy()[None], mu, np.array([[3.]]), src=(0, 0, 1))
        a = loops23(full(*q, 4)[0], mu, 1); b = brute(f, types, 3., 1, 0); print('  tensor algebra   ', a[0], *a[1]); print('  explicit replicas', b[0], *b[1])
    elif m == 'second':
        for N in (1, 2, 3, 4):
            for seed in (0, 1):
                bg = background(N, seed, slope=False); k = 4e-3
                if N == 1: v = F123(bg, 1.); print(f'  N=1: F1-2 = {v[0]-2:.0e}, F2 = {v[1]:.0e}, F3 = {sum(v[2]):.0e}') if seed == 0 else None; continue
                v = np.array([(q[1],)+q[2] for q in (F123(bg, j*k) for j in (-2, -1, 0, 1, 2))]); c = (16*(v[1]+v[3])-v[0]-v[4]-30*v[2])/(24*k*k)/-bg[4]
                print(f'  N={N}, {"g=-ln t" if seed == 0 else "arbitrary g"}: J = {bg[4]:.5f}; order 0 of F3 {v[2, 1:].sum():.0e}; order 2 divided by -J: F2 {c[0]:.4f}, F3 {c[1:].sum():.4f} = '+' '.join(f'{x:.4f}' for x in c[1:]), flush=True)
    elif m == 'modes': modes(int(A[2]), int(A[3]))
    elif m == 'sites': sites(int(A[2]))
    elif m == 'large':
        bg = background(int(A[2]), int(A[3]))
        for y in [float(v) for v in A[4].split(',')]: t0 = time.time(); v = F123(bg, y); print(f'  N={A[2]} {"g=-ln t" if A[3] == "0" else "arbitrary g"} y={y:6.1f}: F1/y={v[0]/y:9.5f}  F2={v[1]:9.5f}  F3={sum(v[2]):10.5f} = '+' '.join(f'{x:.4f}' for x in v[2])+f'   {time.time()-t0:.0f} s', flush=True)

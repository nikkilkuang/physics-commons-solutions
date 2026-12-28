"""Theorem 2 in interacting chains: exact time evolution of critical spin rings of N sites.

xxz:    spin-1/2 XXZ ring, H = sum X X + Y Y + Delta Z Z (S = 1/2), c = 1, velocity v = pi sin(g)/(2g), Delta = cos g; |a>> = singlets on the bonds (0,1), (2,3), ...
potts:  critical three-state Potts ring, H = - sum (s_j s+_{j+1} + h.c.) - sum (t_j + t+_j), c = 4/5, v = 3 sqrt(3)/2; |a>> = |t = 1 on every site>.
The hole is the ring in the state exp(-tau H)|a>>.  Its thermal length beta (in sites) follows from the energy density, e_inf + pi c v/(6 beta^2).  By Theorem 1(c), S_n(R_t) is S_n(A) plus a known logarithm,
where A is a block of t sites of the closed ring at the time t_w + t/2 (times are multiplied by v).  S_n(A) is compared with the replica value
     (1/2)(1+1/n) (c/3) log[(beta/pi) sinh(pi l/beta)] + K_n,   l = min(t, N - t),
with K_n from the ground state of the same ring, so nothing is fitted.  Theorem 2 allows a loss of (1/2)(1+1/n) 4 s t_w after the Page time for n = 1, and constants of order c.
The calculation is done in the sector of the total charge of |a>>, with Chebyshev expansions; for xxz the entropies are averaged over the two positions of A relative to the singlets.

Usage: python3 check_rings.py xxz N tau Delta | potts N tau        writes ../data/rings_xxz_N<N>_D<Delta>.json or rings_potts_N<N>.json      (xxz 24 .5 .5: 8 min; potts 14 .242: 4 min; xxz 20, potts 12: 30 s)
Delta = 0 gives free fermions, for comparison.
"""
import json, math, sys, time
import numpy as np
from scipy.integrate import quad
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import eigsh
from scipy.special import iv, jv

def digits(a, d, n): return [(a//d**i % d).astype(np.int8) for i in range(n)]
def ring(chain, N, D):                                                            # basis states of the sector and the Hamiltonian
    d = 2 if chain == 'xxz' else 3; a = np.arange(d**N, dtype=np.int32); q = sum(digits(a, d, N)); s = a[q == N//2] if d == 2 else a[q % 3 == 0]; r = np.full(d**N, -1, np.int32); r[s] = i0 = np.arange(len(s), dtype=np.int32)
    x = digits(s, d, N); diag = np.zeros(len(s)) if d == 2 else sum(np.where(y == 0, -2., 1.) for y in x); row, col, val = [i0], [i0], [diag]
    for i in range(N):
        j = (i + 1) % N; hop = lambda k, u, z: row.append(k) or col.append(r[s[k] + u*d**i + z*d**j]) or val.append(np.full(len(k), .5 if d == 2 else -1.))
        if d == 2: diag += D/4*np.where(x[i] == x[j], 1., -1.); k = np.flatnonzero(x[i] != x[j]).astype(np.int32); u = 1 - 2*x[i][k].astype(np.int32); hop(k, u, -u)
        else:
            for m in (1, 2): hop(i0, (x[i] + m) % 3 - x[i].astype(np.int32), (x[j] - m) % 3 - x[j].astype(np.int32))
    a0 = np.prod([(x[i + 1].astype(float) - x[i])*2**-.5 for i in range(0, N, 2)], axis=0) if d == 2 else (s == 0).astype(float)
    return d, s, csr_matrix((np.concatenate(val), (np.concatenate(row), np.concatenate(col))), shape=(len(s),)*2), a0
def chebyshev(H, X, c, w, f, turn=lambda Y, k: Y):                                 # sum_k f_k T_k((H-c)/w) X;  turn: multiplication by (-i)^k for X = (real part, imaginary part)
    A, B = X, (H@X - c*X)/w; Y = f[0]*A + f[1]*turn(B, 1)
    for k in range(2, len(f)): A, B = B, 2*(H@B - c*B)/w - A; Y += f[k]*turn(B, k)
    return Y
def cool(H, x, tau, c, w): z = w*tau; k = np.arange(int(z + 14 + 6*z**.5)); x = chebyshev(H, x, c, w, iv(k, z)*np.where(k == 0, 1., 2.)*(-1.)**k); return x/np.linalg.norm(x)
def evolve(H, X, t, c, w):
    z = w*t; k = np.arange(int(z + 14 + 6*z**(1/3))); C, S = math.cos(c*t), math.sin(c*t); turn = lambda Y, k: (Y, np.c_[Y[:, 1], -Y[:, 0]], -Y, np.c_[-Y[:, 1], Y[:, 0]])[k % 4]
    Y = chebyshev(H, X, c, w, jv(k, z)*np.where(k == 0, 1, 2), turn); return np.c_[Y[:, 0]*C + Y[:, 1]*S, Y[:, 1]*C - Y[:, 0]*S]
def entropies(d, N, s, X, p, t):                                                  # S_1, S_2, S_3 of the sites p ... p+t-1
    if t > N//2 and p == 0 and d == 3: return entropies(d, N, s, X, t, N - t)
    a, g = s//d**p % d**t, s % d**p + s//d**(p + t)*d**p; M = np.zeros((d**t, d**(N - t)), complex if X.ndim == 2 else float); M[a, g] = X[:, 0] + 1j*X[:, 1] if X.ndim == 2 else X; w = []
    qa, qg = (sum(digits(np.arange(d**m), d, m)).astype(int) for m in (t, N - t)); total = N//2 if d == 2 else 3; qa, qg = (qa, qg) if d == 2 else (qa % 3, qg % 3)
    for k in range(qa.max() + 1):
        i, j = np.flatnonzero(qa == k), np.flatnonzero(qg == (total - k if d == 2 else -k % 3))
        if len(i) and len(j): m = M[np.ix_(i, j)]; m = m if len(i) <= len(j) else m.T; w.append(np.linalg.eigvalsh(m @ m.conj().T))
    w = np.concatenate(w); w = w[w > 1e-300]/w.sum(); return np.array([-(w*np.log(w)).sum(), -math.log((w**2).sum()), -.5*math.log((w**3).sum())])

if __name__ == '__main__':
    chain, N, tau, D = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]) if sys.argv[1] == 'xxz' else 0; t0 = time.time(); g = math.acos(D); n = np.array([1, 2, 3]); f = (1 + 1/n)/2
    if chain == 'xxz': cc, v = 1, math.pi*math.sin(g)/(2*g); e0 = D/4 - math.sin(g)*quad(lambda x: math.exp(-g*x)*math.expm1(-2*(math.pi - g)*x)/math.expm1(-2*math.pi*x)/math.cosh(g*x) if x else 1 - g/math.pi, 0, 60/g, limit=400)[0]
    else: cc, v, e0 = .8, 1.5*3**.5, -(4/3 + 2*3**.5/math.pi)
    d, s, H, a0 = ring(chain, N, D); hi = float(eigsh(H, k=1, which='LA', tol=1e-3, return_eigenvectors=False)[0]); lo, gs = eigsh(H, k=1, which='SA', v0=a0 + 1e-3, tol=1e-9); c, w = (lo[0] + hi)/2, .505*(hi - lo[0])
    x = cool(H, a0, tau, c, w); e = float(x@(H@x))/N; b = math.sqrt(math.pi*cc*v/(6*(e - e0))); th = math.pi*cc/(6*b); place = (0, 1) if d == 2 else (0,); S = lambda X, t: np.mean([entropies(d, N, s, X, p, t) for p in place], axis=0)
    K = np.mean([S(gs[:, 0], t) - f*cc/3*math.log(N/math.pi*math.sin(math.pi*t/N)) for t in range(N//2 - 3, N//2 + 1)], axis=0); X = np.c_[x, 0*x]; rows = []
    replica = lambda t: f*cc/3*math.log(b/math.pi*math.sinh(math.pi*min(t, N - t)/b)) + K
    print(f'{chain}, N = {N}: beta = {b:.3f} sites, L/beta = {N/b:.2f}, S_0/2 = {th*N:.2f}, K_n = {", ".join(f"{y:.4f}" for y in K)}, energy per site of the ground state {lo[0]/N:.6f} (CFT {e0 - math.pi*cc*v/(6*N*N):.6f}); {time.time() - t0:.0f} s', flush=True)
    for k in range(1, 3*N//2 + 1):                                                # the time k/2 = t_w + t/2, up to 3N/4
        X = evolve(H, X, .5/v, c, w); rows += [dict(tw=u/2, t=k - u, S=S(X, k - u).tolist()) for u in sorted({0, 2, round(N/4), N//2}) if 0 < k - u < N]      # t_w = 0, 1, N/8, N/4
    out = dict(chain=chain, N=N, Delta=D, tau=tau, beta=b, s=th, K=K.tolist(), rows=rows, summary=[]); txt = lambda a: ', '.join(f'{y:+.3f}' for y in a)
    for tw in sorted({r['tw'] for r in rows}):
        q = [(r['t'], np.array(r['S']) - replica(r['t'])) for r in rows if r['tw'] == tw]; early, late = np.array([y for t, y in q if N/8 <= t < N/2 - tw]), np.array([y for t, y in q if N/2 < t <= 7*N/8]); mid = next((y for t, y in q if t == N/2), None)
        out['summary'].append(dict(tw=tw, loss=4*th*tw, early=[early.min(0).tolist(), early.max(0).tolist()], page=mid.tolist(), late=[late.min(0).tolist(), late.max(0).tolist()]))
        print(f't_w = {tw:g} (loss allowed for n = 1: {4*th*tw:.2f}): S_n(A) minus replica value, n = 1, 2, 3: N/8 <= t < N/2 - t_w from {txt(early.min(0))} to {txt(early.max(0))}; t = N/2 {txt(mid)} (S_1 = {mid[0] + replica(N/2)[0]:.3f}); N/2 < t <= 7N/8 from {txt(late.min(0))} to {txt(late.max(0))}')
    json.dump(out, open(f'../data/rings_{chain}_N{N}' + (f'_D{D:g}' if chain == 'xxz' else '') + '.json', 'w')); print(f'norm - 1 = {(X**2).sum() - 1:.0e}; {time.time() - t0:.0f} s')

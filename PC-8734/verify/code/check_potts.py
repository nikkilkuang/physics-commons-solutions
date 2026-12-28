"""Theorem 3 and Proposition D.2 in an interacting CFT: the critical three-state Potts chain (c = 4/5), simulated with matrix-product states with Z3 charge blocks.

H = - sum_j (s_j s+_{j+1} + h.c.) - sum_j (t_j + t+_j) on open chains, with s and t the clock and shift matrices; velocity v = 3 sqrt(3)/2, ground-state energy per site e = -(4/3 + 2 sqrt(3)/pi).
A hole piece of l sites starts in exp(-tau H)|t = 1 on every site>, a state of the form exp(-(beta/4)H)|a>> with a = free ends.  Its thermal length b = beta v (in sites) follows from the
energy density in its middle, e + pi c v/(6 b^2).  Baths are open chains in their ground states (two-site DMRG).  All joints are switched on together, the coupling growing like
sin^2 during the time Tsw, centred at time 0; every piece starts Tsw/2 earlier, so that it is in its prescribed state at time 0.  Real time: second-order Trotter steps 0.05 (TEBD).
length: the closed hole without a bath.  In the CFT the entropy of its half returns after the time L/v, so the time of the recurrence measures the effective length l + x of an open chain of l sites:
       a wave is reflected x/2 sites behind the last site (free fermions: x = 1 exactly).
strip: a hole of l sites, opened to one bath of nb sites after the waiting time tw (in units of l/v).  One cut.  Compared with (D.4) for the length l + x, with x from the mode `length` (run it first),
       and with the waiting time counted from the reflecting point, tw l + x/2; one constant per n.
line:  bath | l sites | l sites | bath, L = 2l.  Two cuts; S_n of the hole from the overlap matrix of the k leading Schmidt states at each end, extrapolated in the weight that is missing.  Compared with (2.17): one constant per n, and
       2 log g_free = log(9 (5-sqrt 5)/30)/2 before the Page time.   (log t is replaced by the exact expression for a bath of finite length.)
test:  comparison with exact evolution of 8 sites, and of the DMRG with exact diagonalisation of 7 sites; c v and v from the exact spectra of rings of 6 to 10 sites:
       E_0 = e N - pi c v/(6N), and the state of the stress tensor (momentum 4 pi/N) lies 4 pi v/N above it.

Usage: python3 check_potts.py test
       python3 check_potts.py length l tau chi                               writes ../data/potts_length_l<l>_tau<tau>.json
       python3 check_potts.py strip l tau nb chi tw tmax(units of l/v)       writes ../data/potts_strip_l<l>_tau<tau>_tw<tw>.json
       python3 check_potts.py line l tau nb chi k nrec                       writes ../data/potts_line_l<l>_tau<tau>.json
       python3 check_potts.py show FILE                                      prints the comparison for a stored file
Environment: PROCS = number of threads (default 4), with OMP_NUM_THREADS=1; TSW = switching time (default 1.5).
"""
import json, math, os, sys, time
import numpy as np
from concurrent.futures import ThreadPoolExecutor
from scipy.linalg import expm
V, CC, E0, LOGG = 3*math.sqrt(3)/2, .8, -(4/3 + 2*math.sqrt(3)/math.pi), .5*math.log(9*(5 - math.sqrt(5))/30); FIELD = np.array([-2., 1., 1.]); DT, EPS, TSW = .05, 2e-9, float(os.environ.get('TSW', 1.5))
TYPE = np.complex64; W3 = os.cpu_count(); POOL = None
size = lambda lam: sum(map(len, lam.values()))

# ---- matrix-product states: B[i][q, s] = matrix (bond i, charge q) x (bond i+1, charge q+s), right-canonical; lam[i][q] = Schmidt values on the bond left of site i; t = exp(2 pi i s/3)
def bond_h(gl, gr, g=1.):                                                        # blocks Q = s1+s2 of the bond Hamiltonian in the basis s1; gl, gr: parts of the two fields; g: strength of the exchange
    out = []
    for Q in range(3):
        h = np.diag([gl*FIELD[s] + gr*FIELD[(Q - s) % 3] for s in range(3)])
        for s in range(3): h[(s + 1) % 3, s] -= g; h[(s - 1) % 3, s] -= g
        out.append(h)
    return out
class MPS:
    def __init__(self, n): self.n = n; self.B = [{(0, 0): np.ones((1, 1), complex)} for _ in range(n)]; self.lam = [{0: np.ones(1)} for _ in range(n + 1)]; self.err = 0.
def join(*p):
    c = MPS(sum(x.n for x in p)); c.B = sum((x.B for x in p), []); c.lam = sum((x.lam[:-1] for x in p), []) + p[-1].lam[-1:]; c.err = sum(x.err for x in p); return c
def leading(X, k, chi, eps):                                                     # leading singular values and right vectors: randomised with two power steps if few are wanted, otherwise the full decomposition
    n = min(X.shape); r = int(1.25*k) + 24
    while k and r < .6*n:
        g = np.random.default_rng(r); Q = np.linalg.qr(X@(g.normal(size=(X.shape[1], r)) + 1j*g.normal(size=(X.shape[1], r))).astype(X.dtype))[0]
        for _ in range(2): Q = np.linalg.qr(X@(X.conj().T@Q))[0]
        _, S, Z = np.linalg.svd(Q.conj().T@X, full_matrices=False)
        if S[-1]**2 < .01*eps or r > .45*chi + 24: return S.astype(float), Z      # everything beyond is below the threshold, or more than this block can keep
        r = int(1.5*r)
    S, Z = np.linalg.svd(X, full_matrices=False)[1:]; return S.astype(float), Z
def update(psi, i, U, chi, eps):                                                 # two-site gate on the sites i, i+1 (blocks U[Q]); keeps at most chi Schmidt values and discards the weight eps
    A, B, lam = psi.B[i], psi.B[i + 1], psi.lam[i]; C = {(q, s, r): a@B[(q + s) % 3, r] for (q, s), a in A.items() for r in range(3) if ((q + s) % 3, r) in B}; D = {}
    for q in {k[0] for k in C}:
        for Q in range(3):
            have = [s for s in range(3) if (q, s, (Q - s) % 3) in C]
            if have:
                for r in range(3): D[q, r, (Q - r) % 3] = sum(U[Q][r, s]*C[q, s, (Q - s) % 3] for s in have)
    parts, w2 = {}, 0.
    for m in range(3):
        rows = [(q, s) for q in sorted(lam) for s in range(3) if (q + s) % 3 == m and any((q, s, r) in D for r in range(3))]; cols = sorted({r for q, s, r in D if (q + s) % 3 == m})
        if not rows: continue
        ro = np.r_[0, np.cumsum([len(lam[q]) for q, _ in rows])]; co = np.r_[0, np.cumsum([next(D[k].shape[1] for k in D if k[2] == r and (k[0] + k[1]) % 3 == m) for r in cols])]; M = np.zeros((ro[-1], co[-1]), A[next(iter(A))].dtype)
        for a, (q, s) in enumerate(rows):
            for b, r in enumerate(cols):
                if (q, s, r) in D: M[ro[a]:ro[a + 1], co[b]:co[b + 1]] = D[q, s, r]
        X = np.concatenate([lam[q] for q, _ in rows]).astype(M.real.dtype)[:, None]*M; w2 += float((X.real**2 + X.imag**2).sum(dtype=float)); parts[m] = (rows, cols, ro, co, M, *leading(X, len(psi.lam[i + 1].get(m, ())), chi, eps))
    S = np.sort(np.concatenate([p[5] for p in parts.values()]))[::-1]; unknown = max(w2 - (S**2).sum() - 5e-6*w2, 0.); tail = (S**2).sum() - np.cumsum(S**2) + unknown; keep = min(chi, int(np.searchsorted(-tail, -eps*w2)) + 1, int((S > 1e-6*S[0]).sum())); cut, kept = S[keep - 1], (S[:keep]**2).sum(); nA, nB, nl = {}, {}, {}
    for m, (rows, cols, ro, co, M, s, Z) in parts.items():
        k = int((s >= cut).sum())
        if not k: continue
        Z = Z[:k]; nl[m] = s[:k]/math.sqrt(kept); X = M @ Z.conj().T/math.sqrt(kept)
        for b, r in enumerate(cols): nB[m, r] = Z[:, co[b]:co[b + 1]]
        for a, key in enumerate(rows): nA[key] = X[ro[a]:ro[a + 1]].astype(M.dtype)
    psi.B[i], psi.B[i + 1], psi.lam[i + 1] = nA, nB, nl; return ((S[keep:]**2).sum() + unknown)/w2       # discarded weight; `unknown`: beyond the computed singular values (below 5e-6: rounding noise in single precision)
def gates(n, dt, g={}, only=None):                                               # exp(-i dt h) for all bonds (or those in `only`); g: bond -> strength of the exchange (default 1)
    return [[expm(-1j*dt*x) for x in bond_h(1. if i == 0 else .5, 1. if i == n - 2 else .5, g.get(i, 1.))] for i in (range(n - 1) if only is None else only)]
def layer(psi, G, par, chi, eps):
    psi.err += sum((POOL.map if POOL else map)(lambda i: update(psi, i, G[i], chi, eps), range(par, psi.n - 1, 2)))
def canon(psi):                                                                  # restores the canonical form after gates that are not unitary
    R = {0: np.ones((1, 1), complex)}; A = []
    for i in range(psi.n):
        T = {(q, s): R[q]@b for (q, s), b in psi.B[i].items() if q in R}; new, R = {}, {}
        for m in range(3):
            keys = [k for k in sorted(T) if (k[0] + k[1]) % 3 == m]
            if keys:
                Q, R[m] = np.linalg.qr(np.concatenate([T[k] for k in keys])); o = 0
                for k in keys: new[k] = Q[o:o + len(T[k])]; o += len(T[k])
        A.append(new)
    nrm = math.sqrt(sum((abs(r)**2).sum() for r in R.values())); C = {q: r/nrm for q, r in R.items()}
    for i in range(psi.n - 1, -1, -1):
        T = {(q, s): a@C[(q + s) % 3] for (q, s), a in A[i].items() if (q + s) % 3 in C}; C, lam, B = {}, {}, {}
        for q in range(3):
            keys = [k for k in sorted(T) if k[0] == q]
            if keys:
                U, S, Z = np.linalg.svd(np.concatenate([T[k] for k in keys], axis=1), full_matrices=False); k0 = max(1, int((S > 1e-11).sum())); C[q] = U[:, :k0]*S[:k0]; lam[q] = S[:k0]; o = 0
                for k in keys: B[k] = Z[:k0, o:o + T[k].shape[1]]; o += T[k].shape[1]
        psi.B[i], psi.lam[i] = B, lam
def cast(psi, dtype): psi.B = [{k: b.astype(dtype) for k, b in B.items()} for B in psi.B]; return psi
def imaginary(psi, tau, dt=.02, chi=200, eps=1e-13):                             # exp(-tau H), normalised
    N = max(1, round(tau/dt)); h, f = gates(psi.n, -.5j*tau/N), gates(psi.n, -1j*tau/N)
    for _ in range(N):
        for G, par in ((h, 0), (f, 1), (h, 0)): layer(psi, G, par, chi, eps); canon(psi)
def bond_energy(psi, i):
    h = bond_h(1. if i == 0 else .5, 1. if i == psi.n - 2 else .5); th = {(q, s, r): psi.lam[i][q][:, None]*(a@psi.B[i + 1][(q + s) % 3, r]) for (q, s), a in psi.B[i].items() for r in range(3) if ((q + s) % 3, r) in psi.B[i + 1]}
    return sum(h[(s + r) % 3][u, s]*np.vdot(th[q, u, (s + r - u) % 3], x).real for (q, s, r), x in th.items() for u in range(3) if (q, u, (s + r - u) % 3) in th)
def evolve(psi, T, chi, eps, links=(), every=10**9, rec=None):                   # real time; the couplings on the bonds `links` grow from 0 to 1 during the first TSW
    N = max(1, round(abs(T)/DT)); d = T/N; half, full = gates(psi.n, d/2), gates(psi.n, d)
    for k in range(N):
        g = math.sin(math.pi*min((k + .5)*d/TSW, 1)/2)**2 if links else 1.; h, f = list(half), list(full); soft = bool(links) and k*d <= TSW + d
        if g < 1:
            for b in links: h[b], f[b] = gates(psi.n, d/2, {b: g}, [b])[0], gates(psi.n, d, {b: g}, [b])[0]
        if k == 0 or soft or k % every == 0: layer(psi, h, 0, chi, eps)
        stop = k + 1 == N or (k + 1) % every == 0; layer(psi, f, 1, chi, eps); layer(psi, h if stop or (links and (k + 1)*d <= TSW + d) else f, 0, chi, eps)
        if rec and stop: rec((k + 1)*d)
def renyi(p): p = p[p > 1e-9]/p.sum(); return [float(-(p*np.log(p)).sum())] + [float(np.log((p**n).sum())/(1 - n)) for n in (2, 3)]
cut_entropy = lambda lam: renyi(np.concatenate(list(lam.values()))**2)
def block_entropy(psi, i1, i2, k):                                               # entropies of the sites i1 ... i2-1: spectrum of the overlap matrix of the k leading Schmidt states on each side, extrapolated linearly
    def top(lam, k): s = np.sort(np.concatenate(list(lam.values())))[::-1]; c = s[min(k, len(s)) - 1]; return {q: int((x >= c).sum()) for q, x in lam.items() if (x >= c).any()}      # to weight 1 from k and 0.7 k states
    na, nb = top(psi.lam[i1], k), top(psi.lam[i2], k); ma, mb = top(psi.lam[i1], int(.7*k)), top(psi.lam[i2], int(.7*k)); mp = POOL.map if POOL else map; sg = np.complex64
    def start(n, lam):
        E = {}
        for q in n:
            for r in n: x = np.zeros((n[q], n[r], len(lam[q]), len(lam[r])), sg); a, b = np.ix_(range(n[q]), range(n[r])); x[a, b, a, b] = 1; E[(q, r), (q, r)] = x.reshape(-1, len(lam[q]), len(lam[r]))
        return E
    def grow(E, i, right):                                                       # adds the site i to E[(q, q'), (m, m')] = array (a a', m, m')
        jobs = {}
        for o, (m, u) in E:
            for s in range(3):
                n = ((m + s) % 3, (u + s) % 3) if right else ((m - s) % 3, (u - s) % 3); b, c = (psi.B[i].get((m, s)), psi.B[i].get((u, s))) if right else (psi.B[i].get((n[0], s)), psi.B[i].get((n[1], s)))
                if b is not None and c is not None: jobs.setdefault((o, n), []).append((E[o, (m, u)], (b if right else b.T).astype(sg), (c if right else c.T).conj().astype(sg)))
        return dict(mp(lambda key: (key, sum(np.matmul(np.matmul(b.T, e), c) for e, b, c in jobs[key])), list(jobs)))
    L = start(na, psi.lam[i1]); L = {key: x*(psi.lam[i1][key[0][0]][:, None]*psi.lam[i1][key[0][1]][None]).astype(sg) for key, x in L.items()}; R = start(nb, psi.lam[i2])
    for i in range(i1, (i1 + i2)//2): L = grow(L, i, True)
    for i in range(i2 - 1, (i1 + i2)//2 - 1, -1): R = grow(R, i, False)
    p, p1 = [], []; flat = lambda x: x.reshape(len(x), -1)
    for Q in range(3):                                                           # Q = charge of the block
        ab = [(q, (q + Q) % 3) for q in na if (q + Q) % 3 in nb]; o = np.r_[0, np.cumsum([na[q]*nb[r] for q, r in ab])].astype(int); G = np.zeros((o[-1], o[-1]), complex)
        for x, (q, r) in enumerate(ab):
            for y, (q1, r1) in enumerate(ab):
                g = sum(flat(L[(q, q1), m])@flat(R[(r, r1), m]).T for (z, m) in L if z == (q, q1) and ((r, r1), m) in R)
                if not np.isscalar(g): G[o[x]:o[x + 1], o[y]:o[y + 1]] = g.reshape(na[q], na[q1], nb[r], nb[r1]).transpose(0, 2, 1, 3).reshape(na[q]*nb[r], na[q1]*nb[r1])
        G = (G + G.conj().T)/2; p.append(np.linalg.eigvalsh(G)); few = np.concatenate([np.outer(np.arange(na[q]) < ma.get(q, 0), np.arange(nb[r]) < mb.get(r, 0)).ravel() for q, r in ab]); p1.append(np.linalg.eigvalsh(G[np.ix_(few, few)]))
    p, p1 = np.concatenate(p), np.concatenate(p1); S, S1, w, w1 = renyi(p), renyi(p1), max(1 - p.sum(), 0.), 1 - p1.sum(); x = w/(w1 - w) if w1 > 1.05*w + 1e-9 else 0.
    return [a + (a - b)*x for a, b in zip(S, S1)], float(w), S

# ---- ground state of a bath: two-site DMRG with the same blocks (superblock = block + site; X = operator that raises the charge of the left part by one)
def superblock(left, H, X):
    HS, SS, bas = {}, {}, {}
    for m in range(3):
        b = [(q, (m - q) % 3 if left else (q - m) % 3) for q in range(3) if q in H]; d = np.r_[0, np.cumsum([len(H[q]) for q, _ in b])].astype(int); h = np.zeros((d[-1], d[-1])); bas[m] = (b, d)
        for i, (q, s) in enumerate(b):
            h[d[i]:d[i + 1], d[i]:d[i + 1]] = H[q] + FIELD[s]*np.eye(len(H[q]))
            for j, (p, _) in enumerate(b):
                if q in X and p == (q + 1) % 3: h[d[j]:d[j + 1], d[i]:d[i + 1]] -= X[q]; h[d[i]:d[i + 1], d[j]:d[j + 1]] -= X[q].T
        HS[m] = h
    for m in range(3):
        (b, d), (b1, d1) = bas[m], bas[(m + 1) % 3]; SS[m] = np.zeros((d1[-1], d[-1]))
        for i, (q, _) in enumerate(b):
            for j, (p, _) in enumerate(b1):
                if p == q: SS[m][d1[j]:d1[j + 1], d[i]:d[i + 1]] = np.eye(d[i + 1] - d[i])
    return HS, SS, bas
def lanczos(f, v, k=12, tol=1e-9):
    U, a, b, e0 = [v/np.linalg.norm(v)], [], [], 0.
    for j in range(k):
        w = f(U[-1]); a.append(U[-1]@w); M = np.array(U); w -= M.T@(M@w); w -= M.T@(M@w); n = np.linalg.norm(w); e, Q = np.linalg.eigh(np.diag(a) + np.diag(b, 1) + np.diag(b, -1))
        if n < 1e-10 or (j and abs(e[0] - e0) < tol): break
        e0 = e[0]; b.append(n); U.append(w/n)
    x = np.array(U[:len(a)]).T@Q[:, 0]; return e[0], x/np.linalg.norm(x)
def ground(n, chis=(16, 32, 48, 64, 64)):
    psi = MPS(n); imaginary(psi, 1., .1, 12, 1e-10); T = [{k: b.real.copy() for k, b in B.items()} for B in psi.B]; vac = ({0: np.zeros((1, 1))}, {}); L, R = [vac]*(n + 1), [vac]*(n + 1)
    shape = lambda sb, U: ({m: U[m].T@sb[0][m]@U[m] for m in U}, {m: U[(m + 1) % 3].T@sb[1][m]@U[m] for m in U if (m + 1) % 3 in U})
    for i in range(n - 1, 1, -1):
        sb = superblock(False, *R[i + 1]); U = {}
        for m in range(3):
            b, d = sb[2][m]; k = [T[i][m, s].shape[0] for _, s in b if (m, s) in T[i]]
            if k: U[m] = np.concatenate([T[i][m, s].T if (m, s) in T[i] else np.zeros((d[j + 1] - d[j], k[0])) for j, (_, s) in enumerate(b)])
        R[i] = shape(sb, U)
    for sweep, chi in enumerate(chis):
        for right, order in ((True, range(n - 1)), (False, range(n - 2, -1, -1))):
            for i in order:
                a, r = superblock(True, *L[i]), superblock(False, *R[i + 2]); ms = [m for m in range(3) if a[0][m].size and r[0][m].size]; sh = [(len(a[0][m]), len(r[0][m])) for m in ms]; o = np.r_[0, np.cumsum([x*y for x, y in sh])]
                un = lambda v: {m: v[o[j]:o[j + 1]].reshape(sh[j]) for j, m in enumerate(ms)}
                def f(v):
                    X = un(v); Y = {m: a[0][m]@X[m] + X[m]@r[0][m] for m in ms}
                    for m in ms:
                        p = (m + 1) % 3
                        if p in X: Y[p] = Y[p] - a[1][m]@X[m]@r[1][m].T; Y[m] = Y[m] - a[1][m].T@X[p]@r[1][m]
                    return np.concatenate([Y[m].ravel() for m in ms])
                v = np.random.default_rng(i).normal(size=o[-1])*10.**-(3 + sweep)/math.sqrt(o[-1]); X = un(v)                                     # start from the present state, with a little noise in the first sweeps
                for m in ms:
                    for j, (q, s) in enumerate(a[2][m][0]):
                        for k, (_, t) in enumerate(r[2][m][0]):
                            if (q, s) in T[i] and (m, t) in T[i + 1]: X[m][a[2][m][1][j]:a[2][m][1][j + 1], r[2][m][1][k]:r[2][m][1][k + 1]] += T[i][q, s]@T[i + 1][m, t]
                e, v = lanczos(f, v); X = un(v); D = {m: np.linalg.svd(X[m], full_matrices=False) for m in ms}; S = np.sort(np.concatenate([D[m][1] for m in ms]))[::-1]; cut = S[min(chi, int(np.searchsorted(np.cumsum(S**2) - 1, -1e-13)) + 1, len(S)) - 1]; UL, UR, sv = {}, {}, {}
                for m in ms:
                    k = int((D[m][1] >= cut).sum())
                    if k: UL[m], sv[m], UR[m] = D[m][0][:, :k], D[m][1][:k], D[m][2][:k].T
                T[i] = {(q, s): (UL[m]*(1. if right else sv[m]))[a[2][m][1][j]:a[2][m][1][j + 1]] for m in UL for j, (q, s) in enumerate(a[2][m][0])}
                T[i + 1] = {(m, t): (UR[m]*(sv[m] if right else 1.))[r[2][m][1][k]:r[2][m][1][k + 1]].T for m in UR for k, (_, t) in enumerate(r[2][m][0])}
                if right: L[i + 1] = shape(a, UL)
                else: R[i + 1] = shape(r, UR)
    psi.B = [{k: x.astype(complex) for k, x in t.items()} for t in T]; canon(psi); return psi, float(e)

# ---- predictions
def dphi(x, l, b): m = np.arange(-12, 13); return float(2*np.pi/b*(1/np.cosh(np.clip(2*np.pi*(x - (m - .5)*l)/b, -300, 300))).sum())
def phi(x, l, b): m = np.arange(-12, 13); return float(2*(np.arctan(np.tanh(np.pi*(x - (m - .5)*l)/b)) - np.arctan(np.tanh(-np.pi*(m - .5)*l/b))).sum())
def bracket(x1, x2, l, b): return math.log(2*abs(math.sin((phi(x1, l, b) - phi(x2, l, b))/2))/math.sqrt(dphi(x1, l, b)*dphi(x2, l, b)))          # curly bracket of (D.4); for x2 = 0 it is log g(x1)
def formula(d, x):                                                               # S_n without the constant at the times x (in sites), n = 1, 2, 3
    l, b, nb, x0 = d['l'], d['b'], d['nb'], d.get('extra', 0.); vac = lambda t: math.log(2*nb/math.pi*math.sin(math.pi*t/2/nb)); F = [(1 + 1/n)/12*CC for n in (1, 2, 3)]
    if d['part'] == 'strip': return np.array([[(bracket(-d['tw']*l - x0/2 - t, -d['tw']*l - x0/2, l + x0, b) + vac(t))*f for f in F] for t in x])
    return np.array([[2*(bracket(min(t, 2*l - t), 0, l, b) + vac(t))*f + (t < l)*LOGG for f in F] for t in x])
def show(d):
    S = np.array(d['S']); t = np.array(d['t'])*V; strip = d['part'] == 'strip'; L = d['l']*(1 if strip else 2); T = t/L; w = (T > .15) & (T < 1.85) if strip else (abs(T - .5) > .03) & (T > .1); side = T > (1 if strip else .5)
    dev = S - formula(d, t); c = (dev[w].max(axis=0) + dev[w].min(axis=0))/2; r = lambda x: ', '.join(f'{y:.3f}' for y in x); med = [np.median(dev[w & s], axis=0) if (w & s).any() else np.zeros(3) for s in (~side, side)]
    print(f'{d["part"]}: l = {d["l"]}, thermal length {d["b"]:.2f} sites' + (f' (extra length {d.get("extra", 0.):.2f}), tw = {d["tw"]:g} l/v' if strip else '') + f'; S_n up to {r(S.max(axis=0))}; one constant per n: {r(c)}; largest deviation {r(abs(dev - c)[w].max(axis=0))}; constants before {r(med[0])} and after {r(med[1])}; discarded weight {d["err"][-1]:.1e}')
    for i in range(len(t)): print(f'   {T[i]:.3f}', ' '.join(f'{x:.4f}' for x in S[i]), ' deviation', ' '.join(f'{x:+.3f}' for x in dev[i] - c), '' if w[i] else ' (not used)')
    X = np.linspace(.03, T[-1] + .02, 240); return dict(constant=c.tolist(), deviation=abs(dev - c)[w].max(axis=0).tolist(), before=med[0].tolist(), after=med[1].tolist(), used=w.tolist(), curve=np.c_[X, formula(d, X*L) + c].tolist())

def velocity(N):                                                                 # c v and v from the exact spectrum of a ring of N sites (total charge 0; momentum 4 pi/N by projection)
    from scipy.sparse import coo_matrix, diags; from scipy.sparse.linalg import eigsh, LinearOperator
    ix = np.arange(3**N); dig = lambda j: (ix//3**j) % 3; st = ix[sum(dig(j) for j in range(N)) % 3 == 0]; n = len(st); new = np.zeros(3**N, int); new[st] = np.arange(n); R = []
    for j in range(N):
        k = (j + 1) % N; a, b = (st//3**j) % 3, (st//3**k) % 3; R += [new[st + ((a + x) % 3 - a)*3**j + ((b - x) % 3 - b)*3**k] for x in (1, 2)]
    H = coo_matrix((-np.ones(n*len(R)), (np.concatenate(R), np.tile(np.arange(n), len(R)))), shape=(n, n)).tocsr() + diags(sum(FIELD[dig(j)] for j in range(N))[st]); T = np.argsort(new[(st*3) % 3**N + st//3**(N - 1)])
    def proj(x):
        y = 0*x + 0j
        for m in range(N): y += np.exp(4j*np.pi*m/N)*x; x = x[T]
        return y/N
    e0 = eigsh(H, k=1, which='SA', tol=1e-10)[0][0]; e1 = eigsh(LinearOperator((n, n), matvec=lambda x: (lambda y: proj(H@y) + 50*(x - y))(proj(x)), dtype=complex), k=1, which='SA', tol=1e-9, return_eigenvectors=False)[0]
    return (E0*N - e0)*6*N/math.pi, (e1 - e0)*N/(4*math.pi)

if __name__ == '__main__':
    mode = sys.argv[1]; t0 = time.time(); W3 = int(os.environ.get('PROCS', 4)); POOL = ThreadPoolExecutor(W3) if W3 > 1 else None
    if mode == 'show': show(json.load(open(sys.argv[2])))
    elif mode == 'test':
        w = np.exp(2j*np.pi/3); S1 = np.roll(np.eye(3), 1, axis=0); op = lambda o, i, n: np.kron(np.kron(np.eye(3**i), o), np.eye(3**(n - 1 - i)))
        ham = lambda n: sum(op(np.diag(FIELD), i, n) for i in range(n)) - sum((lambda x: x + x.T)(op(S1, i, n)@op(S1.T, i + 1, n)) for i in range(n - 1))
        def st(n, tau): e, Q = np.linalg.eigh(ham(n)); x = Q@(Q[0]*np.exp(-tau*(e - e[0]))); return x/np.linalg.norm(x)
        from scipy.sparse import csr_matrix; from scipy.sparse.linalg import expm_multiply
        x = expm_multiply(-1j*csr_matrix(ham(8)), np.kron(np.kron(st(3, .7), st(3, .4)), st(2, .5)).astype(complex)); TSW = 0.; big = {}
        for DT in (.05, .01):
            p = [MPS(3), MPS(3), MPS(2)]
            for y, tau in zip(p, (.7, .4, .5)): imaginary(y, tau, .01)
            psi = cast(join(*p), TYPE); evolve(psi, 1., 200, 1e-14); big[DT] = 0.
            for i1, i2 in ((3, 6), (2, 6), (1, 5), (0, 4)):
                ex = renyi(np.linalg.svd(x.reshape(3**i1, 3**(i2 - i1), -1).transpose(1, 0, 2).reshape(3**(i2 - i1), -1), compute_uv=False)**2); got = block_entropy(psi, i1, i2, 200)[0] if i1 else cut_entropy(psi.lam[i2])
                big[DT] = max(big[DT], *(abs(a - c) for a, c in zip(ex, got))); print(f'step {DT}, sites {i1}-{i2 - 1}: exact', *(f'{y:.6f}' for y in ex), ' MPS', *(f'{y:.6f}' for y in got))
        g7, e7 = ground(7, (16, 32, 32)); ex7 = np.linalg.eigvalsh(ham(7))[0]; E = {n: ground(n)[1] - E0*n for n in (40, 80)}; print(f'largest difference {big[.05]:.1e} with Trotter steps of 0.05, {big[.01]:.1e} with 0.01; ground state of 7 sites: DMRG - exact = {e7 - ex7:.1e}; -pi c v/24 from 40 and 80 sites: {(E[40] - E[80])*80:.3f} (CFT {-math.pi*CC*V/24:.3f})')
        N = np.arange(6, 11); d = np.array([velocity(x) for x in N]); ex = [np.polyfit(N**-p, y, 2)[-1] for p, y in zip((1.6, 2.), d.T)]; print(f'c v and v from rings of 6 to 10 sites: {", ".join(f"({a:.4f}, {b:.4f})" for a, b in d)}, extrapolated {ex[0]:.4f}, {ex[1]:.4f}; expected {CC*V:.4f}, {V:.4f}; {time.time() - t0:.0f} s')
    elif mode == 'length':
        l, tau, chi = int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]); hole = MPS(l); imaginary(hole, tau); cast(hole, TYPE); rows = []; evolve(hole, 1.12*l/V, chi, EPS, (), 2, lambda t: rows.append([t*V, *cut_entropy(hole.lam[l//2])]))
        r = np.array(rows); r1 = r[r[:, 0] > .93*l]; at = []
        for n in (1, 2, 3): k = r1[:, n].argmin(); q = r1[max(0, k - 5):k + 6]; c = np.polyfit(q[:, 0], q[:, n], 2); at.append(float(-c[1]/2/c[0]))
        print(f'closed hole of {l} sites, tau = {tau:g}: S_n of its half up to {", ".join(f"{x:.3f}" for x in r[:, 1:].max(axis=0))}, minimum {", ".join(f"{x:.3f}" for x in r1[:, 1:].min(axis=0))} after the length {", ".join(f"{x:.2f}" for x in at)}: extra length {", ".join(f"{x - l:.2f}" for x in at)}; {time.time() - t0:.0f} s')
        json.dump(dict(l=l, tau=tau, chi=chi, recurrence=at, extra=[x - l for x in at], err=hole.err, rows=rows), open(f'../data/potts_length_l{l}_tau{tau:g}.json', 'w'))
    else:
        l, tau, nb, chi = int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]); hole = MPS(l); imaginary(hole, tau); e = (bond_energy(hole, l//2 - 1) + bond_energy(hole, l//2))/2; b = math.sqrt(math.pi*CC*V/6/(e - E0)); bath, eb = ground(nb); cast(hole, TYPE); cast(bath, TYPE)
        print(f'thermal length {b:.3f} sites, energy of the bath {eb:.8f}, bond dimensions {max(map(size, hole.lam))}, {max(map(size, bath.lam))}; {time.time() - t0:.0f} s', flush=True); out = dict(part=mode, l=l, tau=tau, nb=nb, chi=chi, b=b, dt=DT, eps=EPS, Tsw=TSW, t=[], S=[], err=[])
        if mode == 'strip': tw, tmax = float(sys.argv[6]), float(sys.argv[7]); out.update(tw=tw, extra=json.load(open(f'../data/potts_length_l{l}_tau{tau:g}.json'))['extra'][0]); wait, T, links, name, nrec = tw*l/V - TSW/2, tmax*l/V, [l - 1], f'potts_strip_l{l}_tau{tau:g}_tw{tw:g}', 40
        else: k, nrec = int(sys.argv[6]), int(sys.argv[7]); out.update(k=k, lost=[], raw=[], one_end=[]); wait, T, links, name = -TSW/2, .95*2*l/V, [nb - 1, nb + l - 1, nb + 2*l - 1], f'potts_line_l{l}_tau{tau:g}'
        evolve(hole, wait, chi, EPS); psi = join(hole, bath) if mode == 'strip' else join(bath, hole, hole, bath); every = max(1, round((T + TSW/2)/DT/nrec))
        def rec(t):
            t1 = time.time(); t -= TSW/2
            if t*V < .06*l: return
            if mode == 'strip': S = cut_entropy(psi.lam[l])
            else: S, lost, raw = block_entropy(psi, nb, nb + 2*l, k); out['lost'].append(lost); out['raw'].append(raw); out['one_end'].append(cut_entropy(psi.lam[nb]))
            out['t'].append(t); out['S'].append(S); out['err'].append(psi.err); json.dump(out, open(f'../data/{name}.json', 'w'))
            print(f'{t*V/l:.3f}', *(f'{x:.4f}' for x in S), *([f'(not extrapolated {raw[0]:.4f}, weight {lost:.1e})'] if mode == 'line' else []), f'discarded {psi.err:.1e}; bond dimension {size(psi.lam[links[0] + 1])} at the link, largest {max(map(size, psi.lam))}; {t1 - t0:.0f} + {time.time() - t1:.0f} s', flush=True)
        evolve(psi, T + TSW/2, chi, EPS, links, every, rec); out['comparison'] = show(out); out['seconds'] = round(time.time() - t0); json.dump(out, open(f'../data/{name}.json', 'w'))

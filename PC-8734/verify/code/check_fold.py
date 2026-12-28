"""Theorem 2 and its proof ("cut and fold"), for free fermions (c = 1).

The hole is a ring of L sites at half filling in the state exp(-(beta/4-1/2)H)|dimers>.  The strip that prepares it is cut out over y sites around the link, and its two ends are folded.
On the lattice a folded end adds to d rho/d tau = -{H, rho} the term (c rho c^+ + c^+ rho c)/2 at the last site.  Then rho = det(X) exp(c^+ log(Y X^-1) c) with
X' = hX + PY/2, Y' = -hY + PX/2 (P: projector on the two end sites), and the partition function is det(X+Y).
inequality: rho_I <= C pi_I on the sites I outside the cut.  The smallest possible C is ||K K^+|| Z_fold / Z(L), and K K^+ is the folded state of the y sites; the proof uses
            ||K K^+|| <= Z(2y)^(1/2).  For L = 24 the smallest C is also computed directly, as the largest eigenvalue of pi^(-1/2) rho pi^(-1/2), with 700 digits.
            The same for the constant C' of Step 6 (n = 2, 3): Tr_Q E_Q|psi><psi| <= C' pi with E_Q = exp(eta K_Q), eta = (n-1)/2n and the lattice form K_Q of -log tau (E_I drops out); C' = ||K^+ E_Q K|| Z_fold/Z(L).
bounds:     the hole is left alone for the time t_w and opened for the time t; A = {|x| < t/2} at the time t_w + t/2 in the closed hole.  Lower bound of Step 3, S_n(pi_A) - n/(n-1) log C, with a cut
            of y about beta/2 sites opposite to the link, as long as A is out of its reach; lower bound (2.15a) of Step 6 for later times; upper bound (2.14) of Step 5, for A and for its complement G;
            actual S_n(A), and S_n(R_t) for the hole that is joined to an infinite line.  Free fermions move on light rays, so for them the cut can be made at the link at all times (y about t_w);
            this bound is recorded, too (lower_link), and the formula for S_n(R_t) is that of the strip folded there.
late:       the lower bound (2.15a) of Step 6 as a function of the waiting time, against its leading terms in (2.15b).
old:        (2.15): log F + (n-1) S_n(tau) for G after the Page time grows with t_w as 2 s t_w (n-1)^2/(n(2n-1)).
eternal:    Remark (iv) of Section 2.3.  Thermofield double of two rings, each opened to a line of its own; S_n of both radiations against twice the formula for one hole, for t <= L - 2 t_w.
            Mode k of the rings holds one particle in the orbital (f_k^(1/2) u_k, (1-f_k)^(1/2) u_k); ring 2 and its bath are particle-hole transformed (one-particle Hamiltonian -h).
thermal:    (5.3) in Theorem 8 for one opening.  The thermal state omega of a ring, restricted to l sites: S_m, m = 2, 3, 4, is a concave function of l (even l), so it lies above the straight line
            between its values at 0 and L; the distance from this line is at most (1+1/m)/6 log(beta) + const and does not depend on L.  The proof: omega_Y <= C pi_Y (Lemma 1 for the thermofield double).
mixed:      (2.4) for a hole that starts in the thermal state: S_n of the radiation and of the hole that is left (from check_mixed_strip.py 400 20 420 cross) against S_n of t and of L-t sites of the closed ring
            plus the logarithm in (2.4).

Usage: python3 check_fold.py inequality | thermal | mixed | bounds L beta t_w | late L beta | old L beta | eternal L beta t_w
       writes ../data/fold_inequality.json, fold_thermal.json, fold_mixed.json, fold_bounds_L<L>_b<beta>_tw<t_w>.json, fold_late_L<L>_b<beta>.json, fold_old_L<L>_b<beta>.json,
       fold_eternal_L<L>_b<beta>_tw<t_w>.json
"""
import json, math, sys, time
import numpy as np
from scipy.linalg import eigh_tridiagonal, eigvalsh, qr
from scipy.optimize import brentq

def hop(n, ring):
    h = np.zeros((n, n)); i = np.arange(n - 1); h[i, i + 1] = h[i + 1, i] = -.5
    if ring: h[0, -1] = h[-1, 0] = -.5*(1 if (n//2) % 2 else -1)                 # closed shell at half filling
    return h
def dimers(n): D = np.zeros((n, n//2)); j = np.arange(n//2); D[2*j, j] = D[2*j + 1, j] = 2**-.5; return D
def expm(h, s): e, v = np.linalg.eigh(h); return (v*np.exp(s*e))@v.T
def pure(n, tau, ring=True):                                                      # correlation matrix and log of the squared norm of exp(-tau H)|dimers>
    q, r = np.linalg.qr(expm(hop(n, ring), -tau)@dimers(n)); return q@q.T, 2*np.log(abs(np.diag(r))).sum()
def folded(h, tau, D=None, last=-1):                                              # correlation matrix and log of the partition function of a piece with two folded ends (sites 0 and last); D: state at tau = 0 (default: dimers)
    n = len(h); P = np.zeros((n, n)); P[0, 0] = P[last, last] = .5; D = dimers(n)@dimers(n).T if D is None else D
    XY = expm(np.block([[h, P], [P, -h]]), tau)@np.vstack([np.eye(n) - D, D]); W = XY[:n] + XY[n:]
    G = np.linalg.solve(W.T, XY[n:].T).T; return (G + G.T)/2, np.linalg.slogdet(W)[1]
def constants(L, beta, y):                                                        # log C with the exact norm, and with Z(2y)^(1/2)
    tau = beta/4 - .5; G, z = folded(hop(y, False), tau); g = np.linalg.eigvalsh(G); rest = folded(hop(L - y, False), tau)[1] - pure(L, tau)[1]
    return z + np.log(np.maximum(g, 1 - g)).sum() + rest, .5*pure(2*y, tau)[1] + rest
def thermal_fold(L, beta):                                                        # Lemma 1 for the thermal state omega of a ring, the reduced state of a thermofield double (second ring traced out: start from 1/2)
    y, tau, half = 4*math.ceil(beta/8), beta/2, lambda n: np.eye(n)/2; Z = lambda n: np.log(np.cosh(tau*np.linalg.eigvalsh(hop(n, True)))).sum(); h2 = np.zeros((2*y, 2*y)); h2[:y, :y] = hop(y, False)
    G, z = folded(h2, tau, np.block([[half(y), half(y)], [half(y), half(y)]]), y - 1); g = np.linalg.eigvalsh(G)                                     # K K^+ on the cut pieces of both rings, which start maximally entangled
    P, zf = folded(hop(L - y, False), tau, half(L - y)); rest = zf - Z(L); e, v = np.linalg.eigh(hop(L, True)); W = (v/(1 + np.exp(beta*e)))@v.T; s = math.pi/(6*beta); rows = []; direct = None
    if beta <= 8:                                                                 # smallest C (for larger beta double precision is not enough), from the largest eigenvalue of pi^(-1/2) omega pi^(-1/2)
        p, V = np.linalg.eigh(P); o, U = np.linalg.eigh(W[:L - y, :L - y]); M = (V*np.sqrt((1 - p)/p)).T@(U*np.sqrt(o/(1 - o))); direct = float(np.log1p(-o).sum() - np.log1p(-p).sum() + np.log(np.maximum(np.linalg.eigvalsh(M@M.T), 1)).sum())
    for l in sorted({2*round(x/2) for x in (beta, 2*beta, L/4, L/2, 3*L/4, L - 2*beta, L - beta)}):
        a = (L - y - l)//2; p, o = eigvalsh(P[a:a + l, a:a + l]), eigvalsh(W[:l, :l]); f = lambda m: (1 + 1/m)/2*(2*s*l + math.log(beta)/3); rows.append(dict(l=l, difference=[renyi(o, m) - renyi(p, m) for m in (1, 2, 3)], constant=[renyi(p, m) - f(m) for m in (1, 2, 3)]))
    return dict(L=L, beta=beta, y=y, direct=direct, norm=z + np.log(np.maximum(g, 1 - g)).sum() + rest, bound=.5*Z(2*y) + rest, rows=rows)
def local(l, beta):                                                               # lattice form of -log tau for l sites, without its constant: every bond has its local inverse temperature
    x = np.arange(1, l); K = np.zeros((l, l)); K[x - 1, x] = K[x, x - 1] = -beta*np.sinh(math.pi*x/beta)*np.sinh(math.pi*(l - x)/beta)/np.sinh(math.pi*l/beta); return K
def weighted(L, beta, y, eta):                                                    # log C' of Step 6
    tau = beta/4 - .5; G, z = folded(hop(y, False), tau); w, v = np.linalg.eigh(G); r = (v*np.sqrt(w/(1 - w)))@v.T
    return z + np.log1p(-w).sum() + np.log(np.maximum(eigvalsh(r@expm(local(y, beta), eta)@r), 1)).sum() + folded(hop(L - y, False), tau)[1] - pure(L, tau)[1]
def renyi(x, n):
    x = np.clip(x, 1e-15, 1 - 1e-15); return float(-(x*np.log(x) + (1 - x)*np.log1p(-x)).sum()) if n == 1 else float(np.log(x**n + (1 - x)**n).sum()/(1 - n))

def shrink(R, T, tw, beta, n):                                                    # (2.15a) as a lower bound on S_n(A).  R: state of G, from its left to its right end; T: thermal state of the ring
    m, p = len(R), int(round(tw + beta/2)); cut = [0] + [int(round(q)) for q in (tw - beta/4, tw + beta/4) if 1 < q < p - 1] + [p]; E = np.eye(m, dtype=complex); c = 0
    if 2*p >= m: return -math.inf
    for i, j in zip(cut[:-1], cut[1:]):                                           # omega = product of (thermal state)^((n-1)/2n) over the pieces of P, the same at both ends; log Tr omega^n' and the normalization
        q, Q = np.linalg.eigh(T[:j - i, :j - i]); q = np.clip(q, 1e-13, 1 - 1e-13); c += (2*np.log(q**.5 + (1 - q)**.5) - np.log(1 - q)).sum()
        for k in (i, m - j): E[k:k + j - i, k:k + j - i] = (Q*((1 - q)/q)**((n - 1)/(2*n)))@Q.T
    D = np.eye(m) + R@(E - np.eye(m)); x = np.linalg.eigvals(np.linalg.solve(D, R@E)[p:m - p, p:m - p]).real
    return renyi(x, n) - n/(n - 1)*float(np.linalg.slogdet(D)[1]) - float(c)

def eternal(L, beta, tw):
    half = L//2; Hr = hop(L, True); eh, Qh = np.linalg.eigh(Hr); f = 1/(1 + np.exp(beta*eh)); Nb = 2*(L + 20); hole = np.arange(L) + Nb//2; bath = np.r_[np.arange(Nb//2), np.arange(Nb//2) + Nb//2 + L]
    chain = lambda n: eigh_tridiagonal(np.zeros(n), -.5*np.ones(n - 1)); Qb = chain(Nb)[1]; e, Q = chain(L + Nb); order = np.r_[np.arange(half, L), np.arange(half)]; sg = np.ones(L); sg[half:] = -np.sign(Hr[0, -1]); rows = []
    ring = [((Qh*np.exp(-1j*z*tw*eh))*np.sqrt(p))[order]*sg[:, None] for z, p in ((1, f), (-1, 1 - f))]; sea = [Q[bath].T@Qb[:, :Nb//2], Q[bath].T@Qb[:, Nb//2:]]
    for t in 2*np.round(np.arange(1, 20)/40*L).astype(int):
        if t > L - 2*tw: break
        U = [Q[hole]*np.exp(-1j*z*e*t) for z in (1, -1)]; X = np.vstack([U[i]@(Q[hole].T@ring[i]) for i in (0, 1)]); G = X @ X.conj().T
        for i in (0, 1): Y = U[i]@sea[i]; G[i*L:(i + 1)*L, i*L:(i + 1)*L] += Y @ Y.conj().T
        x = eigvalsh((G + G.conj().T)/2); rows.append(dict(t=int(t), S=[renyi(x, n) for n in (1, 2, 3)]))
    return rows

def direct(L, beta, y, digits=700, eta=0):                                        # largest eigenvalue of pi^(-1/2) rho pi^(-1/2) with mpmath; eta > 0: with the weight E_Q of Step 6
    import mpmath as mp
    mp.mp.dps = digits; tau = mp.mpf(beta)/4 - mp.mpf(1)/2; M = L - y; half = mp.mpf(1)/2; one = mp.eye
    A = lambda m: mp.matrix([[mp.mpf(float(x)) for x in r] for r in m]); pick = lambda m, a, b: mp.matrix([[m[i, j] for j in b] for i in a])
    def flow(h, V, tau=tau):                                                      # exp(tau h) V by the Taylor series; h is sparse
        nz = [[(j, mp.mpf(float(h[i, j]))) for j in np.flatnonzero(h[i])] for i in range(len(h))]; T, S, k = V.copy(), V.copy(), 0
        while True:
            k += 1; T = mp.matrix([[tau*mp.fsum(a*T[j, c] for j, a in r)/k for c in range(V.cols)] for r in nz]); S += T
            if max(abs(x) for x in T) < mp.mpf(10)**(-digits - 5): return S
    F = flow(-hop(L, True), A(np.sign(dimers(L)))); N = F.T*F; I = range(y, L); weight = 0
    if eta: E = np.zeros((L, L)); E[:y, :y] = local(y, beta); F = flow(E, F, mp.mpf(eta)/2); weight = mp.log(mp.det(F.T*F)) - mp.log(mp.det(N)); N = F.T*F    # E_Q^(1/2) acts on the filled orbitals
    G = pick(F*N**-1*F.T, I, I)
    P = np.zeros((M, M)); P[0, 0] = P[-1, -1] = .5; h = hop(M, False); D = dimers(M)@dimers(M).T; D = np.round(2*D)/2
    XY = flow(np.block([[h, P], [P, -h]]), A(np.vstack([np.eye(M) - D, D]))); X, Y = pick(XY, range(M), range(M)), pick(XY, range(M, 2*M), range(M)); W = X + Y; Gp = Y*W**-1; Gp = (Gp + Gp.T)*half
    eta = mp.mpf(10)**(-digits//5); G = (G + G.T)*half*(1 - eta) + one(M)*eta/2          # some modes of rho_I are exactly full or empty
    R, Rp = G*(one(M) - G)**-1, Gp*(one(M) - Gp)**-1; C = mp.cholesky((Rp + Rp.T)*half); Ci = C**-1; T = Ci*R*Ci.T; ev = mp.eigsy((T + T.T)*half, eigvals_only=True)
    return float(weight + mp.log(mp.det(one(M) - G)) - mp.log(mp.det(one(M) - Gp)) + mp.fsum(mp.log(x) for x in ev if x > 1))

if __name__ == '__main__':
    mode = sys.argv[1]; t0 = time.time()
    if mode == 'inequality':
        rows = []
        for L, beta, y in ((24, 8, 8), (48, 8, 8), (48, 8, 16), (128, 8, 8), (128, 16, 16), (256, 32, 32), (400, 64, 64), (128, 16, 8), (256, 32, 16), (400, 64, 32)):
            a, b = constants(L, beta, y); rows.append(dict(L=L, beta=beta, y=y, exact=a, bound=b)); print(f'L = {L}, beta = {beta}, y = {y}: smallest log C {a:.4f}, with Z(2y)^(1/2) {b:.4f}', flush=True)
        d = direct(24, 8, 8); print(f'L = 24, beta = 8, y = 8: largest eigenvalue of pi^(-1/2) rho pi^(-1/2), log: {d:.4f}'); f = lambda k, b: next(r[k] for r in rows if r['beta'] == b == r['y'] and r['L'] > 2*b)
        step6 = [dict(n=n, direct=direct(24, 8, 8, eta=(n - 1)/(2*n)), formula=weighted(24, 8, 8, (n - 1)/(2*n))) for n in (2, 3)]; print('constant of Step 6: ' + '; '.join(f'n = {q["n"]}: log C\' {q["direct"]:.6f}, formula {q["formula"]:.6f}' for q in step6)); assert all(abs(q['direct'] - q['formula']) < 1e-6 for q in step6)
        inc = [f('bound', 2*b) - f('bound', b) for b in (8, 16, 32)]; print('growth of the bound when beta is doubled: ' + ', '.join(f'{x:.4f}' for x in inc) + f' (expected (log 2)/4 = {math.log(2)/4:.4f})')
        json.dump(dict(rows=rows, direct=dict(L=24, beta=8, y=8, logC=d), step6=step6, growth=inc), open('../data/fold_inequality.json', 'w'), indent=0)
    elif mode == 'thermal':
        out = []
        for L, beta, step in ((60, 6, 2), (200, 10, 2), (400, 10, 4), (400, 20, 4), (800, 20, 20), (400, 40, 4), (800, 40, 20)):
            e, v = np.linalg.eigh(hop(L, True)); G = (v/(1 + np.exp(beta*e)))@v.T; l = np.arange(0, L + 1, step); S = np.array([[0.]*3] + [[renyi(eigvalsh(G[:k, :k]), m) for m in (2, 3, 4)] for k in l[1:]])
            line = S - np.outer(l/L, S[-1]); out.append(dict(L=L, beta=beta, second_difference=float((S[2:] - 2*S[1:-1] + S[:-2]).max()), below=float(line.min()), above=line.max(0).tolist(), ring=S[-1].tolist(), formula=[(1 + 1/m)*math.pi*L/(6*beta) for m in (2, 3, 4)]))
            q = out[-1]; print(f'thermal, L = {L}, beta = {beta}: S_2, S_3, S_4 of the ring ' + ', '.join(f'{v:.3f}' for v in q['ring']) + ' (formula ' + ', '.join(f'{v:.3f}' for v in q['formula']) + f'); largest second difference in l {q["second_difference"]:.1e}; above the straight line by '
                  + f'at least {q["below"]:.0e} and at most ' + ', '.join(f'{v:.3f}' for v in q['above']), flush=True)
        fold = [thermal_fold(L, beta) for beta, L in ((8, 80), (16, 160), (32, 320), (16, 320), (16, 640), (64, 640))]
        for q in fold:
            d, k = np.array([r['difference'] for r in q['rows']]), np.array([r['constant'] for r in q['rows']]); assert all((d[:, m - 1] >= -m/(m - 1)*q['bound']).all() for m in (2, 3)) and q['norm'] <= q['bound'] and (q['direct'] is None or q['direct'] <= q['norm'] + 1e-9)
            print(f'Lemma 1 for the thermal state, L = {q["L"]}, beta = {q["beta"]}, cut of {q["y"]} sites: log C ' + (f'at least {q["direct"]:.4f}, ' if q['direct'] else '') + f'with the norm of X {q["norm"]:.4f}, with Z(2y)^(1/2) {q["bound"]:.4f}; beta <= l <= L - beta, m = 1, 2, 3: S_m(omega_Y) - S_m(pi_Y) from '
                  + ', '.join(f'{v:.4f}' for v in d.min(0)) + ' to ' + ', '.join(f'{v:.4f}' for v in d.max(0)) + '; S_m(pi_Y) - (1+1/m)/2 [2sl + (1/3)log beta] from ' + ', '.join(f'{v:.3f}' for v in k.min(0)) + ' to ' + ', '.join(f'{v:.3f}' for v in k.max(0)), flush=True)
        json.dump(dict(ring=out, lemma1=fold), open('../data/fold_thermal.json', 'w'), indent=0); print(f'{time.time()-t0:.0f} s')
    elif mode == 'mixed':
        d = json.load(open('../data/mixed_cross_L400_b20.json')); L = d['Ns']; e, v = np.linalg.eigh(hop(L, True)); G = (v/(1 + np.exp(d['beta']*e)))@v.T; out = []
        for r in d['rows']:
            t = int(r[0]); p = [[renyi(eigvalsh(G[:k, :k]), n) + (1 + 1/n)/6*math.log(t) for n in (1, 2, 3)] for k in (t, L - t)]; out.append(dict(t=t, R=[r[4 + n] - p[0][n - 1] for n in (1, 2, 3)], B=[r[n] - p[1][n - 1] for n in (1, 2, 3)]))
            print(f'mixed, L = {L}, t = {t}: S_n minus (S_n of the closed ring + logarithm), n = 1, 2, 3: radiation ' + ', '.join(f'{x:.3f}' for x in out[-1]['R']) + '; hole ' + ', '.join(f'{x:.3f}' for x in out[-1]['B']))
        json.dump(out, open('../data/fold_mixed.json', 'w'), indent=0)
    elif mode == 'eternal':
        L, beta, tw = int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]); rows = eternal(L, beta, tw); t = np.array([q['t'] for q in rows]); k = math.pi/beta
        lm = np.log(t) - .5*np.logaddexp(-2*np.log(np.sinh(k*t)/k), -2*np.log(np.cosh(k*(L - t - 2*tw))/k)); S = np.array([q['S'] for q in rows]); d = S - np.outer(lm, [(1 + 1/n)/3 for n in (1, 2, 3)]); med = (d.max(0) + d.min(0))/2
        out = dict(L=L, beta=beta, tw=tw, S0_half=2*math.pi*L/(6*beta), rows=rows, constants=med.tolist(), deviation=abs(d - med).max(0).tolist()); json.dump(out, open(f'../data/fold_eternal_L{L}_b{sys.argv[3]}_tw{sys.argv[4]}.json', 'w'), indent=0)
        print(f'eternal, L = {L}, beta = {beta:g}, t_w = {tw:g}: half of the entropy of both holes {out["S0_half"]:.1f}; largest S_n(R) ' + ', '.join(f'{v:.2f}' for v in S.max(0)) + '; constants ' + ', '.join(f'{v:.2f}' for v in med) + '; largest deviation ' + ', '.join(f'{v:.3f}' for v in out['deviation']) + f'; {time.time()-t0:.0f} s')
    else:
        L, beta = int(sys.argv[2]), float(sys.argv[3]); s = math.pi/(6*beta); tau = beta/4 - .5; Hr = hop(L, True); eh, Qh = np.linalg.eigh(Hr); G, _ = pure(L, tau); half = L//2
        b = brentq(lambda b: (eh/(1 + np.exp(b*eh))).sum() - (Hr*G).sum(), beta/3, 3*beta); Gt = (Qh/(1 + np.exp(b*eh)))@Qh.T; ev = lambda t: (Qh*np.exp(-1j*t*eh))@Qh.T      # thermal state with the energy of the hole
        A = lambda t: np.arange(half - t//2, half + t//2); C = lambda t: np.r_[np.arange(half - t//2), np.arange(half + t//2, L)]                                              # the link is between the sites L/2-1 and L/2
        def holder(r, reg, n):                                                    # log F, S_n(tau), the bound (2.14)
            R, T = r[np.ix_(reg, reg)], Gt[np.ix_(reg, reg)]; one = np.eye(len(reg)); lF = np.linalg.slogdet((one - R)@np.linalg.matrix_power(one - T, n - 1) + R @ np.linalg.matrix_power(T, n - 1))[1]
            St = renyi(eigvalsh(T), n); return float(lF), St, float(-n/(n - 1)*lF - (n - 1)*St)
        def late(r, t, tw, n):
            c = C(t); c = np.r_[c[half - t//2:], c[:half - t//2]]; g = np.r_[np.ones(half - t//2), np.full(half - t//2, -np.sign(Hr[0, -1]))]; return shrink(r[np.ix_(c, c)]*np.outer(g, g), Gt, tw, beta, n)
    if mode == 'late':
        rows = []; t = 2*round(L/4)
        for tw in beta*np.array([0, .5, 1, 2, 3, 4, 5, 6]):
            U = ev(tw + t/2); r = U@G @ U.conj().T; b = [late(r, t, tw, n) for n in (2, 3)]
            if min(b) == -math.inf: break
            rows.append(dict(tw=float(tw), S=[renyi(eigvalsh(r[np.ix_(A(t), A(t))]), n) for n in (2, 3)], bound=b, leading=[(1 + 1/n)*s*(L - t - 2*tw) - (4 + (n*n + 1)/(n*(n + 1)))*s*tw for n in (2, 3)]))
        B = np.array([q['bound'] for q in rows]); W = np.array([q['tw'] for q in rows]); slope = (np.diff(B, axis=0)/np.diff(W)[:, None]/s).tolist(); want = [-2*(1 + 1/n) - 4 - (n*n + 1)/(n*(n + 1)) for n in (2, 3)]
        print(f'late, L = {L}, beta = {beta:g}, t = {t}: t_w/beta = ' + ', '.join(f'{w/beta:g}' for w in W) + '; ' + '; '.join(f'S_{n}(A) ' + ', '.join(f'{q["S"][n - 2]:.2f}' for q in rows) + ' and its lower bound ' + ', '.join(f'{q["bound"][n - 2]:.2f}' for q in rows) for n in (2, 3))
              + '; growth of the bound with t_w in units of s, last steps: ' + '; '.join(', '.join(f'{v[i]:.3f}' for v in slope[-3:]) + f' (predicted {want[i]:.3f})' for i in (0, 1)) + f'; {time.time()-t0:.0f} s')
        json.dump(dict(L=L, beta=beta, t=t, rows=rows, slope=slope, predicted=want), open(f'../data/fold_late_L{L}_b{sys.argv[3]}.json', 'w'), indent=0)
    if mode == 'bounds':
        tw = float(sys.argv[4]); y = max(4*int(tw/4), 4); J = np.arange(half - y//2, half + y//2); I = np.r_[np.arange(half + y//2, L), np.arange(half - y//2)]
        logC = constants(L, beta, y); Gf = np.zeros((L, L)); Gf[np.ix_(I, I)] = folded(Hr[np.ix_(I, I)], tau)[0]; Gf[np.ix_(J, J)] = pure(y, tau, False)[0]                    # any state of low energy on the sites that are cut out
        z = 4*math.ceil(beta/8); far = np.r_[np.arange(L - z//2, L), np.arange(z//2)]; near = np.arange(z//2, L - z//2); logF = constants(L, beta, z)[1]; Go = np.zeros((L, L))   # the cut opposite to the link
        Go[np.ix_(near, near)] = folded(Hr[np.ix_(near, near)], tau)[0]; Go[np.ix_(far, far)] = pure(z, tau, False)[0]; t1 = half - tw - z/2 - beta/4
        ts = 2*np.round(np.arange(1, 20)/40*L).astype(int); rows = []
        Nb = 2*(L + 20); hole = np.arange(L) + Nb//2; bath = np.r_[np.arange(Nb//2), np.arange(Nb//2) + Nb//2 + L]; chain = lambda n: eigh_tridiagonal(np.zeros(n), -.5*np.ones(n - 1))
        eb, Qb = chain(Nb); e, Q = chain(L + Nb); order = np.r_[np.arange(half, L), np.arange(half)]   # the ring is cut at the link and put between the two halves of the line
        psi = np.linalg.qr(expm(Hr, -tau)@dimers(L))[0]; psi = ((Qh*np.exp(-1j*tw*eh))@(Qh.T@psi))[order]; psi[half:] *= -np.sign(Hr[0, -1])                                # gauge the sign of the closing bond away
        coef = np.concatenate([Q[hole].T@psi, Q[bath].T@Qb[:, :Nb//2]], axis=1)
        for t in ts:
            U = ev(tw + t/2); r, p = U@G @ U.conj().T, U@Gf @ U.conj().T; a, c = A(t), C(t); ra, pa = eigvalsh(r[np.ix_(a, a)]), eigvalsh(p[np.ix_(a, a)]); X = (Q[hole]*np.exp(-1j*e*t))@coef; rb = eigvalsh(X @ X.conj().T)
            po = eigvalsh((U@Go @ U.conj().T)[np.ix_(a, a)])
            rows.append(dict(t=int(t), S_A=[renyi(ra, n) for n in (1, 2, 3)], S_R=[renyi(rb, n) for n in (1, 2, 3)], S_fold=[renyi(pa, n) for n in (1, 2, 3)], lower_link=[renyi(pa, n) - n/(n - 1)*logC[1] for n in (2, 3)],
                             lower=[renyi(po, n) - n/(n - 1)*logF if t <= t1 else late(r, int(t), tw, n) for n in (2, 3)], upper=[min(holder(r, g, n)[2] for g in (a, c)) for n in (2, 3)]))
        f = lambda k, i: np.array([q[k][i] for q in rows]); x = ts/L
        QB = lambda t: math.log(beta/math.pi*math.sinh(math.pi*t/beta)); QR = lambda t: math.log(beta/math.pi*math.cosh(math.pi*(L - t - 2*tw)/beta)); lm = np.array([-.5*np.logaddexp(-2*QB(t), -2*QR(t)) for t in ts])
        dev = np.array([[q['S_R'][n - 1] - (1 + 1/n)/2*(lm[i] + math.log(q['t']))/3 for n in (1, 2, 3)] for i, q in enumerate(rows)]); med = (dev.max(0) + dev.min(0))/2
        early = ts <= t1; gap = lambda k, n, w: float((f('S_A', n - 1) - f(k, n - 2))[w].max())
        out = dict(L=L, beta=beta, tw=tw, y=y, logC=logC, y_opposite=z, logC_opposite=logF, t1=t1, S0_half=s*L, rows=rows, constants=med.tolist(), deviation=abs(dev - med).max(0).tolist(),
                   below=[gap('lower', n, early) for n in (2, 3)], below_late=[gap('lower', n, (~early) & np.isfinite(f('lower', 0))) for n in (2, 3)], below_link=[gap('lower_link', n, early | ~early) for n in (2, 3)], above=[float((f('upper', n - 2) - f('S_A', n - 1)).max()) for n in (2, 3)],
                   violation=[float(max((f('lower', n - 2) - f('S_A', n - 1)).max(), (f('lower_link', n - 2) - f('S_A', n - 1)).max(), (f('S_A', n - 1) - f('upper', n - 2)).max())) for n in (2, 3)])
        print(f'bounds, L = {L}, beta = {beta:g}, t_w = {tw:g}: S_0/2 = {s*L:.1f}; cut of {z} sites opposite to the link: log C = {logF:.3f}, used for t <= {t1:g}; cut of {y} sites at the link: log C = {logC[1]:.3f} (exact norm {logC[0]:.3f}); largest S_n(A) for n = 1, 2, 3: ' + ', '.join(f'{f("S_A", i).max():.2f}' for i in range(3)) + '; largest S_n(R): '
              + ', '.join(f'{f("S_R", i).max():.2f}' for i in range(3)) + '; the lower bounds for n = 2, 3 are below S_n(A) by at most ' + ', '.join(f'{v:.2f}' for v in out['below']) + ' (Step 3), ' + ', '.join(f'{v:.2f}' for v in out['below_late']) + ' (Step 6), ' + ', '.join(f'{v:.2f}' for v in out['below_link']) + ' (cut at the link), the upper bounds above it by at most ' + ', '.join(f'{v:.2f}' for v in out['above'])
              + f'; largest violation {max(out["violation"]):.1e}; S_n(R) minus formula with the loss 4 s t_w: constants ' + ', '.join(f'{v:.2f}' for v in med) + ', largest deviation ' + ', '.join(f'{v:.3f}' for v in out['deviation']) + f'; {time.time()-t0:.0f} s')
        for q in rows: q['lower'] = [v if math.isfinite(v) else None for v in q['lower']]
        json.dump(out, open(f'../data/fold_bounds_L{L}_b{sys.argv[3]}_tw{sys.argv[4]}.json', 'w'), indent=0)
    if mode == 'old':
        rows = []; t = 2*round(.3*L)                                              # t = 0.6 L, and waiting times up to (L-t)/2
        for tw in np.arange(1, 5)*beta:
            if 2*tw > L - t: break
            U = ev(tw + t/2); r = U@G @ U.conj().T; q = [holder(r, C(t), n) for n in (2, 3)]; rows.append(dict(tw=float(tw), gain=[q[i][0] + (n - 1)*q[i][1] for i, n in enumerate((2, 3))], S=[renyi(eigvalsh(r[np.ix_(C(t), C(t))]), n) for n in (2, 3)], S_tau=[v[1] for v in q]))
        g = np.array([v['gain'] for v in rows]); slope = np.diff(g, axis=0)/beta; want = [2*s*(n - 1)**2/(n*(2*n - 1)) for n in (2, 3)]
        print(f'old, L = {L}, beta = {beta:g}, t = {t}: log F + (n-1) S_n(tau) for t_w = beta, 2 beta, ...: n = 2: ' + ', '.join(f'{v:.4f}' for v in g[:, 0]) + '; n = 3: ' + ', '.join(f'{v:.4f}' for v in g[:, 1]) + '; growth per time ' + ', '.join(f'{v:.5f}' for v in slope[-1]) + ' (predicted ' + ', '.join(f'{v:.5f}' for v in want) + ')'
              + '; S_n(tau) - S_n(G): ' + '; '.join(', '.join(f'{v["S_tau"][i] - v["S"][i]:.2f}' for v in rows) for i in range(2)) + f'; {time.time()-t0:.0f} s')
        json.dump(dict(L=L, beta=beta, t=t, rows=rows, slope=slope.tolist(), predicted=want), open(f'../data/fold_old_L{L}_b{sys.argv[3]}.json', 'w'), indent=0)

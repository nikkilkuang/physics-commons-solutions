"""Theorem 3 for free fermions (c = 1) with literal slits, at every L/beta, and without any fitted constant.

In check_joined.py the joints are switched on smoothly, and the constants C_n are fitted.  Here every joint is the slit of rule (R3): the state after the joining is
    exp(-eps H_joined) exp(+eps H_cut) |state of the separate pieces>,
where an interval of l sites is in the state exp(-(beta/4-1/2) H)|dimers> and a half-line in its ground state.  The bath is a chain of finite length o.
The CFT gives
    S_n(R_t) = -(1+1/n)/12 * log(Q_B^-2 + Q_R^-2) + K_n        (Q_B, Q_R in units of the lattice spacing; phi_n = -(1+1/n)/12 log(1-chi) for free fermions).
K_n is the constant in the entropy S_n = (1+1/n)/6 log l + K_n of l sites in the ground state of the infinite chain, computed below.  So nothing is fitted.
  two:  bath | L/2 | L/2 | bath, Theorem 3.  Q_B^-2 + Q_R^-2 = [2 t g(min{t,L-t})/eps]^-2 at every time, also at t = L/2, and g belongs to the length L/2.
  one:  bath | L | bath, remark (ii).  Q_B = 2 t g(L-t)/eps, Q_R = 2 t g(t)/eps, and g belongs to the length L.
g = y/y'^(1/2) = sn/(a dn^(1/2)) with the Jacobi functions of the rectangle, exact for every L/beta.
  rule: the last sentence of rule (R3).  Two half-lines in their ground states are joined by a slit, or smoothly during the time 2 eps or 4 eps.  Compared are the entropies S_m,
        m = 1/4 ... 3, of a region of 120 sites that contains one of the two pulses.  The rule says that they differ by a number of order c(1+1/m).

Usage: python3 check_slits.py {two|one} L beta eps      writes ../data/slits_<mode>_L<L>_b<beta>_e<eps>.json
       python3 check_slits.py rule                      writes ../data/slits_rule.json
"""
import json, sys, time
import numpy as np, mpmath as mp
from scipy.linalg import eigh_tridiagonal, eigvalsh, qr, toeplitz
mp.mp.dps = 60

chain = lambda n, cut=(): eigh_tridiagonal(np.zeros(n), np.where(np.isin(np.arange(n - 1), list(cut)), 0., -.5))
def renyi(q):
    q = np.clip(q, 1e-15, 1 - 1e-15)
    return np.array([-(q*np.log(q) + (1 - q)*np.log1p(-q)).sum()] + [np.log(q**n + (1 - q)**n).sum()/(1 - n) for n in (2, 3)])
F = np.array([(1 + 1/n)/6 for n in (1, 2, 3)])

def constant(l=800):
    """K_n from blocks of l and l-1 sites of the infinite chain at half filling (the mean removes the alternating part of the lattice corrections)"""
    r = np.arange(l); c = np.where(r == 0, .5, np.sin(np.pi*r/2)/(np.pi*np.where(r == 0, 1, r))); C = toeplitz(c)
    return sum(renyi(eigvalsh(C[:m, :m])) - F*np.log(m) for m in (l, l - 1))/2

def g_of(length, beta):
    """solution of Hill's equation at the distance x from an end of the rectangle length x beta/2: g = y/sqrt(y'), y = sn/(a cn)"""
    m = mp.mfrom(q=mp.exp(-mp.pi*beta/(4*mp.mpf(length)))); a = mp.ellipk(m)/length
    return lambda x: float(mp.ellipfun('sn', a*mp.mpf(x), m=m)/(a*mp.sqrt(mp.ellipfun('dn', a*mp.mpf(x), m=m))))

def interval(n, tau):
    """occupied modes of exp(-tau H)|dimers> on n sites; the state is the graph of a map G from the negative to the positive energies, which keeps full accuracy for every tau"""
    e, Q = chain(n); h = n//2; D = np.zeros((n, h)); D[np.arange(0, n, 2), np.arange(h)] = D[np.arange(1, n, 2), np.arange(h)] = 2**-.5
    A = Q.T@D; G = np.linalg.solve(A[:h].T, A[h:].T).T*np.exp(-tau*(e[h:, None] - e[None, :h]))
    return qr(Q @ np.vstack([np.eye(h), G]), mode='economic')[0]

def run(mode, L, beta, eps, fractions=(.05, .1, .2, .3, .4, .45, .48, .5, .52, .55, .6, .7, .8, .9, .95)):
    lengths = [L//2, L//2] if mode == 'two' else [L]; o = L + 60; blocks = [chain(o)[1][:, :o//2]] + [interval(l, beta/4 - .5 - eps) for l in lengths] + [chain(o)[1][:, :o//2]]
    N = sum(b.shape[0] for b in blocks); C = np.zeros((N, sum(b.shape[1] for b in blocks))); i = j = 0
    for b in blocks: C[i:i + b.shape[0], j:j + b.shape[1]] = b; i += b.shape[0]; j += b.shape[1]
    e, Q = chain(N); C = Q.T@C; steps = max(1, round(eps/4))
    for _ in range(steps): C = qr(np.exp(-eps/steps*(e - e[0]))[:, None]*C, mode='economic')[0]                # the slits
    g = g_of(lengths[0], beta); K = constant(); rows = []
    for f in fractions:
        t = f*L; X = (Q[o:o + L]*np.exp(-1j*e*t))@C; S = renyi(eigvalsh(X @ X.conj().T)); bath = 2*o/np.pi*np.sin(np.pi*t/(2*o))                       # bath: t, for a bath of finite length
        q = 2*bath*g(min(t, L - t))/eps if mode == 'two' else ((2*bath*g(L - t)/eps)**-2 + (2*bath*g(t)/eps)**-2)**-.5
        rows.append([f, *S.tolist(), *(S - F*np.log(q) - K).tolist()])
    return dict(mode=mode, L=L, beta=beta, eps=eps, K=K.tolist(), rows=rows, largest=np.abs(np.array(rows)[:, 4:]).max(axis=0).tolist())

def rule(eps, ms=(1/4, 1/3, 1/2, 1, 2, 3), h=500, t=200, d=60):
    def S(C):
        q = np.clip(eigvalsh(C @ C.conj().T), 1e-16, 1 - 1e-16); return np.array([-(q*np.log(q) + (1 - q)*np.log1p(-q)).sum() if m == 1 else np.log(q**m + (1 - q)**m).sum()/(1 - m) for m in ms])
    N = 2*h; e, Q = chain(N); v = chain(h)[1][:, :h//2]; C = np.zeros((N, h)); C[:h, :h//2] = v; C[h:, h//2:] = v; w = 1 + 1/np.array(ms)
    region = np.arange(h + t - d, h + t + d); at = lambda X, T: (Q[region]*np.exp(-1j*e*T))@X; X = Q.T@C; steps = max(1, round(eps/4)); ec, Qc = chain(N, (h - 1,)); out = {}
    for _ in range(steps): X = qr(np.exp(-eps/steps*(e - e[0]))[:, None]*X, mode='economic')[0]
    slit = S(at(X, t)); vacuum = S(at(np.eye(N)[:, :h], 0.)); out['slit minus vacuum'] = (slit - vacuum).tolist(); out['formula'] = (w/12*np.log(d/eps + eps/(4*d))).tolist()        # u = 2 d^2/eps + eps/2 instead of 2 d, by (2.16)
    for k in (2, 4):
        tau = k*eps; m = max(20, 2*round(tau)); dt = tau/m; U = lambda s: (Qc*np.exp(-1j*ec*s))@Qc.T; half, full = U(dt/2), U(dt); Z = half@(U(-tau/2)@C)
        for j in range(m):
            x = (j + .5)/m; a = .5*dt*(x - np.sin(2*np.pi*x)/(2*np.pi)); p, q = Z[h - 1].copy(), Z[h].copy(); Z[h - 1] = np.cos(a)*p + 1j*np.sin(a)*q; Z[h] = np.cos(a)*q + 1j*np.sin(a)*p
            Z = (full if j < m - 1 else half)@Z
        out[f'smooth, duration {k} eps: (S_m - S_m of the slit)/(1+1/m)'] = ((S(at(Q.T@Z, t - tau/2)) - slit)/w).tolist()
    return out

if __name__ == '__main__' and sys.argv[1] == 'rule':
    t0 = time.time(); d = {f'eps = {eps}': rule(eps) for eps in (2, 4, 8, 16)}; print('                                                                   m = 1/4    1/3    1/2      1      2      3')
    for k, v in d.items(): print(k); [print(f'  {a:62s}' + ' '.join(f'{x:6.3f}' for x in b)) for a, b in v.items()]
    x = np.array([b for v in d.values() for a, b in v.items() if a.startswith('smooth')]); print(f'(S_m - S_m of the slit)/(1+1/m) lies between {x.min():.3f} and {x.max():.3f}; {time.time()-t0:.0f} s'); d['range'] = [x.min(), x.max()]; json.dump(d, open('../data/slits_rule.json', 'w'), indent=0)
elif __name__ == '__main__':
    t0 = time.time(); mode, L, beta, eps = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]); d = run(mode, L, beta, eps); r = np.array(d['rows']); fmt = lambda v: ', '.join(f'{x:.3f}' for x in v)
    for x in d['rows']: print('  t = %.2f L   S_n %7.3f %7.3f %7.3f   minus the formula %+.3f %+.3f %+.3f' % tuple(x))
    print(f'{mode}: L = {L}, beta = {beta:g} (L/beta = {L/beta:.3g}), slits of half-width {eps:g}: S_n up to {fmt(r[:, 1:4].max(axis=0))}; nothing fitted, largest deviation {fmt(d["largest"])} for n = 1, 2, 3; {time.time()-t0:.0f} s')
    json.dump(d, open(f'../data/slits_{mode}_L{L}_b{beta:g}_e{eps:g}.json', 'w'), indent=0)

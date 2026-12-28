"""Theorem 8 (Section 5.3): entropies of the two parts of the mixed hole for a 2d CFT that empties at the speed of light.
A CFT on an interval of length L in the thermal state at temperature 1/beta is opened at one end, at time 0, to a half-line in its vacuum.  Prediction for every CFT and L >> beta, with R = radiation, B = rest:
   S_n(sigma_R) = (c/12)(1+1/n) { log[(beta/pi) sinh(pi t/beta)] + log t } + const_n,     S_n(sigma_B) = the same with sinh(pi (2L-t)/beta),     hence S_n = (1/2)(1+1/n) s t and (1/2)(1+1/n) s (2L-t) at leading order, s = pi c/(6 beta),
   variance of -log sigma_X = S(sigma_X) at leading order,     S(sigma_B) + S(sigma_R) - S(omega) = O(c log).
Test with free fermions on a lattice (c = 1): hopping chain at half filling, velocity 1, hole of Ns sites, bath of Nb sites in its ground state.  const_n is fixed once (n by n) at t = L/4 from sigma_R.
Usage: check_mixed_strip.py Ns beta Nb        writes ../data/mixed_strip_L<Ns>_b<beta>.json
       check_mixed_strip.py Ns beta Nb ring   the hole is a ring that is cut at one point, and both ends are joined to half-lines (Nb sites each); it empties in the time L, and S_n = (1/2)(1+1/n) 2 s t and (1/2)(1+1/n) (S_0 - 2 s t).  Writes ../data/mixed_ring_L<Ns>_b<beta>.json
       check_mixed_strip.py Ns beta Nb cross  the same, but before time 0 the two half-lines are one line (2 Nb sites) in its ground state; ring and line are cut at one point each and joined crosswise, so no boundary condition enters.  Writes ../data/mixed_cross_L<Ns>_b<beta>.json"""
import json, math, sys, time
import numpy as np
from scipy.linalg import eigh_tridiagonal, eigvalsh
Ns, beta, Nb = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]); L = Ns; t0 = time.time(); N = Ns+Nb; s = math.pi/(6*beta); S0 = 2*L*s
def hop(n): e, Q = eigh_tridiagonal(np.zeros(n), -0.5*np.ones(n-1)); return e, Q
def ent(q):                                                                 # S_1, S_2, S_3 and the variance of -log(rho) from the eigenvalues of the correlation matrix
    q = np.clip(q, 1e-15, 1-1e-15); return [float(-(q*np.log(q)+(1-q)*np.log1p(-q)).sum()), float(-np.log(q**2+(1-q)**2).sum()), float(-0.5*np.log(q**3+(1-q)**3).sum()), float((q*(1-q)*np.log(q/(1-q))**2).sum())]
eS, QS = hop(Ns); eB, QB = hop(Nb); e, Q = hop(N); nF = 1/(1+np.exp(beta*eS)); total = ent(nF)
if len(sys.argv) > 4:                                                       # ring: antiperiodic, so that no level lies at zero energy
    H = np.diag(np.full(Ns-1, -0.5), 1); H[0, -1] = 0.5 if (Ns//2) % 2 == 0 else -0.5; H = H+H.T; eS, QS = np.linalg.eigh(H); nF = 1/(1+np.exp(beta*eS)); total = ent(nF); N = Ns+2*Nb; e, Q = hop(N); C0 = np.zeros((N, N)); C0[Nb:Nb+Ns, Nb:Nb+Ns] = (QS*nF) @ QS.T; hole = np.arange(Nb, Nb+Ns); rest = np.r_[np.arange(Nb), np.arange(Nb+Ns, N)]; mode = sys.argv[4]
    if mode == 'cross': q = hop(2*Nb)[1][:, :Nb]; C0[np.ix_(rest, rest)] = q @ q.T
    else: C0[:Nb, :Nb] = C0[Nb+Ns:, Nb+Ns:] = QB[:, :Nb//2] @ QB[:, :Nb//2].T
    W = Q.T @ C0 @ Q; rows = []
    print(f'{mode}, L = {L}, beta = {beta:g}: S_0 = {S0:.3f}; entropy of the thermal state {total[0]:.3f}')
    for f in (0.25, 0.5, 0.75):
        U = Q*np.exp(-1j*e*f*L); C = U @ W @ U.conj().T; a, b = (ent(eigvalsh(C[np.ix_(i, i)])) for i in (hole, rest)); rows.append([f*L]+a+b); t = f*L
        print(f'  t = {f:.2f} L: S(sigma_R) = {b[0]:.3f} (2 s t = {2*s*t:.3f}), S(sigma_B) = {a[0]:.3f} (S_0 - 2 s t = {S0-2*s*t:.3f}), sum - S(omega) = {a[0]+b[0]-total[0]:.3f}; S_2, S_3 of sigma_R {b[1]:.3f}, {b[2]:.3f} (leading {1.5*s*t:.3f}, {4*s*t/3:.3f}), of sigma_B {a[1]:.3f}, {a[2]:.3f} (leading {0.75*(S0-2*s*t):.3f}, {2*(S0-2*s*t)/3:.3f})')
    json.dump(dict(Ns=Ns, beta=beta, Nb=Nb, s=s, S0=S0, omega=total, columns=['t', 'S1_B', 'S2_B', 'S3_B', 'var_B', 'S1_R', 'S2_R', 'S3_R', 'var_R'], rows=rows), open(f'../data/mixed_{mode}_L{Ns}_b{sys.argv[2]}.json', 'w'), indent=1); sys.exit()
C0S = QS*np.sqrt(nF); C0B = QB[:, :Nb//2]; coef = np.concatenate([Q[:Ns].T @ C0S, Q[Ns:].T @ C0B], axis=1); rows = []
for f in (0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75):
    X = Q @ (np.exp(-1j*e*f*L)[:, None]*coef); rows.append([f*L]+ent(eigvalsh(X[:Ns] @ X[:Ns].conj().T))+ent(eigvalsh(X[Ns:] @ X[Ns:].conj().T)))
rows = np.array(rows); lsinh = lambda l: math.log(beta/math.pi)+math.pi*l/beta-math.log(2)+math.log1p(-math.exp(-2*math.pi*l/beta))
form = lambda n, l, t: (1+1/n)/12*(lsinh(l)+math.log(t)); const = [rows[0, 4+n]-form(n, rows[0, 0], rows[0, 0]) for n in (1, 2, 3)]; dev = np.array([[rows[i, n]-form(n, 2*L-t, t)-const[n-1] for n in (1, 2, 3)]+[rows[i, 4+n]-form(n, t, t)-const[n-1] for n in (1, 2, 3)] for i, t in enumerate(rows[:, 0])])
print(f'L = {L}, beta = {beta:g}: S_0 = 2 L s = {S0:.3f}; entropy of the thermal state {total[0]:.3f}, S_2 = {total[1]:.3f} (3/4 S_0 = {0.75*S0:.3f}), S_3 = {total[2]:.3f} (2/3 S_0 = {2*S0/3:.3f})')
for r, d in zip(rows, dev): print(f'  t = {r[0]/L:.2f} L: S(sigma_R) = {r[5]:7.3f} (s t = {s*r[0]:7.3f}), S(sigma_B) = {r[1]:7.3f} (S_0 - s t = {S0-s*r[0]:7.3f}), sum - S(omega) = {r[1]+r[5]-total[0]:.3f}; variances {r[8]:.2f}, {r[4]:.2f}; deviation from the formula, B: '+' '.join(f'{x:+.3f}' for x in d[:3])+', R: '+' '.join(f'{x:+.3f}' for x in d[3:]))
print(f'  largest deviation {np.abs(dev).max():.3f}, constants {np.round(const, 3)}, {time.time()-t0:.0f} s')
json.dump(dict(Ns=Ns, beta=beta, Nb=Nb, s=s, S0=S0, omega=total, columns=['t', 'S1_B', 'S2_B', 'S3_B', 'var_B', 'S1_R', 'S2_R', 'S3_R', 'var_R'], rows=rows.tolist(), const=const, largest_deviation=float(np.abs(dev).max())), open(f'../data/mixed_strip_L{Ns}_b{sys.argv[2]}.json', 'w'), indent=1)

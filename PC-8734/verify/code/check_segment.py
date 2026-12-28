"""Theorem 1(c): for every pure state of the hole and every n, S_n(R_t) is the entropy S_n of one segment of the CLOSED hole at the time t/2, plus a logarithm.

Free fermions (c = 1), L sites, half filling.  Two geometries:
  wall:  open chain of L sites, joined at its right end with a half-line.  Segment: the t/2 sites next to the link, at the time t/2.
  cross: ring of L sites, cut at one bond and joined crosswise with an infinite line.  Segment: t sites around the cut, at the time t/2.
Prediction for n = 1, 2, 3: S_n(R_t) - S_n(segment) = (1+1/n)/2 * k log t + const_n with k = 1/6 (wall) or 1/3 (cross).  For free fermions the chiral modes make
this an identity in the continuum, so the script tests the logarithm and the corrections of the lattice.
States: energy eigenstates occupied at random with thermal probabilities, and the boundary-type state exp(-(beta/4-1/2)H)|dimers> after a waiting time t_w.

Usage: python3 check_segment.py L beta nstates seed      writes ../data/segment_L<L>_b<beta>.json
"""
import json, math, sys, time
import numpy as np
from scipy.linalg import eigh_tridiagonal, eigvalsh, qr

L, beta, ns, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
t0 = time.time(); rng = np.random.default_rng(seed); out = {}
def ent(X):
    q = np.clip(eigvalsh(X @ X.conj().T), 1e-15, 1 - 1e-15)
    return np.array([-(q*np.log(q) + (1 - q)*np.log1p(-q)).sum()] + [np.log(q**n + (1 - q)**n).sum()/(1 - n) for n in (2, 3)])
chain = lambda n: eigh_tridiagonal(np.zeros(n), -0.5*np.ones(n - 1))
def ring(n):
    H = np.diag(np.full(n - 1, -0.5), 1); H[0, -1] = -0.5 if (n//2) % 2 else 0.5       # closed shell at half filling
    return np.linalg.eigh(H + H.T)
for geo in ('wall', 'cross'):
    if geo == 'wall':
        Nb = 2*L + 20; hole = np.arange(L); bath = np.arange(L, L + Nb); eh, Qh = chain(L); eb, Qb = chain(Nb)
        ts = [f*L for f in (0.1, 0.25, 0.4, 0.55, 0.7, 0.85, 1.0, 1.15, 1.3, 1.45, 1.6, 1.75, 1.9)]; seg = lambda t: np.arange(L - int(round(t/2)), L); k = 1/6
    else:
        Nb = 2*(L + 20); hole = np.arange(L) + Nb//2; bath = np.r_[np.arange(Nb//2), np.arange(Nb//2) + Nb//2 + L]; eh, Qh = ring(L); eb, Qb = chain(Nb)
        ts = [f*L for f in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9)]; seg = lambda t: np.r_[np.arange(int(round(t/2))), np.arange(L - int(round(t/2)), L)]; k = 1/3
    e, Q = chain(L + Nb); vac = Q[bath].T@Qb[:, :Nb//2]; states = []; nF = 1/(1 + np.exp(beta*eh))
    for i in range(ns):
        while True:
            occ = rng.random(L) < nF
            if occ.sum() == L//2: break
        states.append((f'eigenstate {i}', Qh[:, occ].astype(complex)))
    D = np.zeros((L, L//2)); D[np.arange(0, L, 2), np.arange(L//2)] = D[np.arange(1, L, 2), np.arange(L//2)] = 2**-.5
    psi = qr(Qh@(np.exp(-(beta/4 - .5)*(eh - eh[0]))[:, None]*(Qh.T@D)), mode='economic')[0]
    for f in (0, 0.1, 0.3): states.append((f'boundary state, t_w = {f} L', (Qh*np.exp(-1j*eh*f*L))@(Qh.T@psi)))
    rows = []
    for name, C in states:
        coef = np.concatenate([Q[hole].T@C, vac], axis=1); r = []
        for t in ts:
            SR = ent((Q[hole]*np.exp(-1j*e*t))@coef); SG = ent(((Qh[seg(t)]*np.exp(-1j*eh*t/2))@(Qh.T@C))); r.append([t/L, *SR, *SG, *(SR - SG - k*math.log(t)*np.array([1, .75, 2/3]))])
        r = np.array(r); rows.append(dict(state=name, rows=r.tolist())); m = [i for i, x in enumerate(ts) if abs(x/L - (1 if geo == 'wall' else .5)) < 1e-9][0]
        print(f'{geo}, {name}: S(R_t) up to {r[:, 1].max():.2f}; at the Page time S(R) = {r[m, 1]:.2f}, S(segment) = {r[m, 4]:.2f}; S(R)-S(segment)-({k:.3f}) log t between {r[:, 7].min():.3f} and {r[:, 7].max():.3f}', flush=True)
    c = np.array([x[7:10] for q in rows for x in q['rows']]); m = np.median(c, axis=0); d = abs(c - m).max(axis=0); out[geo] = dict(states=rows, constants=m.tolist(), largest_deviations=d.tolist())
    print(f'{geo}, L = {L}, beta = {beta:g}: n = 1, 2, 3: constants ' + ', '.join(f'{x:.3f}' for x in m) + '; largest deviations ' + ', '.join(f'{x:.3f}' for x in d))
print(f'{time.time()-t0:.0f} s'); json.dump(dict(L=L, beta=beta, seed=seed, columns=['t/L', 'S_1(R_t)', 'S_2(R_t)', 'S_3(R_t)', 'S_1(segment at t/2)', 'S_2(segment)', 'S_3(segment)', 'difference - log term, n = 1', 'n = 2', 'n = 3'], **out), open(f'../data/segment_L{L}_b{sys.argv[2]}.json', 'w'), indent=0)

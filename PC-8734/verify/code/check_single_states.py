"""Theorem 1 (Section 2.2): what holds for EVERY single pure state of a hole described by a 2d CFT.
For a state with uniform energy density the two geodesic values are S_geo(R_t) = s t + O(c log) and S_geo(B_t) = S_0 - s t + O(c log), s = pi c/(6 beta_eff), beta_eff from the energy of the state.  Statement:
   S(R_t) <= min{S_geo(R_t), S_geo(B_t)};   D_R = S_geo(R_t) - S(R_t) never decreases and D_B = S_geo(B_t) - S(R_t) never increases, up to O(c log(L/eps)).
Test with free fermions on a lattice (c = 1, velocity 1, half filling).  Single states: Slater determinants of energy eigenstates of the closed hole, occupied at random with the thermal probabilities at temperature 1/beta (fixed particle number L/2).
They are stationary, so the waiting time plays no role.  S_geo is taken with the logarithms and the constant found for the mixed hole (../data/mixed_strip_L<L>_b<beta>.json).
Usage: check_single_states.py L beta number_of_states seed      writes ../data/single_states_L<L>_b<beta>.json"""
import json, math, sys, time
import numpy as np
from scipy.linalg import eigh_tridiagonal, eigvalsh
L, beta, ns, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); t0 = time.time(); rng = np.random.default_rng(seed); Nb = 2*L+20; N = L+Nb
hop = lambda n: eigh_tridiagonal(np.zeros(n), -0.5*np.ones(n-1)); eS, QS = hop(L); eB, QB = hop(Nb); e, Q = hop(N)
def ent(q): q = np.clip(q, 1e-15, 1-1e-15); return float(-(q*np.log(q)+(1-q)*np.log1p(-q)).sum())
const = json.load(open(f'../data/mixed_strip_L{L}_b{sys.argv[2]}.json'))['const'][0]; nF = 1/(1+np.exp(beta*eS)); ground = eS[:L//2].sum(); times = np.array([0.1, 0.25, 0.4, 0.55, 0.7, 0.85, 1.0, 1.15, 1.3, 1.45, 1.6, 1.75, 1.9])
lsinh = lambda l, b: math.log(b/math.pi)+math.pi*l/b-math.log(2)+math.log1p(-math.exp(-2*math.pi*l/b)); A = Q[L:].T @ QB[:, :Nb//2]; out = []; worst_up = worst_mono = -9.
for i in range(ns):
    while True:
        occ = rng.random(L) < nF
        if occ.sum() == L//2: break
    E = eS[occ].sum()-ground; b = math.sqrt(math.pi*L/(6*E)); s = math.pi/(6*b); coef = np.concatenate([Q[:L].T @ QS[:, occ], A], axis=1); rows = []
    for f in times:
        t = f*L; X = (Q[:L]*np.exp(-1j*e*t)) @ coef; S = ent(eigvalsh(X @ X.conj().T)); GR = (lsinh(t, b)+math.log(t))/6+const; GB = (lsinh(2*L-t, b)+math.log(t))/6+const; rows.append([t, S, GR, GB])
    rows = np.array(rows); DR, DB = rows[:, 2]-rows[:, 1], rows[:, 3]-rows[:, 1]; up = float((rows[:, 1]-np.minimum(rows[:, 2], rows[:, 3])).max()); mono = float(max((DR[:-1]-DR[1:]).max(), (DB[1:]-DB[:-1]).max())); worst_up, worst_mono = max(worst_up, up), max(worst_mono, mono); m = list(times).index(1.0)
    print(f'state {i}: beta_eff = {b:.2f}, S_0 = {2*L*s:.2f}; S(R) at the Page time {rows[m, 1]:.2f}, geodesic value {min(rows[m, 2:]):.2f}; S(R) - min(S_geo) at most {up:+.2f}; D_R: '+' '.join(f'{x:.2f}' for x in DR[::2])+'; D_B: '+' '.join(f'{x:.2f}' for x in DB[::2])+f'; largest step in the wrong direction {mono:+.3f}', flush=True)
    out.append(dict(beta_eff=b, S0=2*L*s, rows=rows.tolist()))
print(f'L = {L}, beta = {beta:g}, {ns} states: S(R) - min(S_geo) <= {worst_up:+.3f}, largest step of D_R or D_B in the wrong direction {worst_mono:+.3f}; {time.time()-t0:.0f} s')
json.dump(dict(L=L, beta=beta, seed=seed, columns=['t', 'S(R)', 'S_geo(R)', 'S_geo(B)'], states=out, largest_excess=worst_up, largest_wrong_step=worst_mono), open(f'../data/single_states_L{L}_b{sys.argv[2]}.json', 'w'), indent=1)

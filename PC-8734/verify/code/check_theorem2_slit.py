"""Theorem 2 from end to end, without a fitted constant: free fermions (XX ring), hole of L = 320 sites in the state (2.8) with beta = 20, 40, opened crosswise by a literal slit (eps = 1, 2 sites) to a ring of 800 sites in its ground state.
Replica-wormhole value with the known short-distance terms, l = min(t, L - t):   S_n = (1/6)(1+1/n) { log[(beta/pi) sinh(pi l/beta)] + log[(2M/pi) sin(pi t/M)/eps] } + K_n.
K_n is the constant of the lattice; it is taken from the ground state of the closed ring, not from the opened hole.  (2.9) allows S_n(R_t) to lie below this by (1+1/n)/2 * kappa_n s t_w after the Page time (kappa_1 = 4), up to a constant.
Usage: python3 check_theorem2_slit.py      writes ../data/theorem2_slit.json      (15 s)
"""
import json, math, time
import numpy as np
from check_open_ring_scaled import dimers, entropies, hopping
if __name__ == '__main__':
    t0 = time.time(); L, M = 320, 800; w = (1 + 1/np.array([1, 2, 3]))/6; e, u = np.linalg.eigh(hopping(L, L//2)); K = entropies(u[:L//2, :L//2] + 0j) - w*math.log(L/math.pi); e0, u0 = np.linalg.eigh(hopping(M, M//2)); e1, u1 = np.linalg.eigh(hopping(L + M, (L + M)//2)); rows = []; print('K_n =', K.round(4))
    for beta in (20, 40):
        s = math.pi/(6*beta)
        for tw in (0, beta/2):
            for eps in (1., 2.):
                F = np.zeros((L + M, (L + M)//2), complex); F[:L, :L//2] = dimers(L, beta/4 - .5 - eps + 1j*tw); F[L:, L//2:] = u0[:, :M//2]
                for k in range(8): F = np.linalg.qr(u1@(np.exp(-eps/8*e1)[:, None]*(u1.T@F)))[0]
                G = u1.T@F; out = []
                for t in (20, 40, 80, 120, 150, 160, 170, 200, 240, 280, 300):
                    S = entropies(u1[:L]@(np.exp(-1j*e1*t)[:, None]*G)); l = min(t, L - t); P = w*(math.log(beta/math.pi*math.sinh(math.pi*l/beta)) + math.log(2*M/math.pi*math.sin(math.pi*t/M)/eps)) + K; out.append(S - P); rows.append(dict(beta=beta, tw=tw, eps=eps, t=t, S=S.tolist(), minus_value=(S - P).tolist()))
                o = np.array(out); q = np.array([r['t'] <= L/2 - tw for r in rows[-11:]]); print(f'beta = {beta}, t_w = {tw:g}, eps = {eps:g}: largest S_1 {max(r["S"][0] for r in rows[-11:]):.1f}; S_n - value: for t <= L/2 - t_w ' + ', '.join(f'{a:+.2f} to {b:+.2f}' for a, b in zip(o[q].min(0), o[q].max(0))) + '; later ' + ', '.join(f'{a:+.2f} to {b:+.2f}' for a, b in zip(o[~q].min(0), o[~q].max(0))) + f'; 4 s t_w (1+1/n)/2 = ' + ', '.join(f'{x:.2f}' for x in 12*s*tw*w), flush=True)
    json.dump(dict(K=K.tolist(), rows=rows), open('../data/theorem2_slit.json', 'w'), indent=0); print(f'{time.time() - t0:.0f} s')

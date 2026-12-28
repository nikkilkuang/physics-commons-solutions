"""Step 6 of the proof of Theorem 2 for the ring that is made of two intervals (Remark (iv) of Section 2.4), for free fermions.

States at time 0, on a ring of L sites: the standard hole exp(-(beta/4)H)|a>>, and two intervals of L/2 sites in this state that are joined at both ends by slits |tau| < eps (check_slits.py).
The right side of (2.15a), -log Tr omega^n' - n' log ||rho'||_n, is a lower bound on S_n(A) for every omega > 0 on P.  omega is a product of exp(-eta K) over pieces of P, K the lattice form of -log tau, for
  (a) the pieces of Step 6,
  (b) the same pieces, divided also at the distance eps on both sides of the pulses that the joint at the link has emitted.
With (a) the bound is useless for the joined intervals if beta >> eps: omega^-1 takes a length of order eta beta out of a circle of length 4 eps.  With (b) it should be the same as for the standard hole.
In real time the dispersion is exactly linear, so that all fields move on light rays, as the stress tensor does in every CFT.   L = 12 beta, t_w = beta/2, t = L/2.

Usage: python3 check_step6.py      writes ../data/step6.json      (about 1 min)
"""
import json, math, time
import numpy as np
from check_fold import dimers, expm, hop, local, renyi

def states(L, beta, eps):                                                         # filled orbitals of the two states
    tau, half = beta/4 - .5, L//2; o = expm(hop(half, False), -(tau - eps))@dimers(half); X = np.zeros((L, half)); X[:half, :half//2] = X[half:, half//2:] = o; X = np.linalg.qr(X)[0]
    return np.linalg.qr(expm(hop(L, True), -tau)@dimers(L))[0], np.linalg.qr(expm(hop(L, True), -eps)@X)[0]
def evolve(X, T):                                                                 # energies |k| - pi/2; antiperiodic if L/2 is even, as in hop
    L = len(X); d = 0 if (L//2) % 2 else .5; k = 2*math.pi*(np.fft.fftfreq(L, 1/L) + d)/L; g = np.exp(-2j*math.pi*d*np.arange(L)/L)[:, None]
    return np.fft.ifft(np.exp(-1j*T*(abs(k) - math.pi/2))[:, None]*np.fft.fft(g*X, axis=0), axis=0)/g
def bounds(X, L, beta, eps, tw, t, ns):                                           # {n: [S_n(A), right side of (2.15a) for (a), for (b)]}
    half = L//2; Y = evolve(X, tw + t//2); G = np.r_[np.arange(half + t//2, L), np.arange(half - t//2)]; p = tw + beta//2; m = len(G); out = {}
    sg = np.ones(m); sg[half - t//2:] = -np.sign(hop(L, True)[0, -1]); A = Y[half - t//2:half + t//2]; YG = Y[G]*sg[:, None]; inside = A.conj().T@A; a = np.linalg.eigvalsh(A @ A.conj().T)
    cuts = {0, p} | {q for q in (tw - beta//4, tw + beta//4) if 1 < q < p - 1}
    for n in ns:
        eta = (n - 1)/(2*n); r = [renyi(a, n)]
        for c in (sorted(cuts), sorted(cuts | {tw - eps, tw + eps})):
            Z = YG.copy(); l = trace = 0
            for i, j in zip(c[:-1], c[1:]):                                       # omega^(-1/2) on both ends of G, with the normalization of tau; log Tr omega^n' = log Tr tau^(1/2)
                e, v = np.linalg.eigh(local(j - i, beta)); z = np.logaddexp(0, -e).sum(); l += 2*eta*z; trace += 2*(np.logaddexp(0, -e/2).sum() - z/2); E = (v*np.exp(eta*e/2))@v.T
                for k in (i, m - j): Z[k:k + j - i] = E@YG[k:k + j - i]
            N = inside + Z.conj().T@Z; W = Z[p:m - p]; x = np.linalg.eigvalsh(W @ np.linalg.solve(N, W.conj().T)); r.append(float(-trace - n/(n - 1)*(l + np.linalg.slogdet(N)[1]) + renyi(x, n)))
        out[n] = r
    return out
if __name__ == '__main__':
    t0 = time.time(); rows = []
    for beta, eps in ((16, 2), (32, 2), (64, 2), (32, 4), (64, 4), (96, 4), (64, 8), (96, 8)):
        L = 12*beta; tw, t = beta//2, L//2; s, j = (bounds(X, L, beta, eps, tw, t, (2, 3, 6)) for X in states(L, beta, eps))
        for n in s:
            rows.append(dict(beta=beta, eps=eps, L=L, tw=tw, t=t, n=n, standard=s[n], joined=j[n])); print(f'beta {beta}, eps {eps} (ratio {beta/eps:g}), n = {n}: S_n(A) {s[n][0]:.2f}, {j[n][0]:.2f};  (2.15a) with (a): standard {s[n][1]:.2f}, joined {j[n][1]:.2f};  with (b): {s[n][2]:.2f}, {j[n][2]:.2f}', flush=True)
    d = [[r['joined'][k] - r['standard'][k] for r in rows] for k in (1, 2)]; assert all(min(r[q][0] - r[q][k] for k in (1, 2)) > 0 for r in rows for q in ('standard', 'joined'))
    print(f'joined minus standard: with (a) between {min(d[0]):.2f} and {max(d[0]):.2f}, with (b) between {min(d[1]):.2f} and {max(d[1]):.2f}; {time.time() - t0:.0f} s'); json.dump(rows, open('../data/step6.json', 'w'), indent=0)

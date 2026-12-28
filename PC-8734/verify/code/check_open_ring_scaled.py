"""Are the deviations in check_open_ring.py effects of the lattice?  The same protocol for free fermions (Delta = 0) with all lengths multiplied by s.

Hole: XX ring of 10 s sites in the state exp(-tau H)|singlets on every second bond>, tau = 2.6 s (beta = 10.4 s sites); bath: XX ring of 12 s sites in its ground state.
At time 0 both are joined crosswise by a literal slit of half-width eps = s/4 (from s = 4 on), s/2, s, 1.5 s, 2 s, if it is between 1 and 10 sites; waiting times 0 and 2.5 s; times t = s, 2s, ..., 9s.  All states are Slater determinants, so every size is exact.
Compared with (2.4), without a fitted constant:  S_n(R_t) = S_n(t sites of the closed ring at the time t_w + t/2) + (1/6)(1+1/n) log[(2M/pi) sin(pi t/M)/eps].
For s = 1 the numbers have to agree with the exact evolution of all 22 spins (../data/open_ring_N10_M12_D0.json).

Usage: python3 check_open_ring_scaled.py      writes ../data/open_ring_scaled.json      (10 s)
"""
import json, math, os, time
import numpy as np

def hopping(N, n):                                                                # XX ring with n particles after the Jordan-Wigner transformation
    h = np.diag(np.full(N - 1, .5), 1); h[N - 1, 0] = -.5*(-1)**n; return h + h.T
def dimers(N, z):                                                                 # exp(-z h)|singlets on the bonds (0,1), (2,3), ...>, z complex; each pair of momenta k, k + pi holds one particle
    n = N//2; k = (2*np.arange(n) + (n % 2 == 0))*math.pi/N; a, b = (1 - np.exp(-1j*k))/2, (1 + np.exp(-1j*k))/2; c = np.cos(k); m = np.abs(z.real*c)
    a, b = a*np.exp(-z*c - m), b*np.exp(z*c - m); r = np.sqrt(abs(a)**2 + abs(b)**2); x = np.arange(N)[:, None]; return (a/r*np.exp(1j*k*x) + b/r*np.exp(1j*(k + math.pi)*x))/math.sqrt(N)
def entropies(F):                                                                 # S_1, S_2, S_3 of the sites that are the rows of F
    p = np.clip(np.linalg.eigvalsh(F @ F.conj().T), 1e-300, 1 - 1e-16); q = 1 - p; return np.array([-(p*np.log(p) + q*np.log(q)).sum(), -np.log(p**2 + q**2).sum(), -.5*np.log(p**3 + q**3).sum()])

if __name__ == '__main__':
    t0 = time.time(); w = (1 + 1/np.array([1, 2, 3]))/6; rows = []
    for s in (1, 2, 4, 8, 16, 32):
        N, M, tau = 10*s, 12*s, 2.6*s; e0, u0 = np.linalg.eigh(hopping(M, M//2)); e1, u1 = np.linalg.eigh(hopping(N + M, (N + M)//2)); assert e0[M//2] - e0[M//2 - 1] > 1e-9
        for tw in (0., 2.5*s):
            for eps in (.25*s, .5*s, 1.*s, 1.5*s, 2.*s):
                if not 1 <= eps <= 10: continue                                   # at least one site; rounding errors grow like exp(2 eps)
                F = np.zeros((N + M, (N + M)//2), complex); F[:N, :N//2] = dimers(N, tau - eps + 1j*tw); F[N:, N//2:] = u0[:, :M//2]
                for k in range(4*math.ceil(eps)): F = np.linalg.qr(u1@(np.exp(-eps/(4*math.ceil(eps))*e1)[:, None]*(u1.T@F)))[0]      # the slit, in small steps
                G = u1.T@F
                for t in range(s, N, s):
                    SR = entropies(u1[:N]@(np.exp(-1j*e1*t)[:, None]*G)); A = dimers(N, tau + 1j*(tw + t/2)); places = ((t//2) % 2,) if t % 2 == 0 else (0, 1)
                    SA = np.mean([entropies(A[p:p + t]) for p in places if p + t <= N], axis=0); d = SR - SA - w*math.log(2*M/math.pi*math.sin(math.pi*t/M)/eps); rows.append(dict(s=s, tw=tw, eps=eps, t=t, SR=SR.tolist(), difference=d.tolist()))
    f = '../data/open_ring_N10_M12_D0.json'; ed = json.load(open(f))['rows'] if os.path.exists(f) else []; one = [r for r in rows if r['s'] == 1]; assert not ed or [(r['tw'], r['eps'], r['t']) for r in ed] == [(r['tw'], r['eps'], r['t']) for r in one]
    agree = max(abs(np.subtract(a[k], b[k])).max() for a, b in zip(ed, one) for k in ('SR', 'difference')) if ed else -1; print(f's = 1 against the exact evolution of 22 spins: largest difference {agree:.1e}' if ed else 'no stored file of check_open_ring.py 10 12 2.6 0 to compare with'); table = []
    for s in (1, 2, 4, 8, 16, 32):
        for e in (.25, .5, 1., 1.5, 2.):
            a = np.array([r['difference'] for r in rows if r['s'] == s and r['eps'] == e*s and 3*s <= r['t'] <= 7*s])
            if len(a): b = np.array([r['difference'] for r in rows if r['s'] == s and r['eps'] == e*s]); table.append(dict(s=s, eps=e, inner=np.abs(a).max(axis=0).tolist(), all=np.abs(b).max(axis=0).tolist())); print(f's = {s}, eps = {e:g} s: largest deviation for n = 1, 2, 3: ' + ', '.join(f'{x:.3f}' for x in np.abs(a).max(axis=0)) + ' (3s <= t <= 7s); all t: ' + ', '.join(f'{x:.3f}' for x in np.abs(b).max(axis=0)))
    print('largest entropies:', np.max([r['SR'] for r in rows], axis=0).round(2)); json.dump(dict(agreement=float(agree), table=table, rows=rows), open('../data/open_ring_scaled.json', 'w'), indent=0); print(f'{time.time() - t0:.0f} s')

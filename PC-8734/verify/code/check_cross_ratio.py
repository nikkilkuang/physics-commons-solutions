"""Step 2 of the proof of Theorem 2: thermal minus actual entropy of an interval A in the state exp(-(beta/4)H)|a>>, for free fermions (c = 1).

A has t sites and is looked at the time T after the preparation.  Conformal symmetry says that  phi_n = S_n(thermal state on A) - S_n(actual state on A)
depends on t and T only through  chi, chi/(1-chi) = sinh^2(pi t/beta)/cosh^2(2 pi T/beta), eqs. (2.11) and (2.13),
so it is the same as for an interval of length l_eff at T = 0 with tanh^2(pi l_eff/beta) = chi.  For the free Dirac fermion phi_n = -(1/12)(1+1/n) log(1-chi).
 1. Hopping chain on a very long ring, state exp(-(beta/4)H)|charge density wave>: phi_n for several (t,T), the closed form, and phi_n at T = 0 for two intervals
    whose lengths enclose l_eff (linear interpolation).
 2. The same on a ring of finite length L: phi_1 does not change as soon as L - t - 2T is larger than beta (Lemma 1 gives only a bound).
 3. S_n of an interval at T = 0 is at most the sum of the two half-line entropies (n = 1, 2, 3; open chain, dimer state).

Usage: python3 check_cross_ratio.py      writes ../data/cross_ratio.json  (a few seconds)
"""
import json, math, time
import numpy as np

def renyi(G, n):
    w = np.clip(np.linalg.eigvalsh(G), 1e-15, 1 - 1e-15)
    return float(-(w*np.log(w) + (1 - w)*np.log1p(-w)).sum()) if n == 1 else float(np.log(w**n + (1 - w)**n).sum()/(1 - n))

def phi(t, T, beta, L=8192, ns=(1, 2, 3)):
    """S_n(thermal state, infinite line) - S_n(actual state on a ring of L sites) for an interval of t sites at the time T."""
    d = np.arange(t); D = np.abs(d[:, None] - d[None])
    def corr(N):
        k = 2*np.pi*(np.arange(N) + .5)/N; e = -np.cos(k); C = np.cos(np.outer(d, k))
        return (C@(1/(1 + np.exp(beta*e)))/N)[D], (C@(np.exp(2j*e*T)/(2*np.cosh(beta*e/2)))/N)[D]
    a, b = corr(L); th = a if L == 8192 else corr(8192)[0]; rho = a + ((-1.)**d)[:, None]*b
    return [renyi(th, n) - renyi(rho, n) for n in ns]

def chi(t, T, beta):
    a, u = math.pi*t/beta, 2*math.pi*T/beta; return math.sinh(a)**2/(math.cosh(a + u)*math.cosh(a - u))

if __name__ == '__main__':
    t0 = time.time(); out = dict(line=[], ring=[]); worst = [0, 0]; beta = 80
    for t, T in [(100, 50), (200, 100), (400, 200), (200, 110), (200, 95), (200, 90), (400, 150), (400, 100)]:
        x = chi(t, T, beta); le = beta/math.pi*math.atanh(math.sqrt(x)); lo = int(le); f = le - lo; now = phi(t, T, beta); early = [(1 - f)*p + f*q for p, q in zip(phi(lo, 0, beta), phi(lo + 1, 0, beta))]
        exact = [-(1 + 1/n)/12*math.log(4*math.exp(-2*math.pi*le/beta)/(1 + math.exp(-2*math.pi*le/beta))**2) for n in (1, 2, 3)]
        worst = [max(worst[0], *(abs(p - q) for p, q in zip(now, exact))), max(worst[1], abs(now[0] - early[0]))]
        out['line'].append(dict(beta=beta, t=t, T=T, chi=x, l_eff=le, phi=now, exact=exact, phi_interval_at_T0=early))
        print(f't = {t}, T = {T}: chi = {x:.4f}, l_eff = {le:.1f} = {le/beta:.3f} beta; phi_1,2,3 = ' + ', '.join(f'{v:.4f}' for v in now) + '; closed form ' + ', '.join(f'{v:.4f}' for v in exact) + '; interval l_eff at T = 0: ' + ', '.join(f'{v:.4f}' for v in early))
    print(f'largest deviation from the closed form {worst[0]:.4f} (n = 1, 2, 3), from the interval at T = 0 {worst[1]:.4f} (n = 1); phi_1 up to {max(r["phi"][0] for r in out["line"]):.2f}')
    for gap in (20, 40, 100, 400):
        L = 320 + gap; p = phi(160, 80, 20, L, (1,))[0]; out['ring'].append(dict(beta=20, t=160, T=80, gap=gap, phi=p)); print(f'ring: beta = 20, t = 160, T = 80, L - t - 2T = {gap}: phi_1 = {p:.4f}')
    from scipy.linalg import qr
    N, b = 1200, 40; e, Q = np.linalg.eigh(np.diag(np.full(N - 1, -.5), 1) + np.diag(np.full(N - 1, -.5), -1)); D = np.zeros((N, N//2)); D[np.arange(0, N, 2), np.arange(N//2)] = D[np.arange(1, N, 2), np.arange(N//2)] = 2**-.5
    p = qr(Q@(np.exp(-(b/4 - .5)*(e - e[0]))[:, None]*(Q.T@D)), mode='economic')[0]; G = p@p.T; out['half lines'] = []
    for l in (4, 10, 20, 40, 80, 160, 320):
        i, j = N//2 - l//2, N//2 + l//2; S = [renyi(G[i:j, i:j], n) for n in (1, 2, 3)]; H = [renyi(G[:i, :i], n) + renyi(G[j:, j:], n) for n in (1, 2, 3)]; out['half lines'].append(dict(beta=b, l=l, S=S, sum_of_half_lines=H))
        assert all(x <= y + 1e-10 for x, y in zip(S, H))
    print(f'S_n(interval) <= sum of the half-line values for l = 4 ... 320, beta = {b}; at l = 320 the values are ' + ', '.join(f'{x:.4f}' for x in S) + ' and ' + ', '.join(f'{x:.4f}' for x in H))
    json.dump(out, open('../data/cross_ratio.json', 'w'), indent=0); print(f'{time.time()-t0:.0f} s')

"""Inequality (2.5a): a hole of a fixed size, n = 1. The standard hole (2.8) for free fermions, at any L/beta.

Closed ring of L sites, H = -(1/2) sum_j c_j^+ c_{j+1} + h.c. (velocity 1, c = 1), half filled; state e^{-(b/4)H} on the product of
bonds (2k,2k+1), left alone for the time t_w. A is the interval of length t at the time t_w + t/2, so that S(R_t) = S(A) + known log.
Each pair of momenta (q, q+pi) holds exactly one particle. So the state is a set of normalised two-component vectors, which we write
down directly. (Multiplying by e^{-(b/4)H} and orthogonalising afterwards fails for b > 150, because the weights differ by e^{b/2}.)
S_geo is computed from the measured energy of the state: 1/beta^2 = 6E/(pi L), which is negative for L < beta (then sinh -> sin).

Checked: (1) S(A) <= min{S_geo(A), S_geo(G)};  (2) S_geo(A)-S(A) never decreases and S_geo(G)-S(G) never increases with t, so that
the largest shortfall is the one at t = L/2;  (3) E <= pi L/(6 b_eff^2), b_eff = b + 2 (two lattice units: the boundary condition of
the bonds acts at the distance 1/2);  (4) S(A) against the exact function of the continuum.
Usage: python3 check_upper.py             (10 s)      Output: ../data/upper_bound.json
       python3 check_upper.py rings       the same for interacting rings (XXZ, three-state Potts), from the files of check_couplings.py
                                          and check_rings.py in ../data; there beta is measured from the energy, too
       python3 check_upper.py potts 8 10 12        blocks of 1 to 4 sites in the Potts ring at fixed L/beta = 2.588 on finer and finer
                                          lattices (30 s; 14 sites: 5 min)     Output: ../data/upper_bound_potts_N<N>.json"""
import glob, json, os, sys, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))

K1 = 0.7260671          # constant of the free-fermion chain: S = (1/3) log l + K1 for an interval in the ground state

def entropy(C):
    x = np.clip(np.linalg.eigvalsh(C), 1e-15, 1 - 1e-15)
    return float(-(x*np.log(x) + (1 - x)*np.log(1 - x)).sum())

class Ring:
    def __init__(self, L, b):
        self.L = L
        self.q = 2*np.pi*(np.arange(L//2) + (.5 if (L//2) % 2 == 0 else 0.))/L     # momenta in [0, pi); partners q + pi
        self.e, tau = -np.cos(self.q), b/4
        u, v = (1 + np.exp(-1j*self.q))/2, (1 - np.exp(-1j*self.q))/2             # the bond orbital in the two momenta
        m = abs(self.e)
        u, v = u*np.exp(-tau*(self.e + m)), v*np.exp(-tau*(-self.e + m))
        n = np.sqrt(abs(u)**2 + abs(v)**2)
        self.u, self.v = u/n, v/n
        self.E = float((self.e*(abs(self.u)**2 - abs(self.v)**2)).sum()) + L/np.pi  # relative to the infinite chain, as in the CFT
        self.k2 = 6*self.E/(np.pi*L)
    def S(self, T, t):
        """Entropy of the interval of length t around the middle of a bond at the time T, from the smaller of the two parts."""
        L = self.L
        i0 = L//2 - t//2
        x = np.arange(i0, i0 + t) if t <= L - t else np.arange(i0 + t, i0 + L)
        u, v = self.u*np.exp(-1j*T*self.e), self.v*np.exp(1j*T*self.e)
        W = (np.exp(1j*np.outer(x, self.q))*u + np.exp(1j*np.outer(x, self.q + np.pi))*v)/np.sqrt(L)
        return entropy(W @ W.conj().T)

def geodesic(x, k2):
    k = np.sqrt(abs(k2))*np.pi
    return float(np.log((np.sinh(k*x) if k2 > 0 else np.sin(k*x))/k)/3 + K1)

def continuum(t, T, L, b):
    """(2.11) for free fermions on the ring: four movers; distances t (twice), 2T (twice), t + 2T, t - 2T; q = e^{-2 pi L/b}."""
    m, a = np.arange(1, 60), np.pi/b
    def log_sh(z):     # log |sinh(a z) prod (1 - q^m e^{2az})(1 - q^m e^{-2az})/(1 - q^m)^2|
        return np.log(np.sinh(a*z)) + (np.log(abs(1 - np.exp(2*a*(z - m*L)))) + np.log(1 - np.exp(-2*a*(z + m*L))) - 2*np.log(1 - np.exp(-2*a*m*L))).sum()
    def log_ch(z):
        z = abs(z)
        return np.log(np.cosh(a*z)) + (np.logaddexp(0, 2*a*(z - m*L)) + np.log1p(np.exp(-2*a*(z + m*L))) - 2*np.log1p(np.exp(-2*a*m*L))).sum()
    return float((2*log_sh(t) + 2*log_ch(2*T) - log_ch(t + 2*T) - log_ch(t - 2*T))/6 + np.log(1/a)/3 + K1)

def rings():
    """S_1(A) - K_1 against (c/3) log[(beta/pi) sinh(pi x/beta)], x = t and N - t, for all stored curves."""
    out = []
    for f in sorted(glob.glob(os.path.join(HERE, '..', 'data', 'couplings_N*.json'))):
        d = json.load(open(f))
        for m in d['members']:
            for key, tw in (('S', 0.), ('S_old', d['N']/4)):
                out.append(('XXZ', d['N'], m['Delta'], tw, 1., d['beta'], np.arange(1, d['N']), np.array(m[key])[:, 0]))
    for f in sorted(glob.glob(os.path.join(HERE, '..', 'data', 'rings_*_N*.json'))):
        d = json.load(open(f)); c = 1. if d['chain'] == 'xxz' else .8
        for tw in sorted({r['tw'] for r in d['rows']}):
            r = sorted((r['t'], r['S'][0] - d['K'][0]) for r in d['rows'] if r['tw'] == tw)
            out.append((d['chain'], d['N'], d['Delta'], tw, c, d['beta'], np.array([x[0] for x in r]), np.array([x[1] for x in r])))
    low, late, mono, D = [], [], [], {}
    for name, N, De, tw, c, b, t, S in out:
        g = lambda x: c/3*np.log(b/np.pi*np.sinh(np.pi*x/b))
        dA, dG = g(t) - S, g(N - t) - S
        d = np.minimum(dA, dG)
        low.append(d.min()); late.append(abs(int(t[d.argmax()]) - N/2)); mono.append(max((dA[:-1] - dA[1:]).max(), (dG[1:] - dG[:-1]).max()))
        if tw == 0: D.setdefault(name.lower(), []).append(d.max())
        print('%-5s N=%d Delta=%5.2f t_w=%5.2f L/beta=%.2f  shortfall: smallest %.4f, largest %.3f at t = %d; monotonicity violated by %.4f' % (
            name, N, De, tw, N/b, d.min(), d.max(), t[d.argmax()], mono[-1]))
    print('%d curves: smallest distance to the bound %.4f; the largest shortfall is at most %.0f sites away from t = L/2; monotonicity violated by at most %.4f' % (
        len(out), min(low), max(late), max(mono)))
    print('largest shortfall for t_w = 0: ' + '; '.join('%s %.3f to %.3f' % (k, min(v), max(v)) for k, v in D.items()))

def potts(N, ratio=2.588):
    """Largest excess of S_1 over the bound for blocks of 1 to 4 sites, over the times T = 0.05 L, 0.1 L, ..., L."""
    import math
    from scipy.optimize import brentq
    from scipy.sparse.linalg import eigsh
    from check_rings import cool, entropies, evolve, ring
    c, v, e0, b = .8, 1.5*3**.5, -(4/3 + 2*3**.5/math.pi), N/ratio
    d, s, H, a0 = ring('potts', N, 0)
    hi = float(eigsh(H, k=1, which='LA', tol=1e-3, return_eigenvectors=False)[0]); lo, gs = eigsh(H, k=1, which='SA', v0=a0 + 1e-3, tol=1e-9)
    mid, w = (lo[0] + hi)/2, .505*(hi - lo[0])
    def beta(tau):
        x = cool(H, a0, tau, mid, w); e = float(x @ (H @ x))/N - e0
        return math.sqrt(math.pi*c*v/(6*e)) if e > 1e-6 else 99.
    tau = brentq(lambda y: beta(y) - b, .05, 1.2, xtol=1e-5)
    x = cool(H, a0, tau, mid, w); X = np.c_[x, 0*x]
    S = lambda X, t: float(entropies(d, N, s, X, 0, t)[0])
    K = np.mean([S(gs[:, 0], t) - c/3*math.log(N/math.pi*math.sin(math.pi*t/N)) for t in range(N//2 - 3, N//2 + 1)])
    blocks, ex = [1, 2, 3] + ([4] if N > 8 else []), []
    for k in range(1, 21):
        X = evolve(H, X, .05*N/v, mid, w)
        ex.append([S(X, m) - c/3*math.log(b/math.pi*math.sinh(math.pi*m/b)) - K for m in blocks])
    ex = np.array(ex); i = ex.argmax(0)
    print('Potts ring, N = %d, beta = %.3f sites, tau = %.4f: largest excess over the bound ' % (N, b, tau) + '; '.join(
        '%d site%s (%.3f L) %+.4f at T = %.2f L' % (m, 's'*(m > 1), m/N, ex[j, k], .05*(j + 1)) for k, (m, j) in enumerate(zip(blocks, i))), flush=True)
    json.dump(dict(N=N, beta=b, tau=tau, K=float(K), blocks=blocks, times=[.05*k for k in range(1, 21)], excess=ex.tolist()),
              open(os.path.join(HERE, '..', 'data', 'upper_bound_potts_N%d.json' % N), 'w'), indent=1)

if __name__ == '__main__' and sys.argv[1:] == ['rings']:
    rings()
elif __name__ == '__main__' and sys.argv[1:2] == ['potts']:
    for N in map(int, sys.argv[2:] or [8, 10, 12]): potts(N)
elif __name__ == '__main__':
    rows, worst, mono, cont, cont_long = [], -9., 0., 0., 0.
    for L, b in [(400, 20), (400, 40), (400, 100), (400, 200), (400, 300), (400, 400), (400, 600), (400, 1200), (800, 40), (800, 80), (800, 400), (800, 800)]:
        R, beff = Ring(L, b), b + 2
        for name, tw in (('0', 0.), ('beta/4', beff/4), ('L/8', L/8), ('L/4', L/4)):
            t = np.arange(L//20, L, L//20)
            S = np.array([R.S(tw + x/2, int(x)) for x in t])
            dA = np.array([geodesic(x, R.k2) for x in t]) - S
            dG = np.array([geodesic(L - x, R.k2) for x in t]) - S
            d = np.minimum(dA, dG)                                  # shortfall below the smaller geodesic length
            c = S - np.array([continuum(x, tw + x/2, L, beff) for x in t])
            h = len(t)//2                                           # t = L/2
            worst = max(worst, float(-d.min()))
            mono = max(mono, float((dA[:-1] - dA[1:]).max()), float((dG[1:] - dG[:-1]).max()), float((d - d[h]).max()))
            cont = max(cont, float(abs(c).max()))
            if b >= 40: cont_long = max(cont_long, float(abs(c).max()))
            rows.append(dict(L=L, b=b, L_over_beta=L/beff, t_w=name, energy_ratio=R.k2*beff**2, S_max=float(S.max()), Delta=float(d[h]), shortfall=[float(x) for x in d]))
            print('L=%d L/beta=%5.2f E/E_thermal=%7.4f t_w=%-6s S(L/2)=%6.3f  shortfall at t/L=0.1,0.3,0.5,0.7,0.9: %s' % (
                L, L/beff, R.k2*beff**2, name, S[h], ' '.join('%6.3f' % d[i] for i in (1, 5, 9, 13, 17))), flush=True)
    ratio = max(r['energy_ratio'] for r in rows)
    D0 = [r['Delta'] for r in rows if r['t_w'] == '0' and r['L_over_beta'] > 3]
    print('(1) S(A) exceeds the smaller geodesic length by at most %.4f' % worst)
    print('(2) violation of the monotonicity at most %.4f' % mono)
    print('(3) largest E/E_thermal %.4f' % ratio)
    print('(4) largest difference from the continuum %.4f (%.4f for b >= 40)' % (cont, cont_long))
    print('shortfall at the Page time, t_w = 0, L/beta > 3: %.3f to %.3f; (1/3) log 2 = %.3f' % (min(D0), max(D0), np.log(2)/3))
    assert worst < .01 and mono < .02 and ratio < 1.01
    json.dump(dict(rows=rows, excess=worst, monotone=mono, energy_ratio=ratio, continuum=cont, continuum_b40=cont_long, Delta_tw0=[min(D0), max(D0)]),
              open(os.path.join(HERE, '..', 'data', 'upper_bound.json'), 'w'), indent=1)

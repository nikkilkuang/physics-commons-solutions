"""Theorem 2 (ring, profile) and Proposition 1 (reversed, halves): explicit pure states of one hole, for free fermions (c = 1).

The hole is a ring of L sites.  It is cut at one bond at time 0 and joined crosswise with an infinite line in its ground state.  S_n(R_t), n = 1, 2, 3, for 0 < t < L.
ring:    boundary-type state exp(-(beta/4-1/2)H)|dimers> (the hole with one exterior), opened immediately (t_w = 0) or after the waiting time t_w = L/10.
         For comparison S(R) when half of the hole has left, for one opening [0,L/2] and for two openings of length L/4 with a closed period of L/4 or L/2.
profile: the same with a temperature that depends on the position (Section 2.3, "Any emission history"): exp(-sum_x (beta(x)/4-1/2) h(x,x+1))|dimers> with beta(x) = beta (1 +- 0.5 cos(2 pi x/L)),
         x = distance from the link, opened immediately.  The radiation has the temperature 1/beta(t).
reversed: the hole (A) of Section 2.5 with w = L/4 and L/8: divided at the time w into the intervals |x| < w and w < |x| < L/2, the closed hole would consist of two intervals in
         the state e^{-(beta/4)H}|a>> (so it is the time reverse of a ring that is made of two intervals, Remark (iv) of Section 2.4).
halves:  other states that are chosen by what the closed hole would look like at the time L/4 if it were divided into two intervals of L/2 sites, around the link and opposite to it:
           product:    both in energy eigenstates (random orbitals, thermal probabilities), not entangled;
           entangled:  in the thermofield double state of temperature 1/beta;
           half:       every second mode entangled as in the thermofield double, the others in eigenstates;
           ground:     both in their ground states (only the logarithms from the cuts and the link remain).
Values are compared with (1+1/n)/2 times 2 s min(t,L-t) plus the logarithms of the free-fermion formula, up to one constant for each n;
for `profile` with the same formula at g(t) = int_0^t beta/beta(x) dx instead of t in 2st and sinh, and -log(g'(t)g'(0))/6 in addition;
for `reversed` with (1+1/n)/2 {[log u(l) + log t]/3 + log(1-chi)/6}, 1-chi = sinh(k(W-l))/[sinh(k(W-l)) + sinh(kl)], where l = t, W = 2w for t < 2w and l = L-t, W = L-2w for t > 2w,
with one constant on each side of t = 2w.

Usage: python3 check_explicit_states.py {ring|profile|reversed|halves} L beta seed      writes ../data/explicit_{ring|profile|reversed|halves}_L<L>_b<beta>.json
"""
import json, math, sys, time
import numpy as np
from scipy.linalg import eigh_tridiagonal, eigvalsh, qr

geo, L, beta, seed = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
t0 = time.time(); rng = np.random.default_rng(seed); s = math.pi/(6*beta)
chain = lambda n: eigh_tridiagonal(np.zeros(n), -0.5*np.ones(n - 1))
def renyi(X):
    q = np.clip(eigvalsh(X @ X.conj().T), 1e-15, 1 - 1e-15)
    return [float(-(q*np.log(q) + (1 - q)*np.log1p(-q)).sum())] + [float(np.log(q**n + (1 - q)**n).sum()/(1 - n)) for n in (2, 3)]
lsinh = lambda d: math.log(beta/math.pi*math.sinh(math.pi*d/beta))
Nb = 2*(L + 20); hole = np.arange(L) + Nb//2; bath = np.r_[np.arange(Nb//2), np.arange(Nb//2) + Nb//2 + L]
sign = 1 if (L//2) % 2 else -1; H = np.diag(np.full(L - 1, -0.5), 1); H[0, -1] = -0.5*sign; eh, Qh = np.linalg.eigh(H + H.T)          # closed shell at half filling
def boundary(e, Q):                                                              # exp(-(beta/4-1/2)H)|dimers> on a ring or an interval
    n = len(e); D = np.zeros((n, n//2)); D[np.arange(0, n, 2), np.arange(n//2)] = D[np.arange(1, n, 2), np.arange(n//2)] = 2**-.5
    return qr(Q@(np.exp(-(beta/4 - .5)*(e - e[0]))[:, None]*(Q.T@D)), mode='economic')[0]
if geo == 'ring':
    psi = boundary(eh, Qh)
    states = {f't_w = {f} L': (Qh*np.exp(-1j*eh*f*L))@(Qh.T@psi) for f in (0, 0.1)}
elif geo == 'profile':
    states, hist = {}, {}; D = np.zeros((L, L//2)); D[np.arange(0, L, 2), np.arange(L//2)] = D[np.arange(1, L, 2), np.arange(L//2)] = 2**-.5; H = H + H.T; far = np.arange(1, L + 1.)
    for amp in (0.5, -0.5):
        b = lambda x: beta*(1 + amp*np.cos(2*np.pi*np.asarray(x)/L)); w = np.zeros((L, L)); i = np.arange(L); w[i, (i + 1) % L] = w[(i + 1) % L, i] = b(far)/4 - .5     # bond (i, i+1) is at the distance i+1 from the link
        ep, Qp = np.linalg.eigh(H*w); name = f'beta(0) = {b(0):g}, beta(L/2) = {b(L/2):g}'; states[name] = qr(Qp@(np.exp(-(ep - ep[0]))[:, None]*(Qp.T@D)), mode='economic')[0]
        x = np.linspace(0, L, 200001); y = beta/b(x); G = np.concatenate([[0], np.cumsum((y[1:] + y[:-1])/2)*(x[1] - x[0])]); hist[name] = (x, G, b)
elif geo == 'reversed':
    def intervals(w):
        C = np.zeros((L, L//2)); C[np.r_[np.arange(w) + L - w, np.arange(w)], :w] = boundary(*chain(2*w)); C[:w, :w] *= sign; C[np.arange(L - 2*w) + w, w:] = boundary(*chain(L - 2*w)); return C
    states = {f'w = L/{q}': (Qh*np.exp(1j*eh*(L//q)))@(Qh.T@intervals(L//q)) for q in (4, 8)}
else:
    h = L//2; e2, Q2 = chain(h); nF = 1/(1 + np.exp(beta*e2)); far = np.arange(h) + L//4; near = np.r_[np.arange(h//2) + 3*L//4, np.arange(h//2)]
    Q3 = Q2.copy(); Q3[h//2:] *= sign                                            # orbitals of the half around the link; the closing bond of the ring has the sign `sign`
    def halves(kind):
        C = np.zeros((L, h)); p = h - 1 - np.arange(h)                            # orbital p[k] of the other half has the energy -e2[k]
        if kind == 'ground': C[near, :h//2] = Q3[:, :h//2]; C[far, h//2:] = Q2[:, :h//2]; return C
        if kind == 'product':
            occ = []
            while len(occ) < 2:
                o = rng.random(h) < nF
                if o.sum() == h//2: occ.append(o)
            C[near, :h//2] = Q3[:, occ[0]]; C[far, h//2:] = Q2[:, occ[1]]; return C
        for k in range(h):                                                       # one particle in sqrt(n_k)|near k> + sqrt(1-n_k)|far p(k)>
            a = nF[k] if kind == 'entangled' or k % 2 else float(rng.random() < nF[k])
            C[near, k] = math.sqrt(a)*Q3[:, k]; C[far, k] = math.sqrt(1 - a)*Q2[:, p[k]]
        return C
    states = {k + tag: (Qh*np.exp(1j*eh*L/4))@(Qh.T@halves(k)) for k, tag in (('product', ' 1'), ('product', ' 2'), ('product', ' 3'), ('entangled', ''), ('half', ''), ('ground', ''))}
ts = (np.arange(2, 39)/40 if geo == 'reversed' else np.arange(1, 20)/20)*L; ell = lambda t: min(t, L - t); logs = lambda t: (lsinh(ell(t)) + math.log(t))/3; full = 2*s*L
eb, Qb = chain(Nb); e, Q = chain(L + Nb); vac = Q[bath].T@Qb[:, :Nb//2]; out = {}
for name, C in states.items():
    coef = np.concatenate([Q[hole].T@C, vac], axis=1); S = np.array([renyi((Q[hole]*np.exp(-1j*e*t))@coef) for t in ts]); rec = dict(S=S.tolist())
    line = f'{geo}, {name}: S(R) at the Page time {S[len(ts)//2, 0]:.2f}'
    if name in ('t_w = 0 L', 'entangled'):
        dev = np.array([[S[i, n - 1] - (1 + 1/n)/2*logs(t) for n in (1, 2, 3)] for i, t in enumerate(ts)]); c = np.median(dev, axis=0); rec['deviation'] = (dev - c).tolist(); rec['constants'] = c.tolist()
        line += '; S_n minus formula, largest deviation from a constant for n = 1, 2, 3: ' + ', '.join(f'{x:.2f}' for x in abs(dev - c).max(axis=0)) + f' (S_n up to {S[:, 0].max():.1f}, {S[:, 1].max():.1f}, {S[:, 2].max():.1f})'
    if geo == 'profile':
        x, G, b = hist[name]; g = lambda t: min(np.interp(t, x, G), G[-1] - np.interp(t, x, G)); half0 = s*G[-1]
        dev = np.array([[S[i, n - 1] - (1 + 1/n)/2*(lsinh(g(t)) - .5*math.log(beta**2/(b(t)*b(0))) + math.log(t))/3 for n in (1, 2, 3)] for i, t in enumerate(ts)]); c = np.median(dev, axis=0); rec.update(deviation=(dev - c).tolist(), constants=c.tolist(), S0_half=half0)
        line = f'profile, {name}: S_0/2 = {half0:.2f}; constants ' + ', '.join(f'{x:.2f}' for x in c) + '; largest deviation ' + ', '.join(f'{x:.2f}' for x in abs(dev - c).max(axis=0)) + f' (S_n up to {S[:, 0].max():.1f}, {S[:, 1].max():.1f}, {S[:, 2].max():.1f})'
    if geo == 'reversed':
        w = L/int(name[6:]); k = 2*math.pi/beta; ls = lambda x: x + math.log1p(-math.exp(-2*x)) - math.log(2); lu = lambda l: ls(k*l) - math.log(k) - .5*(k*l + math.log1p(math.exp(-2*k*l)) - math.log(2)); rec['sides'] = {}
        def f(t):
            l, W = (t, 2*w) if t < 2*w else (L - t, L - 2*w); return (lu(l) + math.log(t))/3 + (ls(k*(W - l)) - np.logaddexp(ls(k*(W - l)), ls(k*l)))/6
        at = lambda i: ', '.join(f'{x:.2f}' for x in S[i]); i0 = np.argmin(abs(ts - 2*w)); line = f'reversed, {name}: S_n at t = 2w: {at(i0)}; at the Page time: {at(np.argmin(abs(ts - L/2)))}; largest: ' + ', '.join(f'{x:.1f}' for x in S.max(axis=0))
        for side, idx in (('t < 2w', range(i0)), ('t > 2w', range(i0 + 1, len(ts)))):
            dev = np.array([[S[i, n - 1] - (1 + 1/n)/2*f(ts[i]) for n in (1, 2, 3)] for i in idx]); c = np.median(dev, axis=0); rec['sides'][side] = dict(constants=c.tolist(), deviation=abs(dev - c).max(axis=0).tolist())
            line += f'; {side}: constants ' + ', '.join(f'{x:.2f}' for x in c) + ', largest deviation ' + ', '.join(f'{x:.2f}' for x in abs(dev - c).max(axis=0))
    out[name] = rec; print(line, flush=True)
if geo == 'ring':
    step = lambda C, t: Q@(np.exp(-1j*e*t)[:, None]*(Q.T@C)); half = L//4; start = np.zeros((L + Nb, L//2 + Nb//2), complex)
    start[np.ix_(hole, range(L//2))] = states['t_w = 0 L']; start[np.ix_(bath, range(L//2, L//2 + Nb//2))] = Qb[:, :Nb//2]; first = step(start, half); twice = {}
    for wait in (0, L//4, L//2):                                                 # the link is closed for the time wait after the first opening
        C = first.copy(); C[hole] = Qh@(np.exp(-1j*eh*wait)[:, None]*(Qh.T@C[hole])); C[bath] = Qb@(np.exp(-1j*eb*wait)[:, None]*(Qb.T@C[bath]))
        twice[f'{wait/L:g}'] = renyi(step(C, half)[hole])
    out['two openings'] = twice; print('ring, opened for L/4, closed for x L, opened for L/4: S(R) = ' + ', '.join(f'{v[0]:.2f} (x = {k})' for k, v in twice.items()))
print(f'{geo}, L = {L}, beta = {beta:g}: S_0/2 = {full/2:.1f}; {time.time()-t0:.0f} s')
json.dump(dict(geometry=geo, L=L, beta=beta, seed=seed, S0_half=full/2, t_over_L=(ts/L).tolist(), states=out), open(f'../data/explicit_{geo}_L{L}_b{sys.argv[3]}.json', 'w'), indent=0)

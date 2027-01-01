# Independent test of (I2): data ds^2 + gamma_s, K = k ds^2 + ds.w + w.ds + kappa on (-1,1) x T^2, all fields depending on s only;
# gamma, P, w continuous at s = 0; II, k, trace-free part of kappa jump. Mollified fields as in A.1. Derivatives of the mollified
# fields are taken exactly: f' = f'_pm * phi_sigma (f continuous), gamma'' = [gamma'] phi_sigma + gamma''_pm * phi_sigma.
# Claim: |E_0|, |E_1| <= C (sigma phi_sigma + sigma), C independent of sigma; then 16 pi(mu-|J|) > 0 follows for strict data.
import numpy as np
from scipy.integrate import quad
Z = quad(lambda t: np.exp(-1/(1-t*t)), -1, 1)[0]
bump = lambda t: np.where(abs(t) < 1, np.exp(-1/np.maximum(1-t*t, 1e-12)), 0)/Z
xg, wg = np.polynomial.legendre.leggauss(200)
def one(seed):
    rng = np.random.default_rng(seed)
    S = [dict(a1=rng.normal(size=2), a2=rng.normal(size=2), k=rng.normal(size=2), d=rng.normal(size=2), o=rng.normal(size=2),
              P1=rng.normal(), w1=rng.normal(size=2)) for _ in (0, 1)]
    P0, w0 = rng.normal(), rng.normal(size=2); S[0]['a1'] += 2; S[1]['a1'] -= 2
    def F(q, s):   # one-sided fields: gamma, gamma', gamma'', k, d, o, P, P', w, w'
        a = np.outer(q['a1'], s) + np.outer(q['a2'], s*s); a1 = q['a1'][:,None] + 2*np.outer(q['a2'], s); g = np.exp(2*a)
        return [g, 2*a1*g, (4*q['a2'][:,None] + 4*a1**2)*g, q['k'][0]+q['k'][1]*s, q['d'][0]+q['d'][1]*s, q['o'][0]+q['o'][1]*s,
                P0+q['P1']*s, 0*s+q['P1'], w0[:,None]+np.outer(q['w1'], s), 0*w0[:,None]*s+q['w1'][:,None]]
    def constr(g, gp, gpp, k, d, o, P, Pp, w, wp):
        II = gp/2; H = (II/g).sum(0)
        # kappa = kappa_0 + P gamma/2; kappa_0 is made trace-free for the metric g, as in A.1
        kap = np.array([(P/2 + d)*g[0], (P/2 - d)*g[1]]); off = o
        k2 = ((kap/g)**2).sum(0) + 2*off**2/(g[0]*g[1])
        mu = -(gpp/g).sum(0) + 3*((II/g)**2).sum(0) - H*H + 2*k*P + P*P - 2*(w*w/g).sum(0) - k2
        return mu, k*H - (II*kap/g**2).sum(0) - Pp, wp + H*w
    res = []
    for sig in (1e-2, 1e-3, 1e-4, 1e-5):
        t = np.linspace(-1.5, 1.5, 601); m = None; th = np.zeros_like(t)
        for side, q in enumerate(S):
            lo = np.clip(t, -1, 1) if side == 0 else -np.ones_like(t); hi = np.ones_like(t) if side == 0 else np.clip(t, -1, 1)
            acc = None
            for x, w_ in zip(xg, wg):        # convolution over the part that lies on this side: u in (lo,hi), value at s - sigma u
                u = lo + (hi-lo)*(x+1)/2; W = w_*(hi-lo)/2*bump(u); vals = [f*W for f in F(q, sig*(t-u))]
                acc = vals if acc is None else [A+B for A, B in zip(acc, vals)]
                if side == 1: th += W
            m = acc if m is None else [A+B for A, B in zip(m, acc)]
        jump = 2*(S[1]['a1'] - S[0]['a1']); m[2] = m[2] + jump[:,None]*bump(t)/sig
        mu, Js, JA = constr(*m); z = np.zeros(1); e = [constr(*F(q, z)) for q in S]
        conv = lambda i: (1-th)*e[0][i] + th*e[1][i]
        Hj = (S[0]['a1'] - S[1]['a1']).sum(); den = bump(t) + sig
        E0 = mu - 2*Hj*bump(t)/sig - conv(0); E1 = np.sqrt((Js-conv(1))**2 + ((JA-conv(2))**2).sum(0))
        res.append((np.max(abs(E0)/den), np.max(E1/den)))
    return res
for seed in range(4):
    print('data', seed, ' (sup|E0|, sup|E1|)/(sigma phi_sigma+sigma) for sigma = 1e-2..1e-5:', '  '.join('(%.1f, %.1f)' % r for r in one(seed)))

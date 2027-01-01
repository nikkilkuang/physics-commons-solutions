"""Prop 5.1(a) with many admissible histories h (not only periodic ones): all claims of (a)."""
import numpy as np
from dde import *
kappa, lam, d1, eta1 = .06, .616, .07, .0054; c, c1 = np.exp(kappa), np.exp(d1)
rng = np.random.default_rng(1); M = 60
def hist(a, knots):                      # piecewise linear h with values knots[0..M] at the grid points
    H = a/M; t = -a+H*(np.arange(M)[:, None]+(nodes+1)/2); y = (nodes+1)/2; hh = knots[:-1, None]*(1-y)+knots[1:, None]*y; return PW(-a, H, t+hh)
worst = {}
def rec(k, v): worst[k] = min(worst.get(k, 1e9), v)
for a in [3.0, 3.0076, 3.1, 3.5, 4.0, 5.0]:
    eps = np.exp(-a); tests = [np.zeros(M+1), np.r_[np.full(M, kappa), 0], np.linspace(kappa, 0, M+1), np.r_[0, np.full(M-1, kappa), 0]]
    tests += [np.r_[kappa*rng.random(M), 0] for _ in range(20)]+[np.r_[kappa*(rng.random(M) > .5), 0] for _ in range(20)]
    tests += [np.r_[np.where(np.arange(M) < j, kappa, 0), 0] for j in range(0, M, 5)]+[np.r_[np.where(np.arange(M) >= j, kappa, 0), 0] for j in range(0, M, 5)]
    for kn in tests:
        H = a/M; x = propagate(hist(a, kn), a, M, None, int(np.ceil((c+np.exp(a)/lam+3)/H)))
        t = x.times().ravel(); v = x.v.ravel(); pos = t > 1e-9; t, v = t[pos], v[pos]
        F = PW(x.t0, x.H, np.exp(x.v)); mass = F.integral(); Mm = mass(np.array([2*a]))[0]
        ch = np.where(np.sign(v[1:])*np.sign(v[:-1]) < 0)[0]; zeros = [bisect(x, t[i], t[i+1]) for i in ch]
        z = zeros[0]; p = zeros[1]
        assert len([q for q in zeros if q <= Mm+d1]) == 2, (a, zeros, Mm)
        rec('z-a', z-a); rec('2a-z', 2*a-z); rec('p-M', p-Mm); rec('M+d1-p', Mm+d1-p); rec('M/a-6.3', Mm/a-6.3); rec('upper M', c+np.exp(a)/lam-Mm)
        s = t[(t >= 3*a) & (t < p)]; rec('(5.7)', (s-Mm-x(s)).min()); rec('eta1-int', eta1-(mass(np.array([3*a]))[0]-Mm)); rec("x'(p)", 1-np.exp(x(np.array([p-a]))[0]))
        s = np.linspace(0, 2*a, 4001); u = np.exp(s-a); I = s-x(s); rec('I-lam(u-eps)', (I-lam*(u-eps)).min()); rec('c(u-eps)-I', (c*(u-eps)-I).min()); rec('x(2a)<0', -x(np.array([2*a]))[0])
for k, v in worst.items(): print('%-16s smallest margin %.6g' % (k, v))

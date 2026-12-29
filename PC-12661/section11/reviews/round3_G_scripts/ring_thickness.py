"""Effective conformal thickness int ds/M of the ring for f=T p(1-s(1-cos 2n th)/2), q=|dZ|^2 (only to choose parameters)."""
import numpy as np
R0 = 1.01; R = 4.1*R0
def prof(r, eta):
    x = np.maximum((r-R0)/(R-R0), 1e-12); g = np.exp(1-1/x); p = 1-g; dp = -g/x**2/(R-R0); s = np.exp(-eta/x); ds = s*eta/x**2/(R-R0); return p, dp, s, ds
def thick(T, n, eta):
    s0, w = np.polynomial.legendre.leggauss(60); ed = np.concatenate((np.geomspace(1e-5, .5, 30), 1-np.geomspace(.5, 1e-5, 30)[1:])); L = np.log(R/R0); tot = 0
    ed = np.concatenate(([0.], ed, [1.]))
    for a, b in zip(ed[:-1], ed[1:]):
        u = (a+b)/2+(b-a)/2*s0; r = R0*np.exp(L*u); p, dp, s, ds = prof(r, eta); c = (1-np.cos((np.arange(4000)+.5)/4000*np.pi))/2; sn = np.sin((np.arange(4000)+.5)/4000*np.pi)
        fr = T*(dp[:, None]*(1-s[:, None]*c)-p[:, None]*ds[:, None]*c); ft = T*n*(p*s/r)[:, None]*sn
        M = np.mean(np.sqrt(1+fr**2+ft**2)/(1+fr**2), 1); tot += (b-a)/2*L*(w/M).sum()
    return tot
print('available: log(1.1307/R0) = %.4f' % np.log(1.1307/R0))
for eta in (.05, .1, .2):
    for n in (45, 90, 180): print('eta', eta, 'n', n, ' '.join('T=%g: %.4f' % (T, thick(T, n, eta)) for T in (.5, 1, 2, 3, 4, 6)))

"""Referee's own solver (independent of the authors' code).
x'(s) = 1 - F(s-a), F = e^x.   Piecewise Chebyshev representation, method of steps, return map iteration.
All functions are stored on steps of length H = a/M; on every step values at the K Chebyshev-Lobatto nodes."""
import numpy as np
from numpy.polynomial import chebyshev as C
from numpy.polynomial import legendre as Le
K = 14
nodes = -np.cos(np.pi*np.arange(K)/(K-1))            # Lobatto nodes in [-1,1], increasing
V = C.chebvander(nodes, K-1); Vinv = np.linalg.inv(V)
# integration matrix: values -> values of the primitive (from the left end) at the nodes
def _integration():
    M = np.zeros((K, K))
    for j in range(K):
        e = np.zeros(K); e[j] = 1; c = Vinv@e; p = C.chebint(c); M[:, j] = C.chebval(nodes, p)-C.chebval(-1, p)
    return M
INT = _integration()

class PW:
    """piecewise polynomial on [t0, t0+n*H]"""
    def __init__(self, t0, H, vals): self.t0, self.H, self.v = t0, H, np.array(vals)
    @property
    def n(self): return len(self.v)
    @property
    def t1(self): return self.t0+self.H*self.n
    def times(self): return self.t0+self.H*(np.arange(self.n)[:, None]+(nodes+1)/2)
    def __call__(self, t):
        t = np.asarray(t, float); r = (t-self.t0)/self.H; i = np.clip(np.floor(r).astype(int), 0, self.n-1); y = 2*(r-i)-1
        c = self.v@Vinv.T; T = C.chebvander(y.ravel(), K-1); return np.einsum('ij,ij->i', c[i.ravel()], T).reshape(t.shape)
    def integral(self):
        """primitive from t0"""
        w = self.H/2*(self.v@INT.T); base = np.concatenate([[0], np.cumsum(w[:, -1])[:-1]]); return PW(self.t0, self.H, w+base[:, None])

def propagate(hist, a, M, periods_guess, nsteps):
    """hist: PW on [-a,0] with M steps; returns x on [-a, nsteps*H]"""
    H = a/M; vals = [hist.v[i] for i in range(M)]
    x0 = hist.v[-1, -1]
    for j in range(nsteps):
        F = np.exp(vals[j]); g = 1-F; w = H/2*(INT@g); vals.append(x0+w); x0 = vals[-1][-1]
    return PW(-a, H, vals)

def bisect(f, lo, hi):
    flo = f(np.array([lo]))[0]
    for _ in range(80):
        m = (lo+hi)/2; fm = f(np.array([m]))[0]
        if (fm > 0) == (flo > 0): lo = m
        else: hi = m
    return (lo+hi)/2

def orbit(a, M=80, iters=60, h0=None, tol=1e-14, verbose=False):
    """slowly oscillating periodic orbit by iteration of the return map; returns (x on [-a, P+...], P, z)"""
    H = a/M; t = -a+H*(np.arange(M)[:, None]+(nodes+1)/2); hist = PW(-a, H, t if h0 is None else t+h0(t)); Pold = None
    for it in range(iters):
        Pmax = 1.3*np.exp(a)/0.9+3*a+20
        x = propagate(hist, a, M, None, int(np.ceil(Pmax/H)))
        ts = x.times(); v = x.v; s = np.sign(v[:, 0])
        # first upward zero after s > a
        up = [i for i in range(2*M, x.n) if v[i, 0] < 0 <= v[i, -1]]
        dn = [i for i in range(M, x.n) if v[i, 0] > 0 >= v[i, -1]]
        P = bisect(x, ts[up[0], 0], ts[up[0], -1]); z = bisect(x, ts[dn[0], 0], ts[dn[0], -1])
        new = PW(-a, H, x(P+t)); err = np.abs(new.v-hist.v).max(); hist = new
        if verbose: print(it, P, z, err)
        if err < tol*10: break
    return x, P, z, err

if __name__ == '__main__':
    import sys
    for a in [3.0, 3.0076313, 3.5, 4.0, 5.0]:
        x, P, z, err = orbit(a)
        print('a=%.7f  P=%.10f  L=%.10f  z=%.8f  x(-a)+a=%.8f  conv %.1e' % (a, P, P/a, z, x(np.array([-a]))[0]+a, err))

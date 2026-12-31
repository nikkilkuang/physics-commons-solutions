"""Referee's reference solver: periodic orbits of x'(t) = -alpha (e^{x(t-1)}-1) by direct time integration (method of steps, Chebyshev collocation on every unit
interval) and Newton's method for  x(L+theta) = x(theta), theta in [-1,0],  x(0) = 0.  The period L = 2 pi/omega is given, alpha is unknown.
No Fourier series and no formula of the reviewed text is used.  Floating point (double), not rigorous."""
import numpy as np
from numpy.polynomial import chebyshev as Ch
M_ = 48
c = (1-np.cos(np.pi*np.arange(M_+1)/M_))/2                     # nodes in [0,1], c[0] = 0, c[-1] = 1
V = Ch.chebvander(2*c-1, M_); Vi = np.linalg.inv(V)
Bint = np.zeros((M_+1, M_+1))
for k in range(M_+1):
    e = np.zeros(M_+1); e[k] = 1; q = Ch.chebint(e, lbnd=-1)/2; Bint[:, k] = Ch.chebval(2*c-1, q)
Bint = Bint@Vi                                                 # values at nodes -> values of the integral from 0
def interp(pts): return Ch.chebvander(2*np.asarray(pts)-1, M_)@Vi

def flow(y, al, steps):
    """segments X[j] = x on [j-1, j], j = 0..steps at the nodes, and the derivatives with respect to (y, alpha)"""
    X = [y]; dX = [np.hstack([np.eye(M_+1), np.zeros((M_+1, 1))])]
    for _ in range(steps):
        E = np.exp(X[-1]); F = E-1; dF = E[:, None]*dX[-1]
        X.append(X[-1][-1]-al*(Bint@F)); d = dX[-1][-1][None, :]-al*(Bint@dF); d[:, -1] -= Bint@F; dX.append(d)
    return X, dX

def residual(y, al, L):
    X, dX = flow(y, al, int(np.ceil(L))); t = L-1+c; j = np.minimum(np.floor(t).astype(int), int(np.ceil(L))-1)       # t in [j, j+1] = segment j+1
    val = np.zeros(M_+1); dv = np.zeros((M_+1, M_+2)); dt = np.zeros(M_+1)
    for q in np.unique(j):
        i = np.nonzero(j == q)[0]; P = interp(t[i]-q); val[i] = P@X[q+1]; dv[i] = P@dX[q+1]; dt[i] = P@(-al*(np.exp(X[q])-1))
    G = np.append(val-y, y[-1]); J = np.vstack([dv-np.hstack([np.eye(M_+1), np.zeros((M_+1, 1))]), np.eye(M_+2)[M_][None, :]])
    return G, J, np.append(dt, 0.0), X
def newton(y, al, om, tol=1e-13, itmax=12):
    L = 2*np.pi/om
    for it in range(itmax):
        G, J, dt, X = residual(y, al, L); s = np.linalg.solve(J, G); y = y-s[:-1]; al = al-s[-1]
        if abs(s).max() < tol*50: break
    G, J, dt, X = residual(y, al, L); v = np.linalg.solve(J, -dt)                                                       # d(y, alpha)/dL
    return y, al, v[-1]*(-L/om), abs(G).max(), v*(-L/om), X            # dalpha/domega = dalpha/dL * (-2 pi/omega^2)
def start(delta=0.01):
    om = np.pi/2-delta; s = 5*delta; al = np.pi/2+3.71*delta; th = c-1
    return om, *newton(np.log1p(2*np.sqrt(s)*np.sin(om*th)), al, om)
def branch(oms):
    """solutions at the given frequencies (any order), continued from omega = pi/2-0.01"""
    oms = np.asarray(oms, float); res = {}; om0, y0, a0, da0, r0, v0, X0 = start()
    for part in (np.sort(oms[oms >= om0]), np.sort(oms[oms < om0])[::-1]):
        om, y, a, v = om0, y0, a0, v0
        for o in part:
            while om != o:
                new = o if abs(o-om) <= 0.004 else om+0.004*np.sign(o-om); st = new-om
                yn = y+st*v[:-1]
                if new > np.pi/2-0.0099: yn = y*np.sqrt(max(np.pi/2-new, 1e-12)/(np.pi/2-om))       # square-root scaling at the Hopf point
                y, a, da, r, v, X = newton(yn, a+st*v[-1], new); om = new
            res[float(o)] = (a, da if om != om0 else da0, r if om != om0 else r0, y, X if om != om0 else X0)
    return [res[float(o)] for o in oms]
if __name__ == '__main__':
    for o, (a, da, r, y, X) in zip([1.57, 1.5, 1.4, 1.2, 1.0, 0.9, 0.885], branch([1.57, 1.5, 1.4, 1.2, 1.0, 0.9, 0.885])):
        L = 2*np.pi/o; print('omega %.4f  alpha %.12f  dalpha/domega %.10f  L %.10f  dL/dalpha %.10f  x(-1)+alpha %.10f  amplitude %.4f  residual %.1e' % (o, a, da, L, -L/o/da, y[0]+a, max(x.max() for x in X), r))

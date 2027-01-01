"""Explicit 4-parameter family of bounded continuum weights (theta=2 pi d/p, d=p/20 by default):
  f(x) = 0 for |x|<theta ;  f(x) prop. to max(0, 1 + B exp(-u/l) + B1 exp(-u/.2) + B2 exp(-u/.6) + C cos x),  u=(|x|-theta)/theta, |x|>=theta.
psi=(B,B1,B2,C), l fixed (default .05).  Discretized with the trapezoidal rule: the bins |a|=d carry weight 1/2."""
import numpy as np
def cfam(psi, p, l=0.05, q=20):
    B, B1, B2, C = psi; d = p//q; assert d*q == p; a = np.minimum(np.arange(p), p-np.arange(p)); u = (a-d)/d; x = 2*np.pi*a/p; uu = np.maximum(u, 0)
    f = np.where(a >= d, np.maximum(1+B*np.exp(-uu/l)+B1*np.exp(-uu/.2)+B2*np.exp(-uu/.6)+C*np.cos(x), 0), 0.0); f[a == d] *= 0.5
    return f*p/f.sum()
def cfam_mid(psi, d, l=0.05):
    """same continuum weight, midpoint rule: p=20 d-10 states, theta=2 pi (d-1/2)/p lies half way between two grid points, no edge weight"""
    B, B1, B2, C = psi; p = 20*d-10; a = np.minimum(np.arange(p), p-np.arange(p)); u = (a-(d-.5))/(d-.5); x = 2*np.pi*a/p; uu = np.maximum(u, 0)
    f = np.where(a >= d, np.maximum(1+B*np.exp(-uu/l)+B1*np.exp(-uu/.2)+B2*np.exp(-uu/.6)+C*np.cos(x), 0), 0.0); return f*p/f.sum()
def cfam_cell(psi, p, l=0.05, q=20, m=400):
    """same continuum weight, cell averages: f_a = mean of f(x) over the cell |x-x_a|<=pi/p (half of the cell |a|=d is forbidden), so the mass of every cell is exact"""
    B, B1, B2, C = psi; d = p//q; assert d*q == p; y = (np.arange(p)[:, None]+(np.arange(m)+.5)/m-.5) % p; y = np.minimum(y, p-y); u = (y-d)/d; uu = np.maximum(u, 0)
    f = np.where(u >= 0, np.maximum(1+B*np.exp(-uu/l)+B1*np.exp(-uu/.2)+B2*np.exp(-uu/.6)+C*np.cos(2*np.pi*y/p), 0), 0.0).mean(1); f = (f+np.r_[f[0], f[1:][::-1]])/2
    return f*p/f.sum()

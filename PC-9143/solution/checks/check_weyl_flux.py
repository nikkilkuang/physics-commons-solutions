"""Exact identity used for the amplitude (solution.md, Section 4.2): if c(x_n, xi_n) is compactly supported (or Schwartz) in x_n, then
 int dx_n [c^w(x_n, h D) 1](x_n) = int c(m, 0) dm.
Numerical check with a non-symmetric symbol c(x,xi) = exp(-(x-.3)^2) cos(2 xi + x) /(1+xi^2) -> tested via its xi-Fourier transform:
 Weyl kernel K(x,y) = (2 pi h)^{-1} int e^{i(x-y)xi/h} c((x+y)/2, xi) dxi; int int K dx dy must equal int c(m,0) dm."""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(_v, '2')     # few BLAS threads, also when the script is run alone
import numpy as np
h = 0.37
xi = np.linspace(-60, 60, 24001); dxi = xi[1]-xi[0]
m = np.linspace(-6, 7, 401); dm = m[1]-m[0]
r = np.linspace(-14, 14, 1401); dr = r[1]-r[0]
env = np.exp(-xi**2/18)                                 # makes the xi-integral absolutely convergent; c(m,0) is unchanged
tot = 0
for rr in r:
    e = np.exp(1j*rr*xi/h)*env/(1+xi**2)
    A = (e*np.cos(2*xi)).sum()*dxi; B = (e*np.sin(2*xi)).sum()*dxi
    tot += (np.exp(-(m-.3)**2)*(np.cos(m)*A-np.sin(m)*B)).sum()*dm*dr/(2*np.pi*h)
ref = (np.exp(-(m-.3)**2)*np.cos(m)).sum()*dm
print("double integral of the kernel:", tot, " int c(m,0)dm:", ref); assert abs(tot-ref) < 1e-6; print("OK")

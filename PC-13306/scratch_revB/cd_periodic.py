"""Independent nonlinear contour dynamics for two 2pi-periodic graphs f1<f2, theta1 below f1, theta2 above f2, K=r^(-2al).
Image sums by Hurwitz zeta (analytic continuation) and Taylor series in y (|y|<<2pi)."""
import numpy as np, mpmath as mp
from numba import njit, prange
@njit(parallel=True, fastmath=True)
def _rhs(f, fp, c2, C, al, th1, th2, h, zc):
    N = f.shape[1]; nl = C.shape[0]; v = np.zeros((2,N)); U = np.zeros((2,N))
    for a in prange(2*N):
        i = a//N; m = a%N; s = 0.0; uu = 0.0
        for k in range(2):
            sg = -th1 if k==0 else th2; t = 0.0; tk = 0.0
            for j in range(N):
                d = m-j; 
                if d>N//2: d -= N
                if d<=-N//2-1: d += N
                x = d*h; y = f[i,m]-f[k,j]; y2 = y*y
                r2 = x*x+y2; w = 0.0
                if not (i==k and d==0): w = r2**(-al)
                ad = abs(d); pw = 1.0
                for l in range(nl):
                    w += C[l,ad]*pw; pw *= y2
                t += w*(fp[k,j]-fp[i,m]); tk += w
            t *= h
            if i==k: t -= 2*zc*h**(3-2*al)*c2[i,m]
            s += sg*t; uu += sg*tk*h
        v[i,m] = s; U[i,m] = uu
    return v, U
class CD:
    def __init__(s, N, al, th, nl=6):
        s.N, s.al, s.th = N, al, th; s.h = 2*np.pi/N; s.x = s.h*np.arange(N); s.k = np.fft.fftfreq(N,1/N)
        s.zc = float(mp.zeta(2*mp.mpf(al)-2)); s.C = np.zeros((nl,N//2+1)); mp.mp.dps = 20
        for j in range(N//2+1):
            u = mp.mpf(j)/N
            for l in range(nl):
                e = 2*mp.mpf(al)+2*l; b = mp.binomial(-mp.mpf(al), l)
                val = mp.zeta(e,1+u)+mp.zeta(e,1-u)
                if l==0: val -= 2*mp.zeta(e)
                s.C[l,j] = float(b*(2*mp.pi)**(-e)*val)
        s.filt = np.exp(-36*(np.abs(s.k)/(N/2))**24)
    def d(s, f, n):
        g = (1j*s.k)**n
        if n%2: g = g.copy(); g[s.N//2] = 0
        return np.fft.ifft(g*np.fft.fft(f,axis=1),axis=1).real
    def rhs(s, f):
        fp, f2, f3 = s.d(f,1), s.d(f,2), s.d(f,3); q = 1+fp**2
        c2 = f3/2*q**(-s.al)-s.al*fp*f2**2*q**(-s.al-1)
        v, U = _rhs(f, fp, c2, s.C, s.al, float(s.th[0]), float(s.th[1]), s.h, s.zc); s.V = U.mean(); v = v+s.V*fp  # drop the common drift (translation)
        return np.fft.ifft(s.filt*np.fft.fft(v,axis=1),axis=1).real
    def step(s, f, dt):
        a = s.rhs(f); b = s.rhs(f+dt/2*a); c = s.rhs(f+dt/2*b); d = s.rhs(f+dt*c); return f+dt/6*(a+2*b+2*c+d)

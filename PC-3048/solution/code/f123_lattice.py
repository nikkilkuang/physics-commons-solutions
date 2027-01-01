"""Full (unreduced) schematic mode-coupling model on a periodic cubic lattice at its A3 point.
   tau phi' + phi + int_0^t m(t-u) phi'(u) du = 0,   m_x = (v1+dv_x) phi_x + v2 phi_x^2 + v3 phi_x^3 + kap sum_nb (phi_nb - phi_x)
A3 of the F123 family: mu2 = 1 - (1-f)^3 (v2+3 v3 f) = 0, mu3 = 1 - (1-f)^4 v3 (F13 model: f=1/3, v1=9/8, v3=27/8, mu3=1/3).
Couplings of the A3 equation: Gamma = (1-f)^2 kap (lattice constant 1), s_x = (1-f) f dv_x, sigma = (1-f)(dv1 f + dv3 f^3).
Block-doubling scheme (Fuchs et al.); every time step solved by Gauss-Seidel/Newton from the previous value."""
import os; os.environ.setdefault('NUMBA_NUM_THREADS', '1')
import numpy as np
from numba import njit
from scipy.optimize import brentq
def a3_params(mu3):
    """f, v1, v2, v3 at the A3 point with given mu3 (mu3=1/3 <-> v2=0)"""
    def vs(f):
        v3 = (1-mu3)/(1-f)**4; v2 = 1/(1-f)**3-3*v3*f; v1 = 1/(1-f)**2-2*v2*f-3*v3*f*f; return v1, v2, v3
    F = lambda f: f/(1-f)-sum(v*f**k for k, v in enumerate(vs(f), 1))
    fs = np.linspace(0.01, 0.95, 400); val = [F(x) for x in fs]
    i = [k for k in range(399) if val[k]*val[k+1] < 0][0]; f = brentq(F, fs[i], fs[i+1], xtol=1e-15); return (f, *vs(f))
@njit(fastmath=True, error_model='numpy', cache=True)
def _solve(dv, nbr, v1, v2, v3, kap, h, N, ndouble, tol):
    n = len(dv); z = nbr.shape[1]; P = np.zeros((2*N+1, n)); M = np.zeros((2*N+1, n)); dP = np.zeros((2*N+1, n)); dM = np.zeros((2*N+1, n))
    out = np.zeros((ndouble*N+N, 4)); no = 0; C = np.zeros(n)
    def ker(p, m):
        for x in range(n):
            s = 0.0
            for j in range(z): s += p[nbr[x, j]]
            m[x] = (v1+dv[x]+(v2+v3*p[x])*p[x])*p[x]+kap*(s-z*p[x])
    P[0] = 1.0; ker(P[0], M[0])
    for i in range(1, N+1):
        P[i] = np.exp(-i*h); ker(P[i], M[i]); dP[i] = 0.5*(P[i]+P[i-1]); dM[i] = 0.5*(M[i]+M[i-1])
    for b in range(ndouble):
        for i in range(N+1, 2*N+1):
            ib = i//2; q = P[i-1]; q2 = P[i-2]; mm = M[i-ib]; pp = P[ib]; m1 = M[i-1]; d1 = dP[1]; e1 = dM[1]
            for x in range(n): C[x] = (-2*q[x]+0.5*q2[x])/h+mm[x]*pp[x]-m1[x]*d1[x]-q[x]*e1[x]
            for k in range(2, ib+1):
                A, B, D = M[i-k+1], M[i-k], dP[k]
                for x in range(n): C[x] += (A[x]-B[x])*D[x]
            for k in range(2, i-ib+1):
                A, B, D = P[i-k+1], P[i-k], dM[k]
                for x in range(n): C[x] += (A[x]-B[x])*D[x]
            p = P[i]; p[:] = q
            for it in range(10000):
                e = 0.0
                for x in range(n):
                    s = 0.0
                    for j in range(z): s += p[nbr[x, j]]
                    a0 = 1.5/h+1+e1[x]; w = 1-d1[x]; y = p[x]; w1 = v1+dv[x]-z*kap
                    F = a0*y-w*(((v3*y+v2)*y+w1)*y+kap*s)+C[x]; dF = a0-w*((3*v3*y+2*v2)*y+w1)
                    st = F/max(dF, 1e-3*a0); p[x] = y-st; e = max(e, abs(st))
                if e < tol: break
            ker(p, M[i]); 
            for x in range(n): dP[i, x] = 0.5*(p[x]+q[x]); dM[i, x] = 0.5*(M[i, x]+m1[x])
            a1 = a2 = 0.0
            for x in range(n): a1 += p[x]; a2 += p[x]*p[x]
            a3 = 0.0; il = 1/np.log(i/(i-1.0))
            for x in range(n): w = (q[x]-p[x])*il; a3 += w*w
            out[no, 0] = i*h; out[no, 1] = a1/n; out[no, 2] = a2/n; out[no, 3] = a3/n; no += 1      # last column: <(d phi/d ln t)^2>
        for i in range(1, N+1):
            P[i] = P[2*i]; M[i] = M[2*i]; dP[i] = 0.5*(dP[2*i-1]+dP[2*i]); dM[i] = 0.5*(dM[2*i-1]+dM[2*i])
        h *= 2
    return out[:no], P[N].copy()
def neighbours(L, d):
    I = np.arange(L**d).reshape((L,)*d); return np.stack([np.roll(I, s, ax).ravel() for ax in range(d) for s in (1, -1)], 1)
def run(L, d, kap, dv, par, dsig=0.0, h=1e-4, N=32, ndouble=80, tol=1e-12):
    """dsig: uniform separation parameter, applied through v1"""
    f, v1, v2, v3 = par; o, last = _solve(np.asarray(dv, float).ravel()+dsig/(f*(1-f)), neighbours(L, d) if L > 1 else np.zeros((1, 0), np.int64), v1, v2, v3, kap, h, N, ndouble, tol)
    return o, last
if __name__ == '__main__':
    import time; par = a3_params(1/3); print('F13 A3 point:', par)
    for N in (16, 32, 64):
        t0 = time.time(); o, _ = run(1, 3, 0.0, [0.0], par, N=N, ndouble=120); g = (o[:, 1]-par[0])/(1-par[0]); l = np.log(o[:, 0]); mu3 = 1/3; z2 = np.pi**2/6; z3 = 1.2020569
        # critical decay: g = c2/x^2 + c3 ln x/x^3 , x = l - l*,  (Goetze-Sperl); fit l* at late times
        from scipy.optimize import minimize_scalar
        k = l > 50; q = lambda ls: np.sum(((4*z2/mu3)/(l[k]-ls)**2+(24*z3/mu3)*np.log(l[k]-ls)/(l[k]-ls)**3-g[k])**2)
        r = minimize_scalar(q, bounds=(-60, 40), method='bounded'); x = l-r.x
        print(f'N={N}: ln t0={r.x:.3f}; g numerical / 2-term asymptotics at ln t =', ' '.join('%.0f: %.5f/%.5f' % (l[i], g[i], (4*z2/mu3)/x[i]**2+(24*z3/mu3)*np.log(x[i])/x[i]**3) for i in [np.argmin(abs(l-v)) for v in (10, 20, 40, 60, 70)]), '%.1fs' % (time.time()-t0))

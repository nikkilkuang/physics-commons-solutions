"""Full (unreduced) schematic mode-coupling model on a periodic cubic lattice at an A3 point, with polynomial memory kernel of degree K = 5:
   tau phi' + phi + int_0^t m(t-u) phi'(u) du = 0,   m_x = V(phi_x) + s_x S(phi_x) + kap sum_nb (phi_nb - phi_x)
With phi = f + (1-f) y the static equation is exactly
   s_x [1 - (-(1-f) y/f)^5] = -(1-f)^2 kap lap y + mu3 y^3 + mu4 y^4 + mu5 y^5 + y^6 + ... ,
i.e. additive noise and mu4 = 0: the terms of relative order g0 that spoil the comparison with the leading-order equation in f123_lattice.py
(mu4, random mass) are absent. The remaining corrections are the higher orders of the kernel J, relative order (mu3 g0)^(1/2), and O(g0^2).
Numerics as in f123_lattice.py (block doubling, Newton/Gauss-Seidel)."""
import os; os.environ.setdefault('NUMBA_NUM_THREADS', '1')
import numpy as np
from numba import njit
from f123_lattice import neighbours
def model(mu3=1/3, mu4=0.0, f=1/3, mu1=0.0, mu2=0.0, sigma=0.0):
    """coefficients of V and S in powers of phi (index 0..5, V(0) = S(0) = 0); mu5 follows from V(0) = 0 for the unperturbed kernel"""
    u = f/(1-f); mu5 = 1-(1/(1+u)-(1-mu3)+(1-mu4)*u)/u**2; Y = np.poly1d([1/(1-f), -f/(1-f)])       # y as polynomial in phi
    V = (f+Y+Y**2+(1-mu3)*Y**3+(1-mu4)*Y**4+(1-mu5)*Y**5)/(1-f); S = (1-np.poly1d([-1/f, 1])**5)/(1-f)
    # control parameters: sigma - mu1 y - mu2 y^2 , multiplied by a factor that removes the constant term and keeps the order y^4 clean
    D = np.poly1d([sigma]) - mu1*Y - mu2*Y**2; w = np.poly1d([-1/f, 1])**5; D = (D-D(0)*w)/(1-f)
    pad = lambda p: np.concatenate([np.atleast_1d(p.coeffs)[::-1], np.zeros(6)])[:6]
    return f, pad(V)+pad(D), pad(S), mu5
@njit(fastmath=True, error_model='numpy', cache=True)
def _solve(s, nbr, V, S, kap, h, N, ndouble, tol):
    n = len(s); z = nbr.shape[1]; P = np.zeros((2*N+1, n)); M = np.zeros((2*N+1, n)); dP = np.zeros((2*N+1, n)); dM = np.zeros((2*N+1, n))
    out = np.zeros((ndouble*N+N, 4)); no = 0; C = np.zeros(n); W = np.zeros((n, 6))
    for x in range(n):
        for k in range(6): W[x, k] = V[k]+s[x]*S[k]
        W[x, 1] -= z*kap
    def ker(p, m):
        for x in range(n):
            t = 0.0
            for j in range(z): t += p[nbr[x, j]]
            y = p[x]; w = W[x]; m[x] = ((((w[5]*y+w[4])*y+w[3])*y+w[2])*y+w[1])*y+w[0]+kap*t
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
                    t = 0.0
                    for j in range(z): t += p[nbr[x, j]]
                    a0 = 1.5/h+1+e1[x]; c = 1-d1[x]; y = p[x]; w = W[x]
                    m = ((((w[5]*y+w[4])*y+w[3])*y+w[2])*y+w[1])*y+w[0]+kap*t; dm = (((5*w[5]*y+4*w[4])*y+3*w[3])*y+2*w[2])*y+w[1]
                    st = (a0*y-c*m+C[x])/max(a0-c*dm, 1e-3*a0); p[x] = y-st; e = max(e, abs(st))
                if e < tol: break
            ker(p, M[i]); a1 = a2 = a3 = 0.0; il = 1/np.log(i/(i-1.0))
            for x in range(n):
                dP[i, x] = 0.5*(p[x]+q[x]); dM[i, x] = 0.5*(M[i, x]+m1[x]); a1 += p[x]; a2 += p[x]*p[x]; v = (q[x]-p[x])*il; a3 += v*v
            out[no, 0] = i*h; out[no, 1] = a1/n; out[no, 2] = a2/n; out[no, 3] = a3/n; no += 1
        for i in range(1, N+1):
            P[i] = P[2*i]; M[i] = M[2*i]; dP[i] = 0.5*(dP[2*i-1]+dP[2*i]); dM[i] = 0.5*(dM[2*i-1]+dM[2*i])
        h *= 2
    return out[:no], P[N].copy()
def run(L, d, kap, s, V, S, h=1e-4, N=32, ndouble=80, tol=1e-12):
    """columns: t, <phi>, <phi^2>, <(d phi/d ln t)^2>"""
    return _solve(np.asarray(s, float).ravel(), neighbours(L, d) if L > 1 else np.zeros((1, 0), np.int64), V, S, kap, h, N, ndouble, tol)
if __name__ == '__main__':
    f, V, S, mu5 = model(); print('f, mu5 =', f, mu5, ' V =', V.round(5), ' S =', S.round(5)); y = np.array([-0.2, -0.1, 0.1, 0.2]); p = f+(1-f)*y; P = lambda c: sum(c[k]*p**k for k in range(6))
    print('static residual y/(1-y) - (1-f)(V-V(f)) - mu3 y^3 - mu5 y^5 - y^6/(1-y):', np.abs(y/(1-y)-(1-f)*P(V)+f-y**3/3-mu5*y**5-y**6/(1-y)).max())
    z2, z3, mu3 = np.pi**2/6, 1.2020569, 1/3
    for N in (32, 64):
        o, _ = run(1, 3, 0.0, [0.0], V, S, N=N, ndouble=200); g = (o[:, 1]-f)/(1-f); l = np.log(o[:, 0]); th = lambda x: (4*z2/mu3)/x**2+(24*z3/mu3)*np.log(x)/x**3
        from scipy.optimize import brentq
        k = np.argmin(abs(l-110)); ls = brentq(lambda q: th(l[k]-q)-g[k], -40, 60); print(f'N={N}: ln t0={ls:.3f};  g / two-term critical law at ln t =', ' '.join('%.0f: %.6f/%.6f' % (l[i], g[i], th(l[i]-ls)) for i in [np.argmin(abs(l-v)) for v in (30, 50, 80, 110, 125)]))

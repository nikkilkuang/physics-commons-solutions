"""Sec. 2.5 / Appendix A.7: one loop without frozen insertion when the mass of the ladder depends on the pair of times, m_ab = m(t_a,t_b), as 3 mu3 g^2 does in (E).
Formula (A.6): F chi -> -4 sum_ij Phi_ij J[K_i,K_j] + O(chi), K_i = response of the equation of motion to the field D_i:  m K_i - W_phi K_i = D_i (two-time functions).
For slow changes K_i = rho D_i with the response rho to a constant field, 2 zeta(2)|dg/dl| drho/dl + m rho = 1.

The solver (ladder on a chain of N steps, one source at a time; fields restricted to equal row sums by Lagrange multipliers) was written by the fresh-context reviewer (reviews/review_soft_modes.md, j3_solver.py).
It is checked here against the tensor algebra of dyn_loops_two.py: second-order perturbation theory in the varying part of the mass.

python3 dyn_loops_mass.py check     the solver against perturbation theory
python3 dyn_loops_mass.py speed     profile of L1, g = A [4/(u+u1)^2 - 4/(1+u1)^2], m = 3 zeta(2) [4/(u+u1)^2]^2/Lam^2, u = ln t/Lam, at u=1: direct loop, formula, formula with the static susceptibility
python3 dyn_loops_mass.py ratio     L1 in (E), d=3: int rho_q^2 / int chi_q^2
stored output: dyn_loops_mass.out"""
import os, sys
for v in ('NUMBA_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ.setdefault(v, '2')
import numpy as np, numba as nb
from dyn_loops_soft import soft, Cval, uniform
z2 = np.pi**2/6


# ------------------------------------------------------------------ solver of the reviewer
def ov(N, f):
    """overlap matrix over types 0:x_0, 2i-1:x_i, 2i:Q_i; f[i,j], i>j"""
    M = 2*N+1; L = (np.arange(M)+1)//2; e = L.copy(); e[2::2] -= 1; ph = np.zeros((M, M))
    for a in range(M):
        for b in range(M):
            if L[a] > L[b]: ph[a, b] = f[L[a], e[b]]
            elif L[a] < L[b]: ph[a, b] = f[L[b], e[a]]
            elif L[a] > 0: ph[a, b] = f[L[a], L[a]-1]
    w = np.ones(M); w[2::2] = -1; return ph, w
def inverses(N, ph, mm, w):
    """inverse bordered matrices for the two sweeps, packed"""
    IB = []; IF = []; r = np.diag(ph)
    for i in range(1, N+1):
        n = 2*i-1; E = np.arange(n); x = 2*i-1; fi = ph[x, :n]; p = ph[x, x]; A = np.zeros((n+2, n+2)); A[:n, :n] = -(ph[:n, :n]*w[None, :n]); A[E, E] += mm[x, :n]+p+r[:n]-2*fi; B = A.copy()
        A[:n, n] = 2*fi; A[:n, n+1] = 1; A[n, :n] = -w[:n]*fi; A[n, n] = mm[x, x]+2*p; A[n, n+1] = 1; A[n+1, :n] = w[:n]; A[n+1, n] = -2
        B[:n, n] = fi; B[:n, n+1] = 1; B[n, :n] = -2*w[:n]*fi; B[n, n] = mm[x, x]+2*p; B[n, n+1] = 2; B[n+1, :n] = w[:n]; B[n+1, n] = -1
        IB.append(np.linalg.inv(A)); IF.append(np.linalg.inv(B))
    off = np.cumsum([0]+[q.size for q in IB]); return np.concatenate([q.ravel() for q in IB]), np.concatenate([q.ravel() for q in IF]), off
@nb.njit(cache=True, fastmath=True)
def sweep(N, ph, w, IB, IF, off, S, a, mu, j):
    """F for one source: S symmetric source matrix (types), a,mu extra vector of the singled-out copy (zero for single replicas), j: time of the source"""
    M = 2*N+1; F = np.zeros((M, M)); rho = np.zeros((N+1, M)); dl = np.zeros(N+1); nu = np.zeros(N+1); lam = np.zeros(M)
    for i in range(j, 0, -1):
        n = 2*i-1; x = 2*i-1; q = 2*i; rhs = np.zeros(n+2)
        for b in range(n): rhs[b] = S[x, b]-S[q, b]
        rhs[n] = S[x, q]-S[q, q]; rhs[n+1] = -(a[x]-a[q])
        for l in range(i+1, j+1):
            X = 2*l-1; f1 = ph[X, x]; f0 = ph[X, q]; rx = rho[l, x]; rq = rho[l, q]
            for b in range(n): rhs[b] += (f1-f0)*rho[l, b]+(rx-rq)*ph[X, b]
            rhs[n] += (f1-f0)*rq+f0*(rx-rq); rhs[n+1] -= rx-rq
        o = off[i-1]; m = n+2
        for r_ in range(m):
            s = 0.
            for c in range(m): s += IB[o+r_*m+c]*rhs[c]
            if r_ < n: rho[i, r_] = s
            elif r_ == n: dl[i] = s
            else: nu[i] = s
        rho[i, q] = dl[i]
    kap = a[0]; lam[0] = -mu
    for l in range(1, j+1): kap += rho[l, 0]; lam[0] -= nu[l]
    for i in range(1, N+1):
        n = 2*i-1; x = 2*i-1; q = 2*i; rhs = np.zeros(n+2); p = ph[x, x]
        for b in range(n):
            s = S[q, b]+p*rho[i, b]+ph[x, b]*(dl[i]-F[b, b])-lam[b]
            for z in range(n): s += w[z]*ph[x, z]*F[z, b]
            rhs[b] = s
        rhs[n] = S[q, q]+2*p*dl[i]; rhs[n+1] = kap-dl[i]-a[q]
        for l in range(i+1, j+1):
            X = 2*l-1; f0 = ph[X, q]; rq = rho[l, q]
            for b in range(n): rhs[b] += f0*rho[l, b]+rq*ph[X, b]
            rhs[n] += 2*f0*rq; rhs[n+1] -= rq
        o = off[i-1]; m = n+2
        for r_ in range(m):
            s = 0.
            for c in range(m): s += IF[o+r_*m+c]*rhs[c]
            if r_ < n: F[q, r_] = s; F[r_, q] = s; F[x, r_] = s+rho[i, r_]; F[r_, x] = F[x, r_]
            elif r_ == n: F[q, q] = s; F[x, q] = s+dl[i]; F[q, x] = F[x, q]
            else: lam[q] = s; lam[x] = s+nu[i]
    return F
@nb.njit(parallel=True, cache=True)
def run(N, ph, mm, w, IB, IF, off, AV, MU):
    M = 2*N+1; out = np.zeros((2*N, N+1))
    for c in nb.prange(1, M):
        j = (c+1)//2; S = np.full((M, M), -4.); a = np.zeros(M); mu = 0.
        for x in range(M): S[x, 0] += 1; S[0, x] += 1
        if c % 2 == 1:
            for x in range(M): S[x, c] += 1; S[c, x] += 1
            S[c, 0] += 1; S[0, c] += 1
        else:
            a = AV[c]; mu = MU[c]
            for x in range(M):
                for y in range(M): S[x, y] += ph[x, c]*a[y]+a[x]*ph[c, y]
        F = sweep(N, ph, w, IB, IF, off, S, a, mu, j)
        for n in range(j, N+1):
            x = 2*n-1
            if c % 2 == 1: out[c-1, n] = F[x, c] if n > j else F[x, 0]
            else: out[c-1, n] = -(F[x, c]+a[x])
    return out
def L1(f, mass=1.):
    """f[i,j]: two-time background (times chi if mass=1); mass: number or two-time array"""
    N = len(f)-1; ph, w = ov(N, f); M = 2*N+1; mm = np.full((M, M), float(mass)) if np.isscalar(mass) else ov(N, mass)[0]; IB, IF, off = inverses(N, ph, mm, w); AV = np.zeros((M, M)); MU = np.zeros(M); r = np.diag(ph)
    for c in range(2, M, 2):                                    # singled-out copy of Q_j
        K = np.zeros((M+1, M+1)); K[:M, :M] = -ph*w[None, :]; K[np.arange(M), np.arange(M)] += mm[c]+r[c]+r-2*ph[c]; K[:M, c] += 2*ph[c]; K[:M, M] = 1; K[M, :M] = w; K[M, c] -= 2; b = np.ones(M+1); b[0] = 2; b[M] = 0
        s = np.linalg.solve(K, b); AV[c] = s[:M]; MU[c] = s[M]
    return run(N, ph, mm, w, IB, IF, off, AV, MU).sum(0)
def stat(g, N): return uniform(g, N)

# ------------------------------------------------------------------ own part
def responses(phi, m, D):
    """K[a,b,i]: m K_i - W_phi K_i = D_i for two-time functions"""
    N = phi.shape[0]-1; F = phi.copy()
    for i in range(N+1): F[i, i:] = 0.
    p = np.array([0.]+[F[i, i-1] for i in range(1, N+1)]); K = np.zeros(D.shape)
    for a in range(1, N+1): K[a, a-1] = D[a, a-1]/m[a, a-1]
    for s in range(2, N+1):
        for b in range(0, N+1-s): a = b+s; c = np.arange(b+1, a); K[a, b] = (D[a, b]-((F[c+1, b]-F[c, b])@K[a, c]+(F[a, c-1]-F[a, c])@K[c, b]))/(m[a, b]-(2*F[a, b]-p[b+1]-p[a]))
    return K


def vertex(P, ta, tb, w, M):
    """V_ab;jk P_jk/2 = sum_c P_ac,cb + P_ab,ab"""
    from dyn_loops_two import DT, contract, fix
    one = np.ones(M); Q = P.rename({'b': 'c1', 'c': 'c2', 'd': 'b'}); T = contract(Q, DT(('c1', 'c2'), [([('c1', 'c2')], one)]), ('c1', 'c2'), w); t = fix(fix(T, 'a', ta, M), 'b', tb, M).t[()]
    S = P.rename({'c': 'a2', 'd': 'b2'}); S = contract(S, DT(('a', 'a2'), [([('a', 'a2')], one)]), ('a2',), one); S = contract(S, DT(('b', 'b2'), [([('b', 'b2')], one)]), ('b2',), one)
    return float(t+fix(fix(S, 'a', ta, M), 'b', tb, M).t[()])


def check():
    from dyn_loops_two import propagator, full, ren, contract, DT
    from dyn_loops_log import chain
    g = np.concatenate([[0., 0.], -np.cumsum(1/np.arange(1, 60.))]); f = lambda q: (lambda x: q[np.rint(x).astype(int)]); mm = np.exp(g); mm[0] = 0
    print('  g=-y ln t, m = 1+e exp(-ln t), loop at the last of N steps, expanded in e: coefficients of e and e^2 from perturbation theory (own) and from the solver')
    for N in (2, 3, 4):
        for y in (1., 5.):
            M, w, sl, phi, r = chain(np.arange(N+1.), f(g)); _, _, _, X, xr = chain(np.arange(N+1.), f(mm)); X = X.copy(); X[np.arange(M), np.arange(M)] = xr; X[0, 0] = mm[1]; G, _ = full(*propagator(y*phi[None], y*r[None], w, np.eye(1), p=0.), M)
            Md = DT('xy', [(['x', 'y'], X)]); P1 = contract(contract(ren(G, 'abxy'), Md, '', w), ren(G, 'xycd'), 'xy', w).scale(.5); P2 = contract(contract(P1.rename({'c': 'x', 'd': 'y'}), Md, '', w), ren(G, 'xycd'), 'xy', w).scale(.5)
            B = lambda e: L1(y*stat(g, N), 1+e*stat(mm, N))[N]; e = .01; b = [B(k*e) for k in (-2, -1, 0, 1, 2)]; d1 = (b[0]-8*b[1]+8*b[3]-b[4])/(12*e); d2 = (-b[0]+16*b[1]-30*b[2]+16*b[3]-b[4])/(24*e*e)
            print(f'  N={N} y={y:.0f}: {-vertex(P1, M-2, 0, w, M):10.5f} {vertex(P2, M-2, 0, w, M):10.5f}    {d1:10.5f} {d2:10.5f}', flush=True)


def speed():
    for u1, N in ((2., 32), (2., 64), (1., 32), (4., 64)):
        H = np.concatenate([[0., 0.], np.cumsum(1/np.arange(1, N+2.))]); Lam = H[N]; g0 = 4/(H/Lam+u1)**2; m = 3*z2*g0**2/Lam**2; v0 = 8/(1+u1)**3/Lam; g0 = g0-g0[N]; D0, P0, _ = soft(uniform(-H, N)); C = Cval(D0, P0); mm = stat(m, N)
        print(f'  u1={u1:g}, N={N}, Lam={Lam:.3f}, mass at the first step / at the last = {m[1]/m[N]:.2f}, C_N={C:.3f}.  All in units of chi = 1/m at the last step\n        y    rho/chi |   direct    formula   difference | with rho D_i    with the static chi')
        for A in (1., 4., 16., 64., 256.):
            g = A*g0; d = L1(stat(g, N), mm)[N]; D, P, _ = soft(uniform(g, N)); K = responses(stat(g, N), mm, D); rho = K.sum(-1)[N, 0]; f = -Cval(K, P); c = m[N]
            print(f'  {A*v0/c:8.2f} {rho*c:8.4f}  | {d*c:9.4f} {f*c:9.4f}  {(d-f)*c:8.4f}   | {-Cval(D, P)*rho**2*c:9.4f}   {-Cval(D, P)/c:10.4f}', flush=True)


def ratio():
    from scipy.integrate import quad
    R = lambda s: quad(lambda u: u**2.5*np.exp(-s*s*(1-u*u)/64), 0, 1, epsabs=1e-13, epsrel=1e-11, limit=400)[0]/32
    a = quad(lambda s: s*s*R(s)**2, 0, 150, limit=800, epsabs=1e-12)[0]+1/150; b = quad(lambda s: s*s/(s*s+48)**2, 0, np.inf)[0]
    print(f'  L1, g=4/l^2 (scaled units), rho_q = l^4 R(q l^2), 32 s R\' + (s^2+112) R = 1:  rho/chi at q=0: {48*R(0):.5f} (3/7 = {3/7:.5f});  d=3: int rho_q^2 / int chi_q^2 = {a/b:.4f}')


if __name__ == '__main__':
    print('$ python3 dyn_loops_mass.py', sys.argv[1]); {'check': check, 'speed': speed, 'ratio': ratio}[sys.argv[1]]()

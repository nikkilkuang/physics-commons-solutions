"""Sec. 2.5, fast motion (y = chi |dg/dln t| >> 1): soft modes of the ladder in a moving background at lambda=1, and the exact law F(y) -> -4 zeta(2) y.

Chain of times t_0 < ... < t_N: replicas x_0, x_j and k=-1 copies Q_j (j=1..N).  phi[i,j], i>j: overlap of the times i and j; p_j = phi[j,j-1].
D_j   change of phi that leaves J[phi] unchanged for all pairs of times, normalised by D_j(i,i-1) = delta_ij.  W D_j = 0, (D_i,D_j) = 0.
E_i   dual fields: all row sums 2, (D_j,E_i) = delta_ij, W E_i = 4 sum_j Phi_ij D_j.
Double pole of the ladder: <phi phi^T> = 4 T chi^2 sum_ij Phi_ij D_i D_j^T.  Loop for y -> infinity: F = -C y, C = 4 sum_ij Phi_ij J[D_i,D_j], J[.,.] the bilinear form of J.
R_i(m,k) = E_i(x_m,x_k)-E_i(x_m,Q_k), m<k<=i, obeys a closed recursion (difference of W E_i = 4 sum Phi D for the pairs (x_m,x_k), (x_m,Q_k)); Phi_ij follows from R_i.

python3 dyn_loops_soft.py exact              exact rational arithmetic, N=1..4, arbitrary phi[i,j]: null fields, norms, dual fields; Phi from linear algebra = Phi from the recursion
python3 dyn_loops_soft.py direct             C of the soft modes against the loop calculated directly (dyn_loops_two.py) at y = 1000 and 2000, N=2..8
python3 dyn_loops_soft.py chain N            uniform lattice, g = -ln t: Phi(k) and C_N, extrapolation to N -> infinity
python3 dyn_loops_soft.py grid R0,R1,R2 d..  slope of 2-L_B(-x) that dyn_loops_log.py grid must have for x -> infinity on its grid
python3 dyn_loops_soft.py lattice N1,N2,..   D(x) = 2-L_B(-x) for constant slope on the uniform lattice with N steps (L_B: Borel transform of F, F(y) = int_0^inf e^-s L_B(-s y) ds)
python3 dyn_loops_soft.py kappa              D(x) and kappa(y) for an unlimited range of ln t: extrapolation of the grid (dyn_loops_log.out) and lattice values with the exact slope 4 zeta(2)
python3 dyn_loops_soft.py integral           J of (1/(t-t')) int d(u) du with <d(u)d(u')> = -ln|u-u'|: zeta(2)
python3 dyn_loops_soft.py walk               two times t' << t at any speed: variance of the difference of the two overlaps
stored output: dyn_loops_soft.out"""
import sys, time
import numpy as np
z2 = np.pi**2/6


def soft(phi, inv=lambda x: 1/x, zero=0.):
    """D[a,b,j], Phi[i,j], R[i,m,k] for a two-time background; phi: (N+1)x(N+1), entries i>j used"""
    N = phi.shape[0]-1; F = phi.copy()
    for i in range(N+1): F[i, i:] = zero
    p = np.array([zero]+[F[i, i-1] for i in range(1, N+1)], dtype=F.dtype); D = np.zeros((N+1,)*3, F.dtype)+zero; R = np.zeros((N+1,)*3, F.dtype)+zero
    for a in range(1, N+1): D[a, a-1, a] = zero+1
    for s in range(2, N+1):
        for b in range(0, N+1-s): a = b+s; c = np.arange(b+1, a); D[a, b] = ((F[c+1, b]-F[c, b])@D[a, c]+(F[a, c-1]-F[a, c])@D[c, b])*inv(2*F[a, b]-p[b+1]-p[a])
    for m in range(N-1, -1, -1):
        for k in range(N, m, -1):                                              # all i >= k at once; first entry i=k
            if k == m+1: R[k:, m, k] = 2-R[k:, m, k+1:].sum(1) if k < N else zero+2; R[k, m, k] = zero+2; continue
            l = np.arange(m+1, k); v = R[k:, l, k]@F[l, m]-(R[k:, l[:-1], k]@F[l[1:], m] if len(l) > 1 else zero); r = R[k:, k-1, k].copy(); r[0] = zero+1; v = v-2*F[k, m]*r
            if k < N: v = v+(R[k:, k, k+1:]-R[k:, k-1, k+1:])@F[k+1:, m]+R[k:, m, k+1:]@(F[k+1:, k]-F[k+1:, k-1])
            R[k:, m, k] = -v*inv(2*F[k, m]-p[k]-p[m+1])
    P = np.zeros((N+1, N+1), F.dtype)+zero
    for i in range(1, N+1):
        P[i, i] = p[i]
        for j in range(1, i): k = np.arange(j+1, i+1); P[i, j] = P[j, i] = (F[k, j-1]@R[i, j, k]+p[j]*R[i, j-1, j]+F[k, j]@R[i, j-1, k])*inv(zero+4)
    return D, P, R


def Cval(D, P):
    """C = 4 sum Phi_ij J[D_i,D_j] at the pair (t_N,t_0)"""
    N = len(P)-1; A = D[N]; B = D[:, 0]; Q = lambda u, v: u@P@v
    return 4*(sum(Q(A[c-1], B[c]) for c in range(1, N+1))-sum(Q(A[c], B[c]) for c in range(1, N))-Q(A[0], A[0]))


def uniform(g, N): return np.array([[g[i-j] if i > j else 0. for j in range(N+1)] for i in range(N+1)])
def logg(n): return np.concatenate([[0., 0.], -np.cumsum(1/np.arange(1, n+2.))])                       # g(k) = -H_(k-1), the counterpart of -ln t on the lattice; J = -sum_(j<k) 1/j^2 -> -zeta(2)


# ---------------------------------------------------------------- exact arithmetic
def exact():
    import random, sympy as sp
    random.seed(3)
    for N in (1, 2, 3, 4):
        f = {(i, j): sp.Rational(random.randint(-30, 30), random.randint(3, 9)) for i in range(N+1) for j in range(i)}; ty = [('x', 0)]+[(s, j) for j in range(1, N+1) for s in 'xQ']; w = [1]+[1, -1]*N; M = len(ty)
        def ov(a, b, h):
            (s, i), (u, j) = (ty[a], ty[b]) if ty[a][1] > ty[b][1] or (ty[a][1] == ty[b][1] and ty[a][0] == 'x') else (ty[b], ty[a])
            return None if i == j and s == u == 'x' else h[(i, i-1)] if i == j else h[(i, j)] if u == 'x' else h[(i, j-1)]
        fld = lambda h: {(a, b): ov(a, b, h) for a in range(M) for b in range(a, M) if ov(a, b, h) is not None}; ph = fld(f); pairs = sorted(ph); ix = {}; n = len(pairs)
        for k, (a, b) in enumerate(pairs): ix[a, b] = ix[b, a] = k
        P = lambda a, b: ph[pairs[ix[a, b]]]; W = sp.zeros(n, n)
        for k, (a, b) in enumerate(pairs):
            for c in range(M):
                m = w[c]-(c == a)-(c == b)
                if m: W[k, ix[c, b]] += m*P(a, c); W[k, ix[a, c]] += m*P(c, b)
            W[k, k] += 2*ph[a, b]
        nw = [w[a]*w[b] if a != b else sp.Rational(w[a]*(w[a]-1), 2) for a, b in pairs]; ip = lambda u, v: sum(nw[k]*u[k]*v[k] for k in range(n))
        obj = np.array([[f.get((i, j), sp.Integer(0)) for j in range(N+1)] for i in range(N+1)], dtype=object); D, Ph, R = soft(obj, inv=lambda x: 1/sp.sympify(x), zero=sp.Integer(0))
        Dv = [sp.Matrix([fld({k: D[k[0], k[1], j] for k in f})[q] for q in pairs]) for j in range(1, N+1)]; null = all((W*d).applyfunc(sp.nsimplify) == sp.zeros(n, 1) for d in Dv); norm = all(sp.nsimplify(ip(u, v)) == 0 for u in Dv for v in Dv)
        e = sp.symbols('e0:%d' % n); c = sp.symbols('c0:%d' % N); E = sp.Matrix(e); same = True; resp = True
        for i in range(1, N+1):
            eq = [sum((w[b]-(a == b))*e[ix[a, b]] for b in range(M) if w[b]-(a == b) and (a, b) in ix)-2 for a in range(M)]+list(W*E-4*sum((c[j]*Dv[j] for j in range(N)), sp.zeros(n, 1)))+[ip(Dv[j], E)-(1 if j == i-1 else 0) for j in range(N)]
            s = list(sp.linsolve(eq, list(e)+list(c)))[0]; same &= all(sp.simplify(s[n+j]-Ph[i, j+1]) == 0 for j in range(N)); q = {t: k for k, t in enumerate(ty)}
            resp &= all(sp.simplify(s[ix[q['x', m], q['x', k]]]-s[ix[q['x', m], q['Q', k]]]-R[i, m, k]) == 0 for m in range(i) for k in range(m+1, i+1))
        print(f'  N={N}, arbitrary phi(t_i,t_j) = {[str(f[k]) for k in sorted(f)]}: W D_j = 0: {null}; (D_i,D_j) = 0: {norm}; dual fields exist, their response part = recursion: {resp}; Phi_ij of the linear equations = recursion: {same}', flush=True)


def direct():
    from dyn_loops_two import one_loop, propagator
    from dyn_loops_three import background
    for N, seed in ((2, 0), (3, 0), (4, 0), (6, 0), (8, 0), (2, 1), (3, 1), (4, 1), (6, 2)):
        M, w, phi, r, J = background(N, seed); q = np.array([one_loop(*propagator(y*phi[None], y*r[None], w, np.eye(1), p=3*y, tb=0), w, M-2)[0] for y in (1e3, 2e3)]); g = np.concatenate([[0.], phi[2*np.arange(1, N+1)-1, 0]]); D, P, R = soft(uniform(g, N)); print(f'  N={N} {"g=-ln t" if seed == 0 else "arbitrary g"}: directly calculated slope -dF/dy = {-(q[1]-q[0])/1e3:.6f},  soft modes C = {Cval(D, P):.6f}', flush=True)
    X = np.array([[2., -.7, -.3], [-.7, 2.4, -.5], [-.3, -.5, 1.9]]); ch = np.linalg.inv(X)                                     # three coupled sites with different g: slope at x is 4 sum_x' chi_xx'^2 sum_ij Phi^(x')_ij J[D^(x)_i,D^(x)_j]
    for N in (2, 4, 6):
        bg = [background(N, s) for s in (0, 1, 2)]; M, w = bg[0][:2]; f = np.array([b[2] for b in bg]); r = np.array([b[3] for b in bg]); q = [one_loop(*propagator(y*f, y*r, w, X, p=3*y, tb=0), w, M-2) for y in (1e3, 2e3)]
        s = [soft(uniform(np.concatenate([[0.], f[x][2*np.arange(1, N+1)-1, 0]]), N)) for x in range(3)]; print(f'  N={N}, three coupled sites, different g: directly calculated slopes', np.round(-(q[1]-q[0])/1e3, 6), ' soft modes', np.round([sum(ch[x, k]**2*Cval(s[x][0], s[k][1]) for k in range(3)) for x in range(3)], 6), flush=True)


# ---------------------------------------------------------------- uniform lattice, stationary background: only distances matter
def stationary(g, n):
    """R[s,t]: s = i-m, t = i-k"""
    p = g[1]; R = np.zeros((n+2, n+2)); R[1, 0] = 2.
    for s in range(2, n+2):
        for t in range(0, s-1):
            d = s-t; q = np.arange(1, d); v = g[q]@R[s-q, t]-g[q[1:]]@R[s-q[1:]+1, t]-2*g[d]*(R[t+1, t] if t else 1.)
            if t: u = np.arange(1, t+1); v += g[d+u]@(R[t, t-u]-R[t+1, t-u])+(g[u]-g[u+1])@R[s, t-u]
            R[s, t] = -v/(2*g[d]-2*p)
        R[s, s-1] = 2-R[s, :s-1].sum()
    out = [p]
    for m in range(1, n):
        k = np.arange(1, m+1); a = R[m, m-k]; b = R[m+1, m+1-np.arange(1, m+2)]; out.append((g[k+1]@a+p*b[0]+g[k]@b[1:])/4)
    return np.array(out)


def chain(n):
    P = stationary(logg(n+3), n+1); print('  k, Phi(k), Phi(k)+ln k:', '; '.join(f'{k} {P[k]:.5f} {P[k]+np.log(k):.5f}' for k in (1, 2, 3, 4, 8, 16, 32, 64, 128, 256, 512, 1000) if k < n))
    K = P[np.abs(np.subtract.outer(np.arange(n), np.arange(n)))]; S = np.zeros((n+1, n+1)); S[1:, 1:] = np.cumsum(np.cumsum(K, 0), 1)                # <S_a S_b>, S_a = d_1+..+d_a; D_j(a,b) = 1/(a-b)
    def C(N): c = np.arange(1, N); return -4*(((S[N, c]-S[c, c])/((N-c)*c)-(S[N, c]-S[c-1, c])/((N-c+1)*c)).sum()-(S[N, N]-S[N-1, N])/N+S[N, N]/N**2)
    print('  N, C_N:', '; '.join(f'{N} {C(N):.5f}' for N in (2, 3, 4, 6, 8, 16, 32, 64, 128, 256, 512, 1000) if N <= n)); Ns = np.unique(np.round(np.exp(np.linspace(np.log(n/12), np.log(n), 40))).astype(int)); v = np.array([C(N) for N in Ns]); L = np.log(Ns)
    for lo in (n/12, n/6):
        for name, B in (('(ln^3..1)/N', [L**3/Ns, L**2/Ns, L/Ns, 1/Ns]), ('(ln^3..1)/N, (ln,1)/N^2', [L**3/Ns, L**2/Ns, L/Ns, 1/Ns, L/Ns**2, 1/Ns**2])):
            s = Ns >= lo; A = np.array([np.ones(len(Ns))]+B).T[s]; c = np.linalg.lstsq(A, v[s], rcond=None)[0]; print(f'  fit C_N = C + {name}, N >= {lo:.0f}: C = {c[0]:.4f}, largest residual {abs(A@c-v[s]).max():.0e};  4 zeta(2) = {4*z2:.4f}')


def grid(R, ds):
    from dyn_loops_log import grid as G
    for d in ds:
        t, o, s = G(*R, d); n = len(t); T = np.concatenate([[0.], t]); O = np.concatenate([[-1.], o]); TL = T.copy(); OL = O.copy(); TL[1:] = (T[1:]+T[:-1])/2; OL[1:] = (O[1:]+O[:-1])/2                     # as in dyn_loops_log.Solver
        dd = np.where((TL[:, None] > .4) & (T[None, :] > .4), OL[:, None]-O[None, :], TL[:, None]-T[None, :]); low = np.tri(n+1, k=-1) > 0; D, P, _ = soft(np.where(low, -np.log(np.where(low, dd, 1.)), 0.))
        c = s+1; i = np.arange(s+2, n+1); v = 4*P@D[c, 0]; fP = D[i, c]@v; y = (fP-D[i, c-1]@v)/-o[s-1]*OL[i]/TL[i]; x = np.log(OL[i]); k = x >= -R[1]-1e-9; y = y[k]; x = x[k]
        print(f'  range {R}, spacing {d}: {n} points, slope for x -> infinity {-(np.sum((y[1:]+y[:-1])/2*np.diff(x))-fP[k][0]+D[c, 0]@v):.4f}', flush=True)


def walk():
    """two times t' << t with phi(t',0)=q1, phi(t,0)=phi(t,t')=q0 (N=2): fluctuations of phi(t',0) and phi(t,0) from the exact ladder (dyn_loops_two.propagator), in units of T chi, z = chi (q1-q0)"""
    from dyn_loops_two import propagator
    print('        q0       z |  var(t\')     cov      var(t)  | var of the difference   4+4z-2z/(1+z)    4z')
    for q0 in (0., -3.):
        for z in (.01, .1, .5, 1.013, 2.03, 5.07, 20.3, 101.7):
            f = np.array([[0, q0+z, q0+z, q0, q0], [q0+z]*2+[q0+z]+[q0]*2, [q0+z]*3+[q0]*2, [q0]*5, [q0]*5]); f[1, 1] = f[2, 2] = f[1, 2] = f[2, 1] = q0+z; f[3:, 3:] = q0; F, B, C, pos = propagator(f[None], np.diag(f)[None].copy(), np.array([1., 1, -1, 1, -1]), np.eye(1)); F = F[0, :, 0]; B = B[0, 0]; C = C[0, 0]
            own = lambda a: F[pos[a, 0], pos[a, 0]]+B[a, 0, 0]+B[0, a, a]+C[a, 0]; v1, v2, c = own(1), own(3), F[pos[3, 0], pos[1, 0]]+B[0, 3, 1]                                                                 # types: x_0, x_1, Q_1, x_2, Q_2
            print(f'  {q0:8.2f} {z:7.3f} | {v1:9.4f} {c:9.4f} {v2:9.4f}  | {v1+v2-2*c:12.5f}      {4+4*z-2*z/(1+z):12.5f}   {4*z:9.3f}')


def integral():
    """delta phi(t,t') = (1/(t-t')) int_t'^t d(u) du, D(c) = int_0^c d: J = int_0^t dc [d(c)/(t-c)-(D(t)-D(c))/(t-c)^2] D(c)/c + d(t)D(t)/t - D(t)^2/t^2.  Averages for <d d'> = -ln|u-u'|, t=1"""
    import sympy as sp, mpmath as mp
    c = sp.symbols('c', positive=True); h = lambda s: -s**2/2*sp.log(s)+sp.Rational(3, 4)*s**2; h1 = lambda s: -s*sp.log(s)+s                      # <D(a)D(b)> = h(a)+h(b)-h(a-b); <d(a)D(b)> = h'(a)-h'(a-b)
    f = h1(c)/((1-c)*c)-(h(1)+h(c)-h(1-c)-2*h(c))/((1-c)**2*c); g = -1/(2*(1-c))-sp.log(c)/(1-c)-c*sp.log(c)/(2*(1-c)**2)-sp.log(1-c)/(2*c); print('  integrand simplifies:', sp.simplify(sp.expand(f-g)) == 0)
    mp.mp.dps = 25; q = sp.lambdify(c, g, 'mpmath'); eps = mp.mpf(10)**-8; I = mp.quad(q, [0, .1, .5, .9, .999, 1-eps]); rest = h1(1)-2*h(1); print('  <J> =', mp.nstr(I+mp.mpf(str(sp.N(rest, 20))), 9), '  zeta(2) =', mp.nstr(mp.zeta(2), 9))


XS = np.array([.5, 1, 1.5, 2, 3, 4, 6, 8, 12, 16])
LATT = {24: [0.3772, 1.3793, 2.8412, 4.6053, 8.5102, 12.4758, 20.2313, 27.8907, 43.1798, 58.4672],
        32: [0.3801, 1.3969, 2.9007, 4.7409, 8.8745, 13.1123, 21.4222, 29.6225, 45.9827, 62.34],
        48: [0.3833, 1.4157, 2.9663, 4.8955, 9.3074, 13.8888, 22.9171, 31.8233, 49.5784, 67.3282],
        64: [0.3845, 1.4249, 3.0023, 4.9848, 9.5699, 14.3722, 23.8766, 33.2562, 51.9464, 70.6289],
        96: [0.3861, 1.435, 3.0416, 5.0844, 9.872, 14.9414, 25.0407, 35.021, 54.8986, 74.7645]}   # mode lattice
def lattice_D(Ns):
    from dyn_loops_log import LB
    from scipy.special import digamma
    print('  N, D_N(x) at x =', *XS)
    for N in Ns:
        lam, L, _, _ = LB(N, lambda x: -(digamma(np.asarray(x, float))+0.5772156649015329), 16., .05, 1., ncut=6, per=3); print(f'  {N:4d}', ' '.join(f'{v:.4f}' for v in np.interp(XS, lam, 2-L)), flush=True)


def kappa():
    from scipy.interpolate import PchipInterpolator
    x = np.array([.5, 1, 2, 3, 4, 6, 8, 12, 16]); h = np.array([.5, .25, .125, .0625]); l = np.log(h); Ch = np.array([7.0787, 7.3957, 7.3761, 7.2013])                                              # mode grid, range 6,6,6
    G = np.array([[.4806, .4231, .3975, .3866], [1.6961, 1.5521, 1.4846, 1.4547], [5.9622, 5.6465, 5.4679, 5.3808], [11.8031, 11.4196, 11.1067, 10.9205], [18.3507, 18.0103, 17.5384, 17.1852], [32.2044, 32.2265, 31.4849, 30.6810],
                  [46.3225, 46.9077, 46.0281, 44.7882], [74.6330, 76.4702, 75.4779, 73.4941], [102.9478, 106.0525, 104.9801, 102.2930]])                                                      # dyn_loops_log.py grid 16 6,6,6 0.5,0.25,0.125,0.0625 0.05
    f = np.linalg.solve(np.array([np.ones(4), h*l*l, h*l, h]).T, np.column_stack([Ch, G.T]))[0]; a = f[1:]; b = a+(4*z2-f[0])*x                                                               # basis h ln^2 h, h ln h, h
    Ns = np.array([24, 32, 48, 64, 96]); V = np.array([LATT[N] for N in Ns])[:, [0, 1, 3, 4, 5, 6, 7, 8, 9]]; L = np.log(Ns); fit = lambda B: np.linalg.lstsq(np.array([np.ones(5)]+B).T, V, rcond=None)[0][0]
    c = fit([L/Ns, 1/Ns, 1/Ns**2]); d = fit([L**2/Ns, L/Ns, 1/Ns]); print(f'  four grids, terms h ln^2 h, h ln h, h: slope for x -> infinity {f[0]:.3f} instead of 4 zeta(2) = {4*z2:.3f}'); print('  x                              ', ' '.join(f'{v:8.1f}' for v in x))
    for n, v in (('D, grids', a), ('D, grids, slope corrected', b), ('D, lattice, (ln,1)/N, 1/N^2', c), ('D, lattice, (ln^2,ln,1)/N', d)): print(f'  {n:31s}', ' '.join(f'{q:8.3f}' for q in v))
    X = np.array([0, .5, 1, 1.5, 2, 3, 4, 6, 8, 12, 16]); D = np.array([0, .3877, 1.4546, 3.143, 5.36, 10.83, 16.95, 29.3, 41.8, 67.3, 93.2]); er = np.array([0, 0, 0, .003, .02, .1, .3, .6, .9, 1.5, 2.]); print('  adopted (x <= 1.5: exact series, dyn_loops_series.py): x, D, error:', '; '.join(f'{p:g} {q:g} {r:g}' for p, q, r in zip(X[1:], D[1:], er[1:])))
    ys = [.1, .25, .5, 1, 2, 4, 8, 16, 32]; S = np.linspace(1e-6, 60, 240001); out = []
    for D1 in (D, D-er, D+er):
        P = PchipInterpolator(X, np.concatenate([[1.], D1[1:]/X[1:]**2/z2])); out.append([np.sum(np.exp(-S)*np.where(S*y <= 16, P(np.minimum(S*y, 16))*z2*(S*y)**2, D1[-1]+4*z2*(S*y-16)))*(S[1]-S[0])/(2*z2*y*y) for y in ys])
    for n, v in zip(('y', 'kappa', 'lower', 'upper', '2/y'), [ys]+out+[2/np.array(ys)]): print(f'  {n:6s}', ' '.join(f'{q:8.4f}' for q in v))


if __name__ == '__main__':
    A = sys.argv; m = A[1]; print('$ python3 dyn_loops_soft.py', ' '.join(A[1:]), flush=True)
    if m == 'exact': exact()
    elif m == 'direct': direct()
    elif m == 'chain': chain(int(A[2]))
    elif m == 'grid': grid([float(v) for v in A[2].split(',')], [float(v) for v in A[3:]])
    elif m == 'lattice': lattice_D([int(v) for v in A[2].split(',')])
    elif m == 'kappa': kappa()
    elif m == 'integral': integral()
    elif m == 'walk': walk()

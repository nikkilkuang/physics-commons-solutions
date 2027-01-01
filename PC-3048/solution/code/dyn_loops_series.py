"""Sec. 2.5: the loop without frozen insertion for g linear in ln t, power series (2.16) from exact arithmetic, and its sum for small and moderate y.

L_B(lambda) = sum_m l_m lambda^m/m! is defined in dyn_loops.py (Part 2).  Here the same recursion runs on a time lattice of N steps in fixed-point arithmetic
with 400 bits, for g(j) = H_(j-1).  l_m(j) is then extrapolated to j -> infinity (unlimited range of ln t) by solving exactly for the coefficients of
H_(j-1)^k / j^p, k <= m-2, p <= p_max, at the largest j.  Error: change with p_max and with the points used.
Part 1: coefficients.  Part 2: identification with zeta values (PSLQ).  Part 3: sum of the series: 2-L_B(-x) from Pade approximants of (1+x)^p L_B(-x)
(L_B has a double pole at lambda = 1), and kappa(y) = 1/(2 zeta(2) y^2) int_0^inf ds exp(-s) [2-L_B(-s y)] for small y.

python3 dyn_loops_series.py N K nproc [file.pkl]     stored output: N=128, K=13 (10 min with 6 processes); quick test: 40 8 4.   Needs python-flint."""
import sys, os, pickle, time
from fractions import Fraction
from multiprocessing import get_context
import numpy as np
from mpmath import mp, mpf, matrix, lu_solve, zeta, pi, harmonic, factorial, pade, polyval, pslq, nstr
PREC = 400; ONE = 1 << PREC; HALF = 1 << (PREC-1)

def tables(N):
    from flint import fmpz_mat
    M = 2*N+1; w = [1]*M; t = [0]*M; cl = [0]*M
    for i in range(1, N+1): t[2*i-1] = t[2*i] = i; w[2*i] = -1; cl[2*i] = 1
    H = [Fraction(0)]
    for i in range(1, N+3): H.append(H[-1]+Fraction(1, i))
    g = [0]+[(H[j-1].numerator << PREC)//H[j-1].denominator for j in range(1, N+2)]
    phi = [[(g[t[x]-t[y]+cl[y]] if t[x] > t[y] else g[t[y]-t[x]+cl[x]] if t[y] > t[x] else 0) for y in range(M)] for x in range(M)]
    return M, w, phi, fmpz_mat([[phi[x][y]*w[y] for y in range(M)] for x in range(M)])

def source(c):
    """powers of W on the source (c,0): F(x,c)+a(x) for all x, and the element (c,0)"""
    from flint import fmpz_mat
    M, w, phi, PW = TAB; a = [ONE*(1+(x == 0)) for x in range(M)]; F = [[ONE*((x == 0)+(y == 0)-4) for y in range(M)] for x in range(M)]; pc = phi[c]; out = []
    for k in range(KMAX+1):
        out.append(([F[x][c]+a[x] for x in range(M)], F[c][0]+a[0]))
        if k == KMAX: break
        Y = [[int(v) for v in r] for r in (PW*fmpz_mat(F)).tolist()]; A = (PW*fmpz_mat(M, 1, a)).tolist(); d = [F[x][x] for x in range(M)]; Fn = [[0]*M for _ in range(M)]
        for x in range(M):
            Yx = Y[x]; px = phi[x]; Fx = F[x]; pcx = pc[x]; ax = a[x]; dx = d[x]; r = Fn[x]
            for y in range(x, M):
                v = (Yx[y]+Y[y][x]+pcx*a[y]+pc[y]*ax+px[y]*(2*Fx[y]-dx-d[y])+HALF) >> PREC; r[y] = v; Fn[y][x] = v
        ac = a[c]; a = [(int(A[x][0])+2*pc[x]*(a[x]-ac)+HALF) >> PREC for x in range(M)]; F = Fn
    return out

def series(N, K, nproc):
    global TAB, KMAX
    TAB = tables(N); KMAX = K; M, w = TAB[0], TAB[1]
    with get_context('fork').Pool(nproc) as p: R = p.map(source, range(M), chunksize=1)
    return [[sum(w[c]*R[c][k][0][2*j-1] for c in range(M))-R[2*j-1][k][0][2*j-1]-R[0][k][0][2*j-1]+R[2*j-1][k][1] for j in range(1, N+1)] for k in range(K+1)]

def extrapolate(L, N, m, pmax, jmax):
    mp.dps = 260; kmax = max(m-2, 0); n = 1+pmax*(kmax+1); J = list(range(jmax-n+1, jmax+1))
    if J[0] < 2: return None
    A = matrix(n, n); b = matrix(n, 1)
    for r, j in enumerate(J):
        h = harmonic(j-1); A[r, 0] = 1; q = 1
        for p in range(1, pmax+1):
            for k in range(kmax+1): A[r, q] = h**k/mpf(j)**p; q += 1
        b[r] = mpf(int(L[m][j-1]))/mpf(2)**PREC
    return lu_solve(A, b)[0]

def job(a):
    m, p = a
    try: v = [extrapolate(DATA, NN, m, p, NN-s) for s in (0, 3, 7)]
    except ZeroDivisionError: return m, p, None, None
    return (m, p, None, None) if None in v else (m, p, v[0], max(abs(v[0]-v[1]), abs(v[0]-v[2])))

if __name__ == '__main__':
    N, K, nproc = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); f = sys.argv[4] if len(sys.argv) > 4 else ''; t0 = time.time()
    if f and os.path.exists(f): N, K, _, DATA = pickle.load(open(f, 'rb'))
    else:
        DATA = series(N, K, nproc)
        if f: pickle.dump((N, K, PREC, DATA), open(f, 'wb'))
    NN = N; z = zeta; print(f'Part 1: l_m from a time lattice of {N} steps, 400 bits, extrapolated to an unlimited range of ln t')
    with get_context('fork').Pool(nproc) as p: R = p.map(job, [(m, q) for m in range(2, K+1) for q in range(2, 12) if 1+q*max(m-1, 1) <= N-12], chunksize=1)
    mp.dps = 40; ref = {2: -2*z(2), 3: mpf(0), 4: pi**4/5, 5: 80*z(2)*z(3), 6: mpf(61)/63*pi**6, 7: 120*(26*z(2)*z(5)+5*z(3)*z(4))}; l = {0: mpf(2), 1: mpf(0)}; err = {}
    for m in range(2, K+1):
        q = min((r for r in R if r[0] == m and r[2] is not None), key=lambda r: r[3]); l[m], err[m] = q[2], q[3]
        print(f'  m={m:2d}  p_max={q[1]:2d}  {nstr(l[m], 20):>24s}   change with the points used {nstr(err[m], 2):>8s}'+(f'   closed form {nstr(ref[m], 20)}, difference {nstr(l[m]-ref[m], 2)}' if m in ref else ''))
    if K >= 7 and err[7] < 1e-6:
        mp.dps = 18; r = pslq([l[7]/120, z(7), z(2)*z(5), z(3)*z(4)], tol=mpf(10)**-12, maxcoeff=1000, maxsteps=100000); print(f'Part 2: integer relation (l_7/120, zeta(7), zeta(2)zeta(5), zeta(3)zeta(4)): {r}')
    mp.dps = 40; print('Part 3: sum of the series; range over the approximants with n(numerator)-n(denominator) = p+1 +-1 (growth of 2-L_B between constant and x^2)')
    c = [(-1)**m*(ref[m] if m in ref else l[m])/factorial(m) for m in range(K+1)]; ap = []
    for p in (2, 3, 4):
        b = c[:]
        for _ in range(p): b = [b[k]+(b[k-1] if k else 0) for k in range(K+1)]
        for tot in (K-1, K):
            for q in range(2, tot):
                a = tot-q
                if a-q in (p, p+1, p+2):
                    P, Q = pade(b[:tot+1], a, q); P = [float(v) for v in P]; Q = [float(v) for v in Q]; x = np.linspace(0, 40, 4001)
                    if np.polyval(Q[::-1], x).min() > 0: ap.append((p, P, Q))
    D = lambda x, a: 2-np.polyval(a[1][::-1], x)/np.polyval(a[2][::-1], x)/(1+x)**a[0]; z2 = float(z(2)); print(f'  {len(ap)} approximants without poles on 0 < x < 40')
    for x in (.25, .5, 1., 1.5, 2., 2.5, 3., 4.): v = [D(x, a) for a in ap]; print(f'  x={x:4.2f}  2-L_B(-x) = {min(v):8.4f} ... {max(v):8.4f}    divided by zeta(2) x^2: {min(v)/z2/x**2:.4f} ... {max(v)/z2/x**2:.4f}')
    S = np.linspace(1e-6, 40, 400001); w = np.exp(-S)*(S[1]-S[0])
    for y in (.05, .1, .25, .5, .75, 1.): v = [np.sum(w*D(S*y, a))/(2*z2*y*y) for a in ap]; print(f'  kappa({y}) = {min(v):.4f} ... {max(v):.4f}')
    print(f'{time.time()-t0:.0f} s')

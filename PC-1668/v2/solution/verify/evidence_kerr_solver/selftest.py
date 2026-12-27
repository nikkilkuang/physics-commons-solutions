"""Self-test of kerr_solver.py (half a minute): (i) the difference formula dPsi against Psi(K+k, g+h) - Psi(K, g) for LARGE random perturbations;
(ii) Psi against the implementation of reviewer A (../evidence_eigenvalues/ts.py; other series arithmetic, but the same formulas for the geometry); (iii) Pstar against the linearization of Psi, as adjoint operators;
(iv) the matrix of L_0 from galerkin.py (reviewer A) against the integral of |T_0 y|^2 computed with Pstar."""
import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kerr_solver as KS, ts
rng = np.random.default_rng(5); P = 7; KS.NP = P
NM = KS.NM
def rnd(a, deg=4):
    v = a*rng.normal(size=(NM, P))
    for n, (i, j) in enumerate(KS.MON): v[n] /= (1+i+j)**2
    return KS.S(v)
def sym(a): 
    m = [[None]*3 for _ in range(3)]
    for i in range(3):
        for j in range(i, 3): m[i][j] = m[j][i] = rnd(a)
    return m
g = sym(0.2); 
for i in range(3): g[i][i] = g[i][i]+1.5
K = sym(0.7); h = sym(0.25); k = sym(0.9)
G = KS.Geo(g); g1 = [[g[i][j]+h[i][j] for j in range(3)] for i in range(3)]; K1 = [[K[i][j]+k[i][j] for j in range(3)] for i in range(3)]
G1 = KS.Geo(g1)
J0, r0 = KS.Psi(K, G); J1, r1 = KS.Psi(K1, G1); dJ, dr = KS.dPsi(K, G, k, h)
print('dPsi against the difference: rho %.2e, J %.2e   (sizes %.2e, %.2e)' % (np.abs(r1.val-r0.val-dr.val).max(), max(np.abs(J1[i].val-J0[i].val-dJ[i].val).max() for i in range(3)), np.abs(dr.val).max(), max(np.abs(q.val).max() for q in dJ)))
# reviewer A's implementation on the same Taylor data, one point at a time (three-dimensional series, functions of x1, x2 only)
R = ts.Ring(4, 0); worst = 0
for q in range(P):
    def conv(s):
        v = np.zeros(R.n)
        for n, (i, j) in enumerate(KS.MON): v[R.idx[(i, j, 0, 0)]] = s.v[n][q]
        return ts.TS(R, v)
    J, rho = ts.Psi([[conv(K1[i][j]) for j in range(3)] for i in range(3)], [[conv(g1[i][j]) for j in range(3)] for i in range(3)])
    worst = max(worst, abs(rho.at0()-r1.val[q]), max(abs(J[i].at0()-J1[i].val[q]) for i in range(3)))
print('Psi against the implementation of reviewer A (same formulas for the geometry): largest difference %.2e' % worst)

# (iii) Pstar is the formal adjoint of the linearization of Psi: int (Y^i J'_i + N rho') dmu = int (<Pstar_1, Q> + <Pstar_2, h>) dmu for all (Q, h) that vanish at
# the ends of the r interval. The background is NOT Kerr here: all components of g and K are perturbed, so that the terms with tr K and div Y do not drop out.
# Smooth axisymmetric fields; Gauss quadrature in r and z; the linearization by a difference formula of order 4 applied to dPsi.
def adjoint_test(seed, nr=44, nz=36, r0=1.9, r1=4.5):
    rng = np.random.default_rng(seed); R3 = range(3)
    xg, wg = np.polynomial.legendre.leggauss(nr); zq, wz = np.polynomial.legendre.leggauss(nz)
    KS.NP = nr*nz; one_ = np.zeros((NM, KS.NP))
    r = KS.S(one_.copy()); r.v[0] = np.repeat(0.5*(r0+r1)+0.5*(r1-r0)*xg, nz); r.v[KS.IDX[(1, 0)]] = 1
    z = KS.S(one_.copy()); z.v[0] = np.tile(zq, nr); z.v[KS.IDX[(0, 1)]] = 1
    s2 = 1-z*z; rho_ = (r-0.5*(r0+r1))*(2/(r1-r0))
    def f():
        c = rng.normal(size=6); return c[0]+c[1]*z+c[2]*(z*z)+c[3]*rho_+c[4]*(rho_*z)+c[5]*(rho_*rho_)
    def tensor(a):                                                       # a general smooth axisymmetric symmetric tensor in the coordinates (r, z, phi)
        q = [a*f() for _ in range(7)]
        T = [[q[0], q[1], s2*q[2]], [None, q[3]+q[4]*s2.inv(), s2*q[5]], [None, None, s2*s2*q[6]+s2*q[4]]]
        return [[T[min(i, j)][max(i, j)] for j in R3] for i in R3]
    u = 1-rho_*rho_; bump = u*u*u; bump = bump*bump
    add = lambda A, B: [[A[i][j]+B[i][j] for j in R3] for i in R3]
    mul = lambda c, A: [[c*A[i][j] for j in R3] for i in R3]
    g0, K0, _, _ = KS.kerr(r, z, 1.0, 0.6)
    g, K = add(g0, tensor(0.05)), add(K0, tensor(0.1)); G = KS.Geo(g); assert G.det.val.min() > 0
    Q, h = mul(bump, tensor(0.3)), mul(bump, tensor(0.3)); Y = [f(), s2*f(), f()]; N = f()
    p1, p2 = KS.Pstar(K, G, G.d_cov2(K), Y, N)
    def D(t):
        dJ, dr = KS.dPsi(K, G, mul(t, Q), mul(t, h)); return np.array([q.val for q in dJ]+[dr.val])
    t = 1e-3; L = (8*(D(t)-D(-t))-(D(2*t)-D(-2*t)))/(12*t)
    w = np.repeat(wg, nz)*np.tile(wz, nr)*np.sqrt(G.det.val)
    lhs = [np.sum(w*Y[i].val*L[i]) for i in R3]+[np.sum(w*N.val*L[3])]
    pair = lambda A, B: np.sum(w*KS.total(G.gi[i][k]*G.gi[j][l]*A[i][j]*B[k][l] for i in R3 for j in R3 for k in R3 for l in R3).val)
    rhs = [pair(p1, Q), pair(p2, h)]
    return abs(sum(lhs)-sum(rhs))/max(map(abs, lhs+rhs))
print('Pstar against the linearization of Psi, integrated: relative difference %s for three random choices of the background and of all fields' % ', '.join('%.1e' % adjoint_test(s) for s in (1, 2, 3)))

# (iv) the matrix of L_0 (galerkin.py, reviewer A) against the integral of |T_0 y|^2 computed with Pstar of kerr_solver.py, on the Kerr shell, for random y
def matrix_test(seed, xmin=0.12, h=0.8, lmax=4, p=7):
    rng = np.random.default_rng(seed); nz, ng = lmax+8, p+2
    ms = KS.Mesh(xmin, h, lmax, p, nz, ng)
    with KS.Pool(4) as pool:
        A, ne, nb = KS.assemble_all(pool, lmax, xmin, h, nz, p, ng)
    keep = np.arange(p*nb, ne*nb); L = lmax+1; out = []
    for block in (slice(0, L), slice(L, 2*L), slice(2*L, 3*L-1), slice(3*L-1, 4*L-2), slice(0, nb)):      # N, Y^r, Y^z, Y^phi alone, then all together
        c = np.zeros((ne+p, nb)); c[p:ne, block] = rng.normal(size=c[p:ne, block].shape)
        q = sum(KS.chunk_data((ms, e, c, (1.0, 0.6, 0.0), False))['form'] for e in np.array_split(np.arange(ne), max(1, ne//16)))
        v = c.ravel()[keep]; f = v@(A@v); out.append(abs(q-f)/f)
    return out
print('matrix of L_0 (galerkin.py) against the integral of |T_0 y|^2 with Pstar of this code, random y: relative difference %s (N, Y^r, Y^z, Y^phi alone; all)' % ', '.join('%.1e' % v for v in matrix_test(1)))

"""The projected solver of Appendix A, run from beginning to end on the Kerr shell of the text, for axisymmetric data
(numerical evidence, not part of the proof).

Shell 1801/1000 < r < 22 of the slice t = 0 of Kerr, m = 1, a = 3/5. K is not zero, there are two KIDs, and all fields depend on r and z = cos(theta).
Weights phi = x^2, psi = exp(-1/x) with an analytic defining function x(r), see below.
Base data b: U_* + chi(r) (U_eps - U_*) as in Section 3, without the waves. U_eps is Kerr with mass 1 - eps and
   case J: the same m*a (as in Theorem A),   or   case A: the same a (then the angular momentum changes too; a test of the second charge).
Unknown: y = (Y, N) orthogonal to the KIDs; w = psi^2 Phi_phi T_0 y. Equation (4.1): Psi(b + w) = psi^2 (g_*(Y',.), N') with (Y', N') = c_1 e_1 + c_2 e_2,
e_1 = (-beta d_phi, N), e_2 = (-d_phi, 0). Iteration of Section A.4: y <- y - L_0^{-1} pi psi^{-2} Psi(b + w), started at y = 0.

Two codes. The matrix of L_0 comes from ../evidence_eigenvalues/galerkin.py (written by reviewer A of round 1). The constraint map Psi, the adjoint P_0^*, the
correction w and all charges are computed by this file, with truncated Taylor series in (r, z). The contraction factor is proportional to eps only if both agree on the
fields that occur (in cases J and A only N and Y^phi, because the data are invariant under (t, phi) -> (-t, -phi)); selftest.py compares them for all components.
The routines for the geometry (matinv, Geo) are the same as in reviewer A's ts.py up to names, so they are not independent; check_export.py does not use them.

   case V: an axisymmetric perturbation of size eps is added in 5.5 < r < 9.5, and the mass of the outer Kerr end is adjusted (same m*a) until both
   charges vanish. This is the last step of Section 6 (with one parameter; the second charge vanishes by axial symmetry) and gives vacuum data.

usage: python3 kerr_solver.py <case J|A|V> <eps> <x_min> <mesh h> <lmax> [degree p, default 9] [iterations, default 4; 0: only the charges of b]     (NPROC=4 sets the number of processes)
In case V, EXPORT=<file.npz> writes the values of the corrected data at the nodes; check_export.py recomputes the constraints from these values.
XBEND=<w> selects another defining function x(r), closer to the one of the text; XBEND=text one that satisfies Section 3 of the text exactly. See the section on x(r) below.
Trial functions vanish for x < x_min. B-splines of degree p in sigma, dr = x^2 dsigma; polynomials of degree <= lmax in z."""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import inspect, sys, time
from math import factorial
from multiprocessing import Pool
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sla
from scipy.interpolate import BSpline, CubicHermiteSpline
from numpy.polynomial import legendre as Leg
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'evidence_eigenvalues'))
import galerkin as GK

# ------------------------------------------------------------------ truncated Taylor series in (r - r0, z - z0), total degree <= D, vectorized
D = 4
MON = [(i, j) for i in range(D+1) for j in range(D+1-i)]
IDX = {m: n for n, m in enumerate(MON)}
NM = len(MON)
PAIRS = [(a, b, IDX[(p[0]+q[0], p[1]+q[1])]) for a, p in enumerate(MON) for b, q in enumerate(MON) if p[0]+q[0]+p[1]+q[1] <= D]
R3 = range(3)


class S:
    """v is an array (number of monomials, number of points), or None for the zero series"""
    __slots__ = ('v',)

    def __init__(s, v): s.v = v

    def __add__(s, o):
        if isinstance(o, S):
            return s if o.v is None else o if s.v is None else S(s.v+o.v)
        w = np.zeros((NM, NP)) if s.v is None else s.v.copy()
        w[0] += o
        return S(w)
    __radd__ = __add__

    def __neg__(s): return S(None if s.v is None else -s.v)
    def __sub__(s, o): return s+(-o)
    def __rsub__(s, o): return (-s)+o

    def __mul__(s, o):
        if not isinstance(o, S):
            return S(None if s.v is None else s.v*o)
        if s.v is None or o.v is None:
            return S(None)
        w = np.zeros_like(s.v)
        for a, b, c in PAIRS:
            w[c] += s.v[a]*o.v[b]
        return S(w)
    __rmul__ = __mul__

    def comp(s, f):
        """f = list of the Taylor coefficients of an outer function at s.v[0]"""
        n = S(s.v.copy()); n.v[0] = 0
        out = S(None)+f[D]
        for k in range(D-1, -1, -1):
            out = out*n+f[k]
        return out

    def pw(s, al):
        a0, c, f = s.v[0], 1.0, []
        for k in range(D+1):
            f.append(c*a0**(al-k)); c *= (al-k)/(k+1)
        return s.comp(f)

    def inv(s): return s.pw(-1.0)

    def d(s, ax):
        if s.v is None or ax == 2:
            return S(None)
        w = np.zeros_like(s.v)
        for a, m in enumerate(MON):
            if m[ax]:
                q = list(m); q[ax] -= 1
                w[IDX[tuple(q)]] = s.v[a]*m[ax]
        return S(w)

    @property
    def val(s): return np.zeros(NP) if s.v is None else s.v[0]


NP = 0
Z = S(None)


def total(it):
    out = Z
    for t in it:
        out = out+t
    return out


def matinv(g):
    c = lambda i, j: g[(i+1) % 3][(j+1) % 3]*g[(i+2) % 3][(j+2) % 3]-g[(i+1) % 3][(j+2) % 3]*g[(i+2) % 3][(j+1) % 3]
    det = g[0][0]*c(0, 0)+g[0][1]*c(0, 1)+g[0][2]*c(0, 2)
    di = det.inv()
    return [[c(j, i)*di for j in R3] for i in R3], det


class Geo:
    def __init__(s, g, ricci=True):
        s.g = g
        s.gi, s.det = matinv(g)
        dg = [[[g[i][j].d(k) for k in R3] for j in R3] for i in R3]
        low = [[[(dg[l][i][j]+dg[l][j][i]-dg[i][j][l])*0.5 for j in R3] for i in R3] for l in R3]
        s.G = [[[total(s.gi[k][l]*low[l][i][j] for l in R3) for j in R3] for i in R3] for k in R3]   # G[k][i][j] = Gamma^k_ij
        if ricci:
            G = s.G
            s.Ric = [[total(G[k][i][j].d(k)-G[k][i][k].d(j)+total(G[k][k][l]*G[l][i][j]-G[k][j][l]*G[l][i][k] for l in R3) for k in R3) for j in R3] for i in R3]

    def d_cov(s, w): return [[w[j].d(i)-total(s.G[k][i][j]*w[k] for k in R3) for j in R3] for i in R3]                       # nabla_i w_j
    def d_vec(s, V): return [[V[j].d(i)+total(s.G[j][i][k]*V[k] for k in R3) for j in R3] for i in R3]                       # nabla_i V^j
    def d_cov2(s, T): return [[[T[i][j].d(k)-total(s.G[l][k][i]*T[l][j]+s.G[l][k][j]*T[i][l] for l in R3) for j in R3] for i in R3] for k in R3]   # [k][i][j]
    def tr(s, T): return total(s.gi[i][j]*T[i][j] for i in R3 for j in R3)


def kerr(r, z, m, a):
    """(g_ij, K_ij, N, beta) of the slice t_BL = 0 in (r, z, phi); K = -(1/2N) L_{beta d_phi} g up to the sign of Section 2.2: K_{r phi} = -X^2 d_r beta /(2N)"""
    one = 1-z*z
    Sg = r*r+a*a*(z*z)
    De = r*r-2*m*r+a*a
    DD = (r*r+a*a)*Sg+2*m*a*a*(r*one)
    X2 = DD*one*Sg.inv()
    be = -2*m*a*(r*DD.inv())
    N = (Sg*De*DD.inv()).pw(0.5)
    c = X2*N.inv()*(-0.5)
    kr, kz = c*be.d(0), c*be.d(1)
    return [[Sg*De.inv(), Z, Z], [Z, Sg*one.inv(), Z], [Z, Z, X2]], [[Z, Z, kr], [Z, Z, kz], [kr, kz, Z]], N, be


def Psi(K, G):
    """(2.1): J_i = 2(-nabla^j K_ij + d_i tr K),  rho = R - |K|^2 + (tr K)^2"""
    DK = G.d_cov2(K); t = G.tr(K)
    J = [2*(t.d(i)-total(G.gi[j][k]*DK[k][i][j] for j in R3 for k in R3)) for i in R3]
    M = [[total(G.gi[i][k]*K[k][j] for k in R3) for j in R3] for i in R3]
    return J, G.tr(G.Ric)-total(M[i][j]*M[j][i] for i in R3 for j in R3)+t*t


def dPsi(K, G, k, h):
    """Psi(K + k, g + h) - Psi(K, g), written without cancellation (G is the geometry of g)"""
    g1 = [[G.g[i][j]+h[i][j] for j in R3] for i in R3]
    gi1, _ = matinv(g1)
    hg = [[total(h[k_][l]*G.gi[l][j] for l in R3) for j in R3] for k_ in R3]
    dgi = [[-total(gi1[i][k_]*hg[k_][j] for k_ in R3) for j in R3] for i in R3]                         # g1^{-1} - g^{-1}
    Dh = G.d_cov2(h)
    C = [[[total(gi1[q][l]*(Dh[i][j][l]+Dh[j][i][l]-Dh[l][i][j]) for l in R3)*0.5 for j in R3] for i in R3] for q in R3]   # Gamma(g1) - Gamma(g)
    M0 = [[total(G.gi[i][l]*K[l][j] for l in R3) for j in R3] for i in R3]
    dM = [[total(gi1[i][l]*k[l][j]+dgi[i][l]*K[l][j] for l in R3) for j in R3] for i in R3]
    M1 = [[M0[i][j]+dM[i][j] for j in R3] for i in R3]
    dt = total(dM[i][i] for i in R3); t2 = total(M0[i][i]+M1[i][i] for i in R3)
    trC = [total(C[q][q][l] for q in R3) for l in R3]
    # nabla_q C^q_ij
    def div_C(i, j):
        return total(C[q][i][j].d(q)+total(G.G[q][q][l]*C[l][i][j]-G.G[l][q][i]*C[q][l][j]-G.G[l][q][j]*C[q][i][l] for l in R3) for q in R3)
    DtrC = G.d_cov(trC)
    dRic = [[div_C(i, j)-DtrC[j][i]+total(trC[l]*C[l][i][j]-total(C[q][j][l]*C[l][i][q] for q in R3) for l in R3) for j in R3] for i in R3]
    dR = total(dgi[i][j]*G.Ric[i][j]+gi1[i][j]*dRic[i][j] for i in R3 for j in R3)
    drho = dR-total(dM[i][j]*(M0[j][i]+M1[j][i]) for i in R3 for j in R3)+dt*t2
    dJ = []
    for i in R3:
        dv = total(dM[j][i].d(j)+total(G.G[j][j][l]*dM[l][i]-G.G[l][j][i]*dM[j][l] for l in R3) for j in R3)
        dv = dv+total(trC[l]*M1[l][i]-total(C[l][j][i]*M1[j][l] for j in R3) for l in R3)
        dJ.append(2*(dt.d(i)-dv))
    return dJ, drho


def Pstar(K, G, DK, Y, N):
    """formal adjoint of the linearization of Psi at (K, g), formula (CD 2.4); lower indices; first the K part, then the g part"""
    DY = G.d_vec(Y)                                                                                    # nabla_i Y^j
    DYl = [[total(DY[i][q]*G.g[q][j] for q in R3) for j in R3] for i in R3]
    div = total(DY[i][i] for i in R3); trK = G.tr(K)
    M = [[total(G.gi[i][l]*K[l][j] for l in R3) for j in R3] for i in R3]                              # K^i_j
    p1 = [[DYl[i][j]+DYl[j][i]-2*(div*G.g[i][j])-2*(N*K[i][j])+2*(trK*N*G.g[i][j]) for j in R3] for i in R3]
    H = G.d_cov([N.d(i) for i in R3]); lap = G.tr(H)
    KD = [[total(M[l][i]*DYl[j][l] for l in R3) for j in R3] for i in R3]                              # K^l_i nabla_j Y_l
    KDY = total(M[q][l]*DY[q][l] for q in R3 for l in R3)                                              # K^q_l nabla_q Y^l
    dK = [total(G.gi[p][q]*DK[p][l][q] for p in R3 for q in R3) for l in R3]                           # nabla^p K_lp
    dKY = total(dK[l]*Y[l] for l in R3)
    p2 = [[div*K[i][j]-KD[i][j]-KD[j][i]+(KDY-lap+dKY)*G.g[i][j]+H[i][j]-total(Y[l]*DK[l][i][j] for l in R3)-N*G.Ric[i][j]
           + 2*(N*total(M[l][i]*K[j][l] for l in R3))-2*(N*trK*K[i][j]) for j in R3] for i in R3]
    return p1, p2


# ------------------------------------------------------------------ the defining function x(r)
# 1/x = 1/(r - r_a) + 1/(r_b - r) + X0, with X0 such that max x = 0.45. In the text x is smooth and equal to the distance r - r_a or r_b - r near the
# boundary; here it is analytic, and equal to that distance only to first order. Reason: the pointwise residual uses four derivatives, the matrix of L_0 two
# on each side; they agree only if the quadrature is very accurate, because L_0 has eigenvalues of size 1e-7. With the piecewise polynomial x(r) of
# galerkin.py, which is only C^4, they do not agree and the iteration fails. A smooth x(r) that bends sharply, as in the text, needs a much finer mesh.
# galerkin.py is told to use the function defined here and the mesh that belongs to it.
RA, RB = GK.RA, GK.RB
X0 = 1/0.45-4/(RB-RA)
# Option XBEND=w (for example 0.1): x = X(r - r_a) + X(r_b - r) - x_max with X(s) = s - w log((1 + exp((s - 0.4)/w))/(1 + exp(-0.4/w))). This is close to the x(r) of
# the text: X(s) is close to s for small s and constant (0.4) for large s; the bend has width w. It needs a finer mesh, see README.md.
# Option XBEND=text: the same with X(s) = integral of g from 0 to s, g = 1 for s <= 1/4, g = 0 for s >= 3/4 and g = 1/(1 + exp(1/(1-u) - 1/u)), u = 2(s - 1/4), in between. This X is C^infinity,
# X(s) = s for s <= 1/4 and X(s) = 1/2 for s >= 3/4, so x(r) is as in Section 3 of the text: the distance to the boundary up to 1/4, and between 1/4 and 1/2 in the interior.
TEXT = os.environ.get('XBEND') == 'text'
BEND = 1.0 if TEXT else float(os.environ.get('XBEND', '0'))
EDGE = np.linspace(0, 1, 129)
GX, GW = Leg.leggauss(20); GX, GW = 0.5*(GX+1), 0.5*GW


def step(u):
    """Taylor coefficients (order 0 to 3) of 1/(1 + exp(q(u))), q = 1/(1-u) - 1/u, at 0 < u < 1; f' = -q' f (1 - f)"""
    u = np.clip(np.asarray(u, float), 1e-9, 1-1e-9)
    q = [1/(1-u)**(k+1)-(-1)**k/u**(k+1) for k in range(4)]
    flat = np.abs(q[0]) > 500; q0 = np.clip(q[0], -500, 500)
    f = [1/(1+np.exp(q0))]; c = [1/(1+np.exp(-q0))]                                # f and 1 - f, both without loss of digits
    for k in range(1, 4):
        p = [sum(f[i]*c[m-i] for i in range(m+1)) for m in range(k)]              # series of f (1 - f)
        f.append(np.where(flat, 0.0, -sum(j*np.where(flat, 0.0, q[j])*p[k-j] for j in range(1, k+1))/k)); c.append(-f[k])
    return f


CUM = np.concatenate([[0.0], np.cumsum([np.dot(GW, step(a+(b-a)*GX)[0])*(b-a) for a, b in zip(EDGE[:-1], EDGE[1:])])])      # integral of the step up to the points EDGE


def x_text(s):
    """Taylor coefficients of X at s for XBEND=text"""
    s = np.asarray(s, float); u = np.clip(2*(s-0.25), 0, 1); j = np.minimum((128*u).astype(int), 127); d = u-EDGE[j]
    I = CUM[j]+d*np.tensordot(step(EDGE[j][..., None]+d[..., None]*GX)[0], GW, axes=(-1, 0))
    f = step(u); lo, hi = s <= 0.25, s >= 0.75
    g = [np.where(lo, 1.0 if k == 0 else 0.0, np.where(hi, 0.0, f[k]*2.0**k)) for k in range(4)]
    return [np.where(lo, s, np.where(hi, 0.5, 0.25+0.5*I))]+[g[k-1]/k for k in range(1, D+1)]


def x_bend(s):
    """Taylor coefficients of X at s"""
    if TEXT:
        return x_text(s)
    u = (np.asarray(s, float)-0.4)/BEND; g = 1/(1+np.exp(-u)); q = g*(1-g)
    f = [np.logaddexp(0, u)-np.log1p(np.exp(-0.4/BEND)), g, q/2, q*(1-2*g)/6, q*(1-6*g+6*g*g)/24]
    return [s-BEND*f[0], 1-f[1]]+[-f[k]/BEND**(k-1) for k in range(2, D+1)]


def x_taylor(r):
    if BEND:
        a, b, m = x_bend(r-RA), x_bend(RB-r), x_bend(np.array(0.5*(RB-RA)))[0]
        return [a[0]+b[0]-m]+[a[k]+(-1)**k*b[k] for k in range(1, D+1)]
    u, v = r-RA, RB-r
    q = [1/u+1/v+X0]+[(-1)**k/u**(k+1)+1/v**(k+1) for k in range(1, D+1)]
    b = [1/q[0]]
    for k in range(1, D+1):
        b.append(-b[0]*sum(q[i]*b[k-i] for i in range(1, k+1)))
    return b


def x_fun(r):
    c = x_taylor(np.asarray(r, float))
    return c[0], c[1], 2*c[2]


def x_value(t):
    """x at one point (for XBEND=text without the quadrature outside the bend)"""
    if TEXT:
        s = min(t-RA, RB-t)
        if s <= 0.25 or s >= 0.75:
            return s if s <= 0.25 else 0.5
    return float(x_fun(t)[0])


def make_grid(xmin, h):
    """r on a fine uniform mesh in sigma, dr = x^2 dsigma (Runge-Kutta), from x = xmin to x = xmin"""
    # solve 1/u + 1/(L-u) = 1/xmin - X0
    L, q = RB-RA, 1/xmin-X0
    u0 = 0.5*(L-np.sqrt(L*L-4*L/q))
    if BEND:
        u0 = xmin
        for _ in range(50):
            c = x_taylor(np.array(RA+u0)); u0 = u0-(float(c[0])-xmin)/float(c[1])
    n = 16; hs = h/n; r = [RA+u0]; f = lambda t: x_value(t)**2
    while r[-1] < RB-u0:
        t = r[-1]; k1 = f(t); k2 = f(t+hs*k1/2); k3 = f(t+hs*k2/2); k4 = f(t+hs*k3)
        r.append(t+hs*(k1+2*k2+2*k3+k4)/6)
    r = np.array(r)
    return r, n, (len(r)-1)//n, hs


GK.xfun, GK.make_grid = x_fun, make_grid


# The reviewer's assembly routine, applied to pieces of the mesh in parallel. Only change: it returns the rows and columns of all splines of the piece.
_src = inspect.getsource(GK.assemble)
assert _src.count('keep=np.arange(p*nb,nt-p*nb)') == 1
exec(_src.replace('def assemble(', 'def assemble_piece(').replace('keep=np.arange(p*nb,nt-p*nb)', 'keep=np.arange(nt)'), GK.__dict__)


def piece(args):
    lmax, xmin, h, nz, p, ng, r, n, hs, i0, i1 = args
    GK.make_grid = lambda a, b: (r[i0*n:i1*n+1], n, i1-i0, hs)
    A, B, ne, nb = GK.assemble_piece(0, lmax, xmin, h, nz=nz, p=p, ng=ng)
    return i0*nb, A.tocoo()


def assemble_all(pool, lmax, xmin, h, nz, p, ng):
    r, n, ne, hs = make_grid(xmin, h)
    cut = np.linspace(0, ne, max(2, ne//16)+1).astype(int)
    out = pool.map(piece, [(lmax, xmin, h, nz, p, ng, r, n, hs, a, b) for a, b in zip(cut[:-1], cut[1:])], chunksize=1)
    nb = 4*lmax+2; nt = (ne+p)*nb
    I = np.concatenate([q.row+o for o, q in out]); J = np.concatenate([q.col+o for o, q in out]); V = np.concatenate([q.data for _, q in out])
    A = sp.csr_matrix((V, (I, J)), shape=(nt, nt)); keep = np.arange(p*nb, nt-p*nb)
    return A[keep][:, keep], ne, nb


def chi_taylor(r):
    """cut-off: 0 for r <= 5, 1 for r >= 10, polynomial of degree 11 in between (C^5)"""
    t = (r-5)/5
    P = np.polynomial.Polynomial([0]*6+[462, -1980, 3465, -3080, 1386, -252])
    out = []
    for k in range(5):
        q = P.deriv(k) if k else P
        out.append(np.where(t <= 0, 0.0, np.where(t >= 1, 1.0 if k == 0 else 0.0, q(np.clip(t, 0, 1))))/factorial(k)/5**k)
    return out


def bump_taylor(r):
    """((r - 5.5)(9.5 - r)/4)^6 for 5.5 < r < 9.5, zero elsewhere. The power is taken by multiplying Taylor polynomials: evaluating the expanded
    polynomial of degree 12 loses about 12 digits near r = 9 (found with check_export.py)."""
    u = [(r-5.5)*(9.5-r)/4, (15-2*r)/4, np.full_like(r, -0.25)]
    c = [np.ones_like(r)]+[np.zeros_like(r) for _ in range(D)]
    for _ in range(6):
        c = [sum(u[i]*c[k-i] for i in range(min(k, 2)+1)) for k in range(D+1)]
    return [np.where((r > 5.5) & (r < 9.5), q, 0.0) for q in c]


def fun_r(c):
    """series that depends on r only, from its Taylor coefficients"""
    v = np.zeros((NM, NP))
    for k in range(D+1):
        v[IDX[(k, 0)]] = c[k]
    return S(v)


# ------------------------------------------------------------------ discretization (the same basis as in galerkin.py)
class Mesh:
    def __init__(s, xmin, h, lmax, p, nz, ng):
        s.xmin, s.h, s.lmax, s.p, s.nz, s.ng = xmin, h, lmax, p, nz, ng
        rr, n, s.ne, hs = GK.make_grid(xmin, h)
        s.spl = CubicHermiteSpline(np.arange(len(rr))*hs, rr, GK.xfun(rr)[0]**2)
        s.zq, s.wz = np.polynomial.legendre.leggauss(nz)
        xg, wg = np.polynomial.legendre.leggauss(ng)
        s.tg, s.wg = 0.5*(xg+1), 0.5*wg*h
        s.H = np.zeros((D+1, p+1, ng))                                  # Taylor coefficients in sigma of the p+1 splines on an element
        for a in range(p+1):
            b = BSpline.basis_element(np.arange(a-p, a+2, dtype=float), extrapolate=False)
            for k in range(D+1):
                s.H[k, a] = (b.derivative(k) if k else b)(s.tg)/h**k/factorial(k)
        # Legendre polynomials with the normalization of galerkin.py; Taylor coefficients in z of f and of f'
        s.L = np.zeros((D+1, lmax+1, nz)); s.L1 = np.zeros((D+1, lmax+1, nz))
        for l in range(lmax+1):
            c = np.zeros(l+1); c[l] = 1
            c = c/np.sqrt(np.max(Leg.legval(s.zq, c)**2))
            for k in range(D+1):
                s.L[k, l] = Leg.legval(s.zq, Leg.legder(c, k) if k else c)/factorial(k)
                s.L1[k, l] = Leg.legval(s.zq, Leg.legder(c, k+1))/factorial(k)
        s.nb = 2*(lmax+1)+2*lmax                                       # order: N (l=0..), Y^r (l=0..), 'A' (l=1..), 'C' (l=1..)


def chunk_data(args):
    """all pointwise work on the elements els: returns the residual vector (local), and samples"""
    global NP
    ms, els, coef, (m1, a1, amp), want = args
    p, nb, nz, ng, L = ms.p, ms.nb, ms.nz, ms.ng, ms.lmax+1
    nc = len(els); nq = nc*ng; NP = nq*nz
    rq = ms.spl((els[:, None]+ms.tg[None, :])*ms.h).ravel()
    rep = lambda f: np.repeat(f, nz)
    xt = x_taylor(rq); x = fun_r([rep(c) for c in xt])
    r = fun_r([rep(rq), 1.0, 0, 0, 0]); zv = np.zeros((NM, NP)); zv[0] = np.tile(ms.zq, nq); zv[IDX[(0, 1)]] = 1; z = S(zv)
    # sigma - sigma_0 as a series in r - r_0 (one-dimensional), and its powers
    ix2 = (x*x).inv()
    s1 = np.zeros((D+1, nq))
    for k in range(D):
        s1[k+1] = ix2.v[IDX[(k, 0)]][::nz]/(k+1)
    pows = [np.zeros((D+1, nq)) for _ in range(D+1)]; pows[0][0] = 1
    for k in range(1, D+1):
        for i in range(D+1):
            for j in range(D+1-i):
                pows[k][i+j] += pows[k-1][i]*s1[j]
    gi = np.tile(np.arange(ng), nc); ei = np.repeat(np.arange(nc), ng)
    # Taylor coefficients in r of the splines: Br[n][a][point]
    Br = np.array([sum(ms.H[k][:, gi]*pows[k][n] for k in range(D+1)) for n in range(D+1)])
    loc = np.stack([coef[els+a] for a in range(p+1)], axis=1)          # (nc, p+1, nb)
    lq = loc[ei]                                                       # (nq, p+1, nb)

    def field(sl, T, first):
        """sum of coefficients * splines * functions of z, as a series"""
        cr = np.einsum('naq,qal->nql', Br, lq[:, :, sl])                 # (D+1, nq, nl)
        v = np.zeros((NM, NP))
        for n, (i, j) in enumerate(MON):
            v[n] = (cr[i]@T[j][first:]).ravel()
        return S(v)
    m, a = 1.0, 0.6
    g0, K0, N0, be0 = kerr(r, z, m, a)
    G0 = Geo(g0); DK0 = G0.d_cov2(K0)
    one_z = 1-z*z
    er = g0[0][0].pw(-0.5)
    ix = x.inv()
    epsi = (-1.0*ix)                                                   # psi = exp(-1/x): write psi = psi_0 * exp(-(1/x - 1/x_0))
    ex = S(epsi.v.copy()); ex.v[0] = 0
    psi_rel = ex.comp([np.full(NP, 1/factorial(k)) for k in range(D+1)]); ipsi_rel = (-ex).comp([np.full(NP, 1/factorial(k)) for k in range(D+1)])
    psi0 = np.exp(epsi.v[0])
    zero = not np.any(coef)
    # base data
    chi = fun_r([rep(c) for c in chi_taylor(rq)])
    in_r = rep((rq > 5) & (rq < 10))
    if rq.max() <= 5:
        gb, Kb, Gb = g0, K0, G0; Jb, rb = [Z]*3, Z
    else:
        g1, K1, _, _ = kerr(r, z, m1, a1)
        if rq.min() >= 10:
            gb, Kb = g1, K1; Gb = Geo(gb); Jb, rb = [Z]*3, Z
        else:
            def mom(g, K):
                gi_, det = matinv(g); q = det.pw(0.5); t = total(gi_[i][j]*K[i][j] for i in R3 for j in R3)
                return [[q*(total(gi_[i][k]*gi_[j][l]*K[k][l] for k in R3 for l in R3)-t*gi_[i][j]) for j in R3] for i in R3]
            P0, P1 = mom(g0, K0), mom(g1, K1)
            gb = [[g0[i][j]+chi*(g1[i][j]-g0[i][j]) for j in R3] for i in R3]
            Pb = [[P0[i][j]+chi*(P1[i][j]-P0[i][j]) for j in R3] for i in R3]
            Gb = Geo(gb); iq = Gb.det.pw(-0.5)
            Pl = [[total(gb[i][k]*gb[j][l]*Pb[k][l] for k in R3 for l in R3) for j in R3] for i in R3]
            t = total(gb[i][j]*Pb[i][j] for i in R3 for j in R3)
            Kb = [[iq*(Pl[i][j]-0.5*(t*gb[i][j])) for j in R3] for i in R3]
            if amp:                                                    # case V: add amp * (axisymmetric perturbation supported in 5.5 < r < 9.5)
                B = fun_r([rep(c) for c in bump_taylor(rq)])*r*amp; q1 = one_z; q2 = one_z*one_z
                hh = [[Z, Z, Z], [Z, B*r, 0.5*(B*r*q1*z)], [Z, 0.5*(B*r*q1*z), -1.0*(B*r*q2)]]     # transverse and traceless to leading order
                kk = [[Z, Z, Z], [Z, 0.7*(B*z), 0.4*(B*q1)], [Z, 0.4*(B*q1), -0.7*(B*z*q2)]]
                gb = [[gb[i][j]+hh[i][j] for j in R3] for i in R3]; Kb = [[Kb[i][j]+kk[i][j] for j in R3] for i in R3]; Gb = Geo(gb)
            Jb, rb = Psi(Kb, Gb)
    mask = in_r.astype(float)                                          # Psi(b) = 0 exactly for r <= 5 and r >= 10
    JJ = np.array([Jb[i].val*mask for i in R3]); rho = rb.val*mask
    w1 = w2 = None
    if not zero:
        f = field(slice(0, L), ms.L, 0); N = f*ipsi_rel                  # y = u/psi; the constant 1/psi_0 is put in at the end
        Yr = field(slice(L, 2*L), ms.L, 0)*er*ipsi_rel
        fA = field(slice(2*L, 3*L-1), ms.L1, 1); fC = field(slice(3*L-1, 4*L-2), ms.L1, 1)
        Y = [Yr, one_z*fA*ipsi_rel, -1.0*(fC*ipsi_rel)]
        p1, p2 = Pstar(K0, G0, DK0, Y, N)
        phi = x*x; s2 = psi_rel*psi_rel*psi0; f2 = s2*phi*phi; f4 = f2*phi*phi  # psi^2 * (1/psi_0) = psi_0 * psi_rel^2
        w1 = [[f2*p1[i][j] for j in R3] for i in R3]; w2 = [[f4*p2[i][j] for j in R3] for i in R3]
        dJ, dr_ = dPsi(Kb, Gb, w1, w2)
        JJ = JJ+np.array([dJ[i].val for i in R3]); rho = rho+dr_.val
    sq0 = np.sqrt(G0.det.val)
    wq = np.repeat(np.tile(ms.wg, nc)*xt[0]**2, nz)*np.tile(ms.wz, nq)*2*np.pi
    # residual in the weak form: int <Psi(b+w), y_j> dmu_*
    q = (wq*sq0/psi0).reshape(nq, nz)
    fN = (rho.reshape(nq, nz)*q)@ms.L[0].T
    fR = (JJ[0].reshape(nq, nz)*er.val.reshape(nq, nz)*q)@ms.L[0].T
    fA_ = (JJ[1].reshape(nq, nz)*(1-ms.zq**2)*q)@ms.L1[0][1:].T
    fC_ = -(JJ[2].reshape(nq, nz)*q)@ms.L1[0][1:].T
    allb = np.concatenate([fN, fR, fA_, fC_], axis=1)                   # (nq, nb)
    res = np.einsum('aq,qb->qab', ms.H[0][:, gi], allb).reshape(nc, ng, p+1, nb).sum(axis=1)
    # Gram vectors with the KIDs e_1 = (-beta d_phi, N), e_2 = (-d_phi, 0) in L^2_psi
    X2 = g0[2][2].val; be = be0.val; Nl = N0.val
    qg = (wq*sq0*psi0)
    gram = []
    for (YY, NN) in ((-be, Nl), (-np.ones(NP), np.zeros(NP))):
        gN = (NN*qg).reshape(nq, nz)@ms.L[0].T
        gC = -(X2*YY*qg).reshape(nq, nz)@ms.L1[0][1:].T
        full = np.concatenate([gN, np.zeros((nq, L)), np.zeros((nq, L-1)), gC], axis=1)
        gram.append(np.einsum('aq,qb->qab', ms.H[0][:, gi], full).reshape(nc, ng, p+1, nb).sum(axis=1))
    # charges, with the measure of g_* and of g' = g_b + w_2; Gram matrix of the KIDs
    if w2 is None:
        sq1 = np.sqrt(Gb.det.val)
    else:
        sq1 = np.sqrt(matinv([[gb[i][j]+w2[i][j] for j in R3] for i in R3])[1].val)
    pair = [Nl*rho-be*JJ[2], -JJ[2]]                                     # <Psi, e_a>
    ch0 = [np.sum(wq*sq0*t) for t in pair]; ch1 = [np.sum(wq*sq1*t) for t in pair]
    gm = [np.sum(wq*sq0*psi0**2*t) for t in (be*be*X2+Nl*Nl, be*X2, X2)]
    out = dict(res=res, gram=gram, ch0=ch0, ch1=ch1, gm=gm)
    if w1 is not None:                                                   # integral of |T_0 y|^2 psi^2 = <w_1, p_1> + <w_2, p_2>; used in selftest.py
        up = lambda T, i, j: total(G0.gi[i][k]*G0.gi[j][l]*T[k][l] for k in R3 for l in R3).val
        out['form'] = np.sum(wq*sq0/psi0*sum(up(w1, i, j)*p1[i][j].val+up(w2, i, j)*p2[i][j].val for i in R3 for j in R3))
    if want == 'export':
        # only the VALUES of the corrected data and of the base data at the nodes, no derivatives
        val = lambda T: np.array([[T[i][j].val for j in R3] for i in R3]).reshape(3, 3, nc, ng, nz)
        z0 = [[Z]*3 for _ in R3]
        w1_, w2_ = (w1 or z0), (w2 or z0)
        out = dict(rn=rq.reshape(nc, ng), g=val([[gb[i][j]+w2_[i][j] for j in R3] for i in R3]), K=val([[Kb[i][j]+w1_[i][j] for j in R3] for i in R3]), g_base=val(gb), K_base=val(Kb))
        return out
    if want:
        # check of the KIDs: P_0^* e_a = 0
        kid = 0.0
        for (YY, NN) in ((-1.0*be0, N0), (S(None)+(-1.0), Z)):
            q1, q2 = Pstar(K0, G0, DK0, [Z, Z, YY], NN)
            kid = max(kid, max(np.max(np.abs(q1[i][j].val)) for i in R3 for j in R3), max(np.max(np.abs(q2[i][j].val)) for i in R3 for j in R3))
        e = [1/np.sqrt(g0[i][i].val) for i in R3]
        out.update(kid=kid, r=rep(rq), z=zv[0], x=rep(xt[0]), psi=psi0, J=np.array([JJ[i]*e[i] for i in R3]), rho=rho, X=np.sqrt(X2), be=be, Nl=Nl)
        if w1 is not None:
            # sizes of the correction and of its derivatives in a g_*-orthonormal frame up to order 2 in r
            out['w'] = np.array([[max_abs([w1, w2][k], e, n) for n in range(3)] for k in range(2)])
    return out


def max_abs(w, e, n):
    """pointwise maximum over the components of |d_r^n w| (coordinate derivative of the components, normalized with e_i)"""
    return np.max([np.abs(w[i][j].v[IDX[(n, 0)]]*factorial(n)*e[i]*e[j]) if w[i][j].v is not None else np.zeros(NP) for i in R3 for j in R3], axis=0)


def strong_form(parts, unit, name):
    """strong form of (4.1): c_1 and c_2 from the charges and the Gram matrix of e_1, e_2; then the deviation of psi^-2 Psi(b + w) from c_1 e_1 + c_2 e_2 at every quadrature point"""
    ch0 = sum(np.array(q['ch0']) for q in parts); gm = sum(np.array(q['gm']) for q in parts)
    cc = np.linalg.solve(np.array([[gm[0], gm[1]], [gm[1], gm[2]]]), ch0)
    cat = {k: np.concatenate([q[k] for q in parts], axis=-1) for k in ('r', 'z', 'x', 'psi', 'J', 'rho', 'X', 'be', 'Nl')}
    eJ = -cat['X']*(cc[0]*cat['be']+cc[1]); er_ = cc[0]*cat['Nl']                                      # c_1 e_1 + c_2 e_2 in the orthonormal frame
    dev = np.sqrt((cat['J'][0]/cat['psi']**2)**2+(cat['J'][1]/cat['psi']**2)**2+(cat['J'][2]/cat['psi']**2-eJ)**2+(cat['rho']/cat['psi']**2-er_)**2)
    size = np.sqrt(eJ**2+er_**2)
    print('(4.1) pointwise: psi^-2 Psi(b+w) = c_1 e_1 + c_2 e_2 with c/%s = (%.6g, %.6g)' % ((name,)+tuple(cc/unit)))
    print('  relative deviation, maximum and median over z:')
    for lo, hi in ((RA, 1.95), (1.95, 2.0), (2.0, 2.2), (2.2, 5), (5, 10), (10, 21.4), (21.4, 21.8), (21.8, RB)):
        q = (cat['r'] >= lo) & (cat['r'] < hi)
        if q.any():
            print('   r in [%.3f, %.3f], x in [%.3f, %.3f]: max %.1e  median %.1e   (without division by the right side, per %s: max %.1e)' % (lo, hi, cat['x'][q].min(), cat['x'][q].max(), np.max((dev/size)[q]), np.median((dev/size)[q]), name, np.max(dev[q])/unit))
    return cat


def final_step(run, evaluate, its, amp, size0, ps, t0, zq):
    """case V: the last step of Section 6 with real data. The base data contain an axisymmetric perturbation of size amp; the outer end is Kerr with mass m1
    and the same m*a. Find m1 such that both charges vanish. Then Psi(b + w) = 0 by Lemma 4.3."""
    hist = []; mu = 0.0; c = None
    for k in range(3):
        data = (1+mu, 0.6/(1+mu), amp)
        c, h_ = run(data, its if k == 0 else max(3, its//2), True, c)                    # the later runs start from the previous solution
        parts = evaluate(c, data, True)[2]
        P = sum(np.array(q['ch1']) for q in parts)/(16*np.pi); hist.append((mu, P[0]))
        cat = {q_: np.concatenate([q[q_] for q in parts], axis=-1) for q_ in ('r', 'x', 'J', 'rho')}
        size = np.sqrt((cat['J']**2).sum(axis=0)+cat['rho']**2)
        mid = (cat['r'] > 1.95) & (cat['r'] < 21.8)
        print('  outer mass 1 %+.10e: charges P(Phi(U)) = (%.3e, %.3e), max |Psi| for 1.95 < r < 21.8: %.2e   (%.0fs)' % (mu, P[0], P[1], size[mid].max(), time.time()-t0), flush=True)
        if k == 0:                                                        # the mass is not adjusted yet: c_1 is not zero, and all four components of y occur
            strong_form(parts, amp**2, 'amp^2')
        if k == 2:
            break
        mu = -P[0] if k == 0 else mu-P[0]*(mu-hist[-2][0])/(P[0]-hist[-2][1])
    print('result: data that agree with Kerr of mass 1 inside and with Kerr of mass 1 %+.6e and the same m*a outside' % mu)
    print('  vacuum constraints: max |Psi|: base data %.2e, corrected data %.2e for 1.95 < r < 21.8 and %.2e on the whole shell' % (size0.max(), size[mid].max(), size.max()))
    print('  (mass change)/amp^2 = %.4f' % (mu/amp**2))
    if os.environ.get('EXPORT'):
        q = evaluate(c, data, 'export')
        np.savez(os.environ['EXPORT'], r=np.concatenate([a['rn'] for a in q]), z=zq, mass=1+mu, a=0.6/(1+mu), amp=amp,
                 **{k: np.concatenate([a[k] for a in q], axis=2) for k in ('g', 'K', 'g_base', 'K_base')})
        print('values of the data at the nodes written to the file named in EXPORT')


def main():
    t0 = time.time()
    case, eps, xmin, h, lmax = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
    p = int(sys.argv[6]) if len(sys.argv) > 6 else 9
    its = int(sys.argv[7]) if len(sys.argv) > 7 else 4
    nz, ng = lmax+8, p+2
    ms = Mesh(xmin, h, lmax, p, nz, ng)
    NPR = int(os.environ.get('NPROC', '6'))
    with Pool(NPR) as pool:
        A, ne, nb = assemble_all(pool, lmax, xmin, h, nz, p, ng)
    assert ne == ms.ne and nb == ms.nb
    A = (0.5*(A+A.T)).tocsc()
    d = 1/np.sqrt(A.diagonal()); Dg = sp.diags(d); As = (Dg@A@Dg).tocsc()
    keep = np.arange(p*nb, (ne+p)*nb-p*nb)
    print('case %s, eps=%g, %sx_min=%g, h=%g, lmax=%d, degree %d: %d elements, %d unknowns (%.0fs)' % (
        case, eps, 'XBEND=%s, ' % os.environ['XBEND'] if BEND else '', xmin, h, lmax, p, ne, len(keep), time.time()-t0), flush=True)

    def make_solver(G):
        """delta with <T_0 delta, T_0 v> = R(v) for all v orthogonal to e_1, e_2, and delta orthogonal to e_1, e_2: a bordered (saddle point) system.
        L_0 itself is singular up to rounding (eigenvalues of the two KIDs: about 1e-14 and 1e-11), so it must not be inverted alone."""
        Gs = d[:, None]*G; Gs = Gs/np.linalg.norm(Gs, axis=0); n = len(d)
        BM = sp.bmat([[As, sp.csc_matrix(Gs)], [sp.csc_matrix(Gs.T), None]], format='csc')
        lu = sla.splu(BM)

        def solve(R):
            b = np.concatenate([d*R, [0.0, 0.0]]); y = lu.solve(b)
            for _ in range(3):
                y = y+lu.solve(b-BM@y)
            return d*y[:n]
        return solve
    chunks = np.array_split(np.arange(ne), max(1, ne//16))
    with Pool(NPR) as pool:
        def evaluate(c, data, want=False):
            parts = pool.map(chunk_data, [(ms, e, c, data, want) for e in chunks])
            if want == 'export':
                return parts
            R = np.zeros((ne+p, nb)); G = [np.zeros((ne+p, nb)) for _ in range(2)]
            for e, q in zip(chunks, parts):
                for a in range(p+1):
                    np.add.at(R, e+a, q['res'][:, a]); [np.add.at(G[i], e+a, q['gram'][i][:, a]) for i in range(2)]
            return R.ravel()[keep], np.array([g.ravel()[keep] for g in G]).T, parts
        zero = np.zeros((ne+p, nb))
        # data = (mass and rotation parameter of the outer Kerr end, amplitude of the additional perturbation)
        outer = lambda e: (1-e, 0.6/(1-e) if case == 'J' else 0.6, 0.0) if case != 'V' else (1.0, 0.6, e)
        _, G, q0 = evaluate(zero, outer(eps), True); solver = make_solver(G)
        ps = np.concatenate([q['psi'] for q in q0]); size0 = np.sqrt((np.concatenate([q['J'] for q in q0], axis=-1)**2).sum(axis=0)+np.concatenate([q['rho'] for q in q0])**2)
        print('base data: max psi^-2 |Psi(b)|/eps = %.4g' % (np.max(size0/ps**2)/eps))

        def run(data, its, say, start=None):
            c = zero.copy() if start is None else start; hist = []
            for it in range(its):
                dl = solver(evaluate(c, data)[0])
                hist.append(np.sqrt(dl@(A@dl)))
                full = np.zeros((ne+p)*nb); full[keep] = dl; c = c-full.reshape(ne+p, nb)
            if say:
                print('norms of the successive corrections |T_0 (y_k - y_(k-1))|: '+' '.join('%.2e' % v for v in hist)+'   (%.0fs)' % (time.time()-t0), flush=True)
            return c, hist
        if case == 'V':
            final_step(run, evaluate, its, eps, size0, ps, t0, ms.zq)
            return
        c, hist = run(outer(eps), its, True)
        R, G, parts = evaluate(c, outer(eps), True)
        ch1 = sum(np.array(q['ch1']) for q in parts)/(16*np.pi)
        want = (-1.0, 0.0) if case == 'J' else (-1.0, 0.6)
        print('KIDs: max |P_0^* e_a| at the quadrature points: %.1e' % max(q['kid'] for q in parts))
        print('charges P(Phi(U))/eps = (%.7f, %.7f)    expected (Lemma 6.1): (%g, %g) + O(eps)' % (ch1[0]/eps, ch1[1]/eps, want[0], want[1]))
        if its == 0:                                                      # only the charges of the base data, without any correction
            return
        cat = strong_form(parts, eps, 'eps')
        w_ = np.concatenate([q['w'] for q in parts], axis=-1)
        # decay of w, (A.12)
        print('  decay of w_1 (K part) and w_2 (g part): maxima over z of |d_r^n w_k| x^(2n+1)/(psi eps); (A.12) says that they are bounded')
        for side, q in (('inner', cat['r'] < 5), ('outer', cat['r'] > 10)):
            for lo in (0.25, 0.2, 0.15, 0.1, 0.08, 0.06, 0.05, 0.04):
                s_ = q & (np.abs(cat['x']-lo) < 0.02*lo+0.002)
                if lo > xmin and s_.any():
                    print('   %s side, x = %.2f:  ' % (side, lo)+'   '.join('k=%d, n=%d: %.1e' % (k+1, n, np.max((w_[k][n]/cat['psi']*cat['x']**(2*n+1))[s_])/eps) for k in range(2) for n in (0, 1, 2)))
        c2, _ = run(outer(1.1*eps), its, False)
        nrm = lambda q: np.sqrt(q.ravel()[keep]@(A@q.ravel()[keep]))
        print('dependence on the data: |T_0(y(1.1 eps) - y(eps))|/(0.1 eps) = %.6g,  |T_0 y(eps)|/eps = %.6g   (%.0fs)' % (nrm(c2-c)/(0.1*eps), nrm(c)/eps, time.time()-t0))


if __name__ == '__main__':
    main()

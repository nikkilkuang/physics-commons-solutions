"""Approximate solutions (candidates) for cap_verify.py.  Nothing in this file has to be trusted: the verification bounds the defect of whatever is produced here.
Method: Newton iteration for the 3 axis data at K complex nodes a=ac+ah exp(2 pi i k/K) (long double, power series in every step), refinement of the values with cap_hp.py, discrete Fourier
transform to polynomials in p; the xi-derivatives of all functions come from the linearised equations."""
import numpy as np
from flint import arb, acb, ctx
import cap_hp as hp
from cap_sys import *
LD = np.longdouble; CLD = np.clongdouble
# ---------------------------------------------------------------- power-series solution of dv/dsigma=-h rhs(y0-h sigma,v), with derivatives; arrays [order, j, node], j=0 value, j=1..3 derivatives
class Tape:
    def __init__(s, N, shape, dt): s.N = N; s.shape = shape; s.dt = dt; s.ops = []
    def new(s): return Nd(s, np.zeros((s.N+1,)+s.shape, s.dt))
    def const_series(s, coef):
        x = s.new()
        for n, c in enumerate(coef): x.c[n, 0] = c
        x.known = len(coef); return x
class Nd:
    __slots__ = ('t', 'c', 'known')
    def __init__(s, t, c): s.t = t; s.c = c; s.known = None
    def _bin(s, o, f): r = s.t.new(); s.t.ops.append((f, r.c, s.c, o)); return r
    def __add__(s, o): return s._bin(o.c, _add) if isinstance(o, Nd) else s._bin(o, _addc)
    __radd__ = __add__
    def __neg__(s): return s._bin(-1, _scal)
    def __sub__(s, o): return s._bin(o.c, _sub) if isinstance(o, Nd) else s._bin(-o, _addc)
    def __rsub__(s, o): return (-s)+o
    def __mul__(s, o):
        if not isinstance(o, Nd): return s._bin(o, _scal)
        if s.known: return o._bin((s.c[:s.known, 0], s.known), _mulk)
        if o.known: return s._bin((o.c[:o.known, 0], o.known), _mulk)
        return s._bin(o.c, _mul)
    __rmul__ = __mul__
def _add(n, r, a, b): r[n] = a[n]+b[n]
def _sub(n, r, a, b): r[n] = a[n]-b[n]
def _addc(n, r, a, b): r[n] = a[n]; r[0, 0] += b if n == 0 else 0
def _scal(n, r, a, b): r[n] = a[n]*b
def _mulk(n, r, a, b):
    k, m = b; r[n] = a[n]*k[0]
    for i in range(1, min(m, n+1)): r[n] += a[n-i]*k[i]
def _mul(n, r, a, b): A = a[:n+1]; B = b[n::-1]; r[n, 0] = (A[:, 0]*B[:, 0]).sum(0); r[n, 1:] = (A[:, :1]*B[:, 1:]+A[:, 1:]*B[:, :1]).sum(0)
def solve_step(rhs, v0, y0, h, q, N, consts=()):
    T = Tape(N, v0.shape[1:], v0.dtype); y = T.const_series([y0, -h]); v = [T.new() for _ in range(v0.shape[0])]
    for x, z in zip(v, v0): x.c[0] = z
    g = rhs(y, v, q, *[T.const_series([c]) for c in consts])
    for n in range(N):
        for f, r, a, b in T.ops: f(n, r, a, b)
        for x, z in zip(v, g): x.c[n+1] = z.c[n]*(-h/(n+1))
    return np.array([x.c for x in v])
class Ser:
    """the same truncated series with immediate evaluation (used at the axis)"""
    __slots__ = ('c',)
    def __init__(s, c): s.c = c
    def __add__(s, o): return Ser(s.c+o.c) if isinstance(o, Ser) else Ser(s._addc(o))
    def _addc(s, o): c = s.c.copy(); c[0, 0] += o; return c
    __radd__ = __add__
    def __neg__(s): return Ser(-s.c)
    def __sub__(s, o): return Ser(s.c-o.c) if isinstance(o, Ser) else Ser(s._addc(-o))
    def __rsub__(s, o): return (-s)+o
    def __mul__(s, o):
        if not isinstance(o, Ser): return Ser(s.c*o)
        a, b = s.c, o.c; N = a.shape[0]; r = np.zeros_like(a)
        for k in range(N):
            if a[k].any(): m = N-k; r[k:, 0] += a[k, 0]*b[:m, 0]; r[k:, 1:] += a[k, 0]*b[:m, 1:]+a[k, 1:]*b[:m, 0][:, None, :]
        return Ser(r)
    __rmul__ = __mul__
def axis_series(X, q, N):
    """series in t at the axis; X: 3 x K array of (Y,f1,u); derivatives with respect to (Y, ln f1, u)"""
    K = X.shape[1]; v = [np.zeros((N+1, 4, K), CLD) for _ in range(11)]; t = np.zeros((N+1, 4, K), CLD); t[1, 0] = 1
    for i, j in ((9, 0), (6, 1), (8, 2), (10, 0)): v[i][0, 0] = X[j]; v[i][0, 1+j] = X[1] if i == 6 else 1
    n = np.arange(N+1, dtype=LD)[:, None, None]
    for it in range(2*N+4):
        S = rhsA(Ser(t), [Ser(x) for x in v], q); w = []
        for i in range(11):
            if i < 6: w.append(S[i].c/(2*n+LAM[i]))
            else: x = v[i].copy(); x[1:] = S[i].c[:-1]/(2*n[1:]); w.append(x)
        d = max(np.abs(a-b).max() for a, b in zip(v, w)); v = w
        if d == 0: break
    return np.array(v)            # [comp, n, j, k]
# ---------------------------------------------------------------- tools shared by both parts
def toarb(x):
    if isinstance(x, arb): return x
    h = float(x); return arb(h)+arb(float(x-LD(h)))
def ta(w): return acb(toarb(w.real), toarb(w.imag))
class Nodes:
    """K equidistant nodes on the unit circle in p (K//2+1 are computed, the others are complex conjugates)"""
    def __init__(s, K):
        s.K = K; s.nk = K//2+1; pi = LD('3.14159265358979323846264338327950288'); ph = 2*pi*np.arange(s.nk)/K; s.z = np.cos(ph)+1j*np.sin(ph); s.rt = [(arb(2*k)/K).cos_pi()+acb(0, 1)*(arb(2*k)/K).sin_pi() for k in range(K)]
        s.idft = [[s.rt[(-m*k) % K]/K for k in range(K)] for m in range(K)]; s.W = np.empty((K, K), CLD)
        for m in range(K): th = 2*pi*((m*np.arange(K)) % K)/K; s.W[m] = (np.cos(th)-1j*np.sin(th))/K
    def hpoly(s, get, n0):
        """coefficients in p of high-precision values get(k,n)"""
        out = np.empty((n0, s.K), object)
        for n in range(n0):
            vals = [get(k, n) for k in range(s.nk)]; full = vals+[hp.mid(vals[s.K-k].conjugate()) for k in range(s.nk, s.K)]
            for m in range(s.K): out[n, m] = sum((c*x for c, x in zip(s.idft[m], full)), acb(0)).real.mid()
        return out
    def topoly(s, S, C, r):
        """S[comp,n,j,k] -> [comp,n,i,m]: xi_i-derivatives (scaled with r C) as polynomials in p"""
        D = np.einsum('cnjk,jik->cnik', S[:, :, 1:], C)*LD(r); full = np.concatenate([D, np.conj(D[..., 1:s.K//2][..., ::-1])], axis=-1); return np.einsum('mk,cnjk->cnjm', s.W, full).real
def inverses(J):
    C = np.empty_like(J)
    for k in range(J.shape[2]): c0 = np.linalg.inv(J[:, :, k].astype(complex)).astype(CLD); C[:, :, k] = c0@(2*np.eye(3)-J[:, :, k]@c0)
    return C
def stepsize(c, hh, NC, frac):
    """fraction of hh at which the last coefficients fall below frac relative to the size of each component"""
    c = np.abs(c); size = np.maximum(c[:, :3].max(1), 1e-25)[:, None]; nn = np.arange(NC-3, NC+1); rat = np.maximum(c[:, NC-3:]/size, 1e-60); return hh*LD(float(((frac/rat)**(1/nn.astype(float))).min()))
# ---------------------------------------------------------------- finite amplitudes
def residual(v, a): Y, f1, f2, e1, e2, u, w, Z, k, tau = v; return np.array([u[0], Z[0]-1, f1[0]**2+f2[0]**2-a*a*Y[0]]), np.array([u[1:], Z[1:], 2*f1[0]*f1[1:]+2*f2[0]*f2[1:]-a*a*Y[1:]])
def integrate(X, q, s0, NA, NC, grid=None, frac=1e-22, keep=False):
    t0 = s0**2; A = axis_series(X, q, NA); vA = A[:, -1].copy(); K = X.shape[1]; vj = []
    for n in range(NA-1, -1, -1): vA = vA*t0+A[:, n]
    for i in range(11): c = np.zeros((2, 4, K), CLD); c[0] = vA[i]; vj.append(Ser(c))
    v0 = np.array([x.c[0] for x in A_to_C(s0, t0, vj)]); y = LD(1); ys = [y]; parts = []
    while y > 0:
        if grid is None: h = min(stepsize(solve_step(rhsC, v0[:, :, :1], y, LD(max(float(y), 1e-3)/8), q, NC)[:, :, 0, 0], LD(max(float(y), 1e-3)/8), NC, frac), y); e2 = 2.0**np.floor(np.log2(float(h))-6); h = LD(max(1, np.floor(float(h)/e2))*e2); y1 = y-h if y-h > .2*h else LD(0)
        else: y1 = LD(grid[len(ys)])
        c = solve_step(rhsC, v0, y, y-y1, q, NC); v0 = c.sum(1); parts.append(c) if keep else None; y = y1; ys.append(y)
    return v0, ys, (A, parts) if keep else None
def newton(X, a, q, s0, NA, NC, frac):
    grid = None
    for it in range(12):
        v, grid, _ = integrate(X, q, s0, NA, NC, grid, frac); F, J = residual(v, a); err = float(np.abs(F).max()); dX = -np.einsum('ijk,jk->ik', inverses(J), F); dX[1] *= X[1]; X = X+dX
        if err < 3e-16*max(1, float(abs(a[0])))**2: break
    return X, err
def candidate(ac, ah, q, guess, r, s0=.125, NA=20, NC=40, K=16, frac=1e-26, prec=200):
    nd = Nodes(K); nk = nd.nk; a = LD(ac)+LD(ah)*nd.z; qf = LD(q[0])/LD(q[1]); s = LD(s0); X, err = newton(np.array([guess(x) for x in a]).T.astype(CLD), a, qf, s, NA, NC, frac)
    v, grid, (A, parts) = integrate(X, qf, s, NA, NC, None, frac, True); F, J = residual(v, a); J[2] /= LD(ac)**2; C = inverses(J)
    old = ctx.prec; ctx.prec = prec; qa = arb(q[0])/q[1]; sa = arb(s0); ys = [float(y) for y in grid]; Xh = [[ta(X[i, k]) for i in range(3)] for k in range(nk)]; sols = [None]*nk; done = [False]*nk
    for it in range(4):
        big = 0.0
        for k in range(nk):
            if done[k]: continue
            A_, P_, w = hp.run(Xh[k], qa, sa, ys, NA, NC); sols[k] = (A_, P_); ak = arb(ac)+arb(ah)*nd.rt[k]; Fk = [w[5], w[7]-1, (w[1]*w[1]+w[2]*w[2]-ak*ak*w[0])/arb(ac)**2]; m = max(float(abs(f).mid()) for f in Fk); done[k] = m < 1e-30; big = max(big, m)
            if not done[k]: d = [-sum((ta(C[i, j, k])*Fk[j] for j in range(3)), acb(0)) for i in range(3)]; Xh[k] = [hp.mid(Xh[k][0]+d[0]), hp.mid(Xh[k][1]*(1+d[1])), hp.mid(Xh[k][2]+d[2])]
        if big < 1e-30: break
    t0 = s*s; dA = nd.topoly(A*(t0**np.arange(A.shape[1], dtype=LD))[None, :, None, None], C, r); ta0 = sa*sa; cA = []; cP = []
    for i in range(11): c = nd.hpoly(lambda k, n: sols[k][0][i][n], NA+1); c = np.array([[(x*ta0**n).mid() for x in row] for n, row in enumerate(c)], object); cA.append([c]+[dA[i, :, j].copy() for j in range(3)])
    for l in cA[7]: l[0] = arb(0) if l.dtype == object else 0
    for j in range(4): cA[10][j][0] = cA[9][j][0]
    for j, P in enumerate(parts): dP = nd.topoly(P, C, r); cP.append([[nd.hpoly(lambda k, n: sols[k][1][j][i][n], NC+1)]+[dP[i, :, l] for l in range(3)] for i in range(10)])
    ctx.prec = old; return dict(s0=s0, ys=ys, A=cA, parts=cP), X, big
def guess_from(tab):
    """start values from a table (u_c, Y_c, ln f_c, a)"""
    a = tab[:, 3]; Y = np.array([tab[:, 1], tab[:, 2], tab[:, 0]**2])
    def g(x, n=8): i = np.argsort(abs(a-float(np.real(x))))[:n]; aa = a[i]; L = np.array([np.prod([(x-aa[j])/(aa[k]-aa[j]) for j in range(n) if j != k]) for k in range(n)]); v = Y[:, i]@L; return np.array([v[0], np.exp(v[1]), np.sqrt(v[2]+0j)])
    return g
def extrap(L, z):
    """start values outside the last proved interval: ln f, Y, u from their values at 5 points of that interval"""
    ac, ah, C = L; p = np.cos(np.pi*(np.arange(5)+.5)/5); v = [sum(c[m]*p**m for m in range(len(c))) for c in C]; v[1] = np.log(v[1]); x = (z-LD(float(ac)))/LD(float(ah)); W = [np.prod([(x-p[j])/(p[k]-p[j]) for j in range(5) if j != k]) for k in range(5)]; r = [sum(w*y for w, y in zip(W, u)) for u in v]; return np.array([r[0], np.exp(r[1]), r[2]])
# ---------------------------------------------------------------- large amplitudes: unknowns (b0, U, ln c0)
class Jet:                       # value and 3 derivatives at the nodes: array [4, node]
    __array_ufunc__ = None
    def __init__(s, c): s.c = c
    def __add__(s, o):
        if isinstance(o, Jet): return Jet(s.c+o.c)
        c = s.c.copy(); c[0] += o; return Jet(c)
    __radd__ = __add__
    def __neg__(s): return Jet(-s.c)
    def __sub__(s, o): return s+(-o)
    def __rsub__(s, o): return (-s)+o
    def __mul__(s, o):
        if not isinstance(o, Jet): return Jet(s.c*o)
        c = s.c*o.c[0]+s.c[0]*o.c; c[0] = s.c[0]*o.c[0]; return Jet(c)
    __rmul__ = __mul__
    def f(s, v, d): c = s.c*d; c[0] = v; return Jet(c)
    def sqrt(s): r = np.sqrt(s.c[0]); return s.f(r, .5/r)
    def inv(s): r = 1/s.c[0]; return s.f(r, -r*r)
    def exp(s): r = np.exp(s.c[0]); return s.f(r, r)
class H:                         # high-precision scalar with the same operations
    __slots__ = ('v',)
    def __init__(s, v): s.v = v.v if isinstance(v, H) else acb(v)
    def _o(o): return o.v if isinstance(o, H) else (acb(toarb(o)) if not isinstance(o, (int, float, acb, arb)) else o)
    def __add__(s, o): return H(s.v+H._o(o))
    __radd__ = __add__
    def __neg__(s): return H(-s.v)
    def __sub__(s, o): return H(s.v-H._o(o))
    def __rsub__(s, o): return H(H._o(o)-s.v)
    def __mul__(s, o): return H(s.v*H._o(o))
    __rmul__ = __mul__
    def sqrt(s): return H(s.v.sqrt())
    def inv(s): return H(1/s.v)
    def exp(s): return H(s.v.exp())
def core(b0, U, q, d, x):
    """vacuum data at x and WKB start for w: returns w1,w2,p,N1,N2,C0"""
    C0 = b0-b0*b0*b0; d2 = d*d; h = 1+(-1)*(d2*x*x)+C0*(d2*d*x*x*x); hx = C0*(3*d2*d*x*x)+(-2)*(d2*x); p = h.sqrt().inv(); m = q*U; m2 = m*m; N1 = ((m2+(m2*m2+m2*d2).sqrt())*.5).sqrt(); iN = N1.inv(); N2 = m*iN*(d*(-.5)); n2 = (N1*N1+N2*N2).inv(); g = hx*p*.125; return g*N1*n2, -(g*N2*n2), p, N1, N2, C0
def start1(b0, c0, w, xM, d, U):
    """state at xM"""
    w1, w2, p, N1, N2, C0 = w; z = d*xM; h = 1+(-1)*z*z+C0*(z*z*z); k2 = h*p; k3 = p*(3-z*z-h)*.5; E0 = b0*2*(3*b0*b0-1).inv()
    return [0*w1+1, c0*(1-w1), -(c0*w2), c0*(N1*(1+w1)-N2*w2), c0*(N1*w2+N2*(1+w1)), U, 0*w1, E0*E0*h, (2*k2+k3-3)*(1/xM**2), (k3-1)*(1/xM**3)-d*d*(1/(2*xM))]
def run_ld(X, d, q, g0, g1, NC, frac):
    K = X.shape[1]; J = [np.zeros((4, K), CLD) for _ in range(3)]
    for i in range(3): J[i][0] = X[i]; J[i][1+i] = 1
    b0, U, l = [Jet(j) for j in J]; v = np.array([z.c for z in core(b0, U, q, d, LD(g0[0]))]); P0 = []; P1 = []
    for a, b in zip(g0[:-1], g0[1:]): c = solve_step(rhs0, v, LD(a), LD(a)-LD(b), q, NC, (d,)); P0.append(c); v = c.sum(1)
    x = LD(g0[-1]); v = np.array([z.c for z in start1(b0, l.exp(), [Jet(z) for z in v], x, d, U)]); ys = [x]
    while x > 0:
        if g1 is None: h = min(stepsize(solve_step(rhsC, v[:, :, :1], x, LD(1)/4, q, NC, (d[:1], d[:1]**2))[:, :, 0, 0], LD(1)/4, NC, frac), x); h = LD(max(1, np.floor(float(h)*64)))/64; x1 = x-h if x-h > .2*h else LD(0)
        else: x1 = LD(g1[len(ys)])
        c = solve_step(rhsC, v, x, x-x1, q, NC, (d, d*d)); P1.append(c); v = c.sum(1); x = x1; ys.append(x)
    return np.array([v[5, 0], v[7, 0]-1, v[1, 0]**2+v[2, 0]**2-v[0, 0]]), np.array([v[5, 1:], v[7, 1:], 2*v[1, 0]*v[1, 1:]+2*v[2, 0]*v[2, 1:]-v[0, 1:]]), ys, P0, P1
def candidate_la(dc, dh, q, X0, r, xM, x1, n0=10, NC=40, K=16, frac=1e-24, prec=200):
    nd = Nodes(K); nk = nd.nk; d = (LD(dc)+LD(dh)*nd.z).astype(CLD); qf = LD(q[0])/LD(q[1]); g0 = [round((x1-(x1-xM)*i/n0)*64)/64 for i in range(n0+1)]; g1 = None; X = np.array([X0(complex(x)) for x in d]).T.astype(CLD)
    for it in range(14):
        F, J, _, P0, P1 = run_ld(X, d, qf, g0, None, NC, frac); err = float(np.abs(F).max()); dX = -np.einsum('ijk,jk->ik', inverses(J), F); X = X+dX*min(1, .3/float(np.abs(dX).max()))
        if err < 1e-16: break
    F, J, g1, P0, P1 = run_ld(X, d, qf, g0, None, NC, frac); C = inverses(J); old = ctx.prec; ctx.prec = prec; qa = arb(q[0])/q[1]; g1 = [float(y) for y in g1]; Xh = [[ta(X[i, k]) for i in range(3)] for k in range(nk)]; sols = [None]*nk; done = [False]*nk; tot = lambda c: [hp.mid(sum(t, acb(0))) for t in c]
    for it in range(4):
        big = 0.
        for k in range(nk):
            if done[k]: continue
            dk = H(arb(dc)+arb(dh)*nd.rt[k]); b0, U, l = map(H, Xh[k]); v = [hp.mid(t.v) for t in core(b0, U, qa, dk, arb(g0[0]))]; h0 = []; h1 = []
            for a, b in zip(g0[:-1], g0[1:]): c = hp.step(v, arb(a), arb(a)-arb(b), qa, NC, rhs0, (dk.v,)); h0.append(c); v = tot(c)
            v = [hp.mid(t.v) for t in start1(b0, l.exp(), [H(t) for t in v], arb(g0[-1]), dk, U)]
            for a, b in zip(g1[:-1], g1[1:]): c = hp.step(v, arb(a), arb(a)-arb(b), qa, NC, rhsC, (dk.v, dk.v*dk.v)); h1.append(c); v = tot(c)
            Fk = [v[5], v[7]-1, v[1]*v[1]+v[2]*v[2]-v[0]]; m = max(float(abs(f).mid()) for f in Fk); big = max(big, m); done[k] = m < 1e-32; sols[k] = (h0, h1, Xh[k])
            if not done[k]: Xh[k] = [hp.mid(Xh[k][i]-sum((ta(C[i, j, k])*Fk[j] for j in range(3)), acb(0))) for i in range(3)]
        if big < 1e-32: break
    mk = lambda P, idx, nc: [[[nd.hpoly(lambda k, n: sols[k][idx][j][i][n], NC+1)]+[dP[i, :, l] for l in range(3)] for i in range(nc)] for j, dP in enumerate(nd.topoly(S, C, r) for S in P)]
    c0 = np.zeros((3, 1, 4, nk), CLD); ex = np.zeros((1, 1, 4, nk), CLD); ex[0, 0, 3] = np.exp(X[2])
    for i in range(3): c0[i, 0, 1+i] = 1
    par = [[nd.hpoly(lambda k, n: sols[k][2][i], 1)]+[nd.topoly(c0, C, r)[i, :, l] for l in range(3)] for i in range(3)]; pc = [nd.hpoly(lambda k, n: sols[k][2][2].exp(), 1)]+[nd.topoly(ex, C, r)[0, :, l] for l in range(3)]
    ctx.prec = old; return dict(g0=g0, g1=g1, P0=mk(P0, 0, 6), P1=mk(P1, 1, 10), par=par, c0=pc), X, big
PLANAR = {1.5: (.76009799, .47236282, .3841), 1.6: (.78855686, .48647624, .3861), 2.0: (.85929316, .50527208, .3642), 2.4: (.89947378, .51096069, .3454)}      # b0, U, ln(amplitude) for delta -> 0 (double-precision shooting)
def guess_la(q, d, xM):
    """start values from the planar limit and the WKB phase in the core (d may be complex)"""
    gx, gw = np.polynomial.legendre.leggauss(60); b0, U, lA = PLANAR[q]; C0 = b0-b0**3; h = lambda x: 1-(d*x)**2+C0*(d*x)**3; t = .5*xM*(gx+1); return [b0-.383*d*d, U+.444*d*d, lA-q*U*(.5*xM*(gw*h(t)**-.5).sum())-.25*np.log(h(xM))]

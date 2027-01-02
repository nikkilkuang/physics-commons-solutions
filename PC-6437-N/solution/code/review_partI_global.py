# Same test as check_global.py, but the 2-jets are computed by a small Taylor arithmetic (no sympy).
# Flat ball B, M = {1<=|x|<=2} with a metric with a corner at |x|=1 (same induced metric, same H, S = s/2 trace-free, not 0).
import numpy as np
E = np.einsum
class T:
    def __init__(s, v, d, h): s.v, s.d, s.h = v, d, h
    @staticmethod
    def c(a, n): return T(np.full(n, float(a)), np.zeros((n, 3)), np.zeros((n, 3, 3)))
    def _o(s, o): return o if isinstance(o, T) else T.c(o, len(s.v))
    def __add__(s, o): o = s._o(o); return T(s.v + o.v, s.d + o.d, s.h + o.h)
    __radd__ = __add__
    def __neg__(s): return T(-s.v, -s.d, -s.h)
    def __sub__(s, o): return s + (-s._o(o))
    def __rsub__(s, o): return s._o(o) - s
    def __mul__(s, o):
        o = s._o(o); k = E('ni,nj->nij', s.d, o.d)
        return T(s.v * o.v, s.v[:, None] * o.d + o.v[:, None] * s.d, s.v[:, None, None] * o.h + o.v[:, None, None] * s.h + k + k.transpose(0, 2, 1))
    __rmul__ = __mul__
    def f(s, f0, f1, f2): return T(f0, f1[:, None] * s.d, f1[:, None, None] * s.h + f2[:, None, None] * E('ni,nj->nij', s.d, s.d))
    def pw(s, a): return s.f(s.v**a, a * s.v**(a - 1), a * (a - 1) * s.v**(a - 2))
    def sin(s): return s.f(np.sin(s.v), np.cos(s.v), -np.sin(s.v))
def setup(P, inM):
    n = len(P); x = [T(P[:, i].copy(), np.tile(np.eye(3)[i], (n, 1)), np.zeros((n, 3, 3))) for i in range(3)]
    r2 = x[0] * x[0] + x[1] * x[1] + x[2] * x[2]; one = T.c(1, n)
    if inM:
        r = r2.pw(.5); ir2 = r2.pw(-1.)
        Pi = [[(1. if i == j else 0.) - x[i] * x[j] * ir2 for j in range(3)] for i in range(3)]
        Q = [[1/3 + .2 * x[1], .4/3 * one, -.1 + .2 * x[0]], [.4/3 * one, -.5/3 - .2 * x[2], .7/3 * one], [-.1 + .2 * x[0], .7/3 * one, .2/3 + .2 * x[1]]]
        PQ = [[sum((Pi[i][k] * Q[k][j] for k in range(3)), T.c(0, n)) for j in range(3)] for i in range(3)]
        s = [[sum((PQ[i][k] * Pi[k][j] for k in range(3)), T.c(0, n)) for j in range(3)] for i in range(3)]
        tr = s[0][0] + s[1][1] + s[2][2]; s = [[s[i][j] - .5 * tr * Pi[i][j] for j in range(3)] for i in range(3)]
        g = [[(1. if i == j else 0.) + (r - 1.) * s[i][j] for j in range(3)] for i in range(3)]
    else:
        s = None; g = [[T.c(i == j, n) for j in range(3)] for i in range(3)]
    cut = 1. - .25 * r2; cut = cut * cut * cut
    u = 1. + .2 * x[0] * x[1] - .25 * x[2] + x[2] * x[2] * (1/7)
    if inM: u = u + (r2 - 1.) * (.2 + x[0] * (1/6) - x[1] * x[2] * (1/9))
    rho = (x[0] + .5 * x[1]).sin() + .5 * x[2] * x[0] + x[1] * x[1] * (1/3)
    A = [1. + .2 * x[1], .25 * x[2] * x[2] - x[0] * (1/6), x[0] * x[1] * (1/3)]; B = [.25 * x[2], 1. - .2 * x[0], x[1] * (1/3) + .2 * x[0] * x[0]]
    if inM:
        A = [a + (r - 1.) * b for a, b in zip(A, [.3 * one, .5 * x[0], -.4 * one])]; B = [a + (r - 1.) * b for a, b in zip(B, [.5 * x[1], .2 * one, .5 * one])]
    return g, s, u, rho, [cut * a for a in A], [cut * b for b in B]
eps = np.zeros((3, 3, 3))
for i, j, k in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]: eps[i, j, k] = 1; eps[j, i, k] = -1
def density(P, inM):
    g, _, u, rho, Xa, Xb = setup(P, inM)
    G = np.stack([np.stack([g[i][j].v for j in range(3)], -1) for i in range(3)], 1)
    dG = np.stack([np.stack([g[i][j].d for j in range(3)], -1) for i in range(3)], 2)             # n k i j
    ddG = np.stack([np.stack([g[i][j].h for j in range(3)], -1) for i in range(3)], 3)            # n m k i j
    gi = np.linalg.inv(G); sq = np.sqrt(np.linalg.det(G))
    low = .5 * (E('nilj->nlij', dG) + E('njli->nlij', dG) - E('nlij->nlij', dG))
    dlow = .5 * (E('nmilj->nmlij', ddG) + E('nmjli->nmlij', ddG) - E('nmlij->nmlij', ddG))
    Gam = E('nkl,nlij->nkij', gi, low); dgi = -E('nka,nmab,nbl->nmkl', gi, dG, gi)
    dGam = E('nmkl,nlij->nmkij', dgi, low) + E('nkl,nmlij->nmkij', gi, dlow)
    Ric = E('niijk->nkj', dGam) - E('njiik->nkj', dGam) + E('niim,nmjk->nkj', Gam, Gam) - E('nijm,nmik->nkj', Gam, Gam)
    Rs = E('nij,nij->n', gi, Ric); U, dU = u.v, u.d; hU = u.h - E('nkij,nk->nij', Gam, dU)
    dr = rho.d; gr = E('nij,nj->ni', gi, dr); gu = E('nij,nj->ni', gi, dU); lap = E('nij,nij->n', gi, hU)
    A, B = (np.stack([c.v for c in X], -1) for X in (Xa, Xb))
    nA = np.stack([c.d for c in Xa], 1) + E('nkil,nl->nki', Gam, A); nB = np.stack([c.d for c in Xb], 1) + E('nkil,nl->nki', Gam, B)
    cr = lambda V, W: E('nlk,kij,ni,nj,n->nl', gi, eps, V, W, sq)
    Z = cr(A, B); nZ = np.stack([cr(nA[:, :, i], B) + cr(A, nB[:, :, i]) for i in range(3)], -1)
    ip = lambda V, W: E('nij,ni,nj->n', G, V, W)
    kap = .5 * (E('nki,nkl,nl->ni', nA, G, B) - E('nki,nkl,nl->ni', nB, G, A))
    q = E('nkj,nkl,nli->nij', nA, G, nB) - E('nki,nkl,nlj->nij', nA, G, nB)
    wq = (dr[:, 0] * q[:, 1, 2] + dr[:, 1] * q[:, 2, 0] + dr[:, 2] * q[:, 0, 1]) / sq
    tri = np.linalg.det(np.stack([dU, kap, dr], 1)) / sq
    lin = E('nij,ni,nj->n', hU, Z, gr) - lap * ip(Z, gr) - U * (E('nij,ni,nj->n', Ric, Z, gr) - Rs / 2 * ip(Z, gr))
    quad = E('nii->n', nZ) * ip(gu, gr) - ip(E('nki,ni->nk', nZ, gu), gr) - U * wq - tri
    return (lin * sq, quad * sq) if inM else (0 * sq, (-U * wq - tri) * sq)
def sph(nt, nf):
    c, wc = np.polynomial.legendre.leggauss(nt); f = 2 * np.pi * np.arange(nf) / nf
    C, F = np.meshgrid(c, f, indexing='ij'); W = np.repeat(wc[:, None], nf, 1) * 2 * np.pi / nf; S_ = np.sqrt(1 - C**2)
    return np.stack([S_ * np.cos(F), S_ * np.sin(F), C], -1).reshape(-1, 3), W.ravel()
for nt, nr in [(16, 10), (24, 16)]:
    D, W = sph(nt, 2 * nt)
    def vol(a, b, inM):
        t, w = np.polynomial.legendre.leggauss(nr); R = (b - a) / 2 * t + (a + b) / 2; w = w * (b - a) / 2
        P = (R[:, None, None] * D[None]).reshape(-1, 3); ww = (w[:, None] * R[:, None]**2 * W[None]).ravel()
        l, q = density(P, inM); return np.sum(ww * l), np.sum(ww * q)
    lM, qM = vol(1, 2, True); _, qB = vol(0, 1, False)
    g, s, u, rho, Xa, Xb = setup(D, True); nu = D
    S = .5 * np.stack([np.stack([s[i][j].v for j in range(3)], -1) for i in range(3)], 1)
    A, B = (np.stack([c.v for c in X], -1) for X in (Xa, Xb)); Z = np.cross(A, B); Zn = np.sum(Z * nu, 1); ZT = Z - Zn[:, None] * nu
    om = np.sum(u.d * nu, 1); guT = u.d - om[:, None] * nu; drT = rho.d - np.sum(rho.d * nu, 1)[:, None] * nu
    terms = [u.v[:, None] * E('nij,nj->ni', S, ZT), -om[:, None] * ZT, Zn[:, None] * guT]
    p = [float(np.sum(W * np.sum(t * drT, 1))) for t in terms]
    print(f'nt={nt} nr={nr}: int_M linear {lM:.10f}, int_M quadratic {qM:.10f}, int_B {qB:.10f}')
    print(f'   sum {lM + qM + qB:.10f}   -int_Sigma <X(Z),d rho> {-sum(p):.10f}   difference {lM + qM + qB + sum(p):.2e};  surface parts (uS, -omega, Z^n du) {p};  |S|max {np.abs(S).max():.3f}')

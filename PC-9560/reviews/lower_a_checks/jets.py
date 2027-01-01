"""Vectorised 2-jets in 3 variables: value (N,), gradient (N,3), Hessian (N,3,3); exact constraint operator from jets."""
import numpy as np
class J:
    __slots__ = ("v", "g", "h")
    __array_priority__ = 100
    def __init__(s, v, g, h): s.v, s.g, s.h = v, g, h
    @staticmethod
    def const(c, N): return J(np.full(N, float(c)), np.zeros((N, 3)), np.zeros((N, 3, 3)))
    @staticmethod
    def var(Y, i):
        N = len(Y); g = np.zeros((N, 3)); g[:, i] = 1; return J(Y[:, i].copy(), g, np.zeros((N, 3, 3)))
    def _c(s, o): return o if isinstance(o, J) else J.const(o, len(s.v))
    def __add__(s, o): o = s._c(o); return J(s.v+o.v, s.g+o.g, s.h+o.h)
    __radd__ = __add__
    def __neg__(s): return J(-s.v, -s.g, -s.h)
    def __sub__(s, o): return s+(-s._c(o))
    def __rsub__(s, o): return s._c(o)-s
    def __mul__(s, o):
        if not isinstance(o, J): return J(s.v*o, s.g*o, s.h*o)
        c = np.einsum('ni,nj->nij', s.g, o.g)
        return J(s.v*o.v, s.v[:, None]*o.g+o.v[:, None]*s.g, s.v[:, None, None]*o.h+o.v[:, None, None]*s.h+c+c.transpose(0, 2, 1))
    __rmul__ = __mul__
    def f(s, F0, F1, F2):               # composition with a scalar function given by values of F, F', F'' at s.v
        return J(F0, F1[:, None]*s.g, F1[:, None, None]*s.h+F2[:, None, None]*np.einsum('ni,nj->nij', s.g, s.g))
    def __pow__(s, a): return s.f(s.v**a, a*s.v**(a-1), a*(a-1)*s.v**(a-2))
    def __truediv__(s, o): return s*(o**-1.0) if isinstance(o, J) else s*(1.0/o)
    def __rtruediv__(s, o): return (s**-1.0)*o
def exp(a): e = np.exp(a.v); return a.f(e, e, e)
def step(z):                             # C^infinity step, slope <= 2, on arrays: value, 1st, 2nd derivative
    z = np.asarray(z, float); s0 = np.where(z >= 1-2e-3, 1.0, 0.0); s1 = np.zeros_like(z); s2 = np.zeros_like(z)
    m = (z > 2e-3) & (z < 1-2e-3); q = z[m]
    f = 1/q-1/(1-q); f1 = -1/q**2-1/(1-q)**2; f2 = 2/q**3-2/(1-q)**3
    a = 1/(1+np.exp(np.clip(f, -700, 700))); w = a*(1-a); s0[m] = a; s1[m] = -f1*w; s2[m] = -f2*w-f1*s1[m]*(1-2*a)
    return s0, s1, s2
def stepJ(a): return a.f(*step(a.v))
def L(h):                                # d_i d_j h_ij - Lap tr h
    return sum(h[i][j].h[:, i, j] for i in range(3) for j in range(3))-sum(h[j][j].h[:, i, i] for i in range(3) for j in range(3))
def D(k):
    return np.stack([sum(k[i][j].g[:, j] for j in range(3))-sum(k[j][j].g[:, i] for j in range(3)) for i in range(3)], 1)
def constraints(g, K):
    """exact 16 pi mu, 8 pi J_i from jets of g (2-jets) and K (1-jets)"""
    N = len(g[0][0].v); G = np.empty((N, 3, 3)); dg = np.empty((N, 3, 3, 3)); dd = np.empty((N, 3, 3, 3, 3)); Kv = np.empty((N, 3, 3)); dK = np.empty((N, 3, 3, 3))
    for i in range(3):
        for j in range(3):
            G[:, i, j] = g[i][j].v; dg[:, :, i, j] = g[i][j].g; dd[:, :, :, i, j] = g[i][j].h; Kv[:, i, j] = K[i][j].v; dK[:, :, i, j] = K[i][j].g
    gi = np.linalg.inv(G)
    Gl = 0.5*(np.einsum('nilj->nlij', dg)+np.einsum('njli->nlij', dg)-dg); Gam = np.einsum('nkl,nlij->nkij', gi, Gl)
    dgi = -np.einsum('nac,nmcd,ndb->nmab', gi, dg, gi)
    dGl = 0.5*(np.einsum('nmilj->nmlij', dd)+np.einsum('nmjli->nmlij', dd)-dd)
    dGam = np.einsum('nmkl,nlij->nmkij', dgi, Gl)+np.einsum('nkl,nmlij->nmkij', gi, dGl)
    Ric = np.einsum('nkkij->nij', dGam)-np.einsum('njkik->nij', dGam)+np.einsum('nkkl,nlij->nij', Gam, Gam)-np.einsum('nkjl,nlik->nij', Gam, Gam)
    R = np.einsum('nij,nij->n', gi, Ric); tr = np.einsum('nij,nij->n', gi, Kv); K2 = np.einsum('nia,njb,nij,nab->n', gi, gi, Kv, Kv)
    DK = dK-np.einsum('nlki,nlj->nkij', Gam, Kv)-np.einsum('nlkj,nil->nkij', Gam, Kv)
    dtr = np.einsum('nmij,nij->nm', dgi, Kv)+np.einsum('nij,nmij->nm', gi, dK)
    return R+tr**2-K2, np.einsum('nkj,nkij->ni', gi, DK)-dtr, G, gi

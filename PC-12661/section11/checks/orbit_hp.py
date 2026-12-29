"""rho_bar on a general orbit surface with finite elements of high order (Q_p on the cells of a uniform grid in x = log r, theta).

Same model surfaces as in orbit_fem.py (holes, handles, sigma_1 = {r = r_0}, exact Dirichlet-to-Neumann map on r = R).  The connectivity
is that of orbit_fem.Orbit on the p times refined grid; the nodes inside a cell are Gauss-Lobatto points.  The coefficients are evaluated
at Gauss points from exact formulas.  Interior nodes of the cells are eliminated (static condensation); the condensed matrix is
symmetric positive definite and is factorized directly.
"""
import numpy as np, scipy.sparse as sps, scipy.sparse.linalg as spla
from numpy.polynomial import legendre as Leg
from orbit_fem import Orbit

def gll(p):
    c = np.zeros(p+1); c[p] = 1; x = np.concatenate(([-1.], np.sort(Leg.legroots(Leg.legder(c)).real), [1.])); return (x+1)/2
def lagrange(xn, x):
    """values and derivatives at x of the Lagrange basis with nodes xn; shape (len(x), len(xn))"""
    n = len(xn); V = np.vander(2*xn-1, n) if n < 3 else Leg.legvander(2*xn-1, n-1)
    if n < 3: V = Leg.legvander(2*xn-1, n-1)
    Ci = np.linalg.inv(V); P = Leg.legvander(2*x-1, n-1)
    dP = np.stack([Leg.legval(2*x-1, Leg.legder(np.eye(n)[k])) if k else 0*x for k in range(n)], -1)*2
    return P@Ci, dP@Ci

class OrbitHP:
    def __init__(s, r0, R, Nx, Nt, holes, handles, p, nmax=None):
        s.p, s.R, s.r0, s.Nx, s.Nt = p, R, r0, Nx, Nt
        o = s.o = Orbit.__new__(Orbit)                      # connectivity only (the dense DtN matrix of the Q1 code is not needed)
        Orbit.__init__.__wrapped__(o, r0, R, Nx*p, Nt*p, holes, handles) if hasattr(Orbit.__init__, '__wrapped__') else _init_conn(o, r0, R, Nx*p, Nt*p, [(a*p, b*p, c*p, d*p, t) for a, b, c, d, t in holes], [(a*p, b*p, c*p, d*p, n*p, t) for a, b, c, d, n, t in handles])
        s.x = np.linspace(np.log(r0), np.log(R), Nx+1); s.t = np.linspace(0, np.pi, Nt+1); s.hx = s.x[1]-s.x[0]; s.ht = s.t[1]-s.t[0]
        s.xi = gll(p); s.tn = (s.t[:-1, None]+s.ht*s.xi[None, :-1]).ravel(); s.tn = np.append(s.tn, np.pi)
        c = o.c.reshape(Nx, p, Nt, p, 4); ids = np.empty((Nx, Nt, p+1, p+1), int)
        ids[:, :, :p, :p] = c[..., 0].transpose(0, 2, 1, 3); ids[:, :, p, :p] = c[:, p-1, :, :, 1]
        ids[:, :, :p, p] = c[:, :, :, p-1, 2].transpose(0, 2, 1); ids[:, :, p, p] = c[:, p-1, :, p-1, 3]
        s.act = o.active.reshape(Nx, p, Nt, p)[:, 0, :, 0]; s.ids = ids[s.act].reshape(-1, (p+1)**2)
        I, J = np.where(s.act); s.cx, s.ct = s.x[I], s.t[J]
        a, b = np.divmod(np.arange((p+1)**2), p+1); s.inner = (a > 0) & (a < p) & (b > 0) & (b < p)
        # traces on r = R: sine coefficients  a_n(u) = (2/pi) int u sin(n theta)
        s.nmax = nmax or min(Nt*p//2, 800); y, w = Leg.leggauss(p+8); y, w = (y+1)/2, w/2; B, _ = lagrange(s.xi, y); T = np.zeros((s.nmax, Nt*p+1)); n = np.arange(1, s.nmax+1)
        for k in range(Nt): T[:, k*p:k*p+p+1] += (2/np.pi)*s.ht*(np.sin(np.outer(n, s.t[k]+s.ht*y))*w)@B
        s.T = T; s.top = o.nid[-1]
    def solve(s, coef, chunk=512):
        """coef(x, theta) -> A_xx, A_tt, A_xt at arrays of points"""
        p, nb = s.p, (s.p+1)**2; y, w = Leg.leggauss(p+3); y, w = (y+1)/2, w/2; B, D = lagrange(s.xi, y); q = len(y)
        Gx = (D[:, None, :, None]*B[None, :, None, :]).reshape(q*q, nb)/s.hx; Gt = (B[:, None, :, None]*D[None, :, None, :]).reshape(q*q, nb)/s.ht
        W = (w[:, None]*w[None, :]).ravel()*s.hx*s.ht; X = np.repeat(y, q)*s.hx; Y = np.tile(y, q)*s.ht
        ne = len(s.ids); bd = np.where(~s.inner)[0]; it = np.where(s.inner)[0]; s.bd, s.it = bd, it
        S = np.empty((ne, len(bd), len(bd))); E = np.empty((ne, len(it), len(bd)))
        for i in range(0, ne, chunk):
            sl = slice(i, i+chunk); a, b, c = coef(s.cx[sl, None]+X, s.ct[sl, None]+Y); a, b, c = a*W, b*W, c*W
            H1 = a[..., None]*Gx+c[..., None]*Gt; H2 = c[..., None]*Gx+b[..., None]*Gt
            K = Gx.T@H1+Gt.T@H2
            if len(it):
                E[sl] = np.linalg.solve(K[:, it[:, None], it], K[:, it[:, None], bd]); S[sl] = K[:, bd[:, None], bd]-K[:, bd[:, None], it]@E[sl]
            else: S[sl] = K
        ib = s.ids[:, bd]; m = len(bd); N = s.o.ndof
        M = sps.coo_matrix((S.ravel(), (np.repeat(ib, m, 1).ravel(), np.tile(ib, (1, m)).ravel())), shape=(N, N)).tocsr()
        used = np.zeros(N, bool); used[np.unique(ib)] = True; dirn = np.zeros(N, bool); dirn[s.o.nid[s.o.dir]] = True
        s.M, s.E, s.skel = M, E, used
        n = np.arange(1, s.nmax+1); T = s.T[:, 1:-1]; o = s.top[1:-1]; k = len(o); DtN = (np.pi/2)*(T.T*n)@T
        G = sps.coo_matrix((DtN.ravel(), (np.repeat(o, k), np.tile(o, k))), shape=(N, N)).tocsr()
        rhs = np.zeros(N); rhs[o] = np.pi*s.R*T[0]
        fr = np.where(used & ~dirn)[0]; L = (M+G)[fr][:, fr].tocsc(); s.nfree = len(fr)
        lu = spla.splu(L, permc_spec='MMD_AT_PLUS_A', diag_pivot_thresh=0., options=dict(SymmetricMode=True)); v = lu.solve(rhs[fr]); v += lu.solve(rhs[fr]-L@v)
        u = np.zeros(N); u[fr] = v
        if len(it): u[s.ids[:, it]] = -np.einsum('eij,ej->ei', E, u[ib])
        s.u = u; full = np.zeros(N, bool); full[np.unique(s.ids)] = True; s.used, s.dirn = full, dirn
        s.a = s.T@u[s.top]; s.a[0] -= s.R; r = M@u; s.reac = r
        return u

def _init_conn(o, r0, R, Nx, Nt, holes, handles):
    """copy of the connectivity part of orbit_fem.Orbit.__init__ (without the dense DtN matrix)"""
    o.r0, o.R, o.Nx, o.Nt = r0, R, Nx, Nt
    o.active = np.ones((Nx, Nt), bool); o.dir = np.zeros((Nx+1, Nt+1), bool); o.dir[:, 0] = o.dir[:, -1] = True
    for (i0, i1, j0, j1, typ) in holes:
        o.active[i0:i1, j0:j1] = False
        if typ == 'D': o.dir[i0:i1+1, j0:j1+1] = True
    nid = np.arange((Nx+1)*(Nt+1)).reshape(Nx+1, Nt+1); c = np.empty((Nx, Nt, 4), int)
    c[..., 0] = nid[:-1, :-1]; c[..., 1] = nid[1:, :-1]; c[..., 2] = nid[:-1, 1:]; c[..., 3] = nid[1:, 1:]
    nxt = nid.size
    for (k1, a1, k2, a2, n, typ) in handles:
        A = np.concatenate(([nid[k1, a1]], nxt+np.arange(n-1), [nid[k1, a1+n]])); nxt += n-1
        B = np.concatenate(([nid[k1, a1]], nxt+np.arange(n-1), [nid[k1, a1+n]])); nxt += n-1
        if typ == 'cross': L1, U1, L2, U2, e2 = A, B, B, A, (nid[k1, a1], nid[k1, a1+n])
        else:              L1, U1, L2, U2, e2 = A, B, A[::-1], B[::-1], (nid[k1, a1+n], nid[k1, a1])
        for old, new in ((nid[k2, a2], e2[0]), (nid[k2, a2+n], e2[1])): c[c == old] = new
        m = np.arange(n)
        c[k1-1, a1+m, 1], c[k1-1, a1+m, 3] = L1[m], L1[m+1];  c[k1, a1+m, 0], c[k1, a1+m, 2] = U1[m], U1[m+1]
        c[k2-1, a2+m, 1], c[k2-1, a2+m, 3] = L2[m], L2[m+1];  c[k2, a2+m, 0], c[k2, a2+m, 2] = U2[m], U2[m+1]
    o.c, o.nid, o.ndof = c, nid, nxt

if __name__ == '__main__':                                   # exact solution: q itself, no holes: rho_bar = (r + r_0^2/r) sin(theta)
    import time
    for p, Nx, Nt in ((2, 24, 24), (4, 24, 24), (6, 24, 24), (8, 24, 24), (4, 160, 192), (6, 160, 192)):
        t = time.time(); o = OrbitHP(.3, 4.1, Nx, Nt, [], [], p); u = o.solve(lambda x, t: (1+0*x, 1+0*x, 0*x))
        X = np.append((o.x[:-1, None]+o.hx*o.xi[None, :-1]).ravel(), o.x[-1]); ex = (np.exp(X)+.09*np.exp(-X))[:, None]*np.sin(o.tn)
        print(p, Nx, Nt, 'unknowns', o.nfree, 'error', np.abs(u[o.o.nid]-ex).max(), f'{time.time()-t:.1f} s', flush=True)

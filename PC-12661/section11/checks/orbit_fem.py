"""rho_bar on a general orbit surface, by finite elements.

Model surfaces: the half disc {r_0 <= r <= R, 0 <= theta <= pi} in the coordinates x = log r, theta, in which q is conformal to
dx^2 + dtheta^2, with
  * holes      = blocks of cells removed; 'D': the edge is a circle of the axis (rho_bar = 0), 'N': an arc sigma_i that starts and
                 ends on the axis (block touching theta = 0 or pi; conormal derivative 0);
  * handles    = two slits of equal length on circles r = const.  'cross': lower lip of one = upper lip of the other, by a rotation;
                 'tube': upper lip = upper lip and lower lip = lower lip, by a half turn.  Both are orientation preserving, so the
                 surface is oriented and its genus is larger by one;
  * sigma_1    = {r = r_0} (conormal derivative 0).
Outside r = R the structure is standard and is treated exactly through the Dirichlet-to-Neumann map (sine series in theta).
Energy: int (A grad u).grad u dx dtheta,  A = sqrt(det) qbar^{-1}, a symmetric matrix with det A = 1 in every cell.
Q1 elements, A constant in each cell, exact integration.
"""
import numpy as np, scipy.sparse as sps, scipy.sparse.linalg as spla

G = np.array([-1, 1])/np.sqrt(3)
def _ref():
    # shape functions on [0,1]^2, order (0,0),(1,0),(0,1),(1,1) in (x,theta)
    Kxx = np.zeros((4, 4)); Ktt = np.zeros((4, 4)); Kxt = np.zeros((4, 4))
    for a in (G+1)/2:
        for b in (G+1)/2:
            dx = np.array([-(1-b), (1-b), -b, b]); dt = np.array([-(1-a), -a, (1-a), a])
            Kxx += np.outer(dx, dx)/4; Ktt += np.outer(dt, dt)/4; Kxt += (np.outer(dx, dt)+np.outer(dt, dx))/4
    return Kxx, Ktt, Kxt
KXX, KTT, KXT = _ref()

class Orbit:
    def __init__(s, r0, R, Nx, Nt, holes=(), handles=(), x=None):
        s.r0, s.R, s.Nx, s.Nt = r0, R, Nx, Nt
        s.x = np.linspace(np.log(r0), np.log(R), Nx+1) if x is None else np.asarray(x, float)
        s.t = np.linspace(0, np.pi, Nt+1)
        s.hx = np.diff(s.x)[:, None]*np.ones((1, Nt)); s.ht = s.t[1]-s.t[0]        # hx may vary with x
        s.active = np.ones((Nx, Nt), bool); s.dir = np.zeros((Nx+1, Nt+1), bool)
        s.dir[:, 0] = s.dir[:, -1] = True
        for (i0, i1, j0, j1, typ) in holes:
            s.active[i0:i1, j0:j1] = False
            if typ == 'D': s.dir[i0:i1+1, j0:j1+1] = True
        # dof map of the four corners of each cell
        nid = np.arange((Nx+1)*(Nt+1)).reshape(Nx+1, Nt+1)
        c = np.empty((Nx, Nt, 4), int)
        c[..., 0] = nid[:-1, :-1]; c[..., 1] = nid[1:, :-1]; c[..., 2] = nid[:-1, 1:]; c[..., 3] = nid[1:, 1:]
        nxt = nid.size; s.lips = []
        for (k1, a1, k2, a2, n, typ) in handles:      # slits on x-index k1, theta nodes a1..a1+n and k2, a2..a2+n
            A = np.concatenate(([nid[k1, a1]], nxt+np.arange(n-1), [nid[k1, a1+n]])); nxt += n-1
            B = np.concatenate(([nid[k1, a1]], nxt+np.arange(n-1), [nid[k1, a1+n]])); nxt += n-1
            if typ == 'cross': L1, U1, L2, U2, e2 = A, B, B, A, (nid[k1, a1], nid[k1, a1+n])
            else:              L1, U1, L2, U2, e2 = A, B, A[::-1], B[::-1], (nid[k1, a1+n], nid[k1, a1])
            # cells that touch the end points of slit 2 use the end points of slit 1
            for old, new in ((nid[k2, a2], e2[0]), (nid[k2, a2+n], e2[1])): c[c == old] = new
            m = np.arange(n)
            c[k1-1, a1+m, 1], c[k1-1, a1+m, 3] = L1[m], L1[m+1];  c[k1, a1+m, 0], c[k1, a1+m, 2] = U1[m], U1[m+1]
            c[k2-1, a2+m, 1], c[k2-1, a2+m, 3] = L2[m], L2[m+1];  c[k2, a2+m, 0], c[k2, a2+m, 2] = U2[m], U2[m+1]
            s.lips.append((L1, U1, L2, U2))
        s.c, s.nid, s.ndof = c, nid, nxt
        s.xc = 0.5*(s.x[1:]+s.x[:-1])[:, None]*np.ones((1, Nt)); s.tc = 0.5*(s.t[1:]+s.t[:-1])[None, :]*np.ones((Nx, 1))
        # Dirichlet-to-Neumann matrix on r = R (interior theta nodes), lumped weights
        j = np.arange(1, Nt); S = np.sin(np.outer(j, j)*np.pi/Nt)
        s.S = S; s.dtn = s.ht*(2/Nt)*(S*j[None, :])@S

    def A_from_f(s, f, scale=1.0):
        """A for qbar = q + df^2 with q = e^{2x}(dx^2+dtheta^2) (N = 1); f = nodal array"""
        fx = (f[1:, :-1]+f[1:, 1:]-f[:-1, :-1]-f[:-1, 1:])/(2*s.hx)*scale
        ft = (f[:-1, 1:]+f[1:, 1:]-f[:-1, :-1]-f[1:, :-1])/(2*s.ht)*scale
        e = np.exp(-2*s.xc); C = np.sqrt(1+e*(fx**2+ft**2))
        return np.stack([C-e*fx*fx/C, C-e*ft*ft/C, -e*fx*ft/C], -1)     # Axx, Att, Axt

    def solve(s, A):
        act = s.active; a = A[act]; c = s.c[act]
        hx = s.hx[act]
        K = (a[:, 0]*s.ht/hx)[:, None, None]*KXX+(a[:, 1]*hx/s.ht)[:, None, None]*KTT+a[:, 2, None, None]*KXT
        I = np.repeat(c, 4, 1).ravel(); J = np.tile(c, (1, 4)).ravel()
        M = sps.coo_matrix((K.ravel(), (I, J)), shape=(s.ndof, s.ndof)).tocsr(); s.M = M
        o = s.nid[-1, 1:-1]; n = len(o)
        D = sps.coo_matrix((s.dtn.ravel(), (np.repeat(o, n), np.tile(o, n))), shape=(s.ndof, s.ndof)).tocsr()
        rhs = np.zeros(s.ndof); rhs[o] = 2*s.R*np.sin(s.t[1:-1])*s.ht
        used = np.zeros(s.ndof, bool); used[np.unique(c)] = True
        dirn = np.zeros(s.ndof, bool); dirn[s.nid[s.dir]] = True
        fr = np.where(used & ~dirn)[0]
        L = (M+D)[fr][:, fr].tocsc()
        u = np.zeros(s.ndof); u[fr] = spla.splu(L, permc_spec='COLAMD').solve(rhs[fr])
        s.u, s.used, s.dirn = u, used, dirn
        g = u[o]; s.a = 2/s.Nt*(s.S@g); s.a[0] -= s.R          # u' = sum a_n (R/r)^n sin(n theta)
        return u
    # --- the end -----------------------------------------------------------------------------------------------------------
    def gam(s, nmax):
        n = np.arange(1, nmax+1); return n, s.a[:nmax]*(np.sin(n*np.pi/2)-1j*np.cos(n*np.pi/2))   # in units R = 1: (Z/R)^-n
    def dZ(s, W, nmax):
        """d Zbar/dZ at Z = R W, |W| >= 1"""
        n, g = s.gam(nmax); W = np.asarray(W, complex)
        return 1-(n*g/s.R*W[..., None]**(-n-1.0)).sum(-1)
    def zeros_outside(s, nmax, rad=1.0, npts=20001):
        """number of zeros of dZbar/dZ in {|Z| > rad R}, full plane (doubled by the reflection), by the argument principle"""
        ph = np.linspace(-np.pi, np.pi, npts); v = s.dZ(rad*np.exp(1j*ph), nmax)
        w = np.unwrap(np.angle(v)); return int(round(-(w[-1]-w[0])/(2*np.pi))), np.abs(v).min()
    def newton(s, W, nmax, it=60):
        n, g = s.gam(nmax)
        for _ in range(it):
            f = 1-(n*g/s.R*W**(-n-1.0)).sum(); df = (n*(n+1)*g/s.R*W**(-n-2.0)).sum(); st = f/df
            if abs(st) > .05: st *= .05/abs(st)
            W = W-st
        return W, abs(1-(n*g/s.R*W**(-n-1.0)).sum())

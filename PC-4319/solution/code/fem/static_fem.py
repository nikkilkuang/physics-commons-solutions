"""Finite-element solver for the projected nonlinear problem of solution.md, Proposition 7.2 (numerical check only).

Unknown: static metric g = Nt^2 (1+a) dtau^2 + Psi^2 (delta_ij + K_ij) dx^i dx^j on the octant x,y,z >= 0 of
{|x| <= 2} minus balls; gt = Nt^2 dtau^2 + Psi^2 |dx|^2 is the explicit glued metric (5.4), here with a smooth cut-off
0.5*erfc(c log(rho/rho0)) that differs from 0 and 1 by < 1e-12 for rho < 3 mu and near the other holes.
Equation: F(g) = Ein(g) + 3 g - (1/2) L_{W} g = sum_a lambda_a Theta_a,  W = div_{gt} g,  int <u, Theta_a> dv = 0.
Weak form: int <Ein+3g, k> dv_g = -D S_g(k), S = int (R-6) dv with first derivatives only (difference tensor of the
Levi-Civita connections of g and gt); the gauge term is int <W, div_g k> dv_g.
All pointwise nonlinear algebra (flux r in R^28, Jacobian 28x28 in the values and gradients of the seven unknown
functions a,Kxx,Kyy,Kzz,Kxy,Kxz,Kyz) is done by JAX automatic differentiation at the quadrature points; finite elements in
fe3d.py; sparse direct solver MKL Pardiso."""
import math, sys, os, time
import numpy as np
from scipy.special import erfc
import scipy.sparse as sp, pypardiso
from fe3d import Space
import jax; jax.config.update('jax_enable_x64', True); import jax.numpy as jnp
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'balance'))
from jets import Jet, einstein, hess4

SYM = np.array([[1, 4, 5], [4, 2, 6], [5, 6, 3]])                       # position of K_ij among the seven unknowns
I3 = jnp.eye(3)

class Config:
    def __init__(self, name):
        q = {'one': [(0, 0, 0)], 'two': [(0, 0, 1), (0, 0, -1)], 'square': [(1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0)],
             'octa': [(1, 0, 0), (0, 1, 0), (0, 0, 1), (-1, 0, 0), (0, -1, 0), (0, 0, -1)]}[name]
        self.name, self.p = name, q; self.oct = [i for i, v in enumerate(q) if min(v) >= 0]
        self.sigma = sum(1/(2*math.dist(q[0], b)) for b in q[1:])
        self.copies = {i: 2**sum(1 for c in q[i] if c == 0) for i in self.oct}   # number of octants that share the hole

def cut(t, t0, c):
    """jet of 0.5*erfc(c log(t/t0))"""
    v = c*np.log(t.f/t0); e = np.exp(-v*v)/math.sqrt(math.pi); d1 = -e*c/t.f; d2 = (2*v*e)*(c/t.f)**2 + e*c/t.f**2
    return t.comp(0.5*erfc(v), d1, d2)

class Background:
    def __init__(self, name, m, s, rho0=None):
        self.cfg = cfg = Config(name); self.m, self.s = m, s; sg = cfg.sigma; one = name == 'one'
        self.D = (sg*m)**(1/3) if not one else 1.0; self.R = R = s*self.D if not one else 0.0; self.c = c = sg/R if not one else 0.0
        mu = m
        for _ in range(300): mu = m*(1 - R*R/4)*(1 - mu*c)**3/(1 + mu*c)
        PhiR = 1 + R*R/4; self.mu = mu; self.A = 1/((1 - mu*c)**2*PhiR); self.B = (1 - R*R/4)/PhiR*(1 - mu*c)/(1 + mu*c); self.M = self.A*mu
        assert abs(self.M - m*self.B) < 1e-13*m
        self.gamma = -R/(1 - R**4/16) + mu*sg/R**2 if not one else 0.0
        self.q = [tuple(R*t for t in p) for p in cfg.p]
        self.dmin = min([math.dist(self.q[0], b) for b in self.q[1:]] or [1.0])
        self.rho0 = rho0 or math.sqrt(3*mu*0.45*self.dmin); self.cc = 5.0/math.log(self.rho0/(3*mu))

    def fields(self, X):
        """at the points X (n,3): N2, P2, d log Nt, d log Psi, Ric(gt)_tautau/N2, Ric(gt)_ij/P2 (15 numbers), and T_a, Theta_a"""
        co = Jet.coords(X); mu, c, A, B = self.mu, self.c, self.A, self.B
        rho = [((co[0]-q[0])*(co[0]-q[0]) + (co[1]-q[1])*(co[1]-q[1]) + (co[2]-q[2])*(co[2]-q[2])).pow(0.5) for q in self.q]
        rr = co[0]*co[0] + co[1]*co[1] + co[2]*co[2]; ab = Jet(np.sqrt(rr.f), rr.g, rr.h) if self.cfg.name == 'one' else None
        absx = rr.pow(0.5); Phi = 1 + rr*0.25; N0 = (1 - rr*0.25)/Phi
        H = sum((0.5*r.inv() for r in rho[1:]), 0.5*rho[0].inv()); chi0 = cut(absx, 0.7, 7.0)
        psi = 1 + mu/(1 - mu*c)*(chi0*H); phi = 1 - mu/(1 + mu*c)*(chi0*H)
        chi = [cut(r, self.rho0, self.cc) for r in rho]; tot = sum(chi[1:], chi[0])
        o = N0*phi/psi; psi2 = psi*psi; N2 = (1 - tot)*(o*o); P2 = (1 - tot)*(psi2*psi2/(Phi*Phi))
        inn = []
        for r, ch in zip(rho, chi):
            h = 0.5*mu*r.inv(); Nin = B*((1 - h)/(1 + h)); w = (1 + h)*(1 + h); inn.append((Nin, h))
            N2 = N2 + ch*(Nin*Nin); P2 = P2 + A*A*(ch*(w*w))
        nu = N2.g/(2*N2.f[:, None]); f = P2.g/(2*P2.f[:, None])
        near = np.min([r.f for r in rho], axis=0) < 3*mu; far = absx.f > 1.7
        Nj = N2.pow(0.5); u = P2.pow(0.25); E0, Eij = einstein(Nj, u, 0); e0 = E0/N2.f; eij = Eij/P2.f[:, None, None]
        tr = e0 + np.trace(eij, axis1=1, axis2=2); r0 = e0 - tr/2; rij = eij - tr[:, None, None]/2*np.eye(3)
        r0[near] = 0; rij[near] = 0; r0[far] = 3; rij[far] = 3*np.eye(3)
        bg = np.concatenate([N2.f[:, None], P2.f[:, None], nu, f, r0[:, None], rij.reshape(-1, 9)], axis=1)
        T, Th = {}, {}
        if self.cfg.name != 'one':
            for a in self.cfg.oct:
                p, q = self.cfg.p[a], self.q[a]; zp = sum(((co[i] - q[i])*float(p[i]) for i in (1, 2)), (co[0] - q[0])*float(p[0]))
                ph = A*(zp*(1 + 0.25*mu**2*rho[a].pow(-2))); Nin, h = inn[a]; uin = math.sqrt(A)*(1 + h); t0, tij = hess4(ph, Nin, uin)
                t0 = t0/Nin.f**2; tij = tij/uin.f[:, None, None]**4; ct = cut(rho[a], 2.0*mu, 4.0).f
                comp = np.stack([t0, tij[:, 0, 0], tij[:, 1, 1], tij[:, 2, 2], tij[:, 0, 1], tij[:, 0, 2], tij[:, 1, 2]], axis=1)
                T[a] = comp; Th[a] = ct[:, None]*comp
        return bg, T, Th

# ---------- pointwise algebra --------------------------------------------------------------------------------------
def unpack(z):
    d = z[7:].reshape(7, 3); return z[0], z[SYM], d[0], jnp.transpose(d[SYM], (2, 0, 1))      # a, K_ij, d_i a, dK[i,j,k] = d_i K_jk
def Dcf(K, dK, f):
    """covariant derivative of Psi^2 K w.r.t. Psi^2 delta, divided by Psi^2 (the part of delta itself cancels)"""
    fK = f @ K
    return dK - jnp.einsum('j,ik->ijk', f, K) - jnp.einsum('k,ij->ijk', f, K) + jnp.einsum('ij,k->ijk', I3, fK) + jnp.einsum('ik,j->ijk', I3, fK)
def geom(z, bg):
    N2, P2, nu, f = bg[0], bg[1], bg[2:5], bg[5:8]; a, K, da, dK = unpack(z); H = I3 + K
    cr = jnp.stack([jnp.cross(H[1], H[2]), jnp.cross(H[2], H[0]), jnp.cross(H[0], H[1])]); det = H[0] @ cr[0]; Hi = cr.T/det
    DH = Dcf(K, dK, f); low = 0.5*(jnp.transpose(DH, (0, 2, 1)) + jnp.transpose(DH, (2, 0, 1)) - jnp.transpose(DH, (1, 2, 0)))   # low[i,j,l]
    c = jnp.einsum('kl,ijl->kij', Hi, low); p = da/(2*(1 + a)); vol = jnp.sqrt(N2)*P2**1.5*jnp.sqrt(1 + a)*jnp.sqrt(det)
    return a, K, dK, H, Hi, det, c, p, vol, nu, f, P2
def lagr(z, bg):
    a, K, dK, H, Hi, det, c, p, vol, nu, f, P2 = geom(z, bg); r0, rij = bg[8], bg[9:18].reshape(3, 3)
    PN = Hi @ (nu + p) - nu/(1 + a); V = -PN + jnp.einsum('jk,ijk->i', Hi, c); T = p + jnp.einsum('kik->i', c)
    quad = -2*PN @ p + p @ Hi @ p + jnp.einsum('ij,kil,ljk->', Hi, c, c) - V @ T
    return -vol*(quad/P2 + r0/(1 + a) + jnp.sum(Hi*rij) - 6)
def Wfield(z, bg):
    a, K, da, dK = unpack(z); nu, f = bg[2:5], bg[5:8]; return jnp.einsum('iij->j', dK) + (3*f + nu) @ K - f*jnp.trace(K) - nu*a
def gauge(z, k, bg):
    a, K, dK, H, Hi, det, c, p, vol, nu, f, P2 = geom(z, bg); b, Q, _, dQ = unpack(k); DQ = Dcf(Q, dQ, f); ln = nu + p
    div = jnp.einsum('il,lij->j', Hi, DQ) + (Hi @ ln) @ Q - jnp.einsum('il,eli,ej->j', Hi, c, Q) - jnp.einsum('il,elj,ie->j', Hi, c, Q) - ln*b/(1 + a)
    return vol*(Wfield(z, bg) @ Hi @ div)/P2
def pairing(z, th, k, bg):
    a, K, dK, H, Hi, det, c, p, vol, *_ = geom(z, bg); t = th[SYM]; return vol*(th[0]*k[0]/(1 + a)**2 + jnp.sum((Hi @ t @ Hi)*k[SYM]))
zero28 = jnp.zeros(28)
def flux(z, bg, th): return jax.grad(lagr)(z, bg) + jax.grad(gauge, 1)(z, zero28, bg) - jax.grad(pairing, 2)(z, th, zero28, bg)
v_flux = jax.jit(jax.vmap(flux)); v_jac = jax.jit(jax.vmap(jax.jacfwd(flux))); v_border = jax.jit(jax.vmap(lambda z, th, bg: jax.grad(pairing, 2)(z, th, zero28, bg)))
v_W2 = jax.jit(jax.vmap(lambda z, bg: (lambda g, W: jnp.stack([W @ g[4] @ W/g[11]*g[8], g[8]]))(geom(z, bg), Wfield(z, bg))))
def batched(fn, *args, size=20000):
    n = len(args[0]); return np.concatenate([np.asarray(fn(*[a[i:i+size] for a in args])) for i in range(0, n, size)])

# ---------- discretisation ------------------------------------------------------------------------------------------
IDX = np.array([[c, 7+3*c, 8+3*c, 9+3*c] for c in range(7)])                # position in R^28 of (value, gradient) of unknown c
PLANES = {4: (0, 1), 5: (0, 2), 6: (1, 2)}                                  # Kxy = 0 on x=0 and y=0, and so on (mirror symmetry)
@jax.jit
def el_matrix(J, G, w):                                                     # J (q,7,4,7,4), G (q,4,n), w (q)
    A = jnp.einsum('qcadb,qbj->qcadj', J*w[:, None, None, None, None], G, optimize=True); return jnp.einsum('qai,qcadj->cidj', G, A, optimize=True)
v_el = jax.jit(jax.vmap(el_matrix))

class Problem:
    def __init__(self, bg, order=3, penalty=10.0, log=print, **mk):
        self.bg, self.log = bg, log; self.S = S = Space([bg.q[a] for a in bg.cfg.oct], bg.mu/2, order, rb=0.3*bg.dmin, **mk); self.ne, self.nq = S.wq.shape; self.nn = S.conn.shape[1]
        f = bg.fields(S.Xq.reshape(-1, 3)); self.bgd = f[0]; self.T, self.Th = f[1], f[2]; self.keys = list(self.Th); self.lam = {a: 0.0 for a in self.keys}
        self.ndof = 7*S.nnode; self.dof = np.stack([c*S.nnode + S.conn for c in range(7)], axis=1).reshape(self.ne, -1); self.u = np.zeros(self.ndof)
        free = np.ones(self.ndof, bool)
        for c, pl in PLANES.items():
            for i in pl: free[c*S.nnode + np.nonzero(np.abs(S.Xnode[:, i]) < 1e-12)[0]] = False
        self.free = free; self.mult = np.array([1, 1, 1, 1, 2, 2, 2.]); self.w0 = np.sqrt(self.bgd[:, 0])*self.bgd[:, 1]**1.5; self.W = S.wq.ravel()
        # consistent penalty for the regularity condition K n = a n at the horizons, weight kappa * area element of gt
        rows, cols, vals = [], [], []; self.surf = {}
        for k in range(len(S.spheres)):
            e, G, X, n, w = S.surface(k); self.surf[k] = (e, G, X, n, w); P2 = 0.25 if k == 0 else 16*bg.A**2; kap = 1.0 if k == 0 else 1/(4*bg.m)
            D = np.zeros((len(e), 3, 7))
            for i in range(3):
                D[:, i, 0] = -n[:, i]
                for j in range(3): D[:, i, SYM[i, j]] += n[:, j]
            Dn = np.einsum('qic,qn->qicn', D, G[:, 0]).reshape(len(e), 3, -1); q = penalty*kap*P2*w; ue = np.unique(e)
            for el in ue: s = e == el; M = np.einsum('q,qia,qib->ab', q[s], Dn[s], Dn[s]); d = self.dof[el]; rows.append(np.repeat(d, len(d))); cols.append(np.tile(d, len(d))); vals.append(M.ravel())
        self.pen = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(self.ndof,)*2)
        self.cons = {a: self.lin(np.concatenate([self.Th[a]*self.mult*self.w0[:, None], np.zeros((len(self.W), 21))], axis=1)) for a in self.keys}
    def zvals(self): return self._z(self.u)
    def _z(self, u):
        U = u[self.dof].reshape(self.ne, 7, self.nn); v = np.einsum('eqan,ecn->eqca', self.S.G, U, optimize=True).reshape(-1, 7, 4); z = np.empty((len(v), 28)); z[:, IDX] = v; return z
    def lin(self, r):                                                        # int r . (values, gradients of the test functions)
        R = (r[:, IDX]*self.W[:, None, None]).reshape(self.ne, self.nq, 7, 4); return np.bincount(self.dof.ravel(), np.einsum('eqan,eqca->ecn', self.S.G, R, optimize=True).ravel(), self.ndof)
    def matrix(self, z, th):
        out = np.empty((self.ne, (7*self.nn)**2)); ch = max(1, 24000//self.nq)
        for i in range(0, self.ne, ch):
            s = slice(i*self.nq, min(i+ch, self.ne)*self.nq); J = np.asarray(v_jac(z[s], self.bgd[s], th[s])).reshape(-1, self.nq, 28, 28)
            J = J[:, :, IDX][:, :, :, :, IDX]; out[i:i+ch] = np.asarray(v_el(J, self.S.G[i:i+ch], self.S.wq[i:i+ch])).reshape(len(J), -1)
        n = 7*self.nn; return sp.coo_matrix((out.ravel(), (np.repeat(self.dof, n, axis=1).ravel(), np.tile(self.dof, (1, n)).ravel())), shape=(self.ndof,)*2).tocsr()
    def residual(self, z=None):
        z = self.zvals() if z is None else z; th = sum((self.lam[a]*self.Th[a] for a in self.keys), np.zeros((len(z), 7))); return self.lin(batched(v_flux, z, self.bgd, th)) + self.pen @ self.u, z, th
    def newton(self, tol=1e-9, maxit=30, chord=False, verbose=True):
        """Newton iteration, or (chord=True) the contraction of Proposition 7.2: the linear operator is assembled and factorised
        once at u = 0 and re-assembled only if the updates shrink by less than a factor 3."""
        fr = np.nonzero(self.free)[0]; hist = []; solver = None; keys = self.keys
        for it in range(maxit):
            t0 = time.time(); res, z, th = self.residual(); new = solver is None or not chord or (len(hist) > 1 and hist[-1] > hist[-2]/3)
            if new:
                if solver is not None: solver.free_memory(everything=True)
                A = (self.matrix(z, th) + self.pen)[fr][:, fr].tocsr(); A.sort_indices(); solver = pypardiso.PyPardisoSolver(); solver.factorize(A)
                B = [self._solve(solver, A, self.lin(batched(v_border, z, self.Th[a], self.bgd))[fr], fr) for a in keys]
                C = np.array([[self.cons[a] @ b for b in B] for a in keys]); self.border_solutions = B
            du = self._solve(solver, A, -res[fr], fr)
            if keys:
                dl = np.linalg.solve(C, [-self.cons[a] @ (self.u + du) for a in keys])
                for j, a in enumerate(keys): du = du + dl[j]*B[j]; self.lam[a] += float(dl[j])
            self.u = self.u + du; size = float(np.abs(du).max()); hist.append(size)
            if verbose: self.log(f'   it {it}: max|du| = {size:.3e}  lambda = ' + ' '.join(f'{self.lam[a]:+.6e}' for a in keys) + f'  [{"new matrix, " if new else ""}{time.time()-t0:.1f}s]', flush=True)
            if size < tol: break
            if not size < 1e3: raise RuntimeError('diverged')
        if solver is not None: solver.free_memory(everything=True)
        self.A = A; return hist
    def _solve(self, solver, A, b, fr):
        x = solver.solve(A, b); acc = np.abs(A @ x - b).max()/max(np.abs(b).max(), 1e-300); assert acc < 1e-6, f'linear solve inaccurate: {acc}'
        o = np.zeros(self.ndof); o[fr] = x; return o
    def diagnostics(self):
        z = self.zvals(); w = batched(v_W2, z, self.bgd); out = {'W_L2': math.sqrt(8*(w[:, 0] @ self.W)), 'vol': 8*(w[:, 1] @ self.W)}
        u2 = (z[:, :7]**2*self.mult).sum(axis=1); out['u_L2'] = math.sqrt(8*(u2*self.w0) @ self.W); out['u_max'] = float(np.sqrt(u2).max())
        for k, (e, G, X, n, w) in self.surf.items():
            K = np.einsum('qn,qcn->qc', G[:, 0], self.u[self.dof[e]].reshape(len(e), 7, self.nn)); H = np.eye(3) + K[:, SYM]; P2 = 0.25 if k == 0 else 16*self.bg.A**2
            ar = P2*np.sqrt(np.linalg.det(H)*np.einsum('qi,qij,qj->q', n, np.linalg.inv(H), n)); mult = 8 if k == 0 else self.bg.cfg.copies[self.bg.cfg.oct[k-1]]
            out['area_c' if k == 0 else f'area{self.bg.cfg.oct[k-1]}'] = mult*(ar @ w); out[f'defect{k}'] = float(np.abs(np.einsum('qij,qj->qi', K[:, SYM], n) - K[:, :1]*n).max())
        for a in self.keys: out[f'ThT{a}'] = self.bg.cfg.copies[a]*((self.Th[a]*self.T[a]*self.mult).sum(axis=1)*self.w0) @ self.W
        return out

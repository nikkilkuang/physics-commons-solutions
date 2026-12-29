"""If the compactified orbit surface is a disc (no handles, no circles of the axis; several components of sigma), the two statements of
Appendix A that fail in general are true as stated (B1b, B3).  Numerical test with elements of high order, not part of the proof.

For random surfaces with 1-4 components sigma_i and random structures on B_R ('rough': A piecewise constant on blocks of 8 x 8 cells with
eigenvalues up to 30; 'q+df^2': f = a factor up to 10^0.5 times a random sum of 12 products of cosines); 96 cases, 77 different surfaces
(20 seeds give the surface with one component of sigma):
  (a) rho_bar and zbar are computed by two INDEPENDENT problems: rho_bar = 0 on Gamma, natural condition on sigma; zbar = unknown
      constant on each sigma_i (0 on sigma_1), natural condition on Gamma.  If zbar is single valued, its values on r = R must agree with
      the conjugate function of the end computed from rho_bar, up to one constant;
  (b) |zbar| < 8R on B_R;
  (c) dZbar/dZ has no zero in {|Z| >= R} (argument principle), i.e. no critical point on or outside r = R.  For the 'rough' structures the
      series for dZbar/dZ converges slowly on r = R (nothing is smooth there), so the circle |Z| = 1.05 R is used.
A case is resolved if rho_bar at the cell corners on r = R changes by less than 0.5 percent of its maximum from order 4 to order 6.
Run: python3 check_disc_case.py [number of cases] [seed]      (default 96 cases, 2-3 min with 8 processes; NPROC = processes)
"""
import os, sys, numpy as np, scipy.sparse as sps, scipy.sparse.linalg as spla
from concurrent.futures import ProcessPoolExecutor
from numpy.polynomial import legendre as Leg
from orbit_hp import OrbitHP, lagrange
R, r0 = 4.1, .3
def geometry(seed):
    g = np.random.default_rng(10**6+seed); Nx, Nt = 96, 112; X = np.linspace(np.log(r0), np.log(R), Nx+1)
    ix = lambda r: int(round((np.log(r)-X[0])/(X[1]-X[0]))); occ = np.zeros((Nx+1, Nt+1), bool); holes = []
    for _ in range(g.integers(0, 4)):
        for _ in range(50):
            di, dj = int(g.integers(4, 12)), int(g.integers(6, 60)); i0 = int(g.integers(ix(.42), ix(.97)-di)); j0 = 0 if g.random() < .5 else Nt-dj
            if not occ[i0-3:i0+di+4, max(j0-3, 0):j0+dj+4].any(): occ[i0:i0+di+1, j0:j0+dj+1] = True; holes.append((i0, i0+di, j0, j0+dj, 'N')); break
    x0, L = X[0], X[-1]-X[0]; hx, ht = L/Nx, np.pi/Nt
    if seed % 2:
        b = 8; lam = np.exp(g.uniform(0, np.log(30)*g.random(), (Nx//b, Nt//b))); ph = g.uniform(0, np.pi, lam.shape)
        def A(x, t):
            i = np.floor((x-x0)/(b*hx)).astype(int), np.floor(t/(b*ht)).astype(int); l = lam[i]; c, s = np.cos(ph[i]), np.sin(ph[i]); return l*c*c+s*s/l, l*s*s+c*c/l, (l-1/l)*c*s
        return Nx, Nt, holes, A, 'rough'
    modes = []
    for _ in range(12): c = g.normal(); k = int(g.integers(0, 12)); m = int(g.integers(0, 9)); modes.append((c, k, m, g.uniform(0, 6)))
    amp = 10**g.uniform(-1, .5)
    def A(x, t):
        fx = np.zeros_like(x); ft = np.zeros_like(x); xh = (x-x0)/L
        for c, k, m, ph in modes: fx -= c*m*np.pi/L*np.sin(m*np.pi*xh+ph)*np.cos(k*t); ft -= c*k*np.cos(m*np.pi*xh+ph)*np.sin(k*t)
        fx *= amp; ft *= amp; e = np.exp(-2*x); C = np.sqrt(1+e*(fx**2+ft**2)); return C-e*fx*fx/C, C-e*ft*ft/C, -e*fx*ft/C
    return Nx, Nt, holes, A, 'q+df^2'
def zbar(o, holes):
    """zbar from its own boundary value problem (o.solve has been called: o.M = condensed stiffness matrix, o.E = elimination of the inner nodes)"""
    p, Nt = o.p, o.Nt; y, w = Leg.leggauss(p+8); y, w = (y+1)/2, w/2; B, _ = lagrange(o.xi, y); n = np.arange(1, o.nmax+1); T = np.zeros((o.nmax, Nt*p+1))
    for k in range(Nt): T[:, k*p:k*p+p+1] += (2/np.pi)*o.ht*(np.cos(np.outer(n, o.t[k]+o.ht*y))*w)@B
    on = o.top; k = len(on); N = o.o.ndof; D = (np.pi/2)*(T.T*n)@T; L = o.M+sps.coo_matrix((D.ravel(), (np.repeat(on, k), np.tile(on, k))), shape=(N, N)).tocsr(); rhs = np.zeros(N); rhs[on] = np.pi*o.R*T[0]
    lab = np.arange(N); used = o.skel.copy(); nid = o.o.nid; lab[nid[0]] = -1
    for (i0, i1, j0, j1, t) in [tuple(p*v for v in h[:4])+(h[4],) for h in holes]:
        b = np.unique(np.concatenate([nid[i0:i1+1, j0], nid[i0:i1+1, j1], nid[i0, j0:j1+1], nid[i1, j0:j1+1]])); b = b[used[b]]; lab[b] = b[0]
    fr = np.unique(lab[used & (lab >= 0)]); col = -np.ones(N, int); col[fr] = np.arange(len(fr)); ii = np.where(used & (lab >= 0))[0]; P = sps.coo_matrix((np.ones(len(ii)), (ii, col[lab[ii]])), shape=(N, len(fr))).tocsr()
    v = P@spla.splu((P.T@L@P).tocsc(), permc_spec='MMD_AT_PLUS_A', diag_pivot_thresh=0., options=dict(SymmetricMode=True)).solve(P.T@rhs); v[o.ids[:, o.it]] = -np.einsum('eij,ej->ei', o.E, v[o.ids[:, o.bd]]); return v
def one(a):
    seed, p = a; Nx, Nt, holes, A, kind = geometry(seed); o = OrbitHP(r0, R, Nx, Nt, holes, [], p); u = o.solve(A); v = zbar(o, holes); n = np.arange(1, o.nmax+1); th = o.t
    ze = R*np.cos(th)-(o.a[None]*np.cos(np.outer(th, n))).sum(1); d = v[o.top][::p]-ze; oo = o.o; oo.a, oo.R = o.a, R; nz, mn = oo.zeros_outside(o.nmax, 1.05 if kind == 'rough' else 1., 8001)
    return dict(seed=seed, kind=kind, ns=1+len(holes), d=np.abs(d-np.median(d)).max()/R, zb=np.abs(v[o.used]).max()/R, nz=nz, mn=mn, tr=u[o.top][::p]/R)
if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 96; s0 = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    with ProcessPoolExecutor(int(os.environ.get('NPROC', 8))) as ex: r = list(ex.map(one, [(s, p) for s in range(s0, s0+N) for p in (4, 6)]))
    print(f"seeds {s0}-{s0+N-1}")
    for kind in ('rough', 'q+df^2'):
        q = [(c, f, np.abs(f['tr']-c['tr']).max()/f['tr'].max()) for c, f in zip(r[::2], r[1::2]) if f['kind'] == kind]; good = [(c, f) for c, f, d in q if d < .005]
        print(f"{kind}: {len(q)} cases with {min(f['ns'] for c,f,d in q)}-{max(f['ns'] for c,f,d in q)} components of sigma; resolved: {len(good)}, unresolved: {len(q)-len(good)}")
        for name, S in (("resolved", good), ("all", [(c, f) for c, f, d in q])):
            if S and (name == "resolved" or len(good) < len(q)): print(f"   {name}: (a) largest |zbar - zbar^e - const|/R on r=R: order 4 {max(c['d'] for c,f in S):.1e}, order 6 {max(f['d'] for c,f in S):.1e};  (b) largest |zbar|/R on B_R {max(f['zb'] for c,f in S):.3f} (bound 8);  (c) cases with a zero of dZbar/dZ in |Z| >= {'1.05 ' if kind == 'rough' else ''}R: {sum(f['nz'] != 0 for c,f in S)}, smallest |dZbar/dZ| on that circle {min(f['mn'] for c,f in S):.3f}")

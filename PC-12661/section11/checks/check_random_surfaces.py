"""B1a and B1b on random orbit surfaces, with finite elements of high order (numerical support, not part of a proof).

Random surfaces: 0-2 handles, 0-2 extra circles of the axis, 1-2 components of sigma.  Two kinds of structures on B_R (qbar = q for r > R):
  'rough'  = matrix A with det A = 1, constant on blocks of 8 x 8 cells, eigenvalues up to 10^3, random axes;
  'q+df^2' = 10^u times a random sum of 12 products of cosines, u random between -1 and the third argument (f is not constant on sigma, not 0 on r = R).
  (The geometry and the 12 terms depend only on the seed; the same seed with another third argument gives the same surface and a multiple of the same f.)
Bilinear elements are wrong for strongly anisotropic structures ("locking"); elements of order p on the same 160 x 192 cells are not.
Every case is solved with p = 4 and p = 6.  It is called resolved if rho_bar at the 193 cell corners on r = R changes by less than 0.5 percent of
its maximum; if it is not, p = 8 and then p = 10 are added and the last two orders are compared.
List of all cases (csv file) and report, for the last order (in brackets: what is proved):
  excess      = max of rho_bar over B_R / max on r = R - 1 (B1a: 0);   max/(pi R) (B1a: <= 1);   min/max (B1a: 0);
                (the discrete solution is evaluated at (2p+1) x (2p+1) points in every element)
  zbar^e/R    = max of |zbar^e|/R on r = 2R (Lemma B.4: < 4.2);   flux/R = flux of rho_bar into Gamma in B_R, divided by R (B1b: <= 8.4);
  B2.2        = max of |dZbar/dZ - 1| (|Z|^2 - R^2)/R^2 on nine circles with 1.06 R <= |Z| <= 5 R ((B2.2): <= 4);
  critical points in {r > 1.005 R} ('rough': {r > 1.05 R}) by the argument principle, and the largest radius (accuracy 0.005 R) ((B2.1): r <= sqrt(5) R);
     half the number of zeros of dZbar/dZ in the doubled plane, without rounding: a negative number or a fraction would show that the count failed.
     (Closer to r = R the series for dZbar/dZ converges too slowly: with 800 terms spurious zeros can appear at r = R.)
Run: python3 check_random_surfaces.py FIRST_SEED NUMBER LARGEST_LOG10_AMPLITUDE KINDS FILE.csv     (KINDS = all, f or rough)
     python3 check_random_surfaces.py --report FILE.csv [...]      (summary of saved lists; the files *_out.txt were made in this way)
     NPROC = processes for p = 4, 6 (default 8); three quarters of them are used for p = 8 and half of them for p = 10
"""
import os, sys, csv, time, numpy as np
from concurrent.futures import ProcessPoolExecutor
from orbit_hp import OrbitHP, lagrange
R, r0 = 4.1, .3
def setup(seed, AMP):
    """geometry and structure for one seed"""
    g = np.random.default_rng(seed); Nx, Nt = 160, 192; X = np.linspace(np.log(r0), np.log(R), Nx+1)
    ix = lambda r: int(round((np.log(r)-X[0])/(X[1]-X[0])))
    occ = np.zeros((Nx+1, Nt+1), bool); holes = []; handles = []
    def free(i0, i1, j0, j1): return not occ[max(i0-3, 0):i1+4, max(j0-3, 0):j1+4].any()
    for _ in range(g.integers(0, 3)):
        for _ in range(50):
            n = int(g.integers(10, 40)); k1, k2 = (int(g.integers(ix(.45), ix(.97))) for _ in 'ab'); a1, a2 = (int(g.integers(4, Nt-n-4)) for _ in 'ab')
            if free(k1, k1, a1, a1+n) and free(k2, k2, a2, a2+n) and (abs(k1-k2) > 4 or abs(a1-a2) > n+4):
                occ[k1, a1:a1+n+1] = occ[k2, a2:a2+n+1] = True; handles.append((k1, a1, k2, a2, n, 'tube' if g.random() < .5 else 'cross')); break
    nh = g.integers(0, 3)
    for h in range(nh+1):
        typ = 'N' if h == nh else 'D'
        if typ == 'N' and g.random() < .5: break
        for _ in range(50):
            di, dj = int(g.integers(4, 14)), int(g.integers(6, 30)); i0 = int(g.integers(ix(.42), ix(.97)-di))
            j0 = int(g.integers(5, Nt-dj-5)) if typ == 'D' else (0 if g.random() < .5 else Nt-dj)
            if free(i0, i0+di, j0, j0+dj): occ[i0:i0+di+1, j0:j0+dj+1] = True; holes.append((i0, i0+di, j0, j0+dj, typ)); break
    x0, L = np.log(r0), np.log(R)-np.log(r0); hx, ht = L/Nx, np.pi/Nt
    if seed % 2:
        b = 8; lam = np.exp(g.uniform(0, np.log(1e3)*g.random(), (Nx//b, Nt//b))); ph = g.uniform(0, np.pi, lam.shape)
        def A(x, t):
            i = np.floor((x-x0)/(b*hx)).astype(int), np.floor(t/(b*ht)).astype(int); l = lam[i]; c, s = np.cos(ph[i]), np.sin(ph[i])
            return l*c*c+s*s/l, l*s*s+c*c/l, (l-1/l)*c*s
        return (Nx, Nt, holes, handles), A, 'rough', lam.max()
    modes = []
    for _ in range(12): c = g.normal(); k = int(g.integers(0, 12)); m = int(g.integers(0, 9)); modes.append((c, k, m, g.uniform(0, 6)))
    amp = 10**g.uniform(-1, AMP)
    def A(x, t):
        fx = np.zeros_like(x); ft = np.zeros_like(x); xh = (x-x0)/L
        for c, k, m, ph in modes: fx -= c*m*np.pi/L*np.sin(m*np.pi*xh+ph)*np.cos(k*t); ft -= c*k*np.cos(m*np.pi*xh+ph)*np.sin(k*t)
        fx *= amp; ft *= amp; e = np.exp(-2*x); C = np.sqrt(1+e*(fx**2+ft**2)); return C-e*fx*fx/C, C-e*ft*ft/C, -e*fx*ft/C
    return (Nx, Nt, holes, handles), A, 'q+df^2', amp
def extrema(o, u):
    """maximum and minimum of the discrete solution over B_R and its maximum on r = R, on a grid of (2p+1) x (2p+1) points in every element"""
    p = o.p; y = np.linspace(0, 1, 2*p+1); B, _ = lagrange(o.xi, y); top = np.isclose(o.cx, o.x[-2]); mx = mn = 0.; mR = 0.
    for i in range(0, len(o.ids), 2048):
        v = np.einsum('ai,eij,bj->eab', B, u[o.ids[i:i+2048]].reshape(-1, p+1, p+1), B, optimize=True); mx = max(mx, v.max()); mn = min(mn, v.min()); t = top[i:i+2048]
        if t.any(): mR = max(mR, v[t, -1].max())
    return mx, mn, mR
def run(a):
    seed, p, AMP = a; t = time.time(); (Nx, Nt, holes, handles), A, kind, par = setup(seed, AMP); o = OrbitHP(r0, R, Nx, Nt, holes, handles, p)
    u = o.solve(A); mx, mn, mR = extrema(o, u); k = np.arange(1, 150); th = np.linspace(0, np.pi, 721)
    gam = o.a[:149]*(np.sin(k*np.pi/2)-1j*np.cos(k*np.pi/2)); Z = 2*np.exp(1j*(np.pi/2-th)); zb = 2*R*np.cos(th)+(gam[None]*Z[:, None]**(-k[None].astype(float))).sum(1).imag
    oo = o.o; oo.a, oo.R = o.a, R; nm = len(o.a); ph = np.linspace(-np.pi, np.pi, 1441); rr = 1.05 if kind == 'rough' else 1.005
    b2 = max((np.abs(oo.dZ(c*np.exp(1j*ph), nm)-1)*(c*c-1)).max() for c in (1.06, 1.1, 1.2, 1.4, 1.7, 2., 5**.5, 3., 5.))
    c0 = oo.zeros_outside(nm, rr, 16001)[0]; nz = c0/2; rad = max([c for c in np.arange(rr, 2.5, .005) if oo.zeros_outside(nm, c, 8001)[0] > 0], default=rr) if nz else 0.
    return dict(b2=b2, nz=nz, rad=rad, seed=seed, p=p, kind=kind, par=par, mx=mx/(np.pi*R), exc=mx/mR-1, neg=mn/mx, zb=np.abs(zb).max()/R,
                flux=-o.reac[o.dirn & o.used].sum()/R, tr=u[o.top][::p]/R, nh=len(handles), nc=sum(h[4] == 'D' for h in holes), ns=1+sum(h[4] == 'N' for h in holes), t=time.time()-t)
COL = "seed,kind,amplitude_or_largest_eigenvalue,handles,axis_circles,sigma_components,order,change_on_r=R,excess,max/(pi R),min/max,zbar^e/R,flux/R,B2.2,critical_points_outside,largest_radius/R,seconds"
def report(rows, title):
    print(title); F = lambda r, k: float(r[k]); done = lambda r: F(r, 'change_on_r=R') < .005
    for kind in ('rough', 'q+df^2'):
        q = [r for r in rows if r['kind'] == kind]
        if not q: continue
        o = [r for r in q if done(r)]; print(f"{kind}: {len(q)} cases;  resolved: {len(o)} (" + ", ".join(f"order {p}: {sum(int(r['order']) == p for r in o)}" for p in (6, 8, 10)) + f"), unresolved: {len(q)-len(o)}")
        for name, cs in (('resolved', o), ('unresolved', [r for r in q if not done(r)])):
            if not cs: continue
            f = lambda k, w: ", ".join(f"{r['seed']}: {F(r, k):.1e}" for r in sorted(cs, key=lambda r: w*F(r, k))[:4]); m = lambda k: max(F(r, k) for r in cs)
            print(f"   {name}: excess > 1e-3 in {sum(F(r, 'excess') > 1e-3 for r in cs)} cases, largest (seed: value) {f('excess', -1)}\n      min/max < -1 percent in {sum(F(r, 'min/max') < -.01 for r in cs)} cases, smallest (seed: value) {f('min/max', 1)}")
            print(f"      largest values: max/(pi R) {m('max/(pi R)'):.4f},  |zbar^e|/R {m('zbar^e/R'):.4f},  flux/R {m('flux/R'):.4f},  (B2.2) {m('B2.2'):.3f};  critical points outside: " + (", ".join(f"seed {r['seed']}: {r['critical_points_outside']}, r <= {r['largest_radius/R']} R" for r in cs if float(r['critical_points_outside'])) or "none"))
            if name == 'unresolved': print("      change on r = R in the last step (seed: value): " + ", ".join(f"{r['seed']}: {F(r, 'change_on_r=R'):.1e}" for r in sorted(cs, key=lambda r: -F(r, 'change_on_r=R'))))
if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--report':
        for name in sys.argv[2:]: report(list(csv.DictReader(open(name))), os.path.basename(name))
        sys.exit(0)
    if len(sys.argv) != 6: sys.exit(__doc__)
    s0, n, AMP, kinds, name = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), sys.argv[4], sys.argv[5]
    NP = int(os.environ.get('NPROC', 8)); seeds = [s for s in range(s0, s0+n) if kinds == 'all' or (s % 2 == 0) == (kinds == 'f')]; res = {}; fin = {}; ch = {}; todo = seeds
    for ps, np_ in (((6, 4), NP), ((8,), max(1, 3*NP//4)), ((10,), max(1, NP//2))):
        if not todo: break
        with ProcessPoolExecutor(np_) as ex:
            for r in ex.map(run, [(s, p, AMP) for p in ps for s in todo]): res[r['seed'], r['p']] = r
        for s in todo:
            last = sorted(p for (q, p) in res if q == s)[-2:]; a, b = res[s, last[0]], res[s, last[1]]; ch[s] = np.abs(a['tr']-b['tr']).max()/b['tr'].max(); fin[s] = b
        todo = [s for s in seeds if ch[s] >= .005]
    with open(name, 'w') as fh:
        fh.write(COL+"\n")
        for s in seeds: r = fin[s]; fh.write(f"{s},{r['kind']},{r['par']:.4g},{r['nh']},{r['nc']},{r['ns']},{r['p']},{ch[s]:.2e},{r['exc']:.2e},{r['mx']:.5f},{r['neg']:.2e},{r['zb']:.4f},{r['flux']:.4f},{r['b2']:.4f},{r['nz']:g},{r['rad']:.3f},{r['t']:.0f}\n")
    report(list(csv.DictReader(open(name))), f"seeds {s0}-{s0+n-1}, amplitude of f up to 10^{AMP}")

# local refinement in x = log r next to the slits and the holes (geometric grading), same geometry and structure.
# x = X(xi) piecewise linear, xi uniform: A_xx -> A_xx/X', A_tt -> A_tt X', A_xt unchanged (conformal invariance of the Dirichlet form).
# usage: seed_graded.py SEED AMP LEVELS FACTOR p1 p2 ...
import sys, time, resource, numpy as np
sys.path.insert(0, '/tmp/refI_round4/checks')
import check_random_surfaces as c
from orbit_hp import OrbitHP, lagrange
seed, AMP, LV, FA = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]); prev = None
(Nx, Nt, holes, handles), A, kind, par = c.setup(seed, AMP)
x0 = np.log(c.r0); hx = (np.log(c.R)-x0)/Nx; lines = {i: x0+i*hx for i in range(Nx+1)}
spec = sorted({h[0] for h in handles} | {h[2] for h in handles} | {h[0] for h in holes} | {h[1] for h in holes})
pts = [(v, i) for i, v in lines.items()]
for i in spec:
    for j in range(1, LV+1):
        d = hx*FA**j
        if i > 0: pts.append((lines[i]-d, None))
        if i < Nx: pts.append((lines[i]+d, None))
pts.sort(key=lambda z: z[0]); xg = np.array([v for v, _ in pts]); new = {i: k for k, (v, i) in enumerate(pts) if i is not None}; N1 = len(xg)-1; hxi = (np.log(c.R)-x0)/N1
holes = [(new[a], new[b], d, e, t) for a, b, d, e, t in holes]; handles = [(new[a], b, new[d], e, n, t) for a, b, d, e, n, t in handles]
def coef(xi, t):
    s = (xi-x0)/hxi; i = np.clip(np.floor(s).astype(int), 0, N1-1); w = xg[i+1]-xg[i]; X1 = w/hxi; a, b, d = A(xg[i]+(s-i)*w, t); return a/X1, b*X1, d
for p in map(int, sys.argv[5:]):
    t0 = time.time(); o = OrbitHP(c.r0, c.R, N1, Nt, holes, handles, p); u = o.solve(coef); q = o.used; mx = u[q].max(); mR = u[o.top].max()
    y = np.linspace(0, 1, 2*p+3); B, _ = lagrange(o.xi, y); U = u[o.ids].reshape(-1, p+1, p+1); lo = np.inf; hi = -np.inf; em = 0; cnt = 0
    for i in range(0, len(U), 8192):
        V = np.einsum('ai,eij,bj->eab', B, U[i:i+8192], B); m = V.min((1, 2)); j = m.argmin(); cnt += (m < -1e-3*mx).sum()
        if m[j] < lo: lo, em = m[j], i+j
        hi = max(hi, V.max())
    tr = u[o.top][::p]; ch = '' if prev is None else f"change on r=R {np.abs(tr-prev).max()/tr.max():.2e}"; prev = tr; np.save(f'/tmp/refI_round4/run/trace_{seed}_g{LV}_{p}.npy', tr)
    ie = int(round((o.cx[em]-x0)/hxi))
    print(f"seed {seed} graded levels {LV} factor {FA} rows {N1} p {p}: max/(pi R) {mx/np.pi/c.R:.5f} excess {hi/mR-1:.1e}; min nodes/max {min(0, u[q].min())/mx:.2e} fine {lo/mx:.2e} in element x in [{xg[ie]:.6f},{xg[ie+1]:.6f}], theta {o.ct[em]:.4f}; elements below -1e-3: {cnt}; {ch} {o.nfree} unknowns {time.time()-t0:.0f}s {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6:.1f} GB", flush=True)

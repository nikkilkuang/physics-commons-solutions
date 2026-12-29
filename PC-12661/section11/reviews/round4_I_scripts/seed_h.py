# h-refinement for one seed of check_random_surfaces.py: all cells divided into k x k cells, same geometry, same structure.
# usage: seed_h.py SEED AMP K p1 p2 ...
import sys, time, resource, numpy as np
sys.path.insert(0, '/tmp/refI_round4/checks')
import check_random_surfaces as c
from orbit_hp import OrbitHP, lagrange
seed, AMP, k = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]); prev = None
(Nx, Nt, holes, handles), A, kind, par = c.setup(seed, AMP)
holes = [(a*k, b*k, d*k, e*k, t) for a, b, d, e, t in holes]; handles = [(a*k, b*k, d*k, e*k, n*k, t) for a, b, d, e, n, t in handles]
for p in map(int, sys.argv[4:]):
    t0 = time.time(); o = OrbitHP(c.r0, c.R, Nx*k, Nt*k, holes, handles, p); u = o.solve(A); q = o.used; mx = u[q].max(); mR = u[o.top].max()
    y = np.linspace(0, 1, 2*p+3); B, _ = lagrange(o.xi, y); U = u[o.ids].reshape(-1, p+1, p+1); lo = np.inf; hi = -np.inf; em = 0
    for i in range(0, len(U), 8192):
        V = np.einsum('ai,eij,bj->eab', B, U[i:i+8192], B); m = V.min((1, 2)); j = m.argmin()
        if m[j] < lo: lo, em = m[j], i+j
        hi = max(hi, V.max())
    tr = u[o.top][::p*k]; ch = '' if prev is None else f"change on r=R {np.abs(tr-prev).max()/tr.max():.2e}"; prev = tr; np.save(f'/tmp/refI_round4/run/trace_{seed}_{k}_{p}.npy', tr)
    print(f"seed {seed} k {k} p {p}: max/(pi R) {mx/np.pi/c.R:.5f} excess {hi/mR-1:.1e}; min nodes/max {min(0, u[q].min())/mx:.2e} fine {lo/mx:.2e} at (x,theta)=({o.cx[em]:.4f},{o.ct[em]:.4f}) r/R={np.exp(o.cx[em])/c.R:.3f}; {ch} {o.nfree} unknowns {time.time()-t0:.0f}s {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6:.1f} GB", flush=True)

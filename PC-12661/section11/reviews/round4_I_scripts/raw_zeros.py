# raw argument-principle counts for random surfaces (without the max(0, ..//2) of the original script), and the maximum of rho_bar on a fine
# set of points inside cells next to r = R and next to the maximum node (not only at the element nodes)
import sys, numpy as np
sys.path.insert(0, '/tmp/refI_round4/checks')
import check_random_surfaces as c
from orbit_hp import OrbitHP, lagrange
AMP = 1.5
for seed in map(int, sys.argv[2:]):
    p = int(sys.argv[1]); (Nx, Nt, holes, handles), A, kind, par = c.setup(seed, AMP); o = OrbitHP(c.r0, c.R, Nx, Nt, holes, handles, p)
    u = o.solve(A); oo = o.o; oo.a, oo.R = o.a, c.R; nm = len(o.a)
    raw = [oo.zeros_outside(nm, rr, 16001) for rr in (1.0, 1.005, 1.02, 1.05, 1.2)]
    # maximum over a fine grid in all cells
    y = np.linspace(0, 1, 2*p+3); B, _ = lagrange(o.xi, y); U = u[o.ids].reshape(-1, p+1, p+1); V = np.einsum('ai,eij,bj->eab', B, U, B); mfine = V.max(); mR = u[o.top].max(); mfR = V[np.isclose(o.cx, o.x[-2])][:, -1].max()
    print(seed, kind, f"par {par:.3g} handles {len(handles)} axis circles {sum(h[4]=='D' for h in holes)} sigma {1+sum(h[4]=='N' for h in holes)}", 'raw zero counts (plane) at r/R=1,1.005,1.02,1.05,1.2:', [z for z, _ in raw], 'min|dZbar/dZ|', [f"{m:.3f}" for _, m in raw],
          f"max nodes {u[o.used].max():.6f} fine {mfine:.6f} on r=R nodes {mR:.6f} fine {mfR:.6f}; fine excess {mfine/mfR-1:.1e}; min fine/max {V.min()/mfine:.1e}", flush=True)

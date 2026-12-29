# where is the discrete solution negative, and does this decrease with the order?   usage: seed_min.py SEED AMP p1 p2 ...
import sys, time, numpy as np
sys.path.insert(0, '/tmp/refI_round4/checks')
import check_random_surfaces as c
from orbit_hp import OrbitHP, lagrange
seed, AMP = int(sys.argv[1]), float(sys.argv[2]); prev = None
for p in map(int, sys.argv[3:]):
    t0 = time.time(); (Nx, Nt, holes, handles), A, kind, par = c.setup(seed, AMP); o = OrbitHP(c.r0, c.R, Nx, Nt, holes, handles, p)
    if p == int(sys.argv[3]): print(seed, kind, par, 'holes', holes, 'handles', handles, flush=True)
    u = o.solve(A); q = o.used; mx = u[q].max(); y = np.linspace(0, 1, 2*p+3); B, _ = lagrange(o.xi, y); U = u[o.ids].reshape(-1, p+1, p+1); V = np.einsum('ai,eij,bj->eab', B, U, B)
    e, a, b = np.unravel_index(V.argmin(), V.shape); neg = (V.min((1, 2)) < -1e-3*mx).sum(); tr = u[o.top][::p]
    ch = '' if prev is None else f"change on r=R {np.abs(tr-prev).max()/tr.max():.2e}"; prev = tr
    print(f"p {p}: min nodes/max {min(0, u[q].min())/mx:.2e} fine {V.min()/mx:.2e} in element with corner (x,theta)=({o.cx[e]:.4f},{getattr(o, 'cy', getattr(o, 'ct', np.zeros(len(o.cx))))[e]:.4f}) [r/R={np.exp(o.cx[e])/c.R:.3f}], elements below -1e-3: {neg} of {len(V)}; {ch} {time.time()-t0:.0f}s", flush=True)

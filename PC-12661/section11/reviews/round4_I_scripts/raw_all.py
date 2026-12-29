# For saved cases of check_random_surfaces.py whose last order is 6: solve again at order 6, compare with the saved row, and add
# (a) raw argument-principle counts (not cut off at 0, not halved) on several circles, (b) maximum and minimum of rho_bar on (2p+3)^2 points of
# every element.  Cases with last order 8 or 10 are solved at order 4 only (raw counts and fine sampling, no comparison).
# usage: raw_all.py CSV AMP PART NPARTS
import sys, csv, time, numpy as np
sys.path.insert(0, '/tmp/refI_round4/checks')
import check_random_surfaces as c
from orbit_hp import OrbitHP, lagrange
name, AMP, part, nparts = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
rows = list(csv.DictReader(open(name)))[part::nparts]
R = c.R
for r in rows:
    t0 = time.time(); seed = int(r['seed']); p = 6 if int(r['order']) == 6 else 4
    (Nx, Nt, holes, handles), A, kind, par = c.setup(seed, AMP); o = OrbitHP(c.r0, R, Nx, Nt, holes, handles, p)
    u = o.solve(A); q = o.used; mR = u[o.top].max(); k = np.arange(1, 150); th = np.linspace(0, np.pi, 721)
    gam = o.a[:149]*(np.sin(k*np.pi/2)-1j*np.cos(k*np.pi/2)); Z = 2*np.exp(1j*(np.pi/2-th)); zb = 2*R*np.cos(th)+(gam[None]*Z[:, None]**(-k[None].astype(float))).sum(1).imag
    oo = o.o; oo.a, oo.R = o.a, R; nm = len(o.a)
    vals = dict(mx=u[q].max()/(np.pi*R), exc=u[q].max()/mR-1, neg=min(0., u[q].min())/u[q].max(), zb=np.abs(zb).max()/R, flux=-o.reac[o.dirn & o.used].sum()/R)
    raw = [oo.zeros_outside(nm, rr, 16001) for rr in (1.005, 1.01, 1.02, 1.05, 1.1, 1.2)]
    y = np.linspace(0, 1, 2*p+3); B, _ = lagrange(o.xi, y); U = u[o.ids].reshape(-1, p+1, p+1); V = np.einsum('ai,eij,bj->eab', B, U, B)
    mfine = V.max(); mfR = V[np.isclose(o.cx, o.x[-2])][:, -1].max()
    cmp = ''
    if p == 6:
        saved = [float(r['max/(pi R)']), float(r['excess']), float(r['min/max']), float(r['zbar^e/R']), float(r['flux/R'])]; new = [vals['mx'], vals['exc'], vals['neg'], vals['zb'], vals['flux']]
        fm = ("%.5f", "%.2e", "%.2e", "%.4f", "%.4f"); cmp = 'same' if all(float(f % n) == s for f, n, s in zip(fm, new, saved)) else 'DIFF ' + str([(f % n, s) for f, n, s in zip(fm, new, saved) if float(f % n) != s])
    print(f"{seed} {kind} p {p} raw {[z for z, _ in raw]} min|D| {raw[0][1]:.4f} excess nodes {vals['exc']:.1e} fine {mfine/mfR-1:.1e} min nodes {vals['neg']:.1e} fine {V.min()/mfine:.1e} saved-row: {cmp or '-'} {time.time()-t0:.0f}s", flush=True)

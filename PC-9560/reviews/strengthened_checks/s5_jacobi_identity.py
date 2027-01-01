"""Exact test of (4.6)-(4.7) with NON-constant phi, R<0, S mean convex, boundary angle gamma (cos gamma=-lambda):
for a smooth family Sigma_a of capillary minimal discs (prices lambda(a)), the normal speed phi* satisfies
      Q(phi*) = -(d lambda/da) (ds/da),        ds/da = +-(1/sin gamma) oint phi*,
because P_lambda(Sigma_{a+h}) is stationary for every a.  Q is computed from the right side of (4.7) (J_V with K_V, k_g, then R, |A|^2, H_S terms).
Metric psi^4 delta on {z>=0}, psi = 1+exp(-k|x-p|)/|x-p| (as in s4)."""
import numpy as np
from numpy.polynomial import polynomial as P
def run(k, bfrac, tops, nst=2000):
    psi0 = lambda r: 1 + np.exp(-k * r) / r
    rr = np.exp(np.linspace(np.log(1e-3), np.log(5), 40001)); rn = rr[np.argmin(rr * psi0(rr) ** 2)]
    b = bfrac * rn
    def pg(rho, z):
        r = np.sqrt(rho * rho + (z - b) ** 2); e = np.exp(-k * r); f = -e * (k * r + 1) / r ** 2
        return 1 + e / r, f * rho / r, f * (z - b) / r
    def f(y, ln):          # y=(rho,z,th), parameter tau in (0,1), Euclidean length ln
        rho, z, th = y; p, gr, gz = pg(rho, z); dn = (-gr * np.sin(th) + gz * np.cos(th)) / p
        thp = np.where(rho > 1e-12, -np.sin(th) / np.maximum(rho, 1e-12) + 4 * dn, 2 * dn)
        return ln * np.array([np.cos(th), np.sin(th), thp])
    def path(z0, ln, n):
        y = np.array([0.0 * z0, z0, 0.0 * z0]); out = [y]; h = 1.0 / n
        for _ in range(n):
            k1 = f(y, ln); k2 = f(y + h/2*k1, ln); k3 = f(y + h/2*k2, ln); k4 = f(y + h*k3, ln); y = y + h/6*(k1+2*k2+2*k3+k4); out.append(y)
        return np.array(out)          # (n+1,3,m)
    res = []
    for top in tops:
        z0 = b + rn * top; e = 2e-3 * rn
        zz = z0 + e * np.array([-2., -1., 0., 1., 2.])
        ln = np.full(5, 1.5 * rn)
        for _ in range(25):          # Newton for the length at which z=0
            y = path(zz, ln, 400)[-1]; ln = np.clip(ln - y[1] / np.sin(y[2]), 0.05 * rn, 8 * rn)
            if np.max(np.abs(y[1])) < 1e-13: break
        Y = path(zz, ln, nst); y = Y[-1]
        if np.max(np.abs(y[1])) > 1e-8 or np.any(np.sin(y[2]) > 0): continue
        lam = -np.cos(y[2]); D = lambda v: (v[0] - 8*v[1] + 8*v[3] - v[4]) / (12 * e)
        # areas in S
        def SS(x):
            t, w = np.polynomial.legendre.leggauss(400); t = (t + 1) / 2 * x; return np.sum(w / 2 * x * 2 * np.pi * t * pg(t, 0.0)[0] ** 4)
        s = np.array([SS(x) for x in y[0]]); dlam, ds = D(lam), D(s)
        rho, z, th = Y[:, 0, 2], Y[:, 1, 2], Y[:, 2, 2]; p, gr, gz = pg(rho, z)
        X = np.stack([D(Y[:, 0].T), D(Y[:, 1].T)])                    # variation field
        phi = p ** 2 * (-np.sin(th) * X[0] + np.cos(th) * X[1])       # g-normal component (outward from E)
        tau = np.linspace(0, 1, nst + 1); h = tau[1]
        d = lambda v: np.gradient(v, h, edge_order=2)
        L = rho * p ** 2; sp = ln[2] * p ** 2                          # sp = ds_g/dtau
        phis = d(phi) / sp; Ls = d(L) / sp
        dn = (-gr * np.sin(th) + gz * np.cos(th)) / p
        kap = np.where(rho > 1e-12, -np.sin(th) / np.maximum(rho, 1e-12) + 2 * dn, 0) / p ** 2; kap[0] = kap[1]
        R = -8 * k * k * (p - 1) / p ** 5
        w = np.ones(nst + 1); w[1:-1:2] = 4; w[2:-1:2] = 2; w *= h / 3
        J = 2 * np.pi * phi[0] ** 2 + 2 * np.pi * np.sum(w * (L * phis ** 2 + 2 * Ls * phi * phis) * sp)   # = int |grad phi|^2+K phi^2 + oint k_g phi^2
        curv = -0.5 * np.sum(w * 2 * np.pi * L * sp * (R + 2 * kap ** 2) * phi ** 2)
        sg = np.sqrt(1 - lam[2] ** 2); l = 2 * np.pi * L[-1]; H = 4 * gz[-1] / p[-1] ** 3
        bd = H * l * phi[-1] ** 2 / sg
        Q = J + curv + bd
        res.append((k, bfrac, top, lam[2], J, curv, bd, Q, -dlam * ds, abs(ds) - l * abs(phi[-1]) / sg))
    return res
mx = 0; mr = 0; n = 0
print('   k  b/r_n  top  lambda      J_V       curvature    boundary      Q from (4.7)   -lambda\' s\'    rel.err   rel.err of ds formula')
for k in (0.0, 1.0, 3.0):
    for bf in (0.2, 0.5):
        for r in run(k, bf, (0.95, 1.02, 1.1)):
            scale = abs(r[4]) + abs(r[5]) + abs(r[6]); err = abs(r[7] - r[8]) / scale
            e2 = abs(r[9]) / (abs(r[9]) + scale); mx = max(mx, err); mr = max(mr, e2); n += 1
            print(f'{r[0]:5.1f} {r[1]:5.2f} {r[2]:5.2f} {r[3]:7.3f} {r[4]:12.4f} {r[5]:12.4f} {r[6]:12.4f} {r[7]:14.5f} {r[8]:14.5f}   {err:.1e}   {e2:.1e}')
print('n =', n, ' max relative error Q:', mx, ' ds:', mr)

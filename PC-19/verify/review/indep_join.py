"""Independent numerical (non-rigorous) search for the run's three-factor horizons (J1).

Einstein metric dt^2 + A^2 g_{S^k} + b^2 g_{S^d} + c^2 g_{S^2}, Ric = lam g, lam = k+d+2,
on S^{k+d+1} x S^2: S^d collapses at t=0 (A(0)=As, c(0)=p small), S^k collapses at t=L
(b(L)=bo, c(L)=co).  Both caps are integrated in proper distance from series starts to their
slice of zero mean curvature; the four section data are matched by Newton in (As, bo, co)
at fixed p, and the remaining residual in p is solved by bisection.  The base metric
dt^2 + A^2 g_k + b^2 g_d is then tested for local conformal flatness through the Schouten-free
sectional-curvature combination W4 = K_0i + K_jj' - K_0j - K_ij'.
"""
import math
import sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve


def cap(dims, coll, z0, lam, t0scale):
    """dims: factor dimensions; coll: index of the collapsing factor; z0: values of the other radii."""
    e = dims[coll]
    r = {}
    for j, dj in enumerate(dims):
        if j != coll:
            r[j] = ((dj - 1) / z0[j] ** 2 - lam) / (2 * (1 + e))
    z3 = -(lam + 2 * sum(dims[j] * r[j] for j in r)) / (6 * e)
    t0 = 1e-4 * t0scale
    lz, h = [], []
    for j, dj in enumerate(dims):
        if j == coll:
            z = t0 + z3 * t0**3; dz = 1 + 3 * z3 * t0**2
        else:
            z = z0[j] * (1 + r[j] * t0**2); dz = z0[j] * 2 * r[j] * t0
        lz.append(math.log(z)); h.append(dz / z)

    def rhs(t, s):
        n = len(dims)
        lz, h = s[:n], s[n:]
        H = sum(dj * hj for dj, hj in zip(dims, h))
        return list(h) + [(dj - 1) * math.exp(-2 * min(max(l, -300), 300)) - lam - H * hj
                          for dj, l, hj in zip(dims, lz, h)]

    def centre(t, s):
        n = len(dims)
        return sum(dj * hj for dj, hj in zip(dims, s[n:]))
    centre.terminal = True; centre.direction = -1
    sol = solve_ivp(rhs, (t0, 20.0), lz + h, method='DOP853', rtol=1e-12, atol=1e-14,
                    events=[centre], first_step=1e-3 * t0)
    assert sol.status == 1, sol.message
    return np.array(sol.y_events[0][0]), sol.t_events[0][0]


def sections(k, d, As, p, bo, co):
    lam = k + d + 2.0
    dims = [k, d, 2]
    L, tL = cap(dims, 1, {0: As, 2: p}, lam, p)      # S^d collapses (index 1)
    R, tR = cap(dims, 0, {1: bo, 2: co}, lam, 1.0)   # S^k collapses (index 0)
    return L, R, tL + tR


def radius_residual(u, k, d, p):
    As, bo, co = np.exp(u)
    L, R, _ = sections(k, d, As, p, bo, co)
    return L[:3] - R[:3]


def solve_at(k, d, p, guess):
    u, info, ier, msg = fsolve(radius_residual, np.log(guess), args=(k, d, p), full_output=True, xtol=1e-13)
    As, bo, co = np.exp(u)
    L, R, length = sections(k, d, As, p, bo, co)
    return (As, bo, co), L, R, length, ier


def weyl4(k, d, L):
    """W4 at the zero-mean-curvature slice of the base dt^2 + A^2 g_k + b^2 g_d (lam = k+d+2)."""
    lam = k + d + 2.0
    lA, lb, lc, hA, hb, hc = L
    A, b = math.exp(lA), math.exp(lb)
    H = k * hA + d * hb + 2 * hc
    # z''/z = h' + h^2 with h' from the tangential equations
    App = (k - 1) / A**2 - lam - H * hA + hA**2
    bpp = (d - 1) / b**2 - lam - H * hb + hb**2
    K0i, K0j = -App, -bpp
    Kjj = (1 - (b * hb) ** 2) / b**2
    Kij = -hA * hb
    return K0i + Kjj - K0j - Kij


def main():
    k, d = int(sys.argv[1]), int(sys.argv[2])
    emin, emax, npts = float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
    v = d + 1.0
    guess = np.array([1.0, math.sqrt((d - 1) / v), 1 / math.sqrt(v)])
    es = np.linspace(emin, emax, npts)
    vals = []
    for e in es:
        p = 2.0**-e
        g, L, R, length, ier = solve_at(k, d, p, guess)
        if ier == 1:
            guess = np.array(g)
        vals.append((e, L[3] + R[3], ier, g))
    found = []
    for (e1, f1, i1, g1), (e2, f2, i2, g2) in zip(vals, vals[1:]):
        if i1 == 1 and i2 == 1 and f1 * f2 < 0:
            lo, hi, flo, gg = e1, e2, f1, np.array(g1)
            for _ in range(45):
                mid = 0.5 * (lo + hi)
                g, L, R, length, ier = solve_at(k, d, 2.0**-mid, gg)
                fm = L[3] + R[3]
                if fm * flo <= 0:
                    hi = mid
                else:
                    lo, flo, gg = mid, fm, np.array(g)
            p = 2.0**-(0.5 * (lo + hi))
            g, L, R, length, ier = solve_at(k, d, p, gg)
            mism = np.max(np.abs(np.concatenate([L[:3] - R[:3], L[3:] + R[3:]])))
            found.append((p, g, mism, weyl4(k, d, L)))
    print(f'(k,d)=({k},{d}) horizon S^{k+d+1}: {len(found)} closed matches for 2^-{emax}<=p<=2^-{emin}')
    for p, g, mism, w in found:
        print(f'  p={p:.10g} A*={g[0]:.10f} b_o={g[1]:.8f} c_o={g[2]:.8f} full 6-component mismatch={mism:.2e} W4(centre)={w:.4f}')
    if len(found) > 1:
        ps = [f[0] for f in found]
        print('  successive ratios', [ps[i + 1] / ps[i] for i in range(len(ps) - 1)],
              'predicted (J2)', math.exp(-2 * math.pi / math.sqrt((d + 1) * (7 - d))))


if __name__ == '__main__':
    main()

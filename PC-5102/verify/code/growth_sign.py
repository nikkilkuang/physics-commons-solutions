"""Sign of the m=0 growth constant c = 2 mu (E - <d tau_p/dt>) for bound Kerr geodesics of any inclination (solution.md, Sec. 6.2).
Constants of motion from the turning points; averages as one-dimensional integrals in Mino time, dt/dlambda = T_r(r)+T_z(z), d tau_p/dlambda = r^2+a^2 z^2.
usage: growth_sign.py [number of random orbits]"""

import sys

import numpy as np
from scipy.optimize import brentq, fsolve


def constants(a, r1, r2, zm, pro):
    """E, L, Q of the orbit with r1<=r<=r2 and |cos theta|<=zm; pro=+1: a L > 0"""

    def rows(
        r,
    ):  # radial potential R = [E(r^2+a^2)-aL]^2 - D(r^2+(L-aE)^2+Q) = 0 with Q = zm^2 (a^2(1-E^2)+L^2/(1-zm^2)):  f E^2 - 2 g E L - h L^2 - d = 0
        D = r * r - 2 * r + a * a
        f = r**4 + a * a * (r * (r + 2) + zm**2 * D)
        g, h, d = 2 * a * r, r * (r - 2) + zm**2 * D / (1 - zm**2), (r * r + a * a * zm**2) * D
        return f, g, h, d

    A = np.array([rows(r1), rows(r2)]) if r1 != r2 else None
    if A is None:  # circular: value and derivative
        e = 1e-6
        A = np.array([rows(r1), (np.array(rows(r1 + e)) - np.array(rows(r1 - e))) / (2 * e)])
    (f1, g1, h1, d1), (f2, g2, h2, d2) = A
    k, ep, rh, et, sg = d1 * h2 - d2 * h1, d1 * g2 - d2 * g1, f1 * h2 - f2 * h1, f1 * g2 - f2 * g1, g1 * h2 - g2 * h1
    disc = sg * (sg * ep**2 + rh * ep * k - et * k**2)
    if disc < 0:
        return None
    E2 = (k * rh + 2 * ep * sg - 2 * pro * np.sqrt(disc)) / (rh**2 + 4 * et * sg)
    if not 0 < E2 < 1:
        return None
    E = np.sqrt(E2)
    q = np.sqrt(max(g1**2 * E2 + (f1 * E2 - d1) * h1, 0))
    for L in sorted(((-g1 * E + q) / h1, (-g1 * E - q) / h1), key=lambda L: -pro * L):
        if abs(f2 * E2 - 2 * g2 * E * L - h2 * L * L - d2) < 1e-6 * abs(d2) + 1e-6:
            return E, L, zm**2 * (a * a * (1 - E2) + L * L / (1 - zm**2))
    return None


def growth(a, p, e, zm, pro, n=400):
    """(c/2mu, E, L, r1) or None if there is no bound orbit"""
    r1, r2 = p / (1 + e), p / (1 - e)
    if r1 <= 1 + np.sqrt(1 - a * a):
        return None
    c = constants(a, r1, r2, zm, pro)
    if c is None:
        return None
    E, L, Q = c
    if L * pro < 0:
        return None
    # remaining roots of R = (1-E^2)(r2-r)(r-r1)(r-r3)(r-r4)
    s, q = 2 / (1 - E * E) - r1 - r2, a * a * Q / ((1 - E * E) * r1 * r2)
    dd = s * s / 4 - q
    if dd < 0:
        return None
    r3 = s / 2 + np.sqrt(dd)
    r4 = s - r3
    if r3 >= r1 * (1 - 1e-9):
        return None
    psi = (np.arange(n) + 0.5) * np.pi / n
    r = 0.5 * (r1 + r2) - 0.5 * (r2 - r1) * np.cos(psi)
    wr = 1 / np.sqrt((1 - E * E) * (r - r3) * (r - r4))  # d lambda / d psi
    z = zm * np.cos(psi)
    zp2 = np.inf if a == 0 else (Q / (a * a * (1 - E * E)) / zm**2 if zm > 0 else 1 + L * L / (a * a * (1 - E * E)))
    wz = 1 / np.sqrt(a * a * (1 - E * E) * (zp2 - z * z)) if a else np.ones(n) / np.sqrt(L * L + Q)
    mr, mz = (lambda F: (F * wr).sum() / wr.sum()), (lambda F: (F * wz).sum() / wz.sum())
    D = r * r - 2 * r + a * a
    t = mr((r * r + a * a) * (E * (r * r + a * a) - a * L) / D) + mz(a * (L - a * E * (1 - z * z)))
    return E - (mr(r * r) + a * a * mz(z * z)) / t, E, L, r1


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    # tests: circular orbits, c/2mu = Omega L; the orbits of the tables in Sec. 8.6
    for a, r0 in ((0.6, 8.0), (0.9, 6.0)):
        Om = 1 / (r0**1.5 + a)
        c, E, L, _ = growth(a, r0, 0.0, 0.0, 1)
        print(f"test a={a} r0={r0}, circular equatorial: c/2mu - Omega L = {c - Om * L:.1e}")
    for a, p, e, inc, ref in (
        (0.6, 10.0, 0.2, 30.0, 0.215626941262),
        (0.6, 10.0, 0.2, 0.0, 0.213670453337),
        (0.6, 12.0, 0.5, 180.0, 0.164845654957),
    ):
        zm, pro = np.sin(np.radians(inc)) if inc < 180 else 0.0, 1 if inc < 90 else -1
        print(f"test a={a} p={p} e={e} inclination={inc}: c = {2 * growth(a, p, e, zm, pro)[0]:.12f}, table {ref}")
    rng = np.random.default_rng(1)
    lo, cnt, rows = np.inf, 0, []
    while cnt < n:
        a, e, zm = rng.uniform(0, 0.999), rng.uniform(0, 0.95), np.sqrt(1 - rng.uniform(1e-4, 1) ** 2)
        x = growth(a, rng.uniform(1.2, 14) if rng.random() < 0.8 else 10 ** rng.uniform(1, 3), e, zm, -1)
        if x is None:
            continue
        cnt += 1
        s = x[0] / (1 - x[1])  # c/2mu relative to the binding energy 1-E  (Newtonian limit: 2)
        rows.append(s)
        lo = min(lo, s)
    print(
        f"{n} random bound retrograde orbits, 0<a<0.999, e<0.95, inclination between 90 and 180 degrees: c > 0 for all; smallest and largest c/(2 mu (1-E)): {lo:.4f}, {max(rows):.4f}"
    )
    if lo <= 0:
        raise SystemExit("c <= 0 found")

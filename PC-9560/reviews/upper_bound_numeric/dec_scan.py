#!/usr/bin/env python3
"""Strict DEC of the exact data (g~,K~): normalised margin (mu-|J|)/(r^2 s^-7/2), minimised over 66 radii in [1,1e6] x 40 directions.
For every delta the largest tested r with positive margin (numerical r_delta) and the mass ratio are listed.
usage: python3 dec_scan.py seed ratio|vac      (about 1 minute, at most 8 processes)"""
import sys, time
from run_test import *

def job(arg):
    seed, ratio, delta, r = arg
    D = LocalData(seed, ratio if ratio else 1.0, vacuum=(ratio is None)); X = Exterior(D, delta)
    d, S, pts, inv, s = points(40, 11)
    # extra radii inside the thin shell where zeta_delta varies
    ex = np.linspace(X.da, X.db, 13)[1:-1]; pts = np.concatenate([pts, (ex[:, None, None] * d[None]).reshape(-1, 3)]); inv = np.concatenate([inv, np.tile(np.arange(len(d)), len(ex))])
    Q = X.linear(pts); s = Q["s"].v; g, K, _ = X.corrected(r, Q, d, inv); mu, J, Jn = constraints(g, K)
    q = (mu / (16 * PI) - Jn / (8 * PI)) / (r ** 2 * s ** -3.5); k = int(np.argmin(q))
    H = mean_curvature(g, Q["s"]).v; nu, _ = normal(g, Q["s"]); gi = inv3(g)
    p = sum(gi[i][j].v * K[i][j].v for i in R3 for j in R3) - sum(K[i][j].v * nu[i].v * nu[j].v for i in R3 for j in R3)
    return delta, r, q[k], s[k], np.min(q[s <= 1 + 1e-12]), np.min(q[s >= 1.5]), np.min((H - np.abs(p)) * s / 2), np.sqrt(X.Ed ** 2 - X.Pd @ X.Pd) / V0, np.sqrt(max(D.a ** 2 - D.b @ D.b, 0))

if __name__ == "__main__":
    t0 = time.time(); seed = int(sys.argv[1]); ratio = None if sys.argv[2] == "vac" else float(sys.argv[2])
    dl = [0.2, 0.05, 0.0125, 0.003125]; rl = [2.0 ** -k for k in (5, 8, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20)]
    with Pool(8) as p: T = p.map(job, [(seed, ratio, dd, r) for dd in dl for r in rl], chunksize=1)
    print(f"seed {seed}, |J|/mu = {sys.argv[2]}")
    for dd in dl:
        L = [t for t in T if t[0] == dd]; ok = [t for t in L if t[2] > 0]; thr = max(t[1] for t in ok) if ok else np.nan
        print("delta %.6f: DEC strictly satisfied for all tested r <= %.2e (r_delta/delta = %.3f); all smaller r ok: %s; m(X)/(V r^3) = %.6f, sqrt(mu^2-|J|^2) = %.6f"
              % (dd, thr, thr / dd, all(t[2] > 0 for t in L if t[1] <= thr), L[0][7], L[0][8]))
        for t in L[::3]: print("     r=%.2e  min margin %10.5f at s=%-8.4g  on s=1: %9.5f   for s>=3/2: %9.6f   foliation %.4f" % (t[1], t[2], t[3], t[4], t[5], t[6]))
    print("time %.1f s" % (time.time() - t0))

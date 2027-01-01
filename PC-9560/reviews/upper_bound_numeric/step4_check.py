#!/usr/bin/env python3
"""Step 4 on random closed surfaces S = {s = rho(n)} in the exact exterior (g~,K~):
 (A) at the maximum point z of s on S:  H_S(z) >= H_{S_s0}(z) > |tr K~|(z) and tr_S K~(z) = tr_{S_s0} K~(z)   (normal on the grad s side);
 (B) outer-minimising: |S| >= |S_1| + int_F H_{S_s} dV, F = {1 < s < rho}; also for surfaces that coincide with S_1 on an open set.
usage: python3 step4_check.py      (< 1 minute, at most 8 processes)"""
import time
from run_test import *
CASES = [(1, 0.7, 0.2, 0.05), (2, 1.0, 0.2, 0.03), (4, 0.9, 0.05, 0.05), (103, 1.0, 0.02, 0.04)]
def data(X, r, pts):
    s = np.linalg.norm(pts, axis=1); Q = X.linear(pts); g, K, _ = X.corrected(r, Q, pts / s[:, None], np.arange(len(pts))); return Q, g, K
def cubic(c, n):              # random cubic polynomial in n; n: list of arrays or of jets
    return (sum(n[i] * n[j] * float(c[0][i, j]) for i in R3 for j in R3) + sum(n[i] * float(c[1][i]) for i in R3)
            + sum(n[i] * n[j] * n[k] * float(c[2][i, j, k]) for i in R3 for j in R3 for k in R3))
def on_sphere(c, q, N):       # jets of f(y/|y|) at the points q of the unit sphere
    y = [Jet.var(q[:, i].copy(), i, N, 3) for i in R3]; si = (y[0] * y[0] + y[1] * y[1] + y[2] * y[2]).power(-0.5); return cubic(c, [t * si for t in y])
def surface(rng):             # rho = rho0 (1 + amp f) with 1 <= min rho (on a grid); returns also the exact maximum point
    c = (rng.normal(size=(3, 3)), rng.normal(size=3), rng.normal(size=(3, 3, 3))); g = rng.normal(size=(4000, 3)); g /= np.linalg.norm(g, axis=1)[:, None]
    v = cubic(c, list(g.T)); amp = 0.25 / np.max(np.abs(v)); rho0 = rng.uniform(1.0, 2.2) / 0.75; n = g[np.argmax(v)]
    for _ in range(8):        # Newton iteration for the critical point of f on S^2
        f = on_sphere(c, n[None], 2); gr = np.array([f.d(i).v[0] for i in R3]); He = np.array([[f.d(i).d(j).v[0] for j in R3] for i in R3])
        T = np.linalg.svd(n[None])[2][1:]; n = n - T.T @ np.linalg.solve(T @ He @ T.T, T @ gr); n /= np.linalg.norm(n)
    return c, amp, rho0, n, np.linalg.norm(gr), float(cubic(c, list(n))) >= np.max(v) - 1e-12
def partA(k):
    seed, ratio, delta, r = CASES[k]; X = Exterior(LocalData(seed, ratio), delta); rng = np.random.default_rng(1000 + k); S = [surface(rng) for _ in range(40)]
    Z = np.array([n * rho0 * (1 + amp * cubic(c, list(n))) for c, amp, rho0, n, _, _ in S]); Q, g, K = data(X, r, Z); gi = inv3(g)
    tr = lambda nu: sum(gi[i][j].v * K[i][j].v for i in R3 for j in R3) - sum(K[i][j].v * nu[i].v * nu[j].v for i in R3 for j in R3)
    Hs, ps = mean_curvature(g, Q["s"]).v, tr(normal(g, Q["s"])[0]); n = Q["n"]
    C = [np.array([S[m][0][q] for m in range(len(S))]) for q in R3]; amp = np.array([t[1] for t in S]); rho0 = np.array([t[2] for t in S])
    f = (sum(n[i] * n[j] * C[0][:, i, j] for i in R3 for j in R3) + sum(n[i] * C[1][:, i] for i in R3) + sum(n[i] * n[j] * n[l] * C[2][:, i, j, l] for i in R3 for j in R3 for l in R3))
    F = Q["s"] - (f * amp + 1.0) * rho0; HS, pS = mean_curvature(g, F).v, tr(normal(g, F)[0])
    return np.min(HS - Hs), np.min(Hs - np.abs(ps)), np.min(HS - np.abs(pS)), np.max(np.abs(pS - ps)), max(t[4] for t in S), all(t[5] for t in S), Q["s"].v.min(), Q["s"].v.max()
def partB(arg):
    k, m = arg; seed, ratio, delta, r = CASES[k]; X = Exterior(LocalData(seed, ratio), delta); rng = np.random.default_rng(2000 + 10 * k + m)
    q, w = sphere_quad(12, 24); x, gw = np.polynomial.legendre.leggauss(8); c, amp, rho0, _, _, _ = surface(rng); f = on_sphere(c, q, 1); df = np.array([f.d(i).v for i in R3])
    if m % 2: t = np.maximum(f.v - np.median(f.v), 0); e = 0.4 / np.max(t) ** 3; rh = 1 + e * t ** 3; gr = 3 * e * t ** 2 * df / rh     # S = S_1 on half of the nodes
    else: rh = rho0 * (1 + amp * f.v); gr = rho0 * amp * df / rh
    def area(rh, gr):          # gr = Cartesian gradient of rho(y/|y|) at y = rho n
        _, g, _ = data(X, r, rh[:, None] * q); gi = inv3(g); dF = q.T - gr
        return np.sum(w * np.sqrt(det3(g).v * sum(gi[i][j].v * dF[i] * dF[j] for i in R3 for j in R3)) * rh ** 2)
    A1, A = area(np.ones(len(q)), 0 * q.T), area(rh, gr); sg = 1 + (rh[:, None] - 1) * (x + 1) / 2; Q, g, _ = data(X, r, (sg[..., None] * q[:, None, :]).reshape(-1, 3))
    dV = (np.sqrt(det3(g).v) * mean_curvature(g, Q["s"]).v).reshape(sg.shape) * sg ** 2; I = np.sum(w * (rh - 1) / 2 * (dV @ gw)); return k, m, A1, A, I
if __name__ == "__main__":
    t0 = time.time()
    with Pool(8) as p: a = p.map_async(partA, range(len(CASES)), chunksize=1); b = p.map(partB, [(k, m) for k in range(len(CASES)) for m in range(6)], chunksize=1); a = a.get()
    print("(A) 40 random surfaces per data set; z = maximum point of s on S (|grad| at z after Newton <= %.0e, global maximum on the grid: %s)" % (max(t[4] for t in a), all(t[5] for t in a)))
    for (seed, ra, d, r), t in zip(CASES, a): print("    seed %3d |J|/mu %.2f r %.2f: s0 in [%.2f,%.2f], min[H_S-H_s0] = %.4f, min[H_s0-|tr K|] = %.4f, min[H_S-|tr_S K|] = %.4f, max|tr_S K-tr_s0 K| = %.0e" % (seed, ra, r, t[6], t[7], t[0], t[1], t[2], t[3]))
    print("(B) |S| - |S_1| - int_F H dV  (must be >= 0)")
    for k, m, A1, A, I in b: print("    seed %3d  %-28s |S_1| = %.6f  |S| = %.6f  int_F H = %.6f  difference = %.2e" % (CASES[k][0], "S = S_1 on an open set" if m % 2 else "generic S", A1, A, I, A - A1 - I))
    print("time %.1f s" % (time.time() - t0))

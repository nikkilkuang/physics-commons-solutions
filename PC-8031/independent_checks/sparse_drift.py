"""Reviewer's independent end-to-end check of PC-8031 §§2-5 with NONZERO drift.

Written from solution.md only; imports nothing from the run.  A trial program
(any smooth bounded F and constant drift gamma>0 on [q,T]) is evaluated two ways:
  (a) on actual random signed CSP_f(alpha) instances (directed clause messages,
      cavity field, one-step-delayed driver, Euler/bridge substeps, soft score);
  (b) by Monte Carlo on the Gaussian state evolution (7), with the score
      predicted by (10): E[(H + Z^g) g].
Predicates: 3-SAT (b1=3/64, eta=3t^2/64+t^3/64) and MAJ3 (b1=3/16, eta=t^3/16,
eta''(0)=0).
"""
import argparse
import itertools
import json
import math
import sys
import time

import numpy as np

PRED = {
    # Fourier coefficients of f(e_1 x_1, ..., e_r x_r) in the literal variables
    "3sat": {(): 7 / 8, (0,): 1 / 8, (1,): 1 / 8, (2,): 1 / 8,
             (0, 1): -1 / 8, (0, 2): -1 / 8, (1, 2): -1 / 8, (0, 1, 2): 1 / 8},
    "maj3": {(): 1 / 2, (0,): 1 / 4, (1,): 1 / 4, (2,): 1 / 4, (0, 1, 2): -1 / 4},
}


def truth(pred, y):
    """Boolean predicate on literal values y in {-1,1}^3 (independent of the Fourier table)."""
    if pred == "3sat":
        return float(max(y) == 1)
    return float(sum(y) > 0)


def weights(coef):
    b = np.zeros(4)
    for s, c in coef.items():
        b[len(s)] += c * c
    return b


class Program:
    """The scalar finite program of §§3 and 5 (shared definition of the algorithm)."""

    def __init__(self, b, q, T, K, J, L, gamma):
        self.b, self.q, self.T, self.K, self.J, self.L, self.gamma = b, q, T, K, J, L, gamma
        self.s = lambda t: sum(p * b[p] * t ** (p - 1) for p in range(2, 4))
        self.s1 = self.s(1.0)
        self.Delta = (self.s(T) - self.s(q)) / J

    def tau(self, v):
        b = self.b  # invert s(t) = 2 b2 t + 3 b3 t^2 on [0, 1]
        if b[3] == 0:
            return v / (2 * b[2])
        a2, a1 = 3 * b[3], 2 * b[2]
        return (-a1 + math.sqrt(a1 * a1 + 4 * a2 * v)) / (2 * a2)

    def F(self, t, x):
        # trial smooth bounded "Parisi gradient"; not the PDE solution
        return np.tanh(x / math.sqrt(self.s1 - self.s(t) + 0.02))


def run_program(P, field, marks, query, record, ex=lambda a: a):
    """Run the program at a set of sites.  `query(inputs)` returns replies at the same sites.
    marks: dict of per-vertex Gaussian marks; ex() expands a vertex array to the sites."""
    w = ex(marks["seed"]) * math.sqrt(P.s(P.q))
    m_prev = None
    for k in range(P.K):
        m = P.F(P.q, field + w)
        w = query(m)  # w^{k+1}
        m_prev = m
    B_prev = w  # B_0
    x = field + B_prev
    d = ex(marks["D"]) * math.sqrt(P.Delta)
    hL = P.Delta / P.L
    B_list = [B_prev]
    for j in range(1, P.J + 1):
        zv = marks["zeta"][j - 1] * math.sqrt(hL)  # shape (L, vertices)
        zbar = ex(zv.mean(axis=0))
        v0 = P.s(P.q) + (j - 1) * P.Delta
        for ell in range(P.L):
            v = v0 + ell * hL
            x = x + hL * P.gamma * P.F(P.tau(v), x) + ex(zv[ell]) - zbar + d / P.L
        N = P.F(P.tau(P.s(P.q) + j * P.Delta), x)
        if j < P.J:
            B = query(N)
            d = B - B_list[-1]
            B_list.append(B)
    record["g"] = N
    return N


def gaussian_prediction(P, nmc, rng):
    """Monte Carlo of the alpha->infinity state evolution (7) and the score identity (10)."""
    b1 = P.b[1]
    eta_p = lambda rho: sum(p * P.b[p] * rho ** (p - 1) for p in range(2, 4))
    H = rng.normal(0, math.sqrt(b1), nmc)
    marks = {"seed": rng.normal(size=nmc), "D": rng.normal(size=nmc),
             "zeta": rng.normal(size=(P.J, P.L, nmc))}
    inputs, Lrows, xis = [], [], []

    def query(A):
        # new Gaussian reply with Cov(Z^d, Z^e) = eta'(E[A^d A^e])
        inputs.append(A)
        d = len(inputs) - 1
        c = np.array([eta_p(np.mean(A * inputs[e])) for e in range(d + 1)])
        Lmat = np.zeros((d + 1, d + 1))
        for i, row in enumerate(Lrows):
            Lmat[i, :len(row)] = row
        row = np.zeros(d + 1)
        for e in range(d):
            row[e] = (c[e] - Lmat[e, :e] @ row[:e]) / Lmat[e, e] if Lmat[e, e] > 1e-12 else 0.0
        row[d] = math.sqrt(max(c[d] - row[:d] @ row[:d], 0.0))
        Lrows.append(row)
        xis.append(rng.normal(size=nmc))
        return sum(row[e] * xis[e] for e in range(d + 1))

    rec = {}
    g = run_program(P, H, marks, query, rec)
    Zg = query(g)
    eH, eZ = np.mean(H * g), np.mean(Zg * g)
    se = np.std((H + Zg) * g) / math.sqrt(nmc)
    return {"pred": eH + eZ, "pred_se": se, "E_Hg": eH, "E_Zg_g": eZ, "E_g2": float(np.mean(g * g))}


def make_graph(n, alpha, rng):
    m = int(alpha * n)
    var = rng.integers(0, n, size=(m, 3))
    sgn = rng.integers(0, 2, size=(m, 3)) * 2 - 1
    return var, sgn


def graph_run(P, coef, pred, n, alpha, rng):
    var, sgn = make_graph(n, alpha, rng)
    m = len(var)
    keep = (var[:, 0] != var[:, 1]) & (var[:, 0] != var[:, 2]) & (var[:, 1] != var[:, 2])
    kv, ks = var[keep], sgn[keep]
    mk = len(kv)
    sc = 1 / math.sqrt(alpha)
    mixed = [(s, c) for s, c in coef.items() if len(s) >= 2]

    def to_sites(node_vals, inc_vals):
        return np.concatenate([node_vals, inc_vals.ravel()])

    def node_and_cavity(contrib):  # contrib shape (mk,3)
        node = np.bincount(kv.ravel(), weights=contrib.ravel(), minlength=n)
        return to_sites(node, node[kv] - contrib)

    lin = np.array([coef.get((j,), 0.0) for j in range(3)])
    field = node_and_cavity(sc * ks * lin)

    def query(A):
        Ainc = A[n:].reshape(mk, 3)
        lit = ks * Ainc  # e_k * A_k
        Dm = np.zeros((mk, 3))
        for s, c in mixed:
            es = np.prod(ks[:, list(s)], axis=1)
            for j in s:
                prod = np.ones(mk)
                for k in s:
                    if k != j:
                        prod = prod * Ainc[:, k]
                Dm[:, j] += c * es * prod
        return node_and_cavity(sc * Dm)

    # vertex marks expanded to sites (node i, then incidences carrying their vertex's marks)
    site_vertex = np.concatenate([np.arange(n), kv.ravel()])
    seed, D = rng.normal(size=n), rng.normal(size=n)
    zeta = rng.normal(size=(P.J, P.L, n))
    marks = {"seed": seed, "D": D, "zeta": zeta}
    rec = {}
    g_all = run_program(P, field, marks, query, rec, ex=lambda arr: arr[site_vertex])
    g = g_all[:n]
    # exact expected score under independent rounding (handles repeated variables)
    lits = sgn * g[var]
    if pred == "3sat":
        sat = 1 - np.prod((1 - lits) / 2, axis=1)
    else:
        y1, y2, y3 = lits[:, 0], lits[:, 1], lits[:, 2]
        sat = 0.5 + (y1 + y2 + y3) / 4 - y1 * y2 * y3 / 4
    for a in np.flatnonzero(~((var[:, 0] != var[:, 1]) & (var[:, 0] != var[:, 2]) & (var[:, 1] != var[:, 2]))):
        vs = sorted(set(var[a].tolist()))
        tot = 0.0
        for vals in itertools.product([-1, 1], repeat=len(vs)):
            pr = np.prod([(1 + v * g[u]) / 2 for u, v in zip(vs, vals)])
            asg = dict(zip(vs, vals))
            tot += pr * truth(pred, [sgn[a, j] * asg[var[a, j]] for j in range(3)])
        sat[a] = tot
    soft = math.sqrt(alpha) * (sat.mean() - coef[()])
    return {"soft": soft, "field_sq": float(np.mean(field[:n] ** 2)), "g_sq": float(np.mean(g * g))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pred", default="3sat")
    ap.add_argument("--n", type=int, default=8192)
    ap.add_argument("--alphas", default="16,64,256")
    ap.add_argument("--reps", type=int, default=4)
    ap.add_argument("--nmc", type=int, default=2_000_000)
    ap.add_argument("--gamma", type=float, default=3.0)
    ap.add_argument("--K", type=int, default=3)
    ap.add_argument("--J", type=int, default=3)
    ap.add_argument("--L", type=int, default=2)
    ap.add_argument("--q", type=float, default=0.3)
    ap.add_argument("--T", type=float, default=0.8)
    a = ap.parse_args()
    coef = PRED[a.pred]
    b = weights(coef)
    P = Program(b, a.q, a.T, a.K, a.J, a.L, a.gamma)
    rng = np.random.default_rng(20261231)
    t0 = time.time()
    gp = gaussian_prediction(P, a.nmc, rng)
    print(json.dumps({"pred": a.pred, "b": b.tolist(), "args": vars(a), "gaussian": gp}), flush=True)
    for alpha in [int(x) for x in a.alphas.split(",")]:
        rows = [graph_run(P, coef, a.pred, a.n, alpha, np.random.default_rng([7, alpha, r])) for r in range(a.reps)]
        s = np.array([r["soft"] for r in rows])
        print(json.dumps({"alpha": alpha, "soft_mean": s.mean(), "soft_se": s.std(ddof=1) / math.sqrt(len(s)),
                          "field_sq": np.mean([r["field_sq"] for r in rows]),
                          "g_sq": np.mean([r["g_sq"] for r in rows]), "secs": round(time.time() - t0, 1)}),
              flush=True)


if __name__ == "__main__":
    sys.exit(main())

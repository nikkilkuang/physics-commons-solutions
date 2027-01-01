#!/usr/bin/env python3
"""(1) seeds 2 and 3 at smaller r: the r^3 regime of the energy constraint error is reached;
(2) power of the test: deliberately wrong constructions must be detected (observed order 2 instead of 3, or a residual of order 1).
usage: python3 mutation_check.py      (< 1 minute, at most 8 processes)"""
import time
import run_test as R
from run_test import *
def mutated(arg):
    name, seed, ratio, delta, r = arg; E = U.Exterior; keep = (E.h2, E.solve_linear, E.sharp)
    if name == "drop dq(x)dq from h_2": E.h2 = lambda self, y: self.D.g2(y)
    if name in ("drop p_1' (l=3 part of tr K)", "drop toroidal part of omega_1'", "alpha -> 0"):
        def f(self):
            keep[1](self)
            if name[5:8] == "p_1": self.cp[3] = 0 * self.cp[3]
            elif name[:5] == "alpha": self.alpha = 0 * self.alpha
            else: self.cpsi[2] = 0 * self.cpsi[2]
        E.solve_linear = f
    if name == "wrong sign: + df(x)df in g#":
        E.sharp = lambda self, r, Q: ([[(Q["ht"][i][j] + Q["df"][i] * Q["df"][j]) * r ** 2 + (1.0 if i == j else 0.0) for j in R3] for i in R3], keep[2](self, r, Q)[1])
    if name == "u_1 -> 0 (H' not matched)":
        def f2(self): keep[1](self); self.cu = [0 * c for c in self.cu]
        E.solve_linear = f2
    o = one_r((seed, ratio, delta, r)); X = E(LocalData(seed, ratio), delta); w = X.radial(np.array([1e14]), 1)["W"][0].c[0][0, 0] * float(X.H[0][1][0, 0]) / 2 + 8 * PI * delta * 1e-7
    E.h2, E.solve_linear, E.sharp = keep; return name, r, o, abs(w - X.Ed)
if __name__ == "__main__":
    t0 = time.time(); rs = [2.0 ** -k for k in range(11, 17)]
    with Pool(8) as p:
        A = p.map(one_r, [(s, ra, d, r) for s, ra, d in ((2, 1.0, 0.2), (3, None, 0.1)) for r in rs], chunksize=1)
        names = ["none", "drop dq(x)dq from h_2", "wrong sign: + df(x)df in g#", "u_1 -> 0 (H' not matched)", "drop p_1' (l=3 part of tr K)", "drop toroidal part of omega_1'", "alpha -> 0"]
        B = p.map(mutated, [(n, 1, 0.7, 0.2, r) for n in names for r in (2.0 ** -9, 2.0 ** -10)], chunksize=1)
    for k, s in enumerate((2, 3)):
        e = [t["tilde"]["mu"] for t in A[6 * k:6 * k + 6]]; print("seed %d: sup_{s<=2}|16pi mu~ - 16pi r^2 eta|/r^3 at r=2^-11..2^-16: " % s + " ".join("%.1f" % (x / r ** 3) for x, r in zip(e, rs)) + "   orders " + " ".join("%.2f" % np.log2(e[i] / e[i + 1]) for i in range(5)))
    print("%-34s | order (b) gamma    H   trK  omega | order (a) 16pi mu  8pi J | |E_parabolic - E_claimed|" % "mutation (seed 1)")
    for k, n in enumerate(names):
        a, b = B[2 * k], B[2 * k + 1]; o = lambda f: np.log2(f(a[2]) / f(b[2]))
        print("%-34s |          %5.2f %5.2f %5.2f %5.2f  |          %5.2f   %5.2f  | %.1e" % ((n,) + tuple(o(lambda t: t["bd_pre"][q]) for q in range(4)) + tuple(o(lambda t: t["tilde"][q]) for q in ("mu", "J")) + (b[3],)))
    print("time %.1f s" % (time.time() - t0))

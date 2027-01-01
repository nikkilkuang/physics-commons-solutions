#!/usr/bin/env python3
"""Same tests as run_test.py for 12 further random data sets, at r = 2^-10, 2^-11, 2^-12 only (observed orders from the last two).
usage: python3 many_seeds.py [first_seed]      (about 1 minute, at most 8 processes)"""
import sys, time
from run_test import *
if __name__ == "__main__":
    t0 = time.time(); s0 = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    cases = [(s0 + k, [0.3, 0.7, 0.95, 1.0, None, 1.0][k % 6], [0.2, 0.1, 0.05, 0.02][k % 4]) for k in range(12)]; rs = [2.0 ** -10, 2.0 ** -11, 2.0 ** -12]
    with Pool(8) as p: T = p.map(one_r, [(s, ra, d, r) for s, ra, d in cases for r in rs], chunksize=1)
    print("columns 'order': log2 ratio of the errors at r = 2^-11 and 2^-12; claims: 3 (4 for the two columns s>=3/2)")
    print("seed |J|/mu delta | gamma    H  trK  omega (before corr.) | match after | 16pi mu   8pi J (s<=2) | mu,J (s>=3/2) | E: |parab.-claim| |flux-claim| | P: |flux-claim| | foliation")
    for k, (s, ra, d) in enumerate(cases):
        A, B = T[3 * k + 1], T[3 * k + 2]; o = lambda f: np.log2(f(A) / f(B)) if f(B) > 1e-22 and f(A) > 0 else np.nan
        X = Exterior(LocalData(s, ra if ra else 1.0, vacuum=ra is None), d); w = X.radial(np.array([1e14]), 1)["W"][0].c[0][0, 0] * float(X.H[0][1][0, 0]) / 2 + 8 * PI * d * 1e-7
        R, E, P = adm(X, B["r"], [1e6])[0]
        print("%4d %6s %5.2f | %5.2f %5.2f %5.2f %5.2f               |  %.1e    | %5.2f %5.2f            | %5.2f %5.2f   |      %.1e      %.1e  |      %.1e   | %.4f" % (
            (s, "vac" if ra is None else ra, d) + tuple(o(lambda t: t["bd_pre"][q]) for q in range(4)) + (max(B["bd_post"]),) + tuple(o(lambda t: t["tilde"][q]) for q in ("mu", "J", "muf", "Jf"))
            + (abs(w - X.Ed), abs(E + 8 * PI * d * R ** -.5 - X.Ed), norm3(P - X.Pd), B["fol"])))
    print("time %.1f s" % (time.time() - t0))

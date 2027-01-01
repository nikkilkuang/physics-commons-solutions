"""Test (not a step of the proof): the last condition (3.12) for all strips against orbits computed by time integration.

python3 compare_strips.py ../strips.json PROCESSES
For the four nodes c of every strip the file contains a = alpha at the end of the curve.  From the orbit at (a, c) we compute the margin (max y - f_c(X)) / f_c'(X) of (3.12), X = a - l(1) + l(e^{-pa}) - eta.
The lower bound of certify_family.py for the whole strip must not be larger than the smallest of the four margins."""
import json, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from compare_tail import orbit


def one(r):
    out = []
    for c, a in zip(np.linspace(*r["c"], 4), r["alpha"]):
        p = 1 + c
        l = (lambda u: np.log1p(c * u) / c) if c > 0 else (lambda u: u)
        x, P = orbit(a, c, n=800, rounds=7)
        f = lambda u: (np.exp(p * u) - 1) / (1 + c * np.exp(p * u))
        X = a - l(1.0) + l(np.exp(-p * a)) - 0.03
        out.append((f(float(x(a))) - f(X)) / ((1 + f(X)) * (1 - c * f(X))))
    return r["c"], r["good"], min(out), max(out)


if __name__ == "__main__":
    R = json.load(open(sys.argv[1]))
    with ProcessPoolExecutor(int(sys.argv[2])) as pool:
        rows = list(pool.map(one, R, chunksize=4))
    d = np.array([low - good for _, good, low, _ in rows])
    print("%d strips; (margin of the orbits) - (bound of the program): min %.2e, max %.2e; smallest margin of an orbit %.4f" % (len(rows), d.min(), d.max(), min(r[2] for r in rows)))
    sys.exit(bool((d < 0).any()))

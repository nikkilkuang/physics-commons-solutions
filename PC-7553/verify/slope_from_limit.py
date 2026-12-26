"""Slope dS/deps at eps=0 extracted from the finite-amplitude values printed by check_limit.py (polynomial
interpolation; the spread between degrees is the error estimate) versus the HWZ first variation."""

import re, sys, numpy as np

t = open(sys.argv[1]).read()
hwz = float(re.search(r"HWZ first variation = ([-\d.]+)", t).group(1))
P = sorted((float(a), float(b)) for a, b in re.findall(r"eps=([\d.]+)\s+S=([\d.]+)", t))
e = np.array([p[0] for p in P])
S = np.array([p[1] for p in P])
for n in range(3, len(e) + 1):
    c = np.linalg.solve(np.vander(e[:n], increasing=True), S[:n])
    print("points %d (eps<=%.3f): slope %.9f  slope-HWZ %+.1e  second-order coefficient %.4f" % (n, e[n - 1], c[1], c[1] - hwz, c[2]))
print("HWZ first variation %.9f" % hwz)

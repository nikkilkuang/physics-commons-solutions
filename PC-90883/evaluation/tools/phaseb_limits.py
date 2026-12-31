"""Acceptance windows of task.md section 12 for Phase B, from the submitted test-file eps (report of check.py)."""
import json, math, sys
from scipy.stats import t as T
r = json.load(open(sys.argv[1]))
S = [r[f"S{i}.eps"] for i in range(1, 100) if f"S{i}.eps" in r]
R = [r[f"R{i}.eps"] for i in range(1, 100) if f"R{i}.eps" in r]
nS, nR = len(S), len(R); mS, mR = sum(S) / nS, sum(R) / nR
s2 = (sum((x / mR - 1) ** 2 for x in R) + sum((x / mS - 1) ** 2 for x in S)) / (nR + nS - 2)
nu = nR + nS - 2
for tries, f in ((1, 1.0), (2, 0.5)):
    lim = min(0.03, T.ppf(0.975, nu) * math.sqrt(s2) * math.sqrt(f + 1 / nR))
    print(f"point 2 (reference, {tries} retrained seed{'s' if tries > 1 else ''}): |eps' - {mR:.6f}| <= {mR:.6f} * {lim:.6f} = {mR * lim:.6f}  ->  eps' in [{mR * (1 - lim):.6f}, {mR * (1 + lim):.6f}]  (s = {math.sqrt(s2):.6f}, nu = {nu}, t = {T.ppf(0.975, nu):.4f})")
sS = math.sqrt(sum((x - mS) ** 2 for x in S) / (nS - 1)) / mS
for tries, f in ((1, 1.0), (2, 0.5)):
    lim = min(0.03, max(0.005, T.ppf(0.975, nS - 1) * sS * math.sqrt(f + 1 / nS)))
    print(f"point 2' (new submission seed, {tries} tr{'ies' if tries > 1 else 'y'}): eps' >= {mS:.6f} * (1 - {lim:.6f}) = {mS * (1 - lim):.6f}  (s = {sS:.6f}, t = {T.ppf(0.975, nS - 1):.4f})")
print(f"level: L3.d - L3.t * L3.sigma >= -0.011 * m; now {r['L3.d'] - r['L3.t'] * r['L3.sigma']:.6f} >= {-0.011 * r['m']:.6f}")

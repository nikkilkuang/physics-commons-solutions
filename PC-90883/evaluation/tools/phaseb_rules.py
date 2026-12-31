"""Phase B rules of task.md section 12 from a check.py report of sub_l2/ (retrained files in place of the drawn ones).
Usage: python3 -I phaseb_rules.py REPORT.json  (S6 = new seed 1699442668, the largest number; R6 = reference seed 6)."""
import json, sys
r = json.load(open(sys.argv[1]))
S = [r[f"S{i}.eps"] for i in range(1, 100) if f"S{i}.eps" in r]
R = [r[f"R{i}.eps"] for i in range(1, 100) if f"R{i}.eps" in r]
new, ref6 = S[5], R[5]
print(f"S eps: {[round(x, 6) for x in S]}; R eps: {[round(x, 6) for x in R]}")
print(f"point 2' new seed: eps' = {new:.6f} >= 0.482752 -> {'pass' if new >= 0.482752 else 'FAIL'}")
print(f"point 2 reference seed 6: eps' = {ref6:.6f} in [0.429137, 0.431980] -> {'pass' if 0.429137 <= ref6 <= 0.431980 else 'FAIL'}")
lb, lim = r["L3.d"] - r["L3.t"] * r["L3.sigma"], -0.011 * r["m"]
print(f"level: L3.d = {r['L3.d']:.7f}, L3.t = {r['L3.t']:.5f}, L3.sigma = {r['L3.sigma']:.8f}, d - t*sigma = {lb:+.6f} >= -0.011*m = {lim:.6f} "
      f"(m = {r['m']:.7f}) -> {'pass' if lb >= lim else 'FAIL'}")
for k in ("status", "milestone", "score", "G", "G.lower", "L3.pass", "L4.pass", "conditions.pass", "conditionsT.pass", "refcheck.d", "refcheck.sigma",
          "refcheck.t", "refcheck.floor", "refcheck.pass", "L2.pass", "warnings", "equal_runs", "official_truth", "published_standard"):
    print(f"{k} = {r.get(k)}")

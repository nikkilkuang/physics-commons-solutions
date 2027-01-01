"""prints the table of Section 3.6 from the results of certify_family.py"""
import json, sys
import certify_family as cf
R = json.load(open(sys.argv[1]))
print("| $c$ from – to | strips | cells | max $Z$ | max $E$ | max $\\|A\\|$ | max $N$ | min margin | time (1 process) |")
print("|---|---|---|---|---|---|---|---|---|")
tot = [0, 0, 0]
for lo, hi, mode, a0 in cf.LEVELS:
    q = [r for r in R if r["mode"] == mode and r["a0"] == a0 and lo <= r["c"][0] and r["c"][1] <= hi]
    top = lambda k: max(r[k] for r in q)
    sec = sum(r["seconds"] for r in q)
    print("| %g – %g | %d | %d | %.3f | %.1e | %.0f | %d | %.4f | %.1f h |" % (lo, hi, len(q), sum(r["cells"] for r in q), top("Z"), top("E"), top("M"), top("N"), min(r["good"] for r in q), sec / 3600))
    tot = [tot[0] + len(q), tot[1] + sum(r["cells"] for r in q), tot[2] + sec]
print("| all | %d | %d | %.3f | %.1e | %.0f | %d | %.4f | %.1f h |" % (tot[0], tot[1], max(r["Z"] for r in R), max(r["E"] for r in R), max(r["M"] for r in R), max(r["N"] for r in R), min(r["good"] for r in R), tot[2] / 3600))

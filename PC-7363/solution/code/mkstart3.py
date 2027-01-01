"""Starts for the ascents of B_3 from the weights with annealed patterns: for every p the n weights with the largest B_3 in runs/rough/rsopt.jsonl (at most two with the same number of empty pairs). usage: mkstart3.py n joblist alpha [alpha ...]
environment: PREFIX (default so3) name of the start files and logs, PERK (default 2) weights per number of empty pairs, KS_<p> = comma separated list of the numbers of empty pairs to use"""
import sys, os, json, numpy as np
PRE = os.environ.get("PREFIX", "so3"); PERK = int(os.environ.get("PERK", 2))
n, out = int(sys.argv[1]), sys.argv[2]; AL = sys.argv[3:]; R = [json.loads(x) for x in open("../runs/rough/rsopt.jsonl")]; J = []
for p in (3200, 1600, 800, 400):
    ks = os.environ.get("KS_%d" % p); ks = None if ks is None else [int(x) for x in ks.split(",") if x]; S = sorted([r for r in R if r["p"] == p and (ks is None or r["k"] in ks)], key=lambda r: -r["B"][3]); c = {}; sel = []
    for r in S:
        if c.get(r["k"], 0) < PERK and len(sel) < n: sel.append(r); c[r["k"]] = c.get(r["k"], 0)+1
    for i, r in enumerate(sel):
        h = np.array(r["f"]); fn = "../runs/rough/%s_%d_%d.npy" % (PRE, p, i); np.save(fn, np.r_[h, h[1:-1][::-1]]); print(p, i, r["start"], [round(b, 3) for b in r["B"]])
        for a in AL: J.append("sh run_to.sh ../runs/rough/ub3_"+PRE+"_%d_%s_%d.log python3 ubmax.py %d %s 3 %s %d 35 0.4 1 ../runs/rough/ub3.jsonl %d 3" % (p, a, i, p, a, fn, 8192 if p == 3200 else 16384, 16384 if p == 3200 else 32768))
open(out, "w").write("\n".join(J)+"\n"); print(len(J), "jobs")

"""Starts and job list for the ascents of B_3 from annealed patterns with given numbers of empty pairs: for every pattern (p, k, seed) the profile (own | flat | smooth | mid) with the largest B_3 in runs/rough/rsopt.jsonl.
usage: mkstart5.py joblist PREFIX p:k1,k2,...:alpha1,alpha2,... [p:...]      (k: all patterns with k empty pairs, k.s: only the one with seed s)"""
import sys, json, numpy as np
out, PRE = sys.argv[1], sys.argv[2]; R = [json.loads(x) for x in open("../runs/rough/rsopt.jsonl")]; J = []
for a in sys.argv[3:]:
    p, ks, AL = a.split(":"); p = int(p); want = [tuple(int(x) for x in k.split(".")) for k in ks.split(",")]; best = {}; use = lambda r: r["p"] == p and ((r["k"],) in want or (r["k"], r["seed"]) in want)
    for r in R:
        if use(r) and ((r["k"], r["seed"]) not in best or r["B"][3] > best[(r["k"], r["seed"])]["B"][3]): best[(r["k"], r["seed"])] = r
    for (k, s), r in sorted(best.items()):
        h = np.array(r["f"]); fn = "../runs/rough/%s_%d_%d_%d.npy" % (PRE, p, k, s); np.save(fn, np.r_[h, h[1:-1][::-1]]); print(p, k, s, r["base"], [round(b, 3) for b in r["B"]])
        for al in AL.split(","): J.append("sh run_to.sh ../runs/rough/ub3_%s_%d_%s_%d_%d.log python3 ubmax.py %d %s 3 %s %d 35 0.4 1 ../runs/rough/ub3.jsonl %d 3" % (PRE, p, al, k, s, p, al, fn, 8192 if p == 3200 else 16384, 16384 if p == 3200 else 32768))
J.sort(key=lambda j: -int(j.split("ubmax.py ")[1].split()[0])); open(out, "w").write("\n".join(J)+"\n"); print(len(J), "jobs")

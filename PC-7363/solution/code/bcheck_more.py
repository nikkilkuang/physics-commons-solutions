"""More independent samples for the comparison of bcheck_fine.py: B_0..B_3 at the best end point of the ascents for l=3 (runs/rough/ub3.jsonl). usage: bcheck_more.py p alpha kernel|numpy seed0 nseeds U [out [input files, comma list]] ; with ub3.jsonl,ub3loc.jsonl as input: the best weight after the Newton steps"""
import sys, json, numpy as np
import depth, blib
p, A, code, s0, ns, U = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
R = [json.loads(l) for fn in (sys.argv[8] if len(sys.argv) > 8 else "../runs/rough/ub3.jsonl").split(",") for l in open(fn)]; r = max([r for r in R if r["p"] == p and r["l"] == 3 and abs(r["alpha"]-A) < 1e-6], key=lambda r: r["B"][3]); h = np.array(r["f"]); f = np.r_[h, h[1:-1][::-1]]; f /= f.mean()
for s in range(s0, s0+ns):
    B = [b["B"] for b in blib.bounds(f, A, 3, U, s)] if code == "kernel" else [b[1] for b in depth.bounds(f, A, U, 3, s)]
    line = json.dumps(dict(p=p, alpha=A, code=code, seed=s, U=U, start=r["start"], B=[float(x) for x in B])); print(line, flush=True)
    if len(sys.argv) > 7: open(sys.argv[7], "a").write(line+"\n")

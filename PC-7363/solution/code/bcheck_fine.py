"""B_0..B_3 on the finer grids at the best end point of the ascents for l=3: C kernel (blib.py) against the separate numpy code (depth.py).
usage: bcheck_fine.py p nseeds [in.jsonl [alpha]]     default: ../runs/ubmax.jsonl 37.7; weights with empty bins: ../runs/rough/ub3.jsonl 37.6"""
import sys, json, numpy as np
import depth, blib
p, ns = int(sys.argv[1]), int(sys.argv[2]); A = float(sys.argv[4]) if len(sys.argv) > 4 else 37.7; R = [json.loads(l) for l in open(sys.argv[3] if len(sys.argv) > 3 else "../runs/ubmax.jsonl")]
r = max([r for r in R if r["p"] == p and r["l"] == 3 and abs(r["alpha"]-A) < 1e-6 and r.get("qd", 20) == 20], key=lambda r: r["B"][3]); h = np.array(r["f"]); f = np.r_[h, h[1:-1][::-1]]; f /= f.mean(); U = 3200000//p
x = np.array([[b["B"] for b in blib.bounds(f, A, 3, 32768, 40+s)] for s in range(4)]); print("p=%d a=%g kernel (4 x 32768)    " % (p, A)+"  ".join("B%d=%.4f(%.4f)" % (l, x[:, l].mean(), x[:, l].std(ddof=1)/2) for l in range(4)), flush=True)
y = np.array([[b[1] for b in depth.bounds(f, A, U, 3, 70+s)] for s in range(ns)]); print("p=%d a=%g numpy (%d x %d)     " % (p, A, ns, U)+"  ".join("B%d=%.4f(%.4f)" % (l, y[:, l].mean(), y[:, l].std(ddof=1)/ns**.5) for l in range(4)), flush=True)

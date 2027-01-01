"""Standard method: planted start at fixed alpha, overlap q(t). usage: decay.py weight alpha U T seed"""
import sys, json
from pdlib import *
w, al, U, T, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
f = np.array(json.load(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"..","data","fopt_p200.json")))["f"]) if w == "opt" else flat(200, 10, contact=float(w))
P = Pop(f, U=U, seed=seed, Ke=1); q = []
for t in range(T):
    q.append(P.step(al)['q'])
    if q[-1] < 0.02: break
qs = " ".join("%d:%.3f" % (t+1, q[t]) for t in range(19, len(q), 20))
print("w=%s alpha=%.2f %s t_end=%d q_end=%.3f | %s" % (w, al, "DECAYS  " if q[-1] < 0.3 else ("survives" if len(q) > 40 and q[-1] > 0.8*q[len(q)//2] else "undecided"), len(q), q[-1], qs), flush=True)

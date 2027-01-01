"""Standard method for any weight spec of qrun.py: planted start at fixed alpha, overlap q(t) until it is below 0.005 or T iterations are done.
usage: decay2.py name spec p alpha U T seed [out]"""
import sys, json
from pdlib import *
from qrun import weight
name, spec, p, al, U, T, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
P = Pop(weight(spec, p), U=U, seed=seed, Ke=1); q = []
for t in range(T):
    q.append(P.step(al)['q'])
    if q[-1] < 0.005: break
v = "DECAYS" if q[-1] < 0.05 else ("survives" if q[-1] > .9*q[len(q)//2] else "undecided"); slow = int(np.argmin(-np.diff(q[5:])))+5 if len(q) > 8 else 0
line = "%s p=%d alpha=%.2f U=%d %s t_end=%d q_end=%.4f slowest at t=%d q=%.3f | %s" % (name, p, al, U, v, len(q), q[-1], slow, q[slow], " ".join("%d:%.3f" % (t+1, q[t]) for t in range(9, len(q), max(1, len(q)//14))))
print(line, flush=True)
if len(sys.argv) > 8: open(sys.argv[8], "a").write(line+"\n")

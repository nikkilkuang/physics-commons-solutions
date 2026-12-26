# Written by a separate audit agent (Claude, same model family as the review and preparing agents; not the solver). A numerical test of (R3), not part of the proof. Unchanged apart from this line and the sys.path line (the audit's absolute path replaced by this directory).
# Retrograde azimuths (m<0, alpha>0): ordinary and exactly trapped frequencies, own code.
import sys, json, numpy as np
from multiprocessing import Pool
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sweep_r3
sweep_r3.CSTEP = 0.035
cases = []
for m in [-1, -4, -32, -128]:
    for s in (1, -1):
        for n in [0, 2, 10]:
            at = sweep_r3.trap_alpha(m, s, n)
            if at is not None:
                cases.append((s, m, at, 2*at - m, n, 'trap-retro'))
                for f in (0.999, 1.001):
                    cases.append((s, m, at*f, 2*at*f - m, n, 'near-trap-retro'))
        for al in [0.05, 0.5*abs(m), 2.0*abs(m)]:
            for n in [0, 3]:
                cases.append((s, m, al, 2*al - m, n, 'retro'))
with Pool(4) as P:
    out = P.map(sweep_r3.one, cases)
with open(sys.argv[1], 'w') as f:
    for o in out: f.write(json.dumps(o) + '\n')

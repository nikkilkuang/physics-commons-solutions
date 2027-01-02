import sys, os, json, math
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import iv2, iv3
from pathlib import Path
from flint import arb
orig = iv2.BoxMax.max
def mx(self, T, S):
    r = orig(self, T, S)
    if not math.isfinite(r):
        bad = [(a, b) for a in range(5) for b in range(5) if not (T[a][b].is_finite() and S[a][b].is_finite())]
        print('NONFINITE max; nonfinite T/S entries', bad[:5], 'T00', T[0][0], 'S00', S[0][0], flush=True)
        raise SystemExit
    return r
iv2.BoxMax.max = mx
D = Path(sys.argv[1]); forest, rec, o = sys.argv[2], sys.argv[3], int(sys.argv[4])
f = (D / 'clean/out' / forest / rec).with_suffix('.iv')
for line in open(f):
    t = line.split()
    if t[0] == 'B' and int(t[1]) == o: v = [float.fromhex(x) for x in t[5:65]]; lo, hi = v[:15], v[15:30]
c, aux, _, _ = iv2.load_centres(str(D / 'clean/solution/data/pivot_charts/14_0_0_least/input.txt'), str(D / 'clean/solution/data/pivot_charts/aux_centers.bin'))
iv2.centre_tensors(c + aux)
tg = iv2.Tangents(str(D / 'data/tangent_tables.pkl'))
# instrument row makers
om = iv3.Row.__init__
def rinit(self, kind, Af, Bf, cf, make):
    def mk():
        A, B, cc = make()
        if not all(x.is_finite() for r in A for x in r) or not all(x.is_finite() for r in B for x in r) or not cc.is_finite():
            print('nonfinite row', kind, flush=True)
        return A, B, cc
    om(self, kind, Af, Bf, cf, mk)
iv3.Row.__init__ = rinit
r = iv3.check_box(lo, hi, forest, c + aux, tg, budget=60)
print(r['status'], r.get('energy_slack_min'))

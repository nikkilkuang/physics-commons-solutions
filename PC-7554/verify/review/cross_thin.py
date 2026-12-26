import sys, warnings
warnings.filterwarnings('ignore')
sys.path.insert(0, '.'); sys.path.insert(0, '..')
from cross_agent import mine as _m
from indep_B import *
from fastbg import solve_bg
from flint import arb
import verify_diring_three_directions as V3
mp.mp.dps = 50
def mineM(s, f):
    (p, q, d), = solve_bg(s, f, (1, 1), tries=200)
    x = background(s, f, [mp.mpf(p), mp.mpf(q), mp.mpf(d)])
    return _m(s, f), x[5]
for u, f in [(0.5, 0.3), (0.2, 0.9), (0.7, 0.05), (0.1, 0.5)]:
    s = u*u
    (a0, two, three), d = mineM(s, f)
    vals, th = V3.minors(arb(str(u)), arb(str(f)), True)
    print(u, f, 'mine(thin-normalized)', mp.nstr(a0, 13), mp.nstr(two, 13), mp.nstr(three * d**4 / (f*(1-f)), 13))
    print('        agent', vals[1].str(13), vals[2].str(13), th.v.str(13), flush=True)

"""B0(alpha;f) near the boundary of the class: bins of the maximizer f* multiplied by t (t=0: exactly empty, where multiplicative ascent cannot refill them). usage: holetest.py alpha N"""
import sys, json, numpy as np
from bound0 import B0
al, N = float(sys.argv[1]), int(sys.argv[2]); R = [json.loads(l) for l in open('../runs/ubmax.jsonl')]; h = np.array(max([r for r in R if r['p'] == 200 and r['alpha'] == al and r['l'] == 0], key=lambda r: r['B'][0])['f'])
def val(m): g = h*m; f = np.r_[g, g[1:-1][::-1]]; v = B0(f/f.mean(), al, N, np.random.default_rng(3), grad=False); return v[0], v[1]
one = np.ones(101); b, e = val(one); print("f*: B0=%.4f(%.4f)" % (b, e), flush=True); a = np.arange(101); rng = np.random.default_rng(1)
sets = {"bin 11": a == 11, "bin 12": a == 12, "bin 15": a == 15, "bin 30": a == 30, "bin 70": a == 70, "bin 100": a == 100, "bins 50-51": (a > 49) & (a < 52), "bins 60-64": (a > 59) & (a < 65), "every 10th bin": (a > 10) & (a % 10 == 5), "every 4th bin": (a > 10) & (a % 4 == 1), "every 2nd bin": (a > 10) & (a % 2 == 1), "random 5%": (a > 10) & (rng.random(101) < .05), "random 20%": (a > 10) & (rng.random(101) < .2), "contact bin": a == 10}
for n, s in sets.items():
    o = []
    for t in (.5, .1, 1e-2, 1e-4, 0): m = one.copy(); m[s] = t; o.append(val(m)[0]-b)
    print("%-15s change of B0 for factor .5,.1,.01,1e-4,0: %s" % (n, "  ".join("%+.4f" % x for x in o)), flush=True)

"""Cross-check of the explicit bound B0 at a stored weight by three codes: bound0.py (independent Poisson counts per bin + FFT), depth.py (numpy, sampled neighbours), blib.py (C kernel).
usage: bound_check.py alpha file.jsonl index [p]     (weight = entry `index` of file.jsonl, field f)"""
import sys, json, numpy as np
import bound0, depth, blib
al, fn, ix = float(sys.argv[1]), sys.argv[2], int(sys.argv[3]); r = [json.loads(l) for l in open(fn)][ix]; h = np.array(r['f']); f = np.r_[h, h[1:-1][::-1]]; f /= f.mean(); rng = np.random.default_rng(9)
v, er, D, G, _ = bound0.B0(f, al, 1 << 19, rng, grad=False); print("bound0.py  B0=%.5f(%.5f)  D(f)=%.6f" % (v, er, D), flush=True)
x = np.array([[b['B'] for b in blib.bounds(f, al, 3, 131072, 40+s)] for s in range(8)]); print("blib.py    "+"  ".join("B%d=%.5f(%.5f)" % (l, x[:, l].mean(), x[:, l].std(ddof=1)/8**.5) for l in range(4)), flush=True)
y = np.array([[b[1] for b in depth.bounds(f, al, 16384, 3, 70+s)] for s in range(4)]); print("depth.py   "+"  ".join("B%d=%.5f(%.5f)" % (l, y[:, l].mean(), y[:, l].std(ddof=1)/2) for l in range(4)), flush=True)

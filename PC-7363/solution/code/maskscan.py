"""Re-test of the maximum of B_0(alpha;.) at p=200 against rough weights: k pairs of bins are emptied and stay empty, the other values are optimized by mirror ascent with the exact gradient.
usage: maskscan.py alpha kind k seed0 nmask out [p N iters]   kind: random (k random pairs, |a|>d) | comb (every k-th bin) | combc (every k-th bin kept, contact kept) | run (k adjacent bins, random place) | one (single pair number seed)
 | soft (k random pairs multiplied by a random factor in (0,.5); all bins stay free)"""
import sys, json, numpy as np
from bound0 import B0, xlogx
alpha, kind, k, s0, nm, out = float(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]; p, N, iters = (list(map(int, sys.argv[7:]))+[200, 4096, 25][len(sys.argv)-7:]) if len(sys.argv) > 7 else (200, 4096, 25)
import os; QD = int(os.environ.get("QD", 20)); d = p//QD; half = p//2; R = [json.loads(x) for x in open("../runs/ubmax.jsonl")]; r0 = min([r for r in R if r["p"] == p and r["l"] == 0 and r.get("qd", 20) == 20], key=lambda r: abs(r["alpha"]-alpha)) if p == 200 and QD == 20 else None
h0 = np.array(r0["f"]) if r0 else np.r_[np.zeros(d), 2.5, np.ones(half-d)]
for s in range(s0, s0+nm):
    r = np.random.default_rng(5000+s); m = np.ones(half+1, bool); m[:d] = False
    if kind == "random": m[d+1+r.choice(half-d, k, replace=False)] = False
    elif kind == "comb": m[d+(s % k)::k] = False
    elif kind == "combc": q = np.zeros(half+1, bool); q[d+(s % k)::k] = True; q[d] = True; m &= q
    elif kind == "one": m[d+1+s] = False                       # the pair number s, s = 0 ... p/2-d-1 (exhaustive for one empty pair)
    elif kind == "run": i = d+1+r.integers(half-d-k+1); m[i:i+k] = False
    w = m.astype(float)
    if kind == "soft": i = d+1+r.choice(half-d, k, replace=False); w[i] = r.uniform(0, .5, k)
    h = h0*w; f = np.r_[h, h[1:-1][::-1]]; f = f/f.mean(); al = f > 0; rng = np.random.default_rng(s); first = None
    for it in range(iters):
        v, er, D, G, f = B0(f, alpha, N, rng); first = v if first is None else first; g = np.where(al, np.log(np.maximum(f, 1e-12))-2*G, 0); g -= np.sum(f*g)/p
        f = np.where(al, f*np.exp(np.clip(.4*g, -.5, .5)), 0); f = (f+np.r_[f[0], f[1:][::-1]])/2; f = f/f.mean()
    v, er, D, G, f = B0(f, alpha, 8*N, rng, grad=False)
    open(out, "a").write(json.dumps(dict(alpha=alpha, p=p, kind=kind, k=k, seed=s, empty=[int(x) for x in np.flatnonzero(~m[d:])+d], fmin=float(f[:half+1][m].min()), Bstart=first, B0=v, err=er, D=D, N=N, iters=iters, f=[round(float(x), 4) for x in f[:half+1]]))+"\n")
    print("a=%.1f %s k=%d seed %d: B0 start %.3f -> %.4f(%.4f)  D %.4f empty %s" % (alpha, kind, k, s, first, v, er, D, " ".join(map(str, (np.flatnonzero(~m[d:])+d)[:12]))), flush=True)

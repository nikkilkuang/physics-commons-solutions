"""Directed search over patterns of empty bins for the maximum of B_0(alpha;.). Start: the n-th best stored weight with a prescribed pattern (runs/rough/mask<p>.jsonl). Each trial moves (60%), adds (20%) or removes (20%) m empty pairs, re-optimizes the other bins
(mirror ascent with the exact gradient) and is accepted if B_0 increases (both values with the same seed); the final value is computed with new random numbers.
usage: maskevol.py p alpha trials n m out"""
import sys, json, time, numpy as np
from bound0 import B0
p, alpha, T, n, m, out = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]; d = p//20; half = p//2; rng = np.random.default_rng(100+n); t0 = time.time()
R = sorted([r for r in map(json.loads, open("../runs/rough/mask%d.jsonl" % p)) if r["alpha"] == alpha and r["kind"] == "random"], key=lambda r: -r["B0"])[n]
sym = lambda h: np.r_[h, h[1:-1][::-1]]
def ascend(h, iters, N, eta=.4):
    f = sym(h); f = f/f.mean(); al = f > 0
    for it in range(iters):
        v, er, D, G, f = B0(f, alpha, N, rng); g = np.where(al, np.log(np.maximum(f, 1e-12))-2*G, 0); g -= np.sum(f*g)/p; f = np.where(al, f*np.exp(np.clip(eta*g, -.5, .5)), 0); f = (f+np.r_[f[0], f[1:][::-1]])/2; f = f/f.mean()
    return f[:half+1]
val = lambda h, N=65536, s=5: B0(sym(h), alpha, N, np.random.default_rng(s), grad=False)[:3]
h = ascend(np.array(R["f"]), 15, 4096); v0 = val(h, 262144, 9); v = val(h)[0]; acc = 0; k0 = int((h[d:] == 0).sum())
for t in range(T):
    g = h.copy(); E = np.flatnonzero(g[d:] == 0)+d; O = np.flatnonzero(g[d+1:] > 0)+d+1; u = rng.random(); med = np.median(g[g > 0])
    if u < .8 and len(E):
        for e in rng.choice(E, min(m, len(E)), replace=False): g[e] = med        # refill
    if u < .6 or u >= .8: g[rng.choice(O, m, replace=False)] = 0
    g = ascend(g, 8, 4096); w = val(g)[0]
    if w > v: h, v = g, w; acc += 1
    if t % 20 == 19: print("p=%d a=%.1f start %d trial %d: B0=%.4f accepted %d empty %d t %.0f" % (p, alpha, n, t+1, v, acc, int((h[d:] == 0).sum()), time.time()-t0), flush=True)
h = ascend(h, 10, 8192, .2); v1 = val(h, 262144, 10+n)
print("FINAL p=%d a=%.1f start %d: B0 %.4f(%.4f) k=%d -> %.4f(%.4f) k=%d, %d of %d trials accepted, t %.0f" % (p, alpha, n, v0[0], v0[1], k0, v1[0], v1[1], int((h[d:] == 0).sum()), acc, T, time.time()-t0), flush=True)
open(out, "a").write(json.dumps(dict(p=p, alpha=alpha, kind="evol", k=int((h[d:] == 0).sum()), seed=n, empty=[int(x) for x in np.flatnonzero(h[d:] == 0)+d], Bstart=v0[0], B0=v1[0], err=v1[1], D=v1[2], trials=T, accepted=acc, f=[round(float(x), 4) for x in h]))+"\n")

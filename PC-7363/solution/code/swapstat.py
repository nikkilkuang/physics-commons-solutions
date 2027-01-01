"""Effect on B_l of exchanging one empty pair of bins with one occupied pair, for random exchanges: mean, intrinsic scatter (noise removed with two halves of the seeds), share of exchanges with a positive effect if the distribution is Gaussian, and the best ones evaluated again with other seeds.
Start: the stored weight with the largest B_l at (p, alpha). kind "near": the empty pair moves by 1-3 bins; "far": to a random occupied pair; "add": one more empty pair; "drop": one pair refilled. The occupied bins nearby are rescaled so that the local average of the weight stays the same (pattern.py).
usage: swapstat.py p alpha l U nexch nseeds nproc out in.jsonl [in.jsonl ...]"""
import sys, json, time, math, numpy as np
from multiprocessing import Pool
from ubfull import best, full, ev
from pattern import change
if __name__ == "__main__":
    p, alpha, l, U, nx, ns, nproc, out = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), sys.argv[8]; t0 = time.time(); d = p//20; half = p//2; rng = np.random.default_rng(11)
    r0 = best(sys.argv[9:], p, alpha, l); h = np.array(r0["f"]); E = np.flatnonzero(h[d+1:half] == 0)+d+1; O = np.flatnonzero(h[d+1:half] > 0)+d+1; norm = lambda g: full(g)/full(g).mean()
    def ex(kind):
        a, b = rng.choice(E), rng.choice(O)
        if kind == "near":
            while True:
                b = int(np.clip(a+rng.choice([-3, -2, -1, 1, 2, 3]), d+1, half-1))
                if h[b] > 0: break
                a = rng.choice(E)
        return change(h, d, [a] if kind != "add" else [], [b] if kind != "drop" else [])
    print("p=%d alpha=%g l=%d start %s, %d empty pairs, U=%d, %d changes of each kind x %d seeds" % (p, alpha, l, r0["start"], len(E), U, nx, ns), flush=True)
    with Pool(nproc) as pool:
        for kind in ("near", "far", "add", "drop"):
            G = [ex(kind) for _ in range(nx)]; v = np.array(pool.map(ev, [(norm(g), alpha, l, U, 600000+s) for s in range(ns) for g in [h]+G], chunksize=1))[:, 0].reshape(ns, -1); x = v[:, 1:]-v[:, :1]; m = x.mean(0); A, B = x[::2].mean(0), x[1::2].mean(0); c = float(np.mean((A-A.mean())*(B-B.mean()))*nx/(nx-1)); sd = c**.5 if c > 0 else 0.
            j = np.argsort(-m)[:3]; w = np.array(pool.map(ev, [(norm(g), alpha, l, U, 700000+s) for s in range(3*ns) for g in [h]+[G[i] for i in j]], chunksize=1))[:, 0].reshape(3*ns, -1); y = w[:, 1:]-w[:, :1]; z = m.mean()/sd if sd else -9.
            r = dict(p=p, alpha=alpha, l=l, start=r0["start"], kind=kind, k=len(E), U=U, nx=nx, nseeds=ns, mean=float(m.mean()), scatter=sd, noise=float(x.std(0, ddof=1).mean()/ns**.5), noise1=float(x.std(0, ddof=1).mean()), positive=.5*math.erfc(-z/2**.5), best=[float(q) for q in m[j]], again=[float(q) for q in y.mean(0)], againerr=[float(q) for q in y.std(0, ddof=1)/(3*ns)**.5])
            open(out, "a").write(json.dumps(r)+"\n"); print("  %-5s mean %.4f, scatter %.4f (error of one %.4f), positive share %.2f; best three %s, again %s   t %.0f" % (kind, r["mean"], sd, r["noise"], r["positive"], " ".join("%.4f" % q for q in r["best"]), " ".join("%.4f(%.4f)" % q for q in zip(r["again"], r["againerr"])), time.time()-t0), flush=True)

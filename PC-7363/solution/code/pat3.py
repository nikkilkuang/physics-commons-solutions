"""Choice of the pattern of empty bins for B_3: how much do patterns differ that are equally good for the criterion EN of maskopt.py, and does the bin-to-bin structure of the profile matter?
npat patterns with k empty pairs are annealed as in maskopt.py (minimal mean number EN of surviving wrong positions; different seeds). All get the same smooth profile: that of the stored weight with the largest B_3 at (p, alpha), averaged over the neighbouring
occupied bins (the four bins at contact as they are). B_3 is evaluated for all of them with the same seeds. For comparison: the stored weight itself, and its pattern with the smooth profile.
Printed: mean, scatter between the patterns after subtraction of the noise, correlation with EN, the best patterns evaluated again with new seeds. The best ones are appended to out as starts for ubmax.py (and saved as PREFIX_p_alpha_k_seed.npy).
Environment ANN: density at which EN is minimized instead of alpha (another weighting of the coincidences, to test the criterion itself).
usage: pat3.py p alpha k npat moves U nseeds nproc PREFIX out in.jsonl [in.jsonl ...]"""
import os, sys, json, time, numpy as np
from multiprocessing import Pool
from blib import *
p, alpha, k, npat, moves, U, ns, nproc, PRE, out = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8]), sys.argv[9], sys.argv[10]; d = p//20; half = p//2; free = np.arange(d+1, half)
R = [json.loads(x) for fn in sys.argv[11:] for x in open(fn)]; r0 = max([r for r in R if r["p"] == p and r.get("qd", 20) == 20 and abs(r["alpha"]-alpha) < 1e-6 and len(r["B"]) > 3], key=lambda r: r["B"][3]); h0 = np.array(r0["f"])
full = lambda h: np.r_[h, h[1:-1][::-1]]
def smooth(h, w=12):
    """profile without bin-to-bin structure: mean over the occupied bins within +-w (one-sided near contact), the first four bins unchanged"""
    o = np.flatnonzero(h > 0); g = np.zeros(half+1)
    for a in range(d, half+1):
        if a < d+4: g[a] = h[a] if h[a] > 0 else h[o].mean(); continue
        r = min(w, max(a-d-4, 1)); c = o[(abs(o-a) <= r) & (o >= d+4)]; g[a] = h[c].mean() if len(c) else h[o].mean()
    return g
prof = smooth(h0)
def auto(s): F = np.fft.rfft(s); return np.rint(np.fft.irfft(F*np.conj(F), p))
ann = float(os.environ.get("ANN", alpha))
def EN(c, n, al=alpha): return float(np.exp(-2*al*(1-c[1:]/n)).sum())
def make(E): s = np.ones(p); s[:d] = 0; s[p-d+1:] = 0; s[E] = 0; s[p-E] = 0; return s
def anneal(seed):          # as in maskopt.py
    rng = np.random.default_rng(9000+seed); E = rng.choice(free, k, replace=False); s = make(E); n = int(s.sum()); c = auto(s); e = EN(c, n, ann); best = (e, E.copy())
    for m in range(moves):
        i = rng.integers(k); a = E[i]; b = free[rng.integers(len(free))]
        if m % 3 == 0: b = min(max(a+rng.integers(-3, 4), d+1), half-1)
        if s[b] == 0: continue
        x = np.array([a, p-a, b, p-b]); w = np.array([1., 1., -1., -1.]); s2 = np.r_[s, s]; dc = np.zeros(p)
        for xi, wi in zip(x, w): dc += 2*wi*s2[xi:xi+p]
        np.add.at(dc, (x[None, :]-x[:, None]).ravel() % p, np.outer(w, w).ravel()); c1 = c+dc; e1 = EN(c1, n, ann); T = .02*e*(1-m/moves)**2+1e-9
        if e1 < e or rng.random() < np.exp((e-e1)/T): s[a] = s[p-a] = 1; s[b] = s[p-b] = 0; E[i] = b; c, e = c1, e1
        if e < best[0]: best = (e, E.copy())
    return best[0], np.sort(best[1])
def ev(job): h, sd = job; f = full(h); return bounds(f/f.mean(), alpha, 3, U, sd)[3]["B"]
if __name__ == "__main__":
    t0 = time.time()
    with Pool(nproc) as pool:
        P = pool.map(anneal, range(500, 500+npat), chunksize=1); t1 = time.time(); H = []
        for e, E in P: h = prof.copy(); h[E] = 0; H.append(h)
        m0 = prof*(h0 > 0); W = [h0, m0]+H; en = np.array([EN(auto((full(h) > 0).astype(float)), int((full(h) > 0).sum())) for h in W])
        V = np.array(pool.map(ev, [(h, 40000+s) for h in W for s in range(ns)], chunksize=1)).reshape(len(W), ns); B = V.mean(1); e1 = V.std(1, ddof=1)/ns**.5
        # variance between patterns: from the covariance of two halves of the seeds, so that the noise does not contribute; seeds are common, so their mean effect is removed first
        X = V[2:]-V[2:].mean(0); A1, A2 = X[:, ::2].mean(1), X[:, 1::2].mean(1); var = float(np.mean(A1*A2)*npat/(npat-1)); cc = float(np.corrcoef(B[2:], en[2:])[0, 1])
        print("p=%d alpha=%g k=%d: %d patterns annealed at density %g (%.0f s), EN %.4f to %.4f (stored pattern, k=%d: %.4f); B_3 with the smooth profile: mean %.4f, smallest %.4f, largest %.4f, error of one value %.4f, scatter between patterns %s, correlation with EN %.2f" % (p, alpha, k, npat, ann, t1-t0, en[2:].min(), en[2:].max(), int((h0[d:] == 0).sum()), en[0], B[2:].mean(), B[2:].min(), B[2:].max(), e1[2:].mean(), "%.4f" % var**.5 if var > 0 else "0 (variance %.1e)" % var, cc), flush=True)
        print("   stored weight %.4f(%.4f); its pattern with the smooth profile %.4f(%.4f), difference %.4f(%.4f)" % (B[0], e1[0], B[1], e1[1], B[1]-B[0], (V[1]-V[0]).std(ddof=1)/ns**.5), flush=True)
        o = np.argsort(-B[2:])[:4]+2; V2 = np.array(pool.map(ev, [(W[i], 60000+s) for i in o for s in range(2*ns)], chunksize=1)).reshape(len(o), -1)
    for i, v in zip(o, V2):
        sd = 500+int(i)-2; m, e = v.mean(), v.std(ddof=1)/len(v)**.5; f = full(W[i]); f = f/f.mean(); np.save("%s_%d_%g_%d_%d%s.npy" % (PRE, p, alpha, k, sd, "" if ann == alpha else "_ann%g" % ann), f); print("   pattern %d: EN %.4f, B_3 %.4f -> new seeds %.4f(%.4f)" % (sd, en[i], B[i], m, e), flush=True)
        open(out, "a").write(json.dumps(dict(p=p, qd=20, alpha=alpha, l=-1, start="pat3 k=%d seed %d%s" % (k, sd, "" if ann == alpha else " ann %g" % ann), k=k, seed=sd, EN=en[i], U=U, B=[-9]*3+[m], err=[0]*3+[e], KS=ks(f)[0], f=[round(float(x), 5) for x in f[:half+1]]))+"\n")
    open(out.replace(".jsonl", "_stat.jsonl"), "a").write(json.dumps(dict(p=p, alpha=alpha, k=k, ann=ann, npat=npat, moves=moves, U=U, nseeds=ns, EN=[float(x) for x in en], B=[float(x) for x in B], err=[float(x) for x in e1], between_var=var, corr=cc, stored=r0["start"]))+"\n"); print("   t %.0f" % (time.time()-t0), flush=True)

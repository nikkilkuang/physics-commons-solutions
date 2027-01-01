"""How much of B_l is left in bin-to-bin directions, which the Newton steps of localmax.py (smooth directions) do not contain?
Start: the stored weight with the largest B_l at (p, alpha) (environment LABEL: only weights whose start label begins like this; LABEL=localmax: weights after the Newton steps, LABEL=fullgrad: after the ascents with the full derivative). Every occupied pair of bins except the first four (|a| = d ... d+3, which localmax.py resolves) is multiplied by exp(s x_a) with independent random signs x_a. For small s
   B(s x) = B(0) + s sum_a g_a x_a + (s^2/2) sum_ab H_ab x_a x_b ,
so over random signs the odd part has the mean square s^2 sum_a g_a^2 and the even part the mean (s^2/2) tr H. If the bins do not couple, the maximum lies higher by
   gain = sum_a g_a^2/(2 |H_aa|) ~ n sum_a g_a^2/(2 |tr H|) ,   n = number of these pairs.
sum_a g_a^2 is estimated from products of two independent halves of the seeds, so the noise of B gives no bias.
(The contact bin must stay fixed: its derivative depends on the roughness of all other bins, which gives a term of third order that adds up coherently, about -.014 at s = .1 for p = 400, alpha = 40, and would be mistaken for a gradient.)
Terms of higher order: repeat with another step and other seeds (environment SEED0, default 7000); the directions stay the same, so the term of third order can be removed direction by direction (done in fullgrad.py).
usage: rough3.py p alpha l U ndir nseeds s nproc out in.jsonl [in.jsonl ...]"""
import os, sys, json, time, numpy as np
from multiprocessing import Pool
from blib import *
p, alpha, l, U, nd, ns, s0, nproc, out = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), float(sys.argv[7]), int(sys.argv[8]), sys.argv[9]
R = [json.loads(x) for fn in sys.argv[10:] for x in open(fn)]; r0 = max([r for r in R if r["p"] == p and r.get("qd", 20) == 20 and abs(r["alpha"]-alpha) < 1e-6 and len(r["B"]) > l and str(r["start"]).startswith(os.environ.get("LABEL", ""))], key=lambda r: r["B"][l]); h0 = np.array(r0["f"]); free = np.flatnonzero(h0 > 0); free = free[free > p//20+3]; n = len(free)
full = lambda h: np.r_[h, h[1:-1][::-1]]; S0 = int(os.environ.get("SEED0", 7000))
def ev(job):
    i, sg, sd = job; h = h0.copy()
    if sg: h[free] = h[free]*np.exp(sg*s0*np.random.default_rng(500+i).choice([-1., 1.], n))
    f = full(h); return bounds(f/f.mean(), alpha, l, U, S0+sd)[l]["B"]
if __name__ == "__main__":
    t0 = time.time(); J = [(i, sg, sd) for i in range(nd) for sg in (1, -1) for sd in range(ns)]+[(0, 0, sd) for sd in range(ns*2)]
    with Pool(nproc) as pool: v = np.array(pool.map(ev, J, chunksize=1))
    V = v[:2*nd*ns].reshape(nd, 2, ns); z = v[2*nd*ns:]; odd = (V[:, 0]-V[:, 1])/2/s0; even = (V[:, 0]+V[:, 1])/2; A, B = odd[:, ::2].mean(1), odd[:, 1::2].mean(1); q = A*B; g2, eg = q.mean(), q.std(ddof=1)/nd**.5
    e_ = even.mean(1); tr = 2*(z.mean()-e_.mean())/s0**2; et = 2*np.hypot(z.std(ddof=1)/len(z)**.5, e_.std(ddof=1)/nd**.5)/s0**2; gain, er = n*g2/2/tr, n*eg/2/tr
    print("p=%d alpha=%g l=%d start %s: n=%d free pairs, %d empty, U=%d, %d directions x %d seeds, s=%g: B(0) %.4f(%.4f), mean at +-s %.4f, |tr H| %.2f(%.2f), sum g^2 %.2e(%.1e) -> gain in bin-to-bin directions %.4f(%.4f)  t %.0f" % (p, alpha, l, r0["start"], n, int((h0[p//20:] == 0).sum()), U, nd, ns, s0, z.mean(), z.std(ddof=1)/len(z)**.5, e_.mean(), tr, et, g2, eg, gain, er, time.time()-t0), flush=True)
    open(out, "a").write(json.dumps(dict(p=p, alpha=alpha, l=l, start=r0["start"], U=U, ndir=nd, nseeds=ns, s=s0, n=n, B0=z.mean(), B0err=z.std(ddof=1)/len(z)**.5, trH=tr, trHerr=et, g2=g2, g2err=eg, gain=gain, gainerr=er, seed0=S0, odd=[round(float(x), 5) for x in odd.mean(1)], odd1=[round(float(x), 5) for x in A], odd2=[round(float(x), 5) for x in B], even=[round(float(x), 5) for x in e_]))+"\n")

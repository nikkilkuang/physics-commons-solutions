"""Are the empty bins of the best weights for B_l really wanted?  An ascent that multiplies f cannot refill a bin with f = 0.
Start: the stored weight with the largest B_l at (p, alpha).  All empty pairs at allowed distances get the value eps x (mean of the occupied bins), for several eps; printed: change of B_l (common random numbers).
usage: reopen.py p alpha l U nseeds nproc in.jsonl [in.jsonl ...]     (4 nseeds seeds)"""
import sys, json, time, numpy as np
from multiprocessing import Pool
from ubfull import best, full, ev
if __name__ == "__main__":
    p, alpha, l, U, ns, nproc = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]); t0 = time.time(); r0 = best(sys.argv[7:], p, alpha, l); h0 = np.array(r0["f"]); d = p//20; E = np.flatnonzero(h0[d:] == 0)+d; m = h0[h0 > 0].mean(); EPS = (.001, .01, .05, .2)
    def refill(e): h = h0.copy(); h[E] = e*m; f = full(h); return f/f.mean()
    print("p=%d alpha=%g l=%d %s: %d empty pairs, U=%d, %d seeds" % (p, alpha, l, r0["start"], len(E), U, 4*ns), flush=True)
    with Pool(nproc) as pool:
        v = np.array(pool.map(ev, [(w, alpha, l, U, 70000+s) for s in range(4*ns) for w in [full(h0)/full(h0).mean()]+[refill(y) for y in EPS]], chunksize=1))[:, 0].reshape(4*ns, -1); x = v[:, 1:]-v[:, :1]
        print("  B_l = %.4f; all refilled: "%v[:, 0].mean()+"  ".join("eps %g: %+.4f(%.4f)" % z for z in zip(EPS, x.mean(0), x.std(0, ddof=1)/(4*ns)**.5))+"   t %.0f" % (time.time()-t0), flush=True)

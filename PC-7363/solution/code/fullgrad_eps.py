"""Dependence of the implicit parts of dB_l/df (fullgrad.py) on the replacement fraction eps, projected on the parts of the derivative (the directions of "ubfull.py test"): reason for the extrapolation used in fullgrad.combine.
usage: fullgrad_eps.py p alpha l U nseeds nproc in.jsonl [in.jsonl ...]     environment LABEL: only weights whose start label begins like this"""
import os, sys, time, json, numpy as np
from multiprocessing import Pool
from fullgrad import *
from ubfull import full, best, gr
EPS = (.7, .5, .35, .25)
if __name__ == "__main__":
    p, alpha, l, U, ns, nproc = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]); r0 = best(sys.argv[7:], p, alpha, l, os.environ.get("LABEL", "")); f = full(np.array(r0["f"])); f = f/f.mean(); s = f > 0; c = lambda g: np.where(s, g-np.sum(f*np.where(s, g, 0), -1, keepdims=True)/np.sum(f), 0)
    with Pool(nproc) as pool:
        m = combine(f, pool.map(gr, [(f, alpha, l, U, 300+k, .5) for k in range(30)], chunksize=1)).mean(0); V = [y/np.sqrt(np.mean(f*y*y)) for y in m]; R = {}          # the directions of "ubfull.py test" for ns = 15, GM = 4
        for e in EPS: R[e] = pool.map(gr, [(f, alpha, l, U, 7000+k, e) for k in range(ns)], chunksize=1)
        print("p=%d alpha=%g l=%d %s, U=%d x %d: responses at eps (im1 of fullgrad), projected on the normalized parts of the derivative" % (p, alpha, l, r0["start"], U, ns))
        for j in range(3):
            for k in range(l):
                q = {e: np.array([np.mean(f*V[j]*c(r['im1'][k])) for r in R[e]]) for e in EPS}; m_ = [q[e].mean() for e in EPS]; x = np.array(EPS); w = np.polyfit(x, np.log(np.abs(m_)), 1)
                print("  along part %d, k = %d: " % (j, k+1)+"  ".join("eps %g: %.3f(%.3f)" % (e, q[e].mean(), q[e].std(ddof=1)/ns**.5) for e in EPS)+"   exponential fit: %.3f exp(%.2f eps)" % (np.sign(m_[0])*np.exp(w[1]), w[0]), flush=True)

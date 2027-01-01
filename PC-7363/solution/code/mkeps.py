"""Strictly positive version of a weight with forbidden allowed-distance bins: every zero at |a| >= d is replaced by eps times the value of the occupied bins, then normalized.
usage: mkeps.py in.npy eps out.npy [qd]   (theta = 2 pi/qd, d = p/qd, default qd = 20)"""
import sys, numpy as np
f = np.load(sys.argv[1]); eps = float(sys.argv[2]); p = len(f); d = p//(int(sys.argv[4]) if len(sys.argv) > 4 else 20); a = np.minimum(np.arange(p), p-np.arange(p)); al = a >= d; o = f > 0; assert not o[~al].any() and np.ptp(f[o]) < 1e-9*f.max()
g = np.where(al & ~o, eps*f.max(), f); g /= g.mean(); assert (g[al] > 0).all() and (g[~al] == 0).all(); np.save(sys.argv[3], g)
print("%s eps=%g: p=%d, %d of %d allowed bins were empty, min/max of the new weight on the allowed bins %.2g/%.3f" % (sys.argv[1], eps, p, (al & ~o).sum(), al.sum(), g[al].min(), g.max()))

"""Exterior certificate (B2), Arb version.  Usage: run_exterior.py [pieces] [tol] [N0] [procs]
Region: s_D >= .999999 about the archived centre (s_D = max|z_i|/l_i, l = (.18,.30)); parameter interval [t_*-.57/N0, t_*] (split into `pieces`).
Shows for every ell >= N0:  Phat > 0 and [4 rhat + (12 K0hat^2 + 2 Riemhat)/ell]/(ell Phat) < tol on every box."""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from multiprocessing import Pool
from exterior import *
XC, JC = arb(-0.26627094068047524), arb(0.6349773266624049); F33, F44 = arb(0.42534474919988874), arb(0.1265107874437668)     # binary64 numbers of the archive, taken exactly
L1, L2 = arb("0.18"), arb("0.30"); TS = (arb("0.9458505407970484632050"), arb("0.9458505407970484632075"))                    # enclosure of t_* (contact.py)
def outside(x0, x1, j0, j1, start):
    """True if the box is certainly inside {s_D <= start} (then it is dropped)"""
    m = arb.max(arb.max(abs((arb(x0)-XC)/(F33*L1)), abs((arb(x1)-XC)/(F33*L1))), arb.max(abs((arb(j0)-JC)/(F44*L2)), abs((arb(j1)-JC)/(F44*L2))))
    return bool(m < start)
def piece(a):
    i, pieces, N0, tol, start, sig = a; tol, start = arb(tol), arb(start)
    ta = TS[0]-arb(sig[0])/N0; tb = TS[1] if sig[1] is None else TS[1]-arb(sig[1])/N0; h = (tb-ta)/pieces                    # adjacent pieces overlap by the ball radii
    EX = Exterior((ta+i*h).lower(), (ta+(i+1)*h).upper()); st = [(-1.0, 1.0, 0.0, 1.0, 0)]
    n_in = n_ok = n_sub = 0; pmin = None; worst = 0.0; deep = 0; wb = None; pb = None
    while st:
        x0, x1, j0, j1, dp = st.pop()
        if outside(x0, x1, j0, j1, start): n_in += 1; continue
        q = EX(x0, x1, j0, j1, N0)
        if q is not None and q['P'] > 0 and q['ratio'] is not None and bool(q['ratio'] < tol):
            n_ok += 1; deep = max(deep, dp); r = float(q['ratio'].upper())*(1+1e-15)
            if r > worst: worst = r; wb = (x0, x1, j0, j1)
            if pmin is None or bool(q['P'] < pmin): pmin = q['P']; pb = (x0, x1, j0, j1)
            continue
        if dp > 40: raise RuntimeError("unresolved box %r %r" % ((x0, x1, j0, j1), q))
        n_sub += 1
        if dp % 2 == 0: m = (x0+x1)/2; st += [(x0, m, j0, j1, dp+1), (m, x1, j0, j1, dp+1)]
        else: m = (j0+j1)/2; st += [(x0, x1, j0, m, dp+1), (x0, x1, m, j1, dp+1)]
    return n_in, n_ok, n_sub, deep, str(pmin.lower().str(8)), worst, wb, pb
def main(pieces=16, tol="0.97", N0=4096, procs=16, start="0.999999", sig=("0.57", None)):
    t0 = time.time(); jobs = [(i, pieces, N0, str(tol), str(start), sig) for i in range(pieces)]
    with Pool(min(procs, pieces)) as pool: R = pool.map(piece, jobs, chunksize=1)
    print("N0=%d, tol=%s, %d parameter pieces of [t_*-%s/N0, %s], start s_D=%s" % (N0, tol, pieces, sig[0], "t_*" if sig[1] is None else "t_*-%s/N0" % sig[1], start))
    print("leaves inside the excluded well %d, accepted exterior leaves %d, subdivisions %d, max depth %d" % (sum(r[0] for r in R), sum(r[1] for r in R), sum(r[2] for r in R), max(r[3] for r in R)))
    pm = min(R, key=lambda r: float(arb(r[4]))); wr = max(R, key=lambda r: r[5])
    print("min Phat > %s at %s ;  max relative loss < %s at %s" % (dn(arb(pm[4]), 6), pm[7], up(arb(wr[5]), 6), wr[6])); print("time %.1f s" % (time.time()-t0))
    return R
if __name__ == "__main__":
    A = sys.argv[1:]; main(int(A[0]) if A else 16, A[1] if len(A) > 1 else "0.97", int(A[2]) if len(A) > 2 else 4096, int(A[3]) if len(A) > 3 else 16)

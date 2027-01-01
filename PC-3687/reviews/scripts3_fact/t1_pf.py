"""Test of the product formula (PF) of 6.3(v) with zeros found by the argument principle + Newton on my own N_I.
For each t: ALL zeros of N_I(.,t) in the box  Re s in [xmin, K+1/2-Re t], |Im s|<=Y  are found (count = argument principle),
their number must be K+1 (zeros f_0..f_K), the largest ones must be close to k-t.  Then
  N_I(s,t)  vs  (3/4)^t (t+1/2)(s-f_0)/Gamma(1-w) prod_{k=1..K} (f_k-s)/(k-w)   at three s.
Also printed: max_{k>K-3}|f_k-(k-t)| (the text only claims O(1/k)), distance |f_0 tau+1|."""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, time
from multiprocessing import Pool
from mylib import *

def job(a):
    t, K = a
    setprec(260)
    t0 = time.time()
    tt = C(t); tau = t + 0.5
    F = lambda s: N_I(s, tt) * (4.0 ** 0)
    # normalise by Gamma(w) growth is not needed: only phases are used in the winding number
    x1 = K + 0.5 - t.real
    xmin = min(-6.0, -1.6 / abs(tau) - 6) if tau.real >= -1e-12 or abs(tau.imag) > 1e-12 else -6.0
    xmin = max(xmin, -140.0) - abs(t.real)
    Y = 3.0 + 1.5 * abs(t.imag) + (1.6 / abs(tau) if abs(tau.imag) > 1e-12 else 0)
    Y = min(Y, 140.0)
    n = count_rect(F, xmin, x1, -Y, Y, 0.45)
    # near the positive axis the zeros are at k-t: start Newton there, the rest by subdivision
    Z = []
    for k in range(int(K * 0.5), K + 1):
        z = newton(F, acb(k) - tt, maxstep=0.4)
        if z is not None and abs(complex(z) - (k - t)) < 0.2: Z.append(z)
    xc = int(K * 0.5) - 0.5 - t.real
    inner = zeros_rect(F, xmin, xc, -Y, Y, 0.45)
    # zeros far from the axis with Re s>xc (f_0 can be there)
    Zall = inner + Z
    if len(Zall) < n:
        extra = zeros_rect(F, xc, x1, 0.21 - min(0, 0) + abs(t.imag) * 0 + max(0, -t.imag), Y, 0.45) + zeros_rect(F, xc, x1, -Y, -0.21 - max(0, t.imag), 0.45)
        Zall += extra
    # f_0 can also be on the real axis among the k-t (tau<0): add missing ones by subdivision
    if len(Zall) < n:
        Zall = zeros_rect(F, xmin, x1, -Y, Y, 0.45)
    dev = max(abs(complex(newton(F, acb(k) - tt, maxstep=0.4)) - (k - t)) for k in (K, K - 1, K - 2))
    # match: f_1..f_K are the zeros nearest to k-t (greedy), f_0 the remaining one
    rem = [complex(z) for z in Zall]; f0 = None
    if len(rem) == K + 1:
        order = sorted(range(len(rem)), key=lambda i: min(abs(rem[i] - (k - t)) for k in range(1, K + 1)), reverse=True)
        f0 = rem[order[0]]
    errs = []
    for s in (acb(-0.7, 0.4), acb(1.3, 0.4), acb(-3.2, 0.1)):
        w = s + tt
        P = acb(1)
        for z in Zall: P *= (z - s)
        for k in range(1, K + 1): P /= (k - w)
        rhs = -(((acb(3) / 4).log() * tt).exp()) * (tt + HALF()) * P * (1 - w).rgamma()
        errs.append(abs(complex(rhs / N_I(s, tt) - 1)))
    return t, K, n, len(Zall), dev, f0, max(errs), time.time() - t0

if __name__ == "__main__":
    jobs = [(-0.5 + 0.3 + 0j, 24), (-0.5 + 0.05 + 0j, 24), (-0.5 + 0.02 + 0j, 24),
            (-0.5 - 0.0995 + 0j, 30), (-0.5 - 0.0922 + 0j, 30), (-0.5 - 0.05 + 0j, 40), (-0.5 - 0.03 + 0j, 55),
            (-0.5 + 0.05j, 30), (-0.5 - 0.04 + 0.03j, 40), (-0.5 - 0.06 - 0.01j, 36),
            (-1.0 + 0j, 26), (-1.3 + 0j, 26), (-2.0 + 0j, 26), (-2.7 + 0j, 26), (-3.6 + 0.8j, 28), (-1.5 - 2.5j, 28),
            (0.0 + 0j, 24), (1.0 + 0j, 24), (2.0 + 0j, 24), (3.5 + 0j, 24), (4.3 - 1.7j, 28), (0.7 + 3.0j, 30)]
    with Pool(6) as p:
        R = p.map(job, jobs, chunksize=1)
    print("t | K | zeros in the box (arg. principle) = K+1? | zeros found | max|f_k-(k-t)|, k=K-2..K | f_0 (zero farthest from the lattice) | max rel. error of (PF) at 3 values of s | sec")
    for t, K, n, m, dev, f0, e, sec in R:
        print("%-16s %3d  %3d %s  %3d  %.1e  %-28s %.1e  %.1f" % (("%.4g%+.4gi" % (t.real, t.imag)), K, n, n == K + 1, m, dev, "-" if f0 is None else "%.6f%+.6fi" % (f0.real, f0.imag), e, sec))

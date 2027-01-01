"""(a) Enhanced crossing symmetry of M_I read off from (PF): partial products
      E_K(s,t) = prod_{k<=K} A_k(t)(s-f_k(t)) / (A_k(s)(t-f_k(s))),  A_0(x)=x+1/2, A_k=1,
    f_k = Lemma-2 functions (k-th real zero).  [GJ, Def. 6]+crossing demands E_K -> 1.  (PF) predicts (3/4)^(s-t).
    Also for a shuffled enumeration.
(b) uniformity of (PF) for tau -> 0: sup over tau of |P_K/N_I-1| at s=s1 for fixed K,
    tau -> 0+ (claimed), tau -> 0- and along complex rays (not claimed in the text) with f_0 := zero nearest to the
    solution of (s+1/2)tau+1-1/s=0, i.e. s ~ -1/tau, the other zeros in lattice order."""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import random
from multiprocessing import Pool
from mylib import *

def real_zeros(t, K):
    """f_0<...<f_K for real t>-1/2 by scanning for sign changes (Lemma 2: all zeros real, simple)"""
    tt = C(t); F = lambda s: float(N_I(s, tt).real) if False else N_I(s, tt).real
    Z = []
    # f_0 is negative and > -1/tau-6 ; scan with step small enough
    lo = -1.6 / (t + 0.5) - 4 - abs(t); hi = K - t + 0.5
    n = int((hi - lo) * 60)
    prev = F(acb(lo)); xp = lo
    for i in range(1, n + 1):
        x = lo + (hi - lo) * i / n
        v = F(acb(x))
        if (v > 0) != (prev > 0):
            z = newton(lambda s: N_I(s, tt), acb((x + xp) / 2), maxstep=(x - xp))
            Z.append(float(z.real))
            # high precision value
            Z[-1] = z.real
        prev = v; xp = x
    return Z

def ec(a):
    s, t, K = a; setprec(220)
    Zt = real_zeros(t, K); Zs = real_zeros(s, K)
    if len(Zt) != K + 1 or len(Zs) != K + 1: return (s, t, K, len(Zt), len(Zs), None, None, None)
    idx = list(range(K + 1))
    def prod(I):
        P = arb(1)
        for k in I:
            P *= (arb(s) - Zt[k]) / (arb(t) - Zs[k])
        return float(P * (arb(t) + arb(1) / 2) / (arb(s) + arb(1) / 2))
    random.seed(1); J = idx[:]; random.shuffle(J);
    return (s, t, K, len(Zt), len(Zs), prod(idx), prod(J[: 0] + sorted(J, key=lambda k: (k % 3, k))), 0.75 ** (s - t))

def unif(a):
    tau, K = a; setprec(260 + int(3 * min(150, abs(1 / tau))))
    t = acb(fmpq(-1, 2)) + tau; F = lambda s: N_I(s, t)
    # anomalous zero
    g = lambda s: (s + HALF()) * tau + 1 - 1 / s
    s0 = -1 / tau - 1.5
    f0 = newton(F, acb(s0), maxstep=0.3)
    Z = []
    for k in range(1, K + 1):
        z = None
        if k > 3: z = newton(F, acb(k) - t, maxstep=0.3)
        if z is None or abs(complex(z) - (k - complex(t))) > 0.45: z = None
        Z.append(z)
    # small ones: solve for all zeros in a box
    small = zeros_rect(F, -1.2, 3 - complex(t).real + 0.5, -1.9, 1.95, 0.3)
    small = [z for z in small if abs(complex(z) - complex(f0)) > 1e-9]
    if len(small) != 3 or any(z is None for z in Z[3:]): return tau, K, None, len(small), None
    Zs = small + Z[3:]
    out = []
    for s1 in (acb(-0.7, 0.4), acb(1.3, 0.3)):
        w = s1 + t; P = (3 * acb(1) / 4).log() * t
        P = P.exp() * tau * (s1 - f0) * (1 - w).rgamma()
        for k, z in enumerate(Zs): P *= (z - s1) / (k + 1 - w)
        out.append(abs(complex(P / F(s1) - 1)))
    return tau, K, complex(f0), 3, max(out)

if __name__ == "__main__":
    with Pool(6) as p:
        print("(a) s, t, K, #zeros, #zeros, E_K natural order, E_K other order (same K+1 zeros), prediction (3/4)^(s-t)")
        for r in p.map(ec, [(0.8, 2.3, 12), (0.8, 2.3, 24), (1.4, 0.65, 16), (1.4, 0.65, 24), (3.6, 1.2, 24), (0.55, 4.25, 24)], chunksize=1): print("   ", r)
        T = [(complex(x), K) for K in (12, 24) for x in (3e-2, 1e-2, -3.03e-2, -1.013e-2, 0.02j, 0.01j, -0.012 + 0.012j)]
        print("(b) tau, K, f_0, max rel. error of P_K (K factors) at two s")
        for r in p.map(unif, T, chunksize=1): print("   ", r)

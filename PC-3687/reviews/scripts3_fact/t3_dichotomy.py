"""6.3(iv), first step of the proof: for tau -> 0+ every zero of N_II(.,-1/2+tau) has a finite limit or behaves like -(1/4)log^2 tau.
(1) zeros of N_II(.,-1/2) (tau=0) in |s|<R: found by argument principle/Newton: list Z0; test of the claimed regions
    |s-(2/pi)sqrt(s)-k|<1/8, one zero in each, for the large ones.
(2) for tau=10^-m: number of zeros in |s|<R (argument principle) = #Z0 + #{j: |zeta_j|^2<R}, zeta_j = solution of (5.4) with lambda=log tau+2 pi i j;
    every zero of Z0 continues to a zero at distance O(tau); every zeta_j continues to a zero -zeta_j^2(1+small);
(3) growth of the diverging zeros: -4 s_j/log^2 tau -> 1 (slowly)."""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import cmath
from multiprocessing import Pool
from mylib import *

def circ(R, n): return [R * cmath.exp(2j * math.pi * (i + 0.37) / n) for i in range(n)]

def tzero(R):
    setprec(330); F = NII_t(acb(fmpq(-1, 2)))
    n = round(winding(F, circ(R, 240)))
    Z = []
    # small ones by subdivision in a box, large ones by Newton from the predicted points s-(2/pi)sqrt s=k
    Z = zeros_rect(F, -4.0, 6.03, -3.1, 3.2, 0.3)
    k0 = 1
    big = []
    for k in range(1, int(R) + 2):
        s = complex(k)
        for _ in range(60): s = k + 2 / math.pi * cmath.sqrt(s)
        z = newton(F, acb(s), maxstep=0.2)
        if z is None: continue
        big.append((k, z))
    for k, z in big:
        zz = complex(z)
        if abs(zz) < R and all(abs(zz - complex(y)) > 1e-8 for y in Z): Z.append(z)
    dev = []
    for z in Z:
        zz = complex(z)
        if zz.real > 6:
            W = zz - 2 / math.pi * cmath.sqrt(zz); dev.append((round(W.real), abs(W - round(W.real))))
    return R, n, [complex(z) for z in Z if abs(complex(z)) < R], dev

def zeta_j(m, j):
    """solution of the exact form of (5.4): 2 zeta = -log tau - 2 pi i j + log( -f(-zeta^2) e^{2 zeta}/(100 K_0) ), K_0 from (5.1); damped iteration in zeta.
    returns (zeta, zeta with omega=0)"""
    tau = acb(10) ** (-m); t = acb(fmpq(-1, 2)) + tau
    bt = beta(t); ft = (f_fun(t) - f_mhalf()) / (100 * tau)
    L = -tau.log() - 2 * acb.pi() * acb(0, 1) * j
    c = ((acb.pi() * acb(1).exp()).sqrt() / (25 * bt)).log()
    z = (L + c) / 2; z00 = z
    for _ in range(200):
        s = -z * z; V = (1 - s).gamma() * (1 - t).gamma() * (1 - s - t).rgamma()
        K0 = (s + HALF()) * (V + beta(s) / 4 + bt / 4) + ft
        q = -f_fun(s) * (2 * z).exp() / (100 * K0)
        zn = (L + q.log()) / 2
        zn = acb(zn.real.mid(), zn.imag.mid())
        d = abs(complex(zn - z)); z = (zn + z) / 2 if d > 1e-3 else zn
        z = acb(z.real.mid(), z.imag.mid())
        if d < 1e-40: break
    return z, z00

def job(a):
    m, R, Z0 = a; setprec(330); tau = 10.0 ** (-m); t = acb(fmpq(-1, 2)) + acb(10) ** (-m)
    F = NII_t(t)
    n = round(winding(F, circ(R, 240)))
    d = 0; bad = 0; cur = []
    for z in Z0:
        y = newton(F, acb(z), maxstep=0.2)
        if y is None: bad += 1; continue
        d = max(d, abs(complex(y) - z)); cur.append(complex(y))
    B = []
    for j in range(-12, 13):
        z1, z0 = zeta_j(m, j); s0 = complex(-z0 * z0)
        if complex(z1).real < 1: continue
        y = newton(F, -z1 * z1, maxstep=0.5)
        if y is None: bad += 1; continue
        y = complex(y)
        if abs(y) < R and all(abs(y - x) > 1e-7 for x in cur + [b[1] for b in B]): B.append((j, y, abs(y / s0 - 1)))
    L = math.log(tau)
    return m, R, n, len(cur), d, len(B), bad, [(j, "%.3f%+.3fi" % (y.real, y.imag), round(abs(-4 * y / L ** 2), 3), round(e, 3)) for j, y, e in B]

if __name__ == "__main__":
    with Pool(6) as p:
        R = 72.3
        _, n0, Z0, dev = p.map(tzero, [R])[0]
        print("tau=0: number of zeros of N_II(.,-1/2) in |s|<%.1f: arg. principle %d, found %d" % (R, n0, len(Z0)))
        print("   small ones:", ["%.4f%+.4fi" % (z.real, z.imag) for z in sorted(Z0, key=abs)[:9]])
        print("   |s-(2/pi)sqrt(s)-k| for the large ones: k from %d to %d, consecutive: %s, max deviation for k>=10: %.3f, k>=30: %.3f, k>=50: %.3f" % (min(k for k, _ in dev), max(k for k, _ in dev), sorted(k for k, _ in dev) == list(range(min(k for k, _ in dev), max(k for k, _ in dev) + 1)), max(e for k, e in dev if k >= 10), max(e for k, e in dev if k >= 30), max(e for k, e in dev if k >= 50)))
        print("tau, #zeros in |s|<R (arg. pr.), = #(finite limit)+#(diverging)?, max distance to the limit zeros / tau, diverging zeros (j, s, 4|s|/log^2 tau, |s/s_(5.4),omega=0 -1|)")
        for r in p.map(job, [(m, R, Z0) for m in (3, 4, 5, 6, 7, 8, 10, 12)], chunksize=1):
            m, R, n, na, d, nb, bad, B = r
            print("  1e-%d: %d = %d + %d: %s; %.3g; newton failures %d; %s" % (m, n, na, nb, n == na + nb, d * 10 ** m, bad, B))

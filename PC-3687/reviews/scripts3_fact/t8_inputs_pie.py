"""(a) spot checks of the inputs used in 6.3(iv) and Section 4: Lemma 3(ii),(iii), (5.2), |sin(pi s)K_0|<=C|s|e^{pi|Im s|}, 'one zero in each |s-(2/pi)sqrt s-k|<1/8' for small tau.
(b) independent scan of (PIE) for M_II: random t in D_II, 1/2<Re t<9; all zeros in a box (arg. principle); |f'| r^(1/2) with r=min(1, distance to the nearest
    branch point), branch points with |Im t|<0.75 located by my own Newton search (a lower bound of the true r, so the numbers are lower bounds of |f'| r_true^(1/2))."""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import cmath, random, sys, time
from multiprocessing import Pool
from mylib import *
import t6_misc as T6

def checks():
    setprec(420); c = math.sqrt(math.pi * math.e)
    print("(a) Lemma 3(ii): |f/(sqrt(pi e) z^2 e^{-2z})-1|*|z|^(1/2):", ["%s: %.3f" % (z, abs(complex(f_fun(-acb(z) * acb(z)) * (2 * acb(z)).exp() / (acb(z) * acb(z)) / c) - 1) * abs(z) ** 0.5) for z in (complex(5), complex(20), 1 + 10j, 1 + 30j, 3 - 25j)])
    out = []
    for s in (30.3, 100.6, 400.2, 30.3 + 2j, 100.4 + 15j, 400.1 - 30j):
        S = acb(s); r = S.sqrt(); v = (acb.pi() * S).sin() * f_fun(S) + c * S * (acb.pi() * S - 2 * r).sin()
        out.append("%s: %.3f" % (s, abs(complex(v)) / (abs(s) ** 0.5 * math.exp(math.pi * abs(complex(s).imag)))))
    print("    Lemma 3(iii): |sin(pi s)f+sqrt(pi e)s sin(pi s-2 sqrt s)|/(|s|^(1/2)e^{pi|Im s|}):", out)
    out = []; o2 = []
    for tau in (1e-3, -0.1 + 0.05j, 0.12j):
        t = acb(-0.5) + acb(tau); bt = beta(t); ft = (f_fun(t) - f_mhalf()) / (100 * acb(tau))
        for z in (6 + 0j, 1 + 12j, 20 + 0j, 1.01 - 40j):
            s = -acb(z) * acb(z); K0 = (s + HALF()) * ((1 - s).gamma() * (1 - t).gamma() * (1 - s - t).rgamma() + beta(s) / 4 + bt / 4) + ft
            out.append(abs(complex(K0 / (acb(z) * acb(z) * bt) * (-4)) - 1) * abs(z) ** 0.75)
        for s in (20.5, 80.2 + 3j, 300.7 - 10j, 50.0001):
            S = acb(s); K0 = (S + HALF()) * ((1 - S).gamma() * (1 - t).gamma() * (1 - S - t).rgamma() + beta(S) / 4 + bt / 4) + ft
            o2.append(abs(complex((acb.pi() * S).sin() * K0)) / (abs(s) * math.exp(math.pi * abs(complex(s).imag))))
    print("    (5.2): max |K_0/(-z^2 beta(t)/4)-1| |z|^(3/4) = %.3f ;  max |sin(pi s)K_0|/(|s|e^{pi|Im s|}) = %.3f" % (max(out), max(o2)))
    dev = []
    for tau in (0, 1e-4, 1e-3):
        F = NII_t(acb(-0.5) + acb(tau))
        for k in (60, 150, 400, 900):
            s = complex(k)
            for _ in range(60): s = k + 2 / math.pi * cmath.sqrt(s)
            z = newton(F, acb(s), maxstep=0.2); zz = complex(z); W = zz - 2 / math.pi * cmath.sqrt(zz); dev.append((tau, k, round(abs(W - k), 4)))
    print("    |s-(2/pi)sqrt(s)-k| at the zero:", dev)

def bps(a):
    x, ys = a; setprec(150); out = []
    box = lambda s, t: 0.1 < t.real < 10.4 and abs(t.imag) < 0.9 and -2.5 < s.real < 0.9 and abs(s.imag) < 2.6
    for y in ys:
        for u in (-1.2, -0.6, -0.1, 0.35):
            for v in (-1.6, -0.9, -0.3, 0.3, 0.9, 1.6):
                r = T6.solve_bp(NII_t, acb(u, v), acb(x, y), acb(2) ** (-45), it=12, tol=1e-9, box=box)
                if r: out.append((complex(r[1]), complex(r[0])))
    return out

def scan(a):
    t, B = a; setprec(190); F = NII_t(acb(t)); h = acb(2) ** (-60); Fp = NII_t(acb(t) + h); Fm = NII_t(acb(t) - h)
    x0, x1 = -t.real * 1.3 - 4.0, 6.51 - 0.0; Y = 0.75 * t.real + 3.02
    n = count_rect(F, x0, x1, -Y, Y, 0.35); Z = zeros_rect(F, x0, x1, -Y, Y, 0.35, n)
    r = min([1.0] + [min(abs(t - b), abs(t - b.conjugate())) for b in B]); m = 0
    for z in Z:
        d = abs(complex(-(Fp(z) - Fm(z)) / (F(z + h) - F(z - h)))); m = max(m, d)
    return t, n, len(Z), m, r, m * r ** 0.5

if __name__ == "__main__":
    t0 = time.time()
    if len(sys.argv) < 2 or sys.argv[1] == "a": checks()
    if len(sys.argv) < 2 or sys.argv[1] == "b":
        random.seed(11)
        with Pool(6) as p:
            R = p.map(bps, [(0.35 + 0.33 * i, (0.0, 0.2, 0.42, 0.65)) for i in range(30)], chunksize=1); U = []
            for t, s in sorted((q for r in R for q in r), key=lambda q: q[0].real):
                if t.imag < 0: t = t.conjugate()
                if t.imag < 0.75 and all(abs(t - u) > 1e-5 for u in U): U.append(t)
            print("(b) branch points found, |Im t|<0.75, 0.1<Re t<10.4 (Im>=0):", ["%.4f%+.4fi" % (u.real, abs(u.imag)) for u in U], "sec", round(time.time() - t0, 1), flush=True)
            T = [complex(random.uniform(0.5, 9), random.uniform(-0.25, 0.25)) for _ in range(100)]
            S = p.map(scan, [(t, U) for t in T], chunksize=1)
        print("    100 random t in D_II: zeros %d, all counts equal: %s; max |f'| = %.3f; max |f'| r^(1/2) = %.3f at t=%s" % (sum(q[2] for q in S), all(q[1] == q[2] for q in S), max(q[3] for q in S), max(q[5] for q in S), max(S, key=lambda q: q[5])[0]))
    print("sec", round(time.time() - t0, 1))

"""(a) branch points of N_II quoted in Remark 4.1 (real: k=2,4,6,10,40; complex: 3.8601+-0.0137i, 5.9417+-0.1721i): N=N_s=0, N_t, N_ss != 0.
(b) search for ALL solutions of N=N_s=0 with 1/2<Re t<6.3, |Im t|<1/4, -1.7<Re s<0.6, |Im s|<1.7 from a grid of starting points (own Newton).
(c) [GJ, Sec. 7.2] example M=G(-s)G(-t)/G(-s-t)+G(1/2-s)G(1/2-t)/G(1-s-t): branch points near t=1/2 (Remark 2.2), |t*-1/2| sqrt|s*| -> 1/(2 sqrt pi)=0.28209.
(d) M_II near t=-1/2: Hadamard product with NON-power A_n = 1/(s0-f_n(t)) and B_n=exp(-(s-s0)/(s0-f_n)) : converges uniformly for tau->0
    (error ~ 1/R for the product over |f_n|<R), in contrast to A_n ~ a tau^alpha (6.3(iv)). So the break-down in 6.3(iv) concerns the prescribed form of A_n."""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import cmath, time, random
from multiprocessing import Pool
from mylib import *
import t3_dichotomy as T3

def mid(z): return acb(z.real.mid(), z.imag.mid())

def solve_bp(F2, s, t, h, it=30, tol=1e-25, box=None):
    """Newton for F2(s,t)=d_s F2=0; F2(t) returns a function of s"""
    for _ in range(it):
        A, B, D = F2(t), F2(t + h), F2(t - h)
        a = [A(s - h), A(s), A(s + h)]; b = [B(s - h), B(s), B(s + h)]; d = [D(s - h), D(s), D(s + h)]
        f = a[1]; fs = (a[2] - a[0]) / (2 * h); ft = (b[1] - d[1]) / (2 * h); fss = (a[2] - 2 * f + a[0]) / (h * h); fst = (b[2] - b[0] - d[2] + d[0]) / (4 * h * h)
        det = fs * fst - ft * fss
        ds = (f * fst - ft * fs) / det; dt = (fs * fs - f * fss) / det
        q = max(abs(complex(ds)), abs(complex(dt)))
        if not q == q: return None
        lam = min(1.0, 0.2 / q) if q > 0 else 1.0
        s = mid(s - ds * lam); t = mid(t - dt * lam)
        if box and not box(complex(s), complex(t)): return None
        if q < tol: return s, t, complex(ft / fss), complex(ft), complex(fss)
    return None

def quoted(a):
    s, t = a; setprec(300)
    r = solve_bp(NII_t, acb(s), acb(t), acb(2) ** (-90))
    return a, None if r is None else (complex(r[1]), complex(r[0]), r[2])

def grid(a):
    x, ys = a; setprec(150); out = []
    box = lambda s, t: 0.4 < t.real < 6.5 and abs(t.imag) < 0.4 and -2 < s.real < 0.75 and abs(s.imag) < 2
    for y in ys:
        for u in (-1.2, -0.7, -0.3, 0.05, 0.4):
            for v in (-1.2, -0.6, -0.15, 0.15, 0.6, 1.2):
                r = solve_bp(NII_t, acb(u, v), acb(x, y), acb(2) ** (-45), it=14, tol=1e-9, box=box)
                if r: out.append((complex(r[1]), complex(r[0])))
    return out

def gj(k):
    setprec(200)
    def F2(t):
        # common factor sin(pi(s+t)) removed: M = sin(pi w)[ G(-t)G(1+w)/(G(1+s) sin pi s) + G(1/2-t)G(w)/(G(1/2+s) cos pi s) ]; numerator, divided by G(w)
        ga = (-t).gamma(); gb = (HALF() - t).gamma(); pi = acb.pi()
        return lambda s: ga * (s + t) * (1 + s).rgamma() * (pi * s).cos() * (HALF() + s).gamma() + gb * (pi * s).sin()
    best = []
    im = math.log(8 * math.pi * k) / (2 * math.pi)
    for sg in (1, -1):
        for sh in (1, -1):
            t0 = 0.5 + sg * 1j * 0.28209 / math.sqrt(k)
            for ds in (-0.4, -0.2, 0, 0.2, 0.4):
                r = solve_bp(F2, acb(k + ds, sh * im), acb(t0), acb(2) ** (-60), it=60, tol=1e-15, box=lambda s, t: abs(t - 0.5) < 0.3 and abs(s - k) < 4)
                if r and all(abs(complex(r[1]) - b[0]) > 1e-9 for b in best): best.append((complex(r[1]), complex(r[0])))
    best.sort(key=lambda q: abs(q[1] - k))
    return k, [("%.6f%+.6fi" % (t.real, t.imag), "%.4f%+.4fi" % (s.real, s.imag), round(abs(t - 0.5) * math.sqrt(abs(s)), 4)) for t, s in best if t.imag > 0][:3]

def hadamard(a):
    m, R, Z0 = a; setprec(330); t = acb(fmpq(-1, 2)) + acb(10) ** (-m); F = NII_t(t)
    Z = [newton(F, acb(z), maxstep=0.2) for z in Z0]
    for j in range(-12, 13):
        z1, _ = T3.zeta_j(m, j)
        if complex(z1).real < 1: continue
        if abs(complex(z1)) ** 2 > 74: continue
        y = newton(F, -z1 * z1, maxstep=0.5)
        if y is not None and abs(complex(y)) < 72.3 and all(abs(complex(y - x)) > 1e-7 for x in Z): Z.append(y)
    s0 = acb(-1.5, 0.7); h = acb(2) ** (-100); N0 = F(s0); b = (F(s0 + h) - F(s0 - h)) / (2 * h) / N0
    res = []
    for RR in (18.0, 36.0, 72.3):
        e = 0
        for s in (acb(0.3, 0.4), acb(-3.0, -0.5)):
            P = N0 * (b * (s - s0)).exp()
            for z in Z:
                if abs(complex(z)) < RR:
                    y = (s - s0) / (s0 - z); P *= (1 + y) * (-y).exp()
            e = max(e, abs(complex(P / F(s) - 1)))
        res.append(e)
    # for comparison: the same finite product with A_n = 1 : factor (s1-f_n) of the diverging zeros only
    div = 1.0
    for z in Z:
        if all(abs(complex(z) - q) > 1.0 for q in Z0): div *= abs(complex(acb(0.3, 0.4) - z))
    return m, len(Z), ["%.3f" % x for x in res], "%.3g" % div

if __name__ == "__main__":
    t0 = time.time()
    with Pool(6) as p:
        print("(a) start -> t*, s*, N_t/N_ss")
        for r in p.map(quoted, [(-0.385, 1.5595), (-0.364, 3.7853), (-0.064, 5.7667), (0.0127, 9.7402), (0.056, 39.7562), (-0.276 - 0.071j, 3.8601 + 0.0137j), (-0.422 + 0.085j, 5.9417 + 0.1721j)], chunksize=1): print("   ", r)
        R = p.map(grid, [(x, (0.0, 0.08, 0.16, 0.24)) for x in [0.55 + 0.35 * i for i in range(17)]], chunksize=1)
        U = []
        for t, s in sorted((q for r in R for q in r), key=lambda q: q[0].real):
            if t.imag < -1e-9: t, s = t.conjugate(), s.conjugate()
            if 0.5 < t.real < 6.3 and t.imag < 0.25 and all(abs(t - u[0]) > 1e-5 for u in U): U.append((t, s))
        print("(b) all solutions found with t in D_II, Re t<6.3 (up to conjugation):", ["%.5f%+.5fi (s=%.4f%+.4fi)" % (t.real, abs(t.imag) if abs(t.imag) > 1e-9 else 0, s.real, s.imag) for t, s in U], "sec", round(time.time() - t0, 1))
        print("(c) [GJ 7.2] k, (t*, s*, |t*-1/2| sqrt|s*|):")
        for r in p.map(gj, (4, 16, 64, 256, 1024), chunksize=1): print("   ", r)
        _, n0, Z0, dev = p.map(T3.tzero, [72.3])[0]
        print("(d) tau=10^-m: m, #zeros used, max rel. error of the Hadamard product over |f_n|<18, 36, 72 ; product of |s1-f_n| over the diverging zeros (|f_n|<72)")
        for r in p.map(hadamard, [(m, 72.3, Z0) for m in (2, 3, 4, 6, 8, 12, 20, 40)], chunksize=1): print("   ", r)
    print("sec", round(time.time() - t0, 1))

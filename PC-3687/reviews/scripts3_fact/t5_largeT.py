"""Section 4, Step 3 and Remark 4.1 for large T, with exact evaluation of H = 4 Gamma(1-s) N_II / ((s+1/2)(t+1/2) Gamma(t)) = 4G+1+r.
(1) constants: sup |r| on |s+1/2|>=3/8, Re s<=1/4 (text: <0.94), number of zeros in |s+1/2|<=3/8 (text: exactly one for large T, t in D*)
(2) branch points near even k (real) and odd k (complex): Newton for H=H_s=0; comparison with t^s=(-1)^k E Lambda/(4 Gamma(1-s)), s=k-t-1/Lambda;
    imaginary distance vs 2 pi/log T; local constant |f'| sqrt(2 r Lambda) -> 1 (from (4.7): theta-theta*=-x^2/2)
(3) sup of |f'|/(1+(r log|t|)^(-1/2)) over the two zeros of the colliding pair, t in discs around t*."""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import cmath, sys, time
from multiprocessing import Pool
from mylib import *

class H_t:
    def __init__(self, t):
        self.t = t = C(t); self.sn = (acb.pi() * t).sin(); self.b1 = beta(1 - t); self.gt = t.gamma()
        self.sf = acb.pi() * phi(t) / self.gt      # sin(pi t) f(t)
        self.fm = f_mhalf()
    def r(self, s):
        s = C(s); t = self.t; h = HALF()
        r0 = self.sn / acb.pi() * (beta(s) - self.b1)
        p = (self.sn * (f_fun(s) - self.fm) + self.sf) / (25 * acb.pi() * (s + h) * (t + h))
        return r0 + p
    def G(self, s):
        s = C(s); return (1 - s).gamma() / self.gt * (1 - s - self.t).rgamma()
    def __call__(self, s):
        return 4 * self.G(s) + 1 + self.r(s)

def bits(T): return int(260 + 6.5 * math.sqrt(T))

def consts(a):
    T, y = a; setprec(bits(T)); H = H_t(acb(T, y)); m = 0; arg = None
    pts = [complex(0.25, v) for v in [0, 0.05, 0.1, 0.2, 0.4, 0.8, 1.5, 3, 6, 12]] + [complex(0.25, -v) for v in [0.05, 0.1, 0.2, 0.4, 0.8, 1.5]]
    pts += [-0.5 + 0.375 * cmath.exp(2j * math.pi * i / 48) for i in range(48)] + [complex(u, 0) for u in (0.2, 0.1, 0.0, -0.05, -0.1, -1, -2, -5, -20)]
    pts = [q for q in pts if q.real <= 0.2500001 and abs(q + 0.5) >= 0.37499]
    for q in pts:
        v = abs(complex(H.r(acb(q) + acb(1e-13))))
        if v > m: m, arg = v, q
    F = lambda s: H(s) * (C(s) + HALF())
    n = round(winding(F, [-0.5 + 0.375 * cmath.exp(2j * math.pi * i / 64) for i in range(64)]))
    return T, y, m, arg, n

def derivs(s, t, h):
    A, B, D = H_t(t), H_t(t + h), H_t(t - h)
    a = [A(s - h), A(s), A(s + h)]; b = [B(s - h), B(s), B(s + h)]; d = [D(s - h), D(s), D(s + h)]
    return a[1], (a[2] - a[0]) / (2 * h), (b[1] - d[1]) / (2 * h), (a[2] - 2 * a[1] + a[0]) / (h * h), (b[2] - b[0] - d[2] + d[0]) / (4 * h * h)

def mid(z): return acb(z.real.mid(), z.imag.mid())

def branch(a):
    k, m = a          # Im s ~ (2 pi m + pi (k odd))/log T
    setprec(bits(k)); h = acb(2) ** (-70); L = math.log(k)
    s = complex(0.05, 0)
    for _ in range(200):
        t = k - s - 1 / L; Lt = cmath.log(t); E = 1 + complex(H_t(acb(t)).r(acb(s))) if _ % 20 == 0 else E
        g = complex((1 - acb(s)).gamma())
        s = 0.5 * s + 0.5 * (cmath.log(E * Lt / (4 * g)) + 1j * math.pi * (k % 2) + 2j * math.pi * m) / Lt
    s0, t0 = s, k - s - 1 / L
    S, T = acb(s0), acb(t0)
    for it in range(40):
        f, fs, ft, fss, fst = derivs(S, T, h)
        det = fs * fst - ft * fss; ds = (f * fst - ft * fs) / det; dt = (fs * fs - f * fss) / det
        q = max(abs(complex(ds)), abs(complex(dt))); lam = min(1.0, 0.1 / q) if q > 0 else 1.0
        S = mid(S - ds * lam); T = mid(T - dt * lam)
        if q < 1e-16: break
    f, fs, ft, fss, fst = derivs(S, T, h); s1, t1 = complex(S), complex(T); L1 = abs(cmath.log(t1))
    loc = abs(complex(ft / fss)) * L1            # from (4.7): (s-s*)^2 = -2 (t-t*)/Lambda  <=> |N_t/N_ss| = 1/Lambda
    # sup of |f'|/(1+(r L)^(-1/2)) on circles about t*
    sup = 0; near = None
    for rr in (0.02, 0.2, 1.0, 2.0):
        r = rr / L1
        if r > 0.25: continue
        for j in range(6):
            tt = T + acb(r * cmath.exp(2j * math.pi * (j + 0.3) / 6)); H = H_t(tt); Hp = H_t(tt + h); Hm = H_t(tt - h)
            root = cmath.sqrt(complex(-2 * ft / fss * (tt - T)))
            for sg in (1, -1):
                z = newton(H, S + acb(sg * root), maxstep=0.1)
                if z is None: continue
                d = abs(complex(-(Hp(z) - Hm(z)) / (H(z + h) - H(z - h))))
                sup = max(sup, d / (1 + (r * L1) ** -0.5))
                if rr == 0.02: near = d * math.sqrt(2 * r * L1)
    return k, m, t0, t1, s1, it, loc, near, sup

if __name__ == "__main__":
    t0 = time.time()
    with Pool(6) as p:
        print("(1) T, Im t, sup|r| on the sample (|s+1/2|>=3/8, Re s<=1/4), attained at s, #zeros in |s+1/2|<=3/8")
        for r in p.map(consts, [(T + 0.37, y) for T in (3, 10, 100, 1000, 10000) for y in (0.0, 0.374)] + [(100.5, 0.374), (1000.5, 0.374), (10000.5, 0.374)], chunksize=1): print("   ", r)
        print("(2),(3) k, m | predicted t* | t* | s* | Newton steps | |N_t/N_ss| log|t| (->1) | |f'| sqrt(2 r log|t|) at r=0.02/log|t| (->1) | sup |f'|/(1+(r log|t|)^(-1/2)), r<=2/log|t|")
        for r in p.imap(branch, [(10, 0), (100, 0), (1000, 0), (10000, 0), (40000, 0), (101, 0), (1001, 0), (10001, 0), (1001, -1), (1000, 1), (10000, 1)], chunksize=1):
            k, m, a, b, s, it, loc, near, sup = r
            print("    %6d %2d | %.4f%+.4fi | %.6f%+.6fi | %.5f%+.5fi | %2d | %.3f | %s | %.3f" % (k, m, a.real, a.imag, b.real, b.imag, s.real, s.imag, it, loc, "-" if near is None else "%.3f" % near, sup))
    print("sec", round(time.time() - t0, 1))

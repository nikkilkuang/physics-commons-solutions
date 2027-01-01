"""Remark 4.1: two real zeros of N_II collide between t=1 and t=2.
(1) number of real zeros in (-60,1) for t in (1,2) (sign changes on a grid; N_II real for real s,t) and number of zeros of N_II(.,t) in a box around (-3,1) (arg. principle);
(2) the collision point: N=N_s=0, 40 digits; N_t and N_ss there: N_t != 0 and N_ss != 0 means a genuine square-root branch point
    (f' unbounded); N_t=0 would be a cusp/node, for which f' could stay bounded -- the counting argument of the text does not exclude it;
(3) f_0 (= the unique zero < -1/2 for t<1) continued along the real axis is the smaller one of the two;
(4) f_0'(t) (t*-t)^(1/2) -> sqrt(-N_t/(2 N_ss)) =: c.
(5) t slightly above t*: the two zeros are complex conjugate."""
import os; os.environ["OMP_NUM_THREADS"] = "1"
from multiprocessing import Pool
from mylib import *

def real_count(t):
    setprec(160); F = NII_t(acb(t)); n = 0; Z = []
    xs = [-60 + 0.25 * i for i in range(228)] + [-3 + 0.004 * i for i in range(1000)]   # up to 0.996
    xs = [x for x in xs if x < 0.9999] + [0.9999]
    prev = None
    for x in xs:
        v = float((F(acb(x)) * (1 - acb(x)).gamma()).real)
        if prev is not None and (v > 0) != (prev[1] > 0): n += 1; Z.append(round((x + prev[0]) / 2, 3))
        prev = (x, v)
    box = count_rect(F, -6.0, 0.9999, -3.0, 3.0, 0.2)
    return t, n, Z, box

def derivs(s, t, h):
    f = lambda a, b: NII_t(t + b * h)(s + a * h)
    f00 = f(0, 0); fp0 = f(1, 0); fm0 = f(-1, 0); f0p = f(0, 1); f0m = f(0, -1)
    fs = (fp0 - fm0) / (2 * h); fss = (fp0 - 2 * f00 + fm0) / (h * h); ft = (f0p - f0m) / (2 * h)
    fst = (f(1, 1) - f(1, -1) - f(-1, 1) + f(-1, -1)) / (4 * h * h)
    return f00, fs, ft, fss, fst

def branch(s, t):
    setprec(400); h = acb(2) ** (-120); s, t = C(s), C(t)
    for _ in range(40):
        f, fs, ft, fss, fst = derivs(s, t, h)
        det = fs * fst - ft * fss
        ds = (f * fst - ft * fs) / det; dt = (fs * fs - f * fss) / det
        s = s - ds; t = t - dt
        s = acb(s.real.mid(), s.imag.mid()); t = acb(t.real.mid(), t.imag.mid())
        if abs(complex(ds)) + abs(complex(dt)) < 1e-45: break
    return s, t, derivs(s, t, h)

if __name__ == "__main__":
    ts = [1.0005, 1.05, 1.2, 1.4, 1.55, 1.559, 1.5599, 1.6, 1.7, 1.8, 1.9, 1.95, 1.9995]
    with Pool(6) as p:
        print("(1) t, #sign changes on (-60,1), positions, #zeros in the box (-6,1)x(-3,3)")
        for r in p.map(real_count, ts, chunksize=1): print("   ", r)
    s, t, (f, fs, ft, fss, fst) = branch(acb(-0.385), acb(1.5595))
    print("(2) t* =", t.real.str(30, radius=False), " s* =", s.real.str(30, radius=False), " Im:", float(t.imag), float(s.imag))
    print("    N=%.1e  N_s=%.1e  N_t=%.6g  N_ss=%.6g" % (abs(complex(f)), abs(complex(fs)), complex(ft).real, complex(fss).real))
    c = math.sqrt(abs(complex(ft).real / (2 * complex(fss).real)))
    print("    s-s* = +- sqrt(-2 N_t/N_ss (t-t*)); -2N_t/N_ss = %.6f (negative: real for t<t*, complex for t>t*); predicted lim |f'|(t*-t)^(1/2) = %.6f" % (complex(-2 * ft / fss).real, c))
    setprec(300)
    # (3) continuation of f_0 from t=0.9 along the real axis
    x = newton(NII_t(acb(0.9)), acb(-0.51), maxstep=0.05); tt = 0.9; tstar = complex(t).real
    tr = []
    steps = [0.9 + 1e-7 + 0.01 * i for i in range(1, 66)] + [tstar - d for d in (5e-3, 2e-3, 1e-3, 3e-4, 1e-4, 1e-5, 1e-6)]
    for u in steps:
        x = newton(NII_t(acb(u)), x, maxstep=0.02); tr.append((u, float(x.real), float(x.imag)))
    print("(3) f_0 continued: ", [(round(u, 6), round(a, 6)) for u, a, b in tr if any(abs(u - q) < 1e-6 for q in (0.91, 1.0, 1.2, 1.4, 1.5)) or u > 1.5545], " max|Im| %.1e" % max(abs(b) for _, _, b in tr))
    h = acb(2) ** (-100)
    for d in (1e-2, 1e-4, 1e-6):
        T = t - acb(d); y = newton(NII_t(T), s - acb((complex(-2 * ft / fss).real * -d) ** 0.5), maxstep=0.05); _, a, b, _, _ = derivs(y, T, h)
        print("(4) t*-t=%.0e: smaller zero %.8f, f'(t)(t*-t)^(1/2) = %.6f" % (d, float(y.real), complex(-b / a).real * d ** 0.5))
    for d in (1e-3, 1e-2):
        T = t + acb(d); y = newton(NII_t(T), s + acb(0, (abs(complex(-2 * ft / fss).real) * d) ** 0.5), maxstep=0.05); print("(5) t-t*=%.0e: zero %.6f%+.6fi" % (d, float(y.real), float(y.imag)))

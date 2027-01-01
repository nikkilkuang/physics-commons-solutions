"""(a) 6.3(iii) for M_I: f_0 continued once around |t+1/2|=r (start t0=-1/2+r) and then along the real axis to the common base point -1/2+0.12:
    for r between the two branch points with the same k one gets a different lattice zero for every k (=> as many branches as one likes);
    for r outside these short intervals f_0 is restored.  Compare with 'one or two turns'.
(b) repair for 'M_II is not PIE in the literal sense': for even k and real t put s=k-1/log t-t (omega=-1 in Step 3(c)).  H=4G+1+r is >0 at s=0 and <0 at s=1/4,
    so by the intermediate value theorem there is a REAL zero with omega=-1, hence case (c) occurs on the real axis and gives a real square-root branch point.
(c) M_I, tau<0, near resonance: (PF) with f_0 := the zero that is left over when the others are matched to the lattice; sup of the error for fixed K as tau->0-."""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import cmath, time
from multiprocessing import Pool
from mylib import *
import t5_largeT as T5

def mid(z): return acb(z.real.mid(), z.imag.mid())

def track(F2, z, path, maxit=8):
    """continue the zero z of F2(t) along the polygon path: Euler predictor dz/dt=-F_t/F_s, Newton corrector, step halving"""
    z = C(z); told = path[0]; h = acb(2) ** (-50)
    def slope(z, t):
        F = F2(acb(t)); d = (F(z + h) - F(z - h)) / (2 * h); dt = (F2(acb(t) + h)(z) - F2(acb(t) - h)(z)) / (2 * h); return -dt / d
    sl = slope(z, told)
    for tn in path[1:]:
        stack = [tn]
        while stack:
            t1 = stack[-1]; F = F2(acb(t1)); w0 = z + sl * acb(t1 - told); w = w0; ok = False
            for _ in range(maxit):
                d = (F(w + h) - F(w - h)) / (2 * h); st = F(w) / d; q = abs(complex(st))
                if not q < 0.2: break
                w = mid(w - st)
                if q < 1e-15: ok = True; break
            sn = slope(w, t1) if ok else None
            if ok and abs(complex(w - w0)) < 0.03 and abs(complex(sn - sl)) * abs(t1 - told) < 0.06:
                z = w; told = t1; sl = sn; stack.pop()
            else:
                if abs(t1 - told) < 1e-10: return None
                stack.append((t1 + told) / 2)
    return z

def loop(a):
    r, lab, turns = a; setprec(300)
    F2 = lambda t: (lambda s: N_I(s, t))
    t0 = -0.5 + r
    s0 = newton(F2(acb(t0)), acb(-1 / r - 1.5), maxstep=0.3)
    circ = [-0.5 + r * cmath.exp(2j * math.pi * i / 240) for i in range(241)]
    s1 = track(F2, s0, circ)
    ax = [t0 + (-0.5 + 0.12 - t0) * i / 20 for i in range(21)]
    b0 = track(F2, s0, ax); b1 = None if s1 is None else track(F2, mid(acb(s1.real)), ax)
    s2 = None if (s1 is None or turns < 2) else track(F2, s1, circ)
    g = lambda z: None if z is None else "%.6f%+.1ei" % (float(z.real), float(z.imag))
    return lab, r, g(s0), g(s1), g(s2), "at t=-0.38:", g(b0), g(b1)

def ivt(k):
    setprec(T5.bits(k));
    def Hr(sv):          # real t with k-1/log t-t=sv
        t = k - sv - 1 / math.log(k)
        for _ in range(60): t = k - sv - 1 / math.log(t)
        return float(T5.H_t(acb(t))(acb(sv)).real), t
    a, b = 1e-9, 0.25; fa, _ = Hr(a); fb, _ = Hr(b)
    if fa * fb > 0: return k, fa, fb, None
    for _ in range(50):
        c = (a + b) / 2; fc, t = Hr(c)
        if fc * fa > 0: a = c
        else: b = c
    return k, round(fa, 3), round(fb, 3), ("t=%.6f" % t, "s=%.5f" % a)

def leftside(a):
    tau, K = a; setprec(260); t = acb(fmpq(-1, 2)) + acb(tau); F = lambda s: N_I(s, t); x = tau - 0.5
    M = int(1 / abs(tau)) + 6
    # all real/complex zeros with Re s in (-1.2, M+1/2-x): count must be M+1
    cnt = count_rect(F, -1.2, M + 0.5 - x, -1.5, 1.5, 0.35)
    Z = zeros_rect(F, -1.2, 4.5 - x, -1.5, 1.5, 0.35)
    for k in range(5, M + 1):
        z = newton(F, acb(k - x), maxstep=0.2)
        if z is not None and all(abs(complex(z) - complex(y)) > 1e-12 for y in Z) and abs(complex(z).real - (k - x)) < 0.5: Z.append(z)
    if len(Z) < cnt:
        c0 = 1 / abs(tau) - 1.5
        for y in zeros_rect(F, c0 - 1.6, c0 + 1.63, -1.5, 1.52, 0.2):
            if all(abs(complex(z) - complex(y)) > 1e-12 for z in Z): Z.append(y)
    if len(Z) != cnt or cnt != M + 1: return tau, K, "count", cnt, len(Z), M + 1
    # match to the lattice, f_0 = remaining one
    R = list(Z); lab = {}
    for k in range(1, M + 1):
        i = min(range(len(R)), key=lambda i: abs(complex(R[i]) - (k - x))); lab[k] = R.pop(i)
    f0 = R[0]; e = 0
    for s1 in (acb(-0.7, 0.4), acb(1.3, 0.3)):
        w = s1 + t; P = ((3 * acb(1) / 4).log() * t).exp() * acb(tau) * (s1 - f0) * (1 - w).rgamma()
        for k in range(1, K + 1): P *= (lab[k] - s1) / (k - w)
        e = max(e, abs(complex(P / F(s1) - 1)))
    return tau, K, "f_0=%.4f%+.4fi" % (complex(f0).real, complex(f0).imag), "%.1e" % e, "K*error=%.3f" % (K * e)

if __name__ == "__main__":
    import sys
    t0 = time.time(); part = sys.argv[1]
    with Pool(6) as p:
        if part == "a":
            print("(a) k, r, f_0(t0), after 1 turn, after 2 turns, both (f_0 and the zero after one turn) continued to t=-0.38")
            P = {7: (0.6016868922, 0.5973722662), 8: (0.5933775091, 0.5911324029), 9: (0.5860269, 0.5849267), 10: (0.5796330646, 0.5791059152)}
            J = [((a + b) / 2 - 0.5, k, 2 if k in (7, 9) else 1) for k, (a, b) in P.items()] + [(0.095, "between 7 and 8", 1), (0.0885, "between 8 and 9", 1)]
            for r in p.imap(loop, J, chunksize=1): print("   ", r, flush=True)
        if part == "b":
            print("(b) even k: H at s=0, H at s=1/4, real zero with w=k-1/log t")
            for r in p.map(ivt, (4, 6, 10, 20, 100, 1000, 10000), chunksize=1): print("   ", r)
        if part == "c":
            print("(c) tau<0, K, f_0, error of P_K")
            for r in p.imap(leftside, [(-0.0303, 12), (-0.0303, 24), (-0.0222, 12), (-0.0222, 24), (-0.0311, 12), (-0.0311, 24)], chunksize=1): print("   ", r, flush=True)
    print("sec", round(time.time() - t0, 1))

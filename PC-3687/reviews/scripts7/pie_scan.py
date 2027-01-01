"""Search for zeros of N_III(.,t) with large |f'| away from other zeros (own code; N from the definition, entire form, python-flint).
usage: pie_scan.py T0 T1 n Imt procs [Lmin]   -> all zeros s with -L<Re s<5.3, |s| part of box up to Im s=1.2T+4 (both half planes if Im t != 0)
For every t: zeros by winding numbers on a grid + Newton, total compared with the argument principle on the boundary; f'=-N_t/N_s;
for the worst zeros r of (PIE) is computed: largest rho<=1 such that f, continued from t to the circle |t'-t|=rho and round it, closes up and has the
right mean value and first Fourier coefficient (=> numerically holomorphic in the disc)."""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, math, cmath, time, numpy as np
from multiprocessing import Pool
from flint import acb, arb, ctx
h2 = acb(1)/2; BITS = 170
def C(z): z = complex(z); return acb(z.real, z.imag)
def P(x): return ((x-3*h2)*(x-5*h2))**2
def Q(x): return (x+h2)**4
def g(x): return acb.pi().sqrt()*(x*acb(2).log()).exp()*((1-x)/2).rgamma()
def N(s, t): return P(s)*P(t)*acb(-1).hypgeom_2f1(-s, -t, 1-s-t, regularized=True)+Q(s)*Q(t)*(g(t)*(1-s-t/2).rgamma()+g(s)*(1-s/2-t).rgamma())
def num(x):
    if x.rel_accuracy_bits() < 25: raise ArithmeticError('precision')
    return complex(x/acb(abs(x).mid()))
def ders(s, t):
    """N_s/N_s and N_t at (s,t) by central differences (170 bits, h=2^-50): returns (N/N_s, -N_t/N_s)"""
    H = acb(arb(2)**-50); S, T = C(s), C(t); d = N(S+H, T)-N(S-H, T)
    return complex(N(S, T)*2*H/d), -complex((N(S, T+H)-N(S, T-H))/d)
def newton(s, t, its=40, big=.3):
    H = acb(arb(2)**-50); T = C(t); m = 1
    for _ in range(its):
        S = C(s)
        try: d = complex(N(S, T)*2*H/(N(S+H, T)-N(S-H, T)))
        except (ZeroDivisionError, OverflowError): return None
        if d != d: return None
        m = abs(d)
        if m > big: d *= big/m
        s -= d
        if m < 1e-12: return s
    return s if m < 1e-8 else None
def boundary(t, a, b, c, d, st=.08):
    e = lambda p, q: p+(q-p)*np.arange(int(abs(q-p)/st)+1)/(int(abs(q-p)/st)+1); V = [complex(a, c), complex(b, c), complex(b, d), complex(a, d)]
    T = C(t); G = np.array([num(N(C(s), T)) for i in range(4) for s in e(V[i], V[(i+1) % 4])]); q = np.angle(np.roll(G, -1)/G); return q.sum()/2/np.pi, np.abs(q).max()
def zeros(t, a, b, c, d, st):
    nx, ny = math.ceil((b-a)/st), math.ceil((d-c)/st); X = a+(b-a)*np.arange(nx+1)/nx; Y = c+(d-c)*np.arange(ny+1)/ny; T = C(t)
    G = np.array([[num(N(C(complex(x, y)), T)) for y in Y] for x in X]); A = lambda p, q: np.angle(q/p)
    W = np.rint((A(G[:-1, :-1], G[1:, :-1])+A(G[1:, :-1], G[1:, 1:])+A(G[1:, 1:], G[:-1, 1:])+A(G[:-1, 1:], G[:-1, :-1]))/2/np.pi).astype(int); Z = []
    for i, j in zip(*np.nonzero(W)):
        c0 = complex((X[i]+X[i+1])/2, (Y[j]+Y[j+1])/2); w = abs(W[i, j]); S = [c0] if w == 1 else [c0+st*r*cmath.exp(2j*math.pi*(k+.2)/5) for k in range(5) for r in (.1, .4)]
        for s in S:
            z = newton(s, t)
            if z is not None and a < z.real < b and c < z.imag < d and all(abs(z-o) > 1e-7 for o in Z): Z.append(z)
    return Z
def radius(s0, t0):
    """the r of (PIE): bisection in rho"""
    f1 = ders(s0, t0)[1]
    def ok(rho):
        s, t = s0, complex(t0); n = 24                       # go out radially, predictor f', corrector Newton
        def step(s, t, t1):
            k = 1
            while True:                                       # subdivide until predictor and corrector agree
                S, a, good = s, t, True
                for i in range(k):
                    b_ = t+(t1-t)*(i+1)/k; p = S+ders(S, a)[1]*(b_-a); z = newton(p, b_, 12, .05)
                    if z is None or abs(z-p) > .02: good = False; break
                    S, a = z, b_
                if good: return S
                k *= 2
                if k > 256: return None
        t1 = t0+rho; s = step(s, t, t1)
        if s is None: return False
        F = [s]; t = t1
        for j in range(1, n+1):
            t1 = t0+rho*cmath.exp(2j*math.pi*j/n); s = step(s, t, t1)
            if s is None: return False
            F.append(s); t = t1
        if abs(F[-1]-F[0]) > 1e-5: return False
        F = np.array(F[:-1]); k = np.arange(n); m0 = F.mean(); m1 = (F*np.exp(-2j*np.pi*k/n)).mean()/rho; sc = np.abs(F-s0).max()
        return abs(m0-s0) < .01*sc and abs(m1-f1) < .03*max(abs(f1), sc/rho)
    if ok(1.): return 1.
    lo, hi = 0., 1.
    r = .5
    while not ok(r):
        hi = r; r /= 2
        if r < 1e-4: return r
    lo = r
    for _ in range(4):
        m = (lo+hi)/2
        if ok(m): lo = m
        else: hi = m
    return lo
L = 5.
def work(a):
    t, lmin = a; ctx.prec = BITS; T = t.real; top = 1.2*T+4; c = -top if t.imag else -.27
    for k in range(4):
        box = (-L-.13*k, 5.3+.11*k, c-.03*k, top+.05*k)
        try:
            cnt, mx = boundary(t, *box)
            if mx > 2 or abs(cnt-round(cnt)) > .01: continue
            Z = zeros(t, *box, .25)
            if len(Z) != round(cnt): Z = zeros(t, *box, .13)
            if len(Z) == round(cnt): break
        except ArithmeticError: continue
    else: return t, None, []
    out = []
    for i, z in enumerate(Z):
        v = ders(z, t)[1]; d = min([abs(z-o) for j, o in enumerate(Z) if j != i]+[9.]); out.append((abs(v)*min(1, d), abs(v), d, z, v))
    return t, len(Z), out
def rad(a): ctx.prec = BITS; return radius(*a)
if __name__ == '__main__':
    T0, T1, n, et, pr = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]); t00 = time.time()
    ts = [complex(T0+(T1-T0)*(i+.5)/n, et) for i in range(n)]
    with Pool(pr) as p:
        res = p.map(work, [(t, 0) for t in ts][::-1], chunksize=1)
        bad = [r[0] for r in res if r[1] is None]; allz = [(x, r[0]) for r in res for x in r[2]]
        print('Re t in [%g,%g], Im t=%g, %d values, %d zeros, failed t: %s (%.0f s)' % (T0, T1, et, n, len(allz), bad, time.time()-t00))
        far = [(x, t) for x, t in allz if abs(x[3]) >= t.real**.55]
        print('  max |f\'| min(1,d) = %.3f; max |f\'| = %.3f; max |f\'| for |s|>=T^.55: %.3f, for |s|>=2T^.55: %.3f' % (max(x[0] for x, t in allz), max(x[1] for x, t in allz), max(x[1] for x, t in far), max([x[1] for x, t in far if abs(x[3]) >= 2*t.real**.55]+[0])))
        sel = {(x[3], t): x for x, t in sorted(allz, key=lambda q: -q[0][0])[:5]+sorted(allz, key=lambda q: -q[0][1])[:5]}
        R = p.map(rad, [(x[3], t) for (s, t), x in sel.items()], chunksize=1)
        for ((s, t), x), r in zip(sel.items(), R): print('    t=%.4f%+.3fi s=%.4f%+.4fi |f\'|=%.3f d=%.3f |f\'|min(1,d)=%.3f  r=%.4f  |f\'|r^(1/2)=%.3f' % (t.real, t.imag, s.real, s.imag, x[1], x[2], x[0], r, x[1]*r**.5))
    print('  time %.0f s' % (time.time()-t00))

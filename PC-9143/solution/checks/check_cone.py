"""Checks for type (C) (asymptotically conic ends) in the proof of Lemma 8.1 (solution.md, §8.4).

Part 1: formula (8.6a): P_tau v = j^{1/2}((P_0 u) o psi_tau) for v = j^{1/2}(u o psi_tau), tested in 30-digit arithmetic for a metric that depends on theta.
Part 2: (8.6b): Im p_0^omega <= 0, and < 0 for r > r_1, on a large random sample (two metrics, one depending on theta).
Part 3: (d), numerically: for the capped cones f_0 = r near 0, f_0 = a(r + const) for r >= 3, a = 1/2 and a = 2, and all angular momenta with h|m| <= f_0(r_1)+1/2:
        the number of eigenvalues of the scaled operator P_0^omega in |z| < C h (energy 0 in the normalization of the text), and h * ||(P_0^omega - z)^-1||.
        Lemma 8.1 says: none in D(0, C_D h) for small h, and a polynomial bound of the inverse. (For h|m| > f_0(r_1) the operator
        is elliptic: its symbol does not vanish for r > r_1 by (8.6b), and h^2 m^2/f_0^2 > 1 for r <= r_1. Only C <= 3 is used: farther away from 0
        the matrices also have eigenvalues that come from the discretization.)"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(_v, '1')     # few BLAS threads, also when the script is run alone
import numpy as np, mpmath as mp
from multiprocessing import Pool
from scipy.linalg import solve_banded

# ---------- part 1 ----------
def part1():
    mp.mp.dps = 30
    f0 = lambda r, t: r*(1 + mp.mpf(3)/10*mp.cos(t) + mp.sin(2*t)/(5*(1+r)))         # of type (C) for large r; only used for r > 1 here
    G = lambda r: (r-1)**2/(r+1); dG = lambda r: mp.diff(G, r)
    u = lambda r, t: mp.exp(-r/3)*mp.sin(r*mp.cos(t)) + mp.cos(t)/(1+r)
    h = mp.mpf(7)/10
    def lap(w, F, dr, r, t):                                                         # Laplacian of the metric dr(r)^2 dr^2 + F(r,t)^2 dt^2
        a = mp.diff(lambda x: F(x, t)/dr(x)*mp.diff(lambda y: w(y, t), x), r)
        b = mp.diff(lambda y: dr(r)/F(r, y)*mp.diff(lambda s: w(r, s), y), t)
        return (a+b)/(dr(r)*F(r, t))
    worst = 0
    for tau in [mp.mpf(1)/10, -mp.mpf(1)/12]:
        rt = lambda r: r+tau*G(r); drt = lambda r: 1+tau*dG(r)
        F = lambda r, t: f0(rt(r), t); j = lambda r, t: drt(r)*F(r, t)/f0(r, t)
        v = lambda r, t: mp.sqrt(j(r, t))*u(rt(r), t)
        for r, t in [(mp.mpf(2), mp.mpf(1)/3), (mp.mpf(5)/2, mp.mpf(2)), (mp.mpf(4), mp.mpf(4))]:
            lhs = mp.sqrt(j(r, t))*(-h**2*lap(lambda x, y: v(x, y)/mp.sqrt(j(x, y)), F, drt, r, t)) - v(r, t)
            rhs = mp.sqrt(j(r, t))*(-h**2*lap(u, f0, lambda x: mp.mpf(1), rt(r), t) - u(rt(r), t))
            worst = max(worst, abs(lhs-rhs)/abs(rhs))
    print(f"part 1: (8.6a) largest relative error {mp.nstr(worst, 3)}"); assert worst < 1e-12

# ---------- a smooth contour and the capped cones ----------
def step(t):
    t = np.clip(t, 0, 1); a = np.where(t > 0, np.exp(-1/np.maximum(t, 1e-300)), 0.); b = np.where(t < 1, np.exp(-1/np.maximum(1-t, 1e-300)), 0.)
    return a/(a+b)
_s = np.linspace(0, 2, 40001); _d = step((_s-1)/0.9)*(1+ 0*_s); _bell = step((_s-1)/0.3)*step((2-_s)/0.3)
_I = lambda y: np.concatenate([[0], np.cumsum((y[1:]+y[:-1])/2)*(_s[1]-_s[0])])
_c = (2-_I(_d)[-1])/_I(_bell)[-1]; _dG1 = _d+_c*_bell; _G1 = _I(_dG1)                  # G_1 = 0 on [0,1], G_1' > 0 on (1,2), G_1(2) = 2, G_1' = 1 at 2
def G_dG(r, r1):
    s = r/r1
    return r1*np.where(s < 2, np.interp(s, _s, _G1), s), np.where(s < 2, np.interp(s, _s, _dG1), 1.)
def part2():
    rng = np.random.default_rng(1); n = 400000; r1, om = 12., 0.2
    assert _dG1[_s > 1.02].min() > 0 and _dG1.max() <= 4
    r = np.concatenate([rng.uniform(r1, 2.2*r1, n), rng.uniform(r1, 400*r1, n)]); t = rng.uniform(0, 2*np.pi, 2*n)
    G, dG = G_dG(r, r1)
    for name, f in [("a = 1/2, constant 1", lambda z, t: 0.5*(z+1)), ("theta-dependent", lambda z, t: z*(1+0.3*np.cos(t)+0.2*np.sin(2*t)/(1+z))+0.4*np.sin(t))]:
        A = (1/(1+1j*om*dG)**2).imag; B = (1/f(r+1j*om*G, t)**2).imag*f(r, t)**2
        ok = G > 1e-9
        assert A.max() <= 0 and B[ok].max() < 0
        print(f"part 2: {name}: sup Im(1+i om G')^-2 = {A.max():.1e}, sup f^2 Im f(r+i om G)^-2 over G > 1e-9: {B[ok].max():.1e}")

def f0(r, a):                      # f_0 = r near 0, slope a for r >= 3, increasing
    x = np.linspace(0, 3, 30001); sl = 1+(a-1)*step((x-0.5)/2.5); F = np.concatenate([[0], np.cumsum((sl[1:]+sl[:-1])/2)*(x[1]-x[0])])
    return np.where(r < 3, np.interp(r, x, F), F[-1]+a*(r-3)), F[-1]-3*a
R1 = 4.                            # the radius r_1 in part 3
def mmax(h, a): return int((float(f0(np.array([R1]), a)[0][0])+0.5)/h)
def matrix(h, a, ms):
    """tridiagonal matrices (one row per m) of P_0^omega, conjugated so that they act in the standard l^2"""
    r1, om = R1, 0.35; rmax = 2*r1+4; n = int(rmax/(2*np.pi*h/36)); dx = rmax/n
    r = (np.arange(n)+.5)*dx; e = np.arange(n+1)*dx
    def fc(x):
        fr, c = f0(x, a); G, dG = G_dG(x, r1)
        return np.where(x < r1, fr, a*(x+1j*om*G)+c), 1+1j*om*dG, fr
    F, d, fr = fc(r); Fe, de, _ = fc(e); k = h*h*Fe/de/dx**2; j = d*F/fr; w = np.sqrt(j)*np.sqrt(fr)
    main = (k[1:]+k[:-1])/(d*F) + h*h*np.asarray(ms)[:, None]**2/F**2 - 1
    return main, -k[1:-1]/(d*F)[:-1]*w[:-1]/w[1:], -k[1:-1]/(d*F)[1:]*w[1:]/w[:-1]
def count(arg):
    """number of eigenvalues in |z| < C h for all m: (1/2 pi i) contour integral of tr (z-A)^-1, trapezoidal rule with 256 points"""
    h, a, C = arg; ms = np.arange(0, mmax(h, a)+1); main, up, lo = matrix(h, a, ms); b = up*lo; n = main.shape[1]
    z = C*h*np.exp(2j*np.pi*(np.arange(256)+.5)/256); D = lambda i: main[:, i][:, None]-z
    fw = [D(0)]
    for i in range(1, n): fw.append(D(i)-b[i-1]/fw[-1])
    tr = 1/fw[-1]; bw = D(n-1)
    for i in range(n-2, -1, -1):
        bw = D(i)-b[i]/bw; tr = tr+1/(fw[i]+bw-D(i))
    N = (-(tr*z).mean(axis=1))*np.where(ms == 0, 1, 2); return N.sum(), np.abs(N-np.round(N.real)).max()
def norms(arg):
    h, a, m = arg; main, up, lo = matrix(h, a, [m]); main = main[0]; n = len(main); out = []
    for z in (0., -1j*h, -2j*h):
        ab = np.zeros((3, n), complex); ab[0, 1:] = up; ab[1] = main-z; ab[2, :-1] = lo
        bh = np.zeros((3, n), complex); bh[0, 1:] = lo.conj(); bh[1] = (main-z).conj(); bh[2, :-1] = up.conj()
        v = np.random.default_rng(m).normal(size=n)+0j; v /= np.linalg.norm(v); s = 0
        for it in range(40):
            v = solve_banded((1, 1), bh, solve_banded((1, 1), ab, v)); s1 = np.linalg.norm(v); v /= s1
            if abs(s1-s) < 1e-3*s1: break
            s = s1
        out.append(h*np.sqrt(s1))
    return out

if __name__ == "__main__":
    part1(); part2()
    hs, al, Cs = [0.1, 0.05, 0.025], (0.5, 2.), (1, 2, 3)
    tc = [(h, a, C) for a in al for h in hs for C in Cs]; tn = [(h, a, int(m)) for a in al for h in hs for m in np.unique(np.linspace(0, mmax(h, a), 32).astype(int))]
    tc.sort(key=lambda t: (t[0], -t[1]))       # the long ones first
    with Pool(6) as pool: cnt = pool.map(count, tc, chunksize=1); nr = pool.map(norms, tn, chunksize=4)
    print("part 3: number of eigenvalues of P_0^omega in |z| < C h, all m;   h*||(P_0^omega-z)^-1|| for z = 0, -ih, -2ih (maximum over 32 values of m)")
    for a in al:
        rows = []
        for h in hs:
            c = [cnt[tc.index((h, a, C))] for C in Cs]; dev = max(x[1] for x in c)
            q = np.max([y for t, y in zip(tn, nr) if t[:2] == (h, a)], axis=0); k = [int(round(x[0].real)) for x in c]; rows.append((k, q))
            print(f"   a = {a:3.1f}, h = {h:5.3f}:  " + "  ".join(f"C={C}: {x:3d}" for C, x in zip(Cs, k)) + "   norms " + " ".join(f"{x:8.2f}" for x in q) + f"   ({2*mmax(h, a)+1} modes; contour integrals: distance from integers <= {dev:.0e})")
            assert dev < 0.01 and k == [0, 0, 0], "eigenvalues in D(0,3h)"
        assert max(rows[-1][1]) < 50*max(rows[0][1]), "the inverse should be polynomially bounded"
    print("PASS")

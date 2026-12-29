#!/usr/bin/env python3
"""Numbers of step4_stationarity.md for photons and gravitons with the real barrier (own solver, barrier.py).  Units r_h = 1.
1. kappa and sigma.                    2. kappa_par (section 11): what does not depend on S0, for a sequence of parameters; it has to go to zero.
3. kappa_per (section 11): the explicit bounds (4.4), (4.5), (7.3), (8.1), (8.4) for periods of different length, with eps_5 = tau_1 = 0; first with the best eps, b, kappa_1, k_1 on a grid (and the eps_5 that adds 0.001), then with the choices of section 11
   (k_1 = b = floor(sqrt m), eps = 1/m, kappa_1 = sqrt a).  Both contain the cost kappa_1 s_inf.  Gravitons of even parity have the reflection amplitude of odd parity times a phase (Chandrasekhar's transformation).
4. kappa if the packets c are used only where Gamma is above a limit (compare 0.0427, 0.0438, 0.0495 in the package).      5. numbers of sections 1, 9, 10 and 11: slots, numbers of quanta (3d), motion of the hole in a slot, ends of the slots, waves that straddle a cut.
6. the delta_5 that adds 0.001 to kappa_per (err_5 in (7.4))."""
import barrier as br, numpy as np, sys, packets as pk          # barrier first: it limits the number of threads
from scipy.interpolate import CubicSpline
from concurrent.futures import ProcessPoolExecutor
g, TH = br.g, br.TH; w0 = np.concatenate([np.geomspace(.006, .1, 41)[:-1], np.linspace(.1, 3.2, 311)]); tab = br.table("grid_const", w0); ok = True
chan = {c: (CubicSpline(w0, r), CubicSpline(np.log(w0), np.log(np.maximum(G, 1e-300))), 2*(2*c[1]+1)) for c, (r, G) in tab.items()}
Gam = lambda c, w: np.minimum(np.exp(chan[c][1](np.log(np.maximum(w, 1e-4)))), 1.); n_ = lambda w: 1/np.expm1(w/TH)          # below 0.006: power law from the spline
x = np.linspace(1e-4, 3.2, 128001); dx = x[1]-x[0]; I = lambda f: dx*(f.sum()-(f[0]+f[-1])/2); n = n_(x); mul = lambda c: chan[c][2]
fall = sum(mul(c)*I(Gam(c, x)*n*x/TH) for c in chan); top = sum(mul(c)*I(g(n)-g((1-Gam(c, x))*n)) for c in chan); num = sum(mul(c)*I(Gam(c, x)*n) for c in chan); kap = top/fall-1; sig = fall/2/np.pi
print(f"1. kappa = {kap:.5f}; sigma = {sig:.4e}; fall of S_BH per quantum {fall/num:.3f}, deviation per quantum {(top-fall)/num:.4f}; quanta per time r_h: {num/2/np.pi:.3e}"); ok &= abs(kap-.04255) < 1e-5
def par(A, w1, w2, eta, q):
    X1 = X2 = nb = 0.; W = w2-w1
    for c in chan:
        k, N = mul(c), Gam(c, x)*n; h = np.log1p(1/np.maximum(N, 1e-300))
        if c not in A: X2 += k*I((1+h)*N); continue
        inb = (x > w1-eta) & (x < w2+eta); W2 = np.where(inb, pk.window(x, w1, w2, eta)**2, 0.); lo, hi = abs(x-w1) < eta, abs(x-w2) < eta; H = lambda y: np.log1p(1/np.maximum(Gam(c, y)*n_(y), 1e-300)); hh = np.zeros_like(x); hh[lo] = H(x[lo]+W); hh[hi] = H(x[hi]-W)
        X2 += k*I(((1-W2)+(1-W2)**2*h+W2*(1-W2)*hh)*N); X1 += k*I(np.where((abs(x-w1) < 2*eta) | (abs(x-w2) < 2*eta) | ((x > w1) & (x < w2) & (Gam(c, x) < 2*q)), g(N), 0)); nb += k*I(W2*N)/W
    return X1/fall, X2/fall, nb
class Per:
    """explicit error of one channel for periods of m packets"""
    def __init__(s, c, w1, w2, eta, q, even=False, ns=2**17):
        lam = (c[1]-1)*c[1]*(c[1]+1)*(c[1]+2); refl = (lambda y: chan[c][0](y)*(lam+6j*y)/(lam-6j*y)) if even else chan[c][0]
        B = pk.Band(w1, w2, eta, q, refl, lambda y: Gam(c, y)*n_(y), n=ns, gam=lambda y: Gam(c, y)); kk, yc = B.fourier(B.y); _, rc = B.fourier(B.rho); a = abs(kk); o = np.argsort(a); cum = lambda f: np.bincount(a, np.abs(f)); s.q = q; s.ns = ns; s.even = even
        s.ty = np.cumsum(cum(yc)[::-1])[::-1]; s.tr = np.cumsum(cum(rc)[::-1])[::-1]; s.Y1 = s.ty[0]; s.nb = B.nu.mean(); s.cb = (B.nu*abs(B.rho)**2*B.y**2).mean(); s.ntot = s.nb+s.cb      # ty[j] = sum over |l| >= j
        Sh = [np.abs(np.fft.fft(z)/ns)**2 for z in (B.nu, -B.nu*B.rho*B.y, B.nu*abs(B.rho)**2*B.y**2)]; h2 = (Sh[0]+Sh[2]+Sh[1]+Sh[1][(-np.arange(ns)) % ns])[:ns//2]; d = np.arange(ns//2); c1 = np.cumsum((h2*d)[::-1])[::-1]; c0 = np.cumsum(h2[::-1])[::-1]; s.H = 2*(c1-d*c0)
        s.s = (g(B.nu*(1+abs(B.rho)**2*B.y**2))-g(B.nu*abs(B.rho)**2*B.y**2)).mean()
    def a(s, m, k1, e5, nA):                                           # (4.5) and (7.3) with tau_1 = 0
        ty, tr = s.ty[k1+1], s.tr[k1+1]; ep = (1+ty)**2-1+(s.q**-.5+ty)**2*(tr**2+2*e5); return 5*((ep/2)**2*s.cb+(ty**2+s.Y1**2*tr**2)*s.nb+e5**2*(s.q**-.5+ty)**2*(2*m+k1+1)/(m-2*k1)*nA)
    def err(s, m, e5, nA):                                             # minimum over eps, b, kappa_1, k_1 of err_alpha plus kappa_1 s_inf
        es = 10.**np.arange(-24, 0, .25)[:, None]; b = np.unique(np.round(1.1**np.arange(0, 108)).astype(int)); b = b[b < min(m, s.ns//2)]; fin = (2*g(es)+(2*b*s.ntot+s.H[b]/es)/m).min(); best = np.inf; k = 10.**np.arange(-16, 0, .1)
        for k1 in np.unique(np.round(1.1**np.arange(0, 108)).astype(int)):
            if 2*k1 > m/4 or k1+1 >= len(s.ty): break
            best = min(best, (k*(s.s+fin)+g((1+1/k)*s.a(m, k1, e5, nA))).min()+2*k1/m*g(s.nb))
        return fin+best
    def fixed(s, m, nA):                                               # the choices of section 11
        k1 = int(m**.5); b = min(k1, s.ns//2-1); a = s.a(m, min(k1, len(s.ty)-2), 0., nA); k = max(a**.5, 1e-300); fin = 2*g(1/m)+(2*b*s.ntot+s.H[b]*m)/m
        return (1+k)*fin+k*s.s+g(a+a/k)+2*k1/m*g(s.nb)
def per_line(S, lp):                                                   # one value of P: best kappa_per, eps_5 that adds 0.001, best kappa_per without the phase of the even gravitons, kappa_per with the choices of section 11
    A, w1, w2, eta, q = S; T = 2*np.pi/(w2-w1); nA = par(A, w1, w2, eta, q)[2]; m = int(10**lp/T); Ps = [(mul(c)/(1+(c[0] == 2)), Per(c, w1, w2, eta, q, even)) for c in A for even in ((False, True) if c[0] == 2 else (False,))]
    tot = lambda e5: sum(k*X.err(m, e5, nA) for k, X in Ps)/(sig*T); k0 = tot(0.); lo, hi = -14., -2.
    for _ in range(8): mid = (lo+hi)/2; lo, hi = (mid, hi) if tot(10**mid) < k0+1e-3 else (lo, mid)
    return lp, k0, 10**lo, sum((k*(1+(c[0] == 2)))*X.err(m, 0., nA) for (k, X), c in zip(Ps, [c for c in A for _ in range(1+(c[0] == 2))]) if not X.even)/(sig*T), sum(k*X.fixed(m, nA) for k, X in Ps)/(sig*T)
if __name__ == "__main__":
    al = list(chan); A1, A2 = [c for c in al if c[1] <= c[0]+1], [c for c in al if c[1] <= c[0]+2]
    sets = [(A1, .1, 2., .05, 1e-4), (A1, .06, 2.3, .04, 1e-6), (A2, .04, 2.6, .03, 1e-8), (A2, .02, 2.8, .015, 1e-10)]; last = 9.
    print("2. l (photons; gravitons), w1, w2, eta, q | T | packets' quanta, all channels | Xi_1/(2 pi sigma) + Xi_2/(2 pi sigma) = kappa_par")
    for A, w1, w2, eta, q in sets:
        X1, X2, nb = par(A, w1, w2, eta, q); print(f"   1-{max(l for s, l in A if s == 1)}; 2-{max(l for s, l in A if s == 2)}, {w1}, {w2}, {eta}, {q:.0e} | {2*np.pi/(w2-w1):.2f} | {nb:.2e} | {X1:.5f} + {X2:.5f} = {X1+X2:.5f}"); ok &= X1+X2 < last; last = X1+X2
    print("3. kappa_per with eps_5 = tau_1 = 0; best parameters (in brackets the eps_5 that adds 0.001), and with the choices of section 11")
    with ProcessPoolExecutor(6) as ex:
        for (A, w1, w2, eta, q), res in zip(sets[:3], [[ex.submit(per_line, s, lp) for lp in (4, 5, 6, 7, 8, 9, 10, 12)] for s in sets[:3]]):
            res = [r.result() for r in res]; ok &= all(a[1] > b[1] and a[4] > b[4] for a, b in zip(res, res[1:]))
            print(f"   q = {q:.0e}, best: "+"; ".join(f"P = 1e{r[0]}: {r[1]:.2g} ({r[2]:.0e})" for r in res)+f"\n{'':12}  section 11: "+"; ".join(f"P = 1e{r[0]}: {r[4]:.2g}" for r in res), flush=True)
            print(f"{'':12}  largest relative change of the best values if the phase of the even gravitons is left out: {max(abs(r[3]/r[1]-1) for r in res):.1e}")
    s = "4. kappa with the c's only where Gamma > limit: "
    for cut, ref in ((1e-6, .0427), (1e-5, .0438), (1e-4, .0495)):
        v = sum(mul(c)*I(np.where(Gam(c, x) > cut, g(n)-g((1-Gam(c, x))*n), g(Gam(c, x)*n))) for c in chan)/fall-1; s += f" {cut:.0e}: {v:.4f} (package {ref});"; ok &= abs(v-ref) < 1e-4
    print(s); tt = (2/3)*.5975**1.5/sig; ta = (2/3)/sig; good = lambda name, val, text, tol: (print(f"   {name}: {val:.4g} (text: {text:g})"), abs(val-text) <= tol)[1]; most = lambda name, val, text: (print(f"   {name}: {val:.4g} (text: at most {text:g})"), val <= text)[1]
    print("5. sections 1, 9, 10, 11.  Slots of the length L < 2 S0^(3/5) r0, lambda = S0^(11/20) r0, w_0 = S0^(-1/4)/r0, w_3 = ln^2 S0/(4 pi r0)")
    ok &= good("time from the Page time until the end, S0 r0", tt, 163.5, .1) & most("number of slots / S0^(2/5) (largest for eps_3 = 0.03)", tt/.97, 170)
    ntot = num/2/np.pi*ta*1.5; i0 = np.argmin(abs(w0-8e-3)); low = tab[(1, 1)][1][i0]/w0[i0]**4; c4 = 6*(4/9)*TH/(2*np.pi)/4*ta/2                                     # Gamma = (4/9) (w r_h)^4 for photons with l = 1; r_h^3 = r0^3 (1 - t/t_ev)
    ok &= good("(3d) quanta in the whole evaporation / S0", ntot, .17, .005) & most("(3d) quanta during S0^(1/2) r0 at S_BH = S0/50, / S0^(1/2)", num/2/np.pi*50**.5, .0023) & good("(3d) quanta with w < 2 w_0", 16*c4, 24, .3) & good("     Gamma/(w r_h)^4 at w r_h = 0.008", low, 4/9, .02)
    TT, dw_ = 200., 2*np.pi/200.; w_ = dw_*np.arange(1, int(25/dw_)+1); N_ = 6*np.where(w_ < 3.1, Gam((1, 1), w_), 1.)*n_(w_); nt = 6*len(w_); t_ = np.arange(nt)*TT/nt; E_ = np.exp(-1j*np.outer(t_, w_))*w_**-.5; th = pk.step((t_-30)/20)*pk.step((170-t_)/20)          # functions of an interval as in Section 3.1, tau = 20 r_h; photons with l = 1
    A_ = np.fft.fft((1-th)[:, None]*E_, axis=0)/nt*np.sqrt(np.abs(np.fft.fftfreq(nt, 1/nt))*dw_)[:, None]; e_, U_ = np.linalg.eigh(A_.conj().T@A_); V_ = U_[:, e_ < 1e-8]; d_ = (np.abs(V_@(V_.conj().T*np.sqrt(N_)[None]))**2).sum(1); hi = [d_[w_ > O].sum() for O in (2, 4, 8, 16)]
    print("   ends of a slot, quanta with w > 2, 4, 8, 16 (without the ends: 1e-10, 1e-21, ...): "+", ".join(f"{z:.1e}" for z in hi)); ok &= 1e-4 < hi[0] < 3e-4 and hi[0] > hi[1] > hi[2] > hi[3] > .1*hi[0]
    a_, dP, dE = 3.7475e-5, 3.2660e-6, 9.801e-6; rt = np.sqrt(np.pi); vel = lambda s: np.sqrt(dP/2/a_*(1/s-1))*2*rt        # coefficients of Appendix A of the package; Planck units, S0 = pi r0^2, M = r0 sqrt(s)/2 with s = S_BH/S0
    kick = lambda s: np.sqrt(dP/3)*2**1.5*(2/np.sqrt(s))**2.5*np.pi                                                              # rms of int P_rad dt/M for quanta emitted later in the slot: (dP/3)^(1/2) L^(3/2) M^(-5/2) = kick S0^(9/10)/(pi r0) = kick S0^(-1/10) r0
    ok &= most("recoil during a slot, rms along one axis, S0^(-1/10) r0, at S0/50", kick(.02), 8) & good("     the same at the Page time", kick(.5975), .1, .005) & most("spread of the momentum in x times L/M, S0^(-1/5) r0", .5*2*2/np.sqrt(.02)*np.pi, 50)          # the limits leave room for the time 2 xi besides L
    mu, wt = np.polynomial.legendre.leggauss(20); tr = lambda s: ta*s**1.5; print(f"   what is left after a cut that is not centred at the hole, isotropic emission: int dOmega/4pi n (n.X)^2 = {np.sum(wt*mu**3)/2:.4f} |X|^2 (text: 0, so no mean shift of the place at the time of the cut), int dOmega/4pi n (n.X) = {np.sum(wt*mu**2)/2:.4f} X (text: X/3, so the mean shift of the velocity is |X|/(9 t_r))"); ok &= abs(np.sum(wt*mu**3)/2) < 1e-12 and abs(np.sum(wt*mu**2)/2-1/3) < 1e-12
    ok &= good("     remaining life time at S0/50, S0 r0", tr(.02), 1.0, .01) & good("     shift of the line in a slot, |X| L/(9 t_r), at the Page time for |X| = 3^(1/2) 56 sqrt(S0) r0 and the smallest L, S0^(1/10) r0 (text: at least 0.06)", 3**.5*56/9/tr(.5975), .066, .001) & most("     bound for every direction with twice the mean energy, 8 |X|^2/(3 t_r), at S0/50 for |X| = xi, in ln S0 r0", 8*524**2/3/tr(.02), 8e5) & most("     with |X| = 2 S0^(1/10) r0: S0^(-4/5) r0", 32/3/tr(.02), 11) & most("     velocity 4 |X|/(3 t_r), S0^(-9/10)", 8/3/tr(.02), 3) & most("     the shift by it in the time L + 2 xi < 2.2 S0^(3/5) r0: S0^(-3/10) r0", 8*2.2/3/tr(.02), 6)
    e1 = sum(mul(c)*I(Gam(c, x)*n*x) for c in chan)/2/np.pi; cum = lambda y: sum(mul(c)*I(-np.log(np.maximum(1-Gam(c, x)*n*np.expm1(y*x), 1e-300))) for c in chan)/2/np.pi; rate = max(2*y*e1-cum(y) for y in np.arange(.01, .5, .01)/TH)          # Chernoff: every mode has the geometric distribution with the mean Gamma n
    print(f"   Hawking's calculation: P(energy in the time t > 2 x its mean) <= exp(-{rate:.2e} t/r_h) (text: 1e-4)"); ok &= 1e-4 < rate < 1.2e-4
    nu = num/2/np.pi; fi = sum(4*((c[1]+1)**2-c[0]**2)/(3*(c[1]+1))*I(2*x**2*(lambda a, b: (a-b)**2/np.maximum(a+b, 1e-300))(Gam(c, x)*n, Gam((c[0], c[1]+1), x)*n if (c[0], c[1]+1) in chan else 0*n)) for c in chan); one = (num/fi)**.5          # quantum Fisher information of one quantum about one component of the place where it starts, unknown time of emission
    steady = lambda s, z: (lambda q, r: ((2**.5*q**.25*r**.75)**.5, 2*(2**.5*q**.75*r**.25)**.5, (r/q)**.25))(8*dP/z**3/(z/2/np.pi)**2, s*s*z**3/nu)          # place and velocity of the hole from the quanta that have gone out, each showing one component up to s r_h (Kalman filter, steady state)
    rows = [steady(s, z) for s in (one, 3**.5*one) for z in (.02**.5, .5975**.5)]; rest = 2*(8*dP/.02**1.5*2*524)**.5/(.02**.5/2/np.pi)
    print(f"   the earlier radiation (section 10, estimate): one quantum shows one component of the place of the hole up to {one:.2f} r_h.  Place in S0^(-1/4) r0: "+", ".join(f"{r[0]:.0f}" for r in rows)+"; error of the line in a slot by the velocity, S0^(-3/20) r0: "+", ".join(f"{r[1]:.1f}" for r in rows)+"; time needed, S0^(1/2) r0: "+", ".join(f"{r[2]:.0f}" for r in rows)+f" (S0/50, Page time; the same with every quantum used for one axis only); recoil of the quanta that have not crossed the cut, in a slot: {rest:.0f} (ln S0)^(1/4) S0^(-3/20) r0")
    F_, Q_ = np.array([[1, .01], [0, 1]]), np.array([[1e-6/3, 5e-5], [5e-5, .01]]); P_ = np.diag([1e6, 1e2])                                                                                   # the formula against the iterated filter (q = r = 1)
    for _ in range(4000): P_ = F_@P_@F_.T+Q_; K_ = P_[:, 0]/(P_[0, 0]+100.); P_ = P_-np.outer(K_, P_[0])
    ok &= abs(P_[0, 0]/2**.5-1) < .02 and abs(P_[1, 1]/2**.5-1) < .02 and abs(one-2.6) < .05 and max(r[0] for r in rows) < 30 and max(r[1] for r in rows) < 15 and max(r[2] for r in rows) < 60 and rest < 300
    ok &= most("     parts of the motion that are not random, |v| = 15 sqrt(ln S0/S0): line with p/M, M at the beginning of the slot, and recoil in the slot for given p, sqrt(ln S0) S0^(-3/10) r0", 15*2.2**2/3/tr(.02)*(1+1/.98), 60) & most("     long waves that straddle the second cut: shift ln S0/M for each quantum, ln S0 r0/S0", 2/np.sqrt(.02)*np.pi, 50)
    ok &= most("     largest velocity of the labels that are kept: sqrt(8) times the rms value, sqrt(ln S0/S0)", 8**.5*vel(.02), 15) & most("     way of the hole between the two cuts, xi times this velocity, in ln S0 r0", 185.2*8**.5*15, 1e4) & good("     shift at S0/50 by one quantum that went out when the hole formed, r0", fall/num*TH*(ta-tr(.02))/(np.sqrt(.02)/2)*np.pi, 7e3, 600) & good("     quanta with w < S0^(-1/2)/r0, 1/S0", c4, 1.5, .05)
    ok &= most("fall of M during a slot / (S0^(-2/5) M)", .5*sig*2/.02**1.5, 1) & most("ln S0 Planck masses / (ln S0 M/sqrt(S0))", 2*rt/np.sqrt(.02), 26) & good("velocity of the hole at S0/50, one axis, rms, 1/sqrt(S0)", vel(.02), 5.2, .1) & good("xi/(sqrt(ln S0) sqrt(S0) r0) = 185.2 sqrt(8)", 185.2*8**.5, 524, .5)
    rng = np.random.default_rng(1); ns_, nc = 3000, 6000; tm_ = ta*(1-.02**1.5); k_ = .5; st = tm_/ns_; ve, x_ = np.zeros((2, nc))                                  # random walk of the velocity from the beginning until S_BH = S0/50; lengths in r0, times in S0 r0: M = m r0/2, dv^2 = dP/M^5 dt
    for i in range(ns_): m_ = (1-i*st/ta)**(1/3); x_ += ve*st; ve += np.sqrt(dP*2**5/m_**5*st)*rng.normal(size=nc)
    ok &= most("Monte Carlo (6000 histories): rms displacement along one axis until S0/50, sqrt(S0) r0 (185.2 at the very end, package)", x_.std()*np.pi, 185.2); L6 = 2.; n6 = 2000; w6 = rng.normal(size=(4000, n6))*np.sqrt(dP*(2/np.sqrt(.02))**3*L6/n6)
    ok &= good("Monte Carlo (4000 histories): recoil during a slot at S0/50, S0^(-1/10) r0", (np.cumsum(w6, axis=1)*L6/n6*(2/np.sqrt(.02))).sum(1).std()*np.pi, 6.97, .3)
    xs = np.arange(50., 5000.); eun = max(170*(6*x**1.5+(5*num/2/np.pi*x**.5+.01)*3.4)/x**1.5 for x in xs)
    sq = max(700*(1+np.logaddexp(0, 1.6*x-np.log(700)))/x for x in xs); nq = max(2*np.exp(-.65*x)+4*(170+2*np.exp(-.4*x)) for x in xs); nx = max(8*185.2*8**.5+2*x**-.5 for x in xs)          # D/N_Q = S0^(5/2)/(700 S0^(9/10))
    lD = next(x for x in np.arange(50., 1000.) if all(4*np.exp(-.05*z)*z < .5 for z in np.arange(x, 2000.))); print(f"   Lemma D: 4 sqrt(S0) ln S0 r0 < lambda/2 for ln S0 >= {lD:.0f}; the logarithm in its proof / ln S0: at most {max((2/np.pi+4/np.pi*np.log(np.exp(.01*x-.55*x)*(np.exp(x)+np.exp(.55*x)/2)/2))/x for x in xs if x < 700):.2f} (text: less than 2)"); ok &= lD < 200
    ok &= most("ends of the slots, sum of E_end / (|A| (r_h/T) S0^(19/20) ln^(3/2) S0)", eun, 1100) & most("N_Q / S0^(9/10)", nq, 700) & most("S(Q) / (S0^(9/10) ln S0)", sq, 1200) & most("quanta less than 4 xi from an end of a slot, from (3d), / (sqrt(ln S0) sqrt(S0))", nx, 5000)
    A2 = [c for c in chan if (c[0], c[1]) in ((1, 1), (1, 2), (2, 2), (2, 3))]; nA = sum(mul(c) for c in A2); lim = 200.
    for _ in range(200): lim = 20*np.log(1100*nA/2.80*lim**1.5/.01)
    ok &= good(f"(11.2) below 0.01 S0 for ln S0 above (second line of the table, |A| = {nA})", lim, 470, 5)
    late = (1+kap)*(.5975-.02); ent = sum(mul(c)*I(g(Gam(c, x)*n)) for c in chan)/fall; ok &= good("later times: (1+kappa)(0.5975-0.02), more than 0.5975", late, .602, 5e-4) & (late > .5976) & good("entropy of the radiation per fall of S_BH", ent, 1.4847, 2e-3) & most("     the same minus (1+kappa)", ent-1-kap, .45)
    tm = 2*np.pi/sig; ok &= good("difference between position and -int P dt/M, spread at the Page time or at S0/50, r0", ((.5975-.02)*tm/2)**.5, 31, .5)
    s = "6. delta_5/q that adds 0.001 to kappa_per, P = 1e6:"
    for A, w1, w2, eta, q in sets[:3]:
        T = 2*np.pi/(w2-w1); nA = par(A, w1, w2, eta, q)[2]; nch = sum(mul(c) for c in A); m = int(1e6/T); e5 = lambda d: nch/(sig*T)*(2*g(d/q)+8*d*g(2+2*nA/(nch*d))+4/m*g(d)); lo, hi = -14., -2.
        for _ in range(50): mid = (lo+hi)/2; lo, hi = (mid, hi) if e5(q*10**mid) < 1e-3 else (lo, mid)
        s += f"  q = {q:.0e}: {10**lo:.1e} (|A| = {nch}; of this from the second term of err_5: {8*q*10**lo*g(2+2*nA/(nch*q*10**lo))*nch/(sig*T):.0e});"; ok &= 1e-9 < 10**lo < 5e-9
    print(s)
    print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")

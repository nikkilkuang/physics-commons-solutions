"""T7: the example of [GJ, Sec. 7.2]  M = G(-s)G(-t)/G(-s-t) + G(1/2-s)G(1/2-t)/G(1-s-t).
 Dividing by Gamma factors: zeros <=> g(s) g(t) = s+t, g(x)=Gamma(1/2-x)/Gamma(-x).
 Branch points: also g'(s) g(t) = 1.  Follow the zero f_1 (real, -> -inf like -1/(4 pi eps^2) for t=1/2-eps) to them."""
import mpmath as mp, math, cmath
mp.mp.dps = 25
g = lambda x: mp.gammaprod([mp.mpf(1)/2 - x], [-x])
lg1 = lambda x: mp.digamma(-x) - mp.digamma(mp.mpf(1)/2 - x)           # (log g)'
lg2 = lambda x: -mp.polygamma(1, -x) + mp.polygamma(1, mp.mpf(1)/2 - x)
def E(s, t):
    a, b = g(s), g(t)
    return a*b - s - t, a*lg1(s)*b - 1, a*b*lg1(t) - 1, a*(lg2(s) + lg1(s)**2)*b
M = lambda s, t: mp.gammaprod([-s, -t], [-s-t]) + mp.gammaprod([mp.mpf(1)/2 - s, mp.mpf(1)/2 - t], [1-s-t])
def bp(k, up=1):
    # s near k + i log(4 k..)/(2 pi); solve 1/lg1(s) = s+t, g(s)g(t)=s+t by Newton in 2 unknowns
    s = mp.mpc(k + 0.05, up*(mp.log(4*mp.pi*k)/(2*mp.pi) + 0.1)); t = mp.mpf(1)/2 + up*mp.mpc(0, 1)/(2*mp.sqrt(mp.pi*k))
    best = None
    for sg in (1, -1):
        for ds in (0, 0.25, 0.5, 0.75):
            try:
                sol = mp.findroot(lambda S, T: (E(S, T)[0], E(S, T)[1]), (s + ds, mp.mpf(1)/2 + sg*(t - mp.mpf(1)/2)), tol=1e-30, maxsteps=40)
                S, T = sol[0], sol[1]
                if abs(S - k) < 1.6 and abs(T - 0.5) < 1.0/math.sqrt(k): 
                    if best is None or abs(S - s) < abs(best[0] - s): best = (S, T)
            except Exception: pass
    return best
def follow(path, s, n0=60):
    x = mp.mpf(0); h = mp.mpf(1)/n0; t = path(x)
    def newt(s, t):
        f = None
        for _ in range(30):
            e = E(s, t); d = e[0]/e[1]; s -= d
            if f is None: f = abs(d)
            if abs(d) < mp.mpf(10)**(-20)*(1 + abs(s)): return s, f, E(s, t)
        raise ValueError
    s, _, e = newt(s, t)
    while x < 1:
        xn = min(mp.mpf(1), x + h); tn = path(xn); sp = -e[2]/e[1]; gap = min(mp.mpf(1), abs(2*e[1]/e[3]))
        if abs(sp*(tn - t)) > 0.15*gap: h *= 0.6; continue
        try: sn, c, en = newt(s + sp*(tn - t), tn)
        except ValueError: h *= 0.4; continue
        if c > 0.05*gap: h *= 0.5; continue
        s, t, e, x = sn, tn, en, xn; h *= 1.5
    return s
print('check of the reduction: M at a zero of g(s)g(t)=s+t:')
for k in (2, 4, 8, 16, 30, 100):
    b = bp(k)
    if b is None: print(k, 'no root'); continue
    S, T = b
    e = E(S, T); 
    msg = f"k={k}: s*={mp.nstr(S, 10)} t*-1/2={mp.nstr(T - 0.5, 10)} |t*-1/2|={mp.nstr(abs(T - 0.5), 5)} |t*-1/2|*sqrt|s*|={mp.nstr(abs(T - 0.5)*mp.sqrt(abs(S)), 6)} E_ss={mp.nstr(abs(e[3]), 3)} |M|={mp.nstr(abs(M(S, T)), 2)}"
    if k <= 16:
        # f_1 from the real axis: t0 = 1/2-r real, s0 = real zero near -1/(4 pi r^2); path: |t-1/2|=r to a point next to t*
        r = abs(T - 0.5); t0 = mp.mpf(1)/2 - r
        s0 = mp.findroot(lambda S: E(S, t0)[0], -1/(4*mp.pi*r**2))
        phi = mp.arg(T - 0.5)            # from angle pi to phi
        ang = lambda x: mp.pi*mp.sign(phi) + (phi - mp.pi*mp.sign(phi))*x
        eta = mp.mpf(10)**(-6)
        s1 = follow(lambda x: mp.mpf(1)/2 + r*mp.expjpi(ang(x*(1 - eta))/mp.pi), s0)
        pr = mp.sqrt(-2*e[2]/e[3]*(mp.mpf(1)/2 + r*mp.expjpi(ang(1 - eta)/mp.pi) - T))
        msg += f" | f_1(t0)={mp.nstr(s0, 6)} -> {mp.nstr(s1, 8)}: |s1-s*|={mp.nstr(abs(s1 - S), 3)} (sqrt law {mp.nstr(abs(pr), 3)})"
    print(msg, flush=True)

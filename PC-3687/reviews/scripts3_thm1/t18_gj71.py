"""T18: the example of [GJ, Sec. 7.1], c_i=1, m_i^2=i^2:  M = h(s)+h(t),  h(x) = (pi sqrt(x) cot(pi sqrt(x)) - 1)/(2x) = sum 1/(x-i^2).
 [GJ]: after the zero f_1 has gone to -infinity it is "stuck" there (natural boundary on the real axis).
 Test: f_1 diverges at the zero t_1 of h in (1,4); are there branch points of f_1 accumulating at t_1, and is f_1 finite beyond t_1?"""
import mpmath as mp
mp.mp.dps = 22
def h(x): q = mp.sqrt(x); return (mp.pi*q*mp.cot(mp.pi*q) - 1)/(2*x)
def hs(x):
    # h, h', h'' analytic
    q = mp.sqrt(x); c = mp.cot(mp.pi*q); u = mp.pi*q
    H = (u*c - 1)/(2*x)
    # d/dx (u c) = (pi/(2q)) (c - u (1+c^2))
    A = mp.pi/(2*q)*(c - u*(1 + c*c))
    H1 = A/(2*x) - H/x
    e = mp.mpf(10)**(-7)*(1 + abs(x))
    return H, H1
def h2(x):
    e = mp.mpf(10)**(-7)*(1 + abs(x)); return (hs(x + e)[1] - hs(x - e)[1])/(2*e)
def E(s, t):
    a, a1 = hs(s); b, b1 = hs(t)
    return a + b, a1, b1, h2(s)
def follow(path, s, n0=60):
    x = mp.mpf(0); H = mp.mpf(1)/n0; t = path(x)
    def newt(s, t):
        f = None
        for _ in range(40):
            e = E(s, t); d = e[0]/e[1]; s -= d
            if f is None: f = abs(d)
            if abs(d) < mp.mpf(10)**(-15)*(1 + abs(s)): return s, f, E(s, t)
        raise ValueError
    s, _, e = newt(s, t)
    while x < 1:
        xn = min(mp.mpf(1), x + H); tn = path(xn); sp = -e[2]/e[1]; gap = abs(2*e[1]/e[3])
        if abs(sp*(tn - t)) > 0.12*gap: H *= 0.6; continue
        try: sn, c, en = newt(s + sp*(tn - t), tn)
        except ValueError: H *= 0.4; continue
        if c > 0.05*gap: H *= 0.5; continue
        s, t, e, x = sn, tn, en, xn; H *= 1.5
    return s
t1 = mp.findroot(h, 2.0)
print('t_1 =', mp.nstr(t1, 12), ' h\'(t_1) =', mp.nstr(hs(t1)[1], 8))
for k in (1, 2, 3, 4, 6, 8, 16, 64):
    q = mp.mpc(k + 0.75, mp.log(4*mp.pi*(k + 0.75))/(2*mp.pi))
    q = mp.findroot(lambda z: hs(z*z)[1]*z**2*mp.sin(mp.pi*z)**2, q)     # h'(s)=0, s=q^2
    s = q*q
    t = mp.findroot(lambda x: h(x) + h(s), t1 - h(s)/hs(t1)[1])
    r = abs(t - t1); phi = mp.arg(t - t1)
    msg = f"k={k}: s*={mp.nstr(s, 8)} t*-t_1={mp.nstr(t - t1, 8)}  |t*-t_1|*k={mp.nstr(r*k, 5)}"
    if k <= 8:
        a = t1 - r
        s0 = mp.findroot(lambda x: h(x) + h(a), -(mp.pi/2)**2/h(a)**2)
        sg = mp.sign(phi); eta = mp.mpf(10)**(-5)
        p = lambda x: t1 + r*mp.expj(sg*mp.pi + (phi - sg*mp.pi)*x*(1 - eta))
        sf = follow(p, s0)
        msg += f" | f_1(t_1-r)={mp.nstr(s0, 6)} -> {mp.nstr(sf, 8)}, |f_1-s*|={mp.nstr(abs(sf - s), 3)}"
    print(msg, flush=True)
for r in (0.25, 0.12):
    a = t1 - r; s0 = mp.findroot(lambda x: h(x) + h(a), -(mp.pi/2)**2/h(a)**2)
    s1 = follow(lambda x: t1 + r*mp.expj(mp.pi*(1 - x)), s0)
    s2 = follow(lambda x: t1 + r + (3.9 - t1 - r)*x, s1)
    print(f"beyond t_1: r={r}: f_1(t_1-r)={mp.nstr(s0, 6)} -> f_1(t_1+r)={mp.nstr(mp.chop(s1, 1e-10), 8)} -> f_1(3.9)={mp.nstr(mp.chop(s2, 1e-10), 8)}")

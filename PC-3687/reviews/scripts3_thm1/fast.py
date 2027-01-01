"""
Double precision evaluation (pure python complex) of
   H(s,t) = Gamma(1-w) N_I(s,t) = [(s+1/2)(t+1/2)+1] 2F1(-s,-t;1-w;1/4) + 3/4 2F1(1-s,1-t;2-w;1/4)/(1-w),   w=s+t
with first and second derivatives (forward differentiation of the series), and a path follower.
Zeros of H = zeros of N_I (away from w in N, where Gamma(1-w) has poles).
"""
import cmath, math
class Lost(Exception): pass

def _F(a, b, c, asg, bsg, csg_s, csg_t, tol=1e-18):
    """2F1(a,b;c;1/4) with a=a0+asg*s, b=b0+bsg*t, c=c0+csg_s*s+csg_t*t; returns value, s,t,ss,st,tt derivatives"""
    p = 1+0j; ps = pt = pss = pst = ptt = 0j
    S = [p, 0j, 0j, 0j, 0j, 0j]
    n = 0
    small = 0
    while True:
        A = a+n; B = b+n; C = c+n
        k = 0.25/(n+1)
        # q = A*B/C *k ; derivatives
        iC = 1/C
        q = A*B*iC*k
        A1 = asg; B1 = bsg
        # log-derivative free formulas
        qs = (A1*B*iC - A*B*iC*iC*csg_s)*k
        qt = (A*B1*iC - A*B*iC*iC*csg_t)*k
        qss = (-2*A1*B*iC*iC*csg_s + 2*A*B*iC**3*csg_s*csg_s)*k
        qtt = (-2*A*B1*iC*iC*csg_t + 2*A*B*iC**3*csg_t*csg_t)*k
        qst = (A1*B1*iC - A1*B*iC*iC*csg_t - A*B1*iC*iC*csg_s + 2*A*B*iC**3*csg_s*csg_t)*k
        nss = pss*q + 2*ps*qs + p*qss
        ntt = ptt*q + 2*pt*qt + p*qtt
        nst = pst*q + ps*qt + pt*qs + p*qst
        ns = ps*q + p*qs
        nt = pt*q + p*qt
        p = p*q; ps = ns; pt = nt; pss = nss; pst = nst; ptt = ntt
        S[0] += p; S[1] += ps; S[2] += pt; S[3] += pss; S[4] += pst; S[5] += ptt
        n += 1
        if n > abs(c)+5 and abs(p) <= tol*(abs(S[0])+1e-300) and abs(pss) <= tol*1e2*(abs(S[3])+abs(S[0])):
            small += 1
            if small > 3: break
        if n > 6000: raise Lost('series')
    return S

def mul(f, g):
    return [f[0]*g[0], f[1]*g[0]+f[0]*g[1], f[2]*g[0]+f[0]*g[2],
            f[3]*g[0]+2*f[1]*g[1]+f[0]*g[3],
            f[4]*g[0]+f[1]*g[2]+f[2]*g[1]+f[0]*g[4],
            f[5]*g[0]+2*f[2]*g[2]+f[0]*g[5]]
def H(s, t):
    """H, for Re w>0.5 multiplied by sin(pi w) (then it is pi N_I/Gamma(w), without the poles at w in N)"""
    w = s+t
    h = H0(s, t)
    if w.real > 0.5 and abs(w.imag) < 40:
        sn = cmath.sin(math.pi*w); cs = cmath.cos(math.pi*w); p = math.pi
        return mul(h, [sn, p*cs, p*cs, -p*p*sn, -p*p*sn, -p*p*sn])
    return h

def H0(s, t):
    w = s+t
    FA = _F(-s, -t, 1-w, -1, -1, -1, -1)
    FB = _F(1-s, 1-t, 2-w, -1, -1, -1, -1)
    tau = t+0.5
    pre = [(s+0.5)*tau+1, tau, s+0.5, 0j, 1+0j, 0j]
    u = 1/(1-w)
    inv = [0.75*u, 0.75*u*u, 0.75*u*u, 1.5*u**3, 1.5*u**3, 1.5*u**3]
    a = mul(pre, FA); b = mul(inv, FB)
    return [x+y for x, y in zip(a, b)]

def newton(s, t, it=25, tol=3e-15, fun=H):
    first = None
    last = None
    for i in range(it):
        j = fun(s, t)
        ds = j[0]/j[1]
        if first is None: first = abs(ds)
        s = s - ds
        if abs(ds) < tol*(1+abs(s)) or (last is not None and abs(ds) >= last and abs(ds) < 1e-11*(1+abs(s))):
            return s, first, fun(s, t)
        last = abs(ds)
    raise Lost(f'newton t={t} s={s} ds={abs(ds)}')

def follow(path, s, frac=0.25, h0=1e-2, hmin=1e-13, rec=None, fun=H, maxsteps=200000, bps=None, q=0.12):
    """bps: known branch points; every step is limited to q*distance(t,bps) (needed: when two branch points are
    very close together a predictor can jump over the avoided crossing without noticing it)"""
    x = 0.0; t = path(0.0)
    s, _, j = newton(s, t, fun=fun)
    h = h0; steps = 0
    while x < 1.0:
        steps += 1
        if steps > maxsteps: raise Lost('maxsteps')
        xn = min(1.0, x+h); tn = path(xn); dt = tn-t
        if bps:
            d = min(abs(t-b) for b in bps)
            if abs(dt) > q*d:
                h *= max(0.1, 0.9*q*d/abs(dt))
                if h < hmin: raise Lost('h small (bps)')
                continue
        sp = -j[2]/j[1]
        gap = abs(2*j[1]/j[3]) if j[3] != 0 else 1.0
        gap = min(gap, 1.0)
        move = abs(sp*dt)
        if move > frac*gap:
            h *= max(0.2, 0.8*frac*gap/move)
            if h < hmin: raise Lost(f'h small t={t} s={s} gap={gap}')
            continue
        spp = -(j[5]+2*j[4]*sp+j[3]*sp*sp)/j[1]
        pred = s+sp*dt+0.5*spp*dt*dt
        try:
            sn, corr, jn = newton(pred, tn, fun=fun)
        except (Lost, ZeroDivisionError, OverflowError):
            h *= 0.3
            if h < hmin: raise Lost(f'h small(newton) t={t} s={s} gap={gap}')
            continue
        gapn = min(1.0, abs(2*jn[1]/jn[3])) if jn[3] != 0 else 1.0
        if corr > 0.05*min(gap, gapn):
            h *= 0.4
            if h < hmin: raise Lost('h small(corr)')
            continue
        s, t, j, x = sn, tn, jn, xn
        if rec is not None: rec(t, s)
        h *= 1.7
    return s

def arc(c, r, a0, a1):
    return lambda x: c+cmath.rect(r, a0+(a1-a0)*x)
def seg(p, q):
    return lambda x: p+(q-p)*x

def f0_real(t):
    """f_0(t), real -1/2<t<0: unique zero of F=(s+1/2)tau+1+G on (-inf,0]; bracket from (f0+1/2)tau in (-2,-1)"""
    tau = t+0.5
    def F(s):
        FA = _F(-s, -t, 1-s-t, -1, -1, -1, -1)[0]; FB = _F(1-s, 1-t, 2-s-t, -1, -1, -1, -1)[0]
        return ((s+0.5)*tau+1+0.75*FB/(1-s-t)/FA).real
    lo, hi = -0.5-2/tau, -0.5-1/tau
    assert F(lo) < 0 < F(hi)
    for _ in range(60):
        m = 0.5*(lo+hi)
        if F(m) > 0: hi = m
        else: lo = m
    return newton(complex(0.5*(lo+hi)), complex(t))[0].real

def real_zeros(t, smax, ds=0.02):
    """all real zeros of N_I(.,t) with f_0 <= s <= smax for real t (sign changes of pi N_I/Gamma(w) resp. H)"""
    def g(s):
        try: return H(complex(s), complex(t))[0].real
        except ZeroDivisionError:   # w is an integer in double precision: move s by a few ulp
            return H(complex(s)*(1+4e-16)+2e-15, complex(t))[0].real
    out = []
    lo = -0.5-2.2/(t+0.5) if t > -0.5 else -3.0
    n = int((smax-lo)/ds)+1
    xs = [lo+(smax-lo)*i/n+1.2345e-7 for i in range(n+1)]
    gs = [g(x) for x in xs]
    for i in range(n):
        if gs[i] == 0 or (gs[i] > 0) != (gs[i+1] > 0):
            a, b = xs[i], xs[i+1]; ga = gs[i]
            for _ in range(60):
                m = 0.5*(a+b); gm = g(m)
                if (gm > 0) == (ga > 0): a = m
                else: b = m
            out.append(0.5*(a+b))
    return out
if __name__ == '__main__':
    import time, random
    from flint import acb, ctx
    from nz import NI, jets
    ctx.prec = 200
    random.seed(3); worst = 0
    for _ in range(100):
        s = complex(random.uniform(-15, 25), random.uniform(-3, 3)); t = complex(random.uniform(-1.2, 0.9), random.uniform(-0.6, 0.6))
        a = H0(s, t); S, T = acb(s.real, s.imag), acb(t.real, t.imag)
        j = jets(lambda x, y: NI(x, y), S, T)
        # compare ratios N_s/N etc through H = Gamma(1-w) N_I
        g = (1-S-T).gamma()
        v = complex(g*j[0])
        worst = max(worst, abs(a[0]-v)/abs(v))
        psi = (1-S-T).digamma()
        v1 = complex(g*(j[1]-psi*j[0]))
        worst = max(worst, abs(a[1]-v1)/abs(v1))
        v2 = complex(g*(j[2]-psi*j[0])); worst = max(worst, abs(a[2]-v2)/abs(v2))
        psi1 = (1-S-T).polygamma(1)
        v3 = complex(g*(j[3]-2*psi*j[1]+(psi*psi+psi1)*j[0])); worst = max(worst, abs(a[3]-v3)/abs(v3))
        v4 = complex(g*(j[4]-psi*(j[1]+j[2])+(psi*psi+psi1)*j[0])); worst = max(worst, abs(a[4]-v4)/abs(v4))
        v5 = complex(g*(j[5]-2*psi*j[2]+(psi*psi+psi1)*j[0])); worst = max(worst, abs(a[5]-v5)/abs(v5))
    print('fast H and its derivatives vs 200 bit: max rel. error', worst)
    a = time.time()
    for _ in range(200): H(8.3+0.2j, -0.55+0.01j)
    print('time per evaluation', (time.time()-a)/200)
    r = 0.0934; n = [0]
    def rec(t, s): n[0] += 1
    a = time.time(); s0 = f0_real(-0.5+r); s1 = follow(arc(-0.5, r, 0, math.pi*0.999), s0, rec=rec)
    print(s0, s1, n, time.time()-a)

"""Checks of Section 6.7 (M_III is PIE): identities (M6)-(M9), (M12), (M13), (M16); asymptotics (M10), (M11); non-degeneracy (ND);
bounds (M18), (M19), (M21); zeros near the imaginary s-axis, their speed and y S_2/S_1 (Step 2).
b, n, H by the integrals (M5) (mpmath quadrature) and by hypergeometric functions in ball arithmetic (python-flint)."""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import mpmath as mp, numpy as np
from multiprocessing import Pool
from flint import acb, arb, ctx
mp.mp.dps = 30
PI = acb.pi; I = acb(0, 1)
def prec(p): ctx.prec = p
def b(z, t): return (1+t).gamma()*(1+z).gamma()*acb(-1).hypgeom_2f1(z, t, 1+z+t, regularized=True)
def n(z, t): return (1+z).gamma()*t.rgamma()*acb(-1).hypgeom_2f1(z, -t, 1+z-t, regularized=True)
def H(z, t): return n(z, t)-(PI()*(t-z)).sin()*b(z, t)/PI()
def m(z, t): return ((I*PI()*t/2).exp()*b(z, t)-(-I*PI()*t/2).exp()*b(-z, t))/(2*I)
def good(f, *a, bits=70, start=300):
    """evaluate f with increasing precision until the relative accuracy is sufficient"""
    p = start
    while True:
        prec(p); x = f(*[acb(*c) if isinstance(c, tuple) else acb(c) for c in a])
        if x.rel_accuracy_bits() > bits or p > 60000: return x
        p *= 2
def c_(x): return complex(x)
def tup(z): z = complex(z); return (z.real, z.imag)
h = acb(1)/2
def P(x): return ((x-3*h)*(x-5*h))**2
def Q(x): return (x+h)**4
def V(x, y): return (1-x).gamma()*(1-y).gamma()*(1-x-y).rgamma()
def Aminus(s, t): return (1-s).gamma()*(1-t).gamma()*acb(-1).hypgeom_2f1(-s, -t, 1-s-t, regularized=True)
def M3(s, t): return P(s)*P(t)*Aminus(s, t)+Q(s)*Q(t)*(V(s, t/2)+V(s/2, t))
def rho(s, t): return Q(s)*Q(t)/P(s)/P(t)
def sn(x): return (PI()*x).sin()
def u1(z, t): return (1+z).gamma()*(t/2).rgamma()*(1+z-t/2).rgamma()
def u2(z, t): return (1+z/2).gamma()*t.rgamma()*(1+z/2-t).rgamma()
def u3(s, t): return (s+t/2).gamma()*s.rgamma()*(t/2).rgamma()
def u4(s, t): return (s/2+t).gamma()*(s/2).rgamma()*t.rgamma()
def rel(a, c): return abs(c_(a-c))/(abs(c_(a))+abs(c_(c)))

def identities(_):
    rng = np.random.default_rng(5); prec(300); e = {}
    def put(k, v): e[k] = max(e.get(k, 0), v)
    for _ in range(40):
        z = acb(rng.uniform(-.9, 5), rng.uniform(-9, 9)); t = acb(rng.uniform(.3, 9), rng.uniform(-.4, .4)); s = acb(rng.uniform(-.9, 6), rng.uniform(-9, 9)); w = acb(rng.uniform(-.9, .9), rng.uniform(-9, 9))
        put('(M6) Re s<1', rel(sn(t)*Aminus(-z, t)/PI(), n(z, t)))
        put('(M6) Re s>-1', rel(sn(s)*sn(t)*Aminus(s, t)/PI(), sn(s+t)*n(s, t)-sn(t)**2/PI()*b(s, t)))
        put('(M6) with H', rel(sn(s)*sn(t)*Aminus(s, t)/PI(), sn(s+t)*H(s, t)-sn(s)**2/PI()*b(s, t)))
        put('H=sin(pi z)b(-z)/pi', rel(H(w, t), sn(w)/PI()*b(-w, t)))
        put('(M7) n', rel(n(z, t+1)-n(z, t-1), 2*z/t*n(z, t))); put('(M7) b', rel(b(z, t+1)-b(z, t-1), -2*z/t*b(z, t)))
        put('(M8)', rel(n(z, t+1)*b(z, t)+n(z, t)*b(z, t+1), 2*z))
        put('(M9) recurrence', rel(m(w, t+1)+m(w, t-1), -2*I*w/t*m(w, t)))
        put('(M9) n', rel(n(w, t), (I*PI()*(t/2-w)).exp()/PI()*m(w, t)+((I*PI()*w).exp()*b(-w, t)-(-I*PI()*(t-w)).exp()*b(w, t))/(2*I*PI())))
        put('(M12)', rel(sn(t)*M3(-z, t)/PI()/P(-z)/P(t), n(z, t)+rho(-z, t)*(2*(PI()*t/2).cos()*u1(z, t)+u2(z, t))))
        put('(M13)', rel(sn(s)*sn(t)*M3(s, t)/PI()/P(s)/P(t), sn(s+t)*n(s, t)-sn(t)**2/PI()*b(s, t)+rho(s, t)*(u3(s, t)*(sn(s+t)+sn(s))+u4(s, t)*(sn(s+t)+sn(t)))))
        r = rho(w, t); B = b(-w, t); E = lambda x: (I*PI()*x).exp()
        Y = (1-w).gamma()*(w+t/2).gamma()*(t/2).rgamma()/B; w1 = E(w/2)*r*(1-w/2).gamma()*(w/2+t).gamma()*t.rgamma()/B; w2 = -b(w, t)/B
        C0 = (E(2*w+t)-E(-t))*(1+r*Y)+r*Y*(E(2*w)-1); C1 = E(w+t)-E(-t); C2 = E(2*w)-1
        put('(M16)', rel(C0+C1*w1+C2*w2, 2*I*E(w)*sn(t)*M3(w, t)/P(w)/P(t)/B))
    return ['identities, largest relative error at 40 random points: '+', '.join('%s %.0e' % x for x in e.items())]

def quadrature(_):
    e = [0, 0, 0, 0]
    for z, t in ((mp.mpc(.7, 1.3), mp.mpf(2.3)), (mp.mpc(2.4, -3), mp.mpc(1.7, .2)), (mp.mpc(.2, 5), mp.mpf(4.6)), (mp.mpc(-.4, .6), mp.mpf(.8))):
        Z, T = tup(z), tup(t); i = mp.mpc(0, 1)
        vb = t*mp.quad(lambda v: mp.tanh(v/2)**z*mp.exp(-t*v), [0, .5, 1, 2, 4, 8, 16, mp.inf])
        co = lambda v: mp.coth(v/2)**z*mp.exp(t*v)
        vn = t/(2j*mp.pi)*mp.quad(co, [-i*mp.pi, -i*mp.pi/2+.5, 1, i*mp.pi/2+.5, i*mp.pi])
        vH = t/(2j*mp.pi)*(mp.quad(co, [-i, 1, i])+mp.quad(lambda w: co(-i-w)-co(i-w), [0, 1, 3, 8, 20, 90]))
        vm = t/2*mp.exp(1j*mp.pi*(z+t)/2)*mp.quad(lambda th: mp.tan(th/2)**z*mp.exp(-1j*t*th), [0, .1, 1, 2, 3, mp.pi]) if abs(z.real) < 1 else None
        for k, (a, f) in enumerate(((vb, b), (vn, n), (vH, H), (vm, m))):
            if a is not None: e[k] = max(e[k], abs(complex(a)/c_(good(f, Z, T))-1))
    return ['integrals (M5) for b, n, Hankel integral for H, integral for m against hypergeometric functions: relative errors '+' '.join('%.0e' % x for x in e)]

def m10(R):
    en = eb = 0
    for a in (0, .3, -.3, .5, -.5, .6, -.6):
        z = R*np.exp(1j*np.pi*a)
        for t in (-1.7, -.6+.2j, .4, 1., 1.5+.3j, 2.7, 3.2-.4j):
            en = max(en, R*abs(c_(good(lambda Z, T: n(Z, T)*(-T*(2*Z).log()).exp()/T, tup(z), tup(t))-(1+acb(*tup(t))).rgamma())))
            if complex(t).real > -1: eb = max(eb, R*abs(c_(good(lambda Z, T: b(Z, T)*(T*(2*Z).log()).exp()*(1+T).rgamma(), tup(z), tup(t)))-1))
    return ['(M10), |z|=%d, |arg z|<=3pi/5: |z|*error = %.2f (n), %.2f (b)' % (R, en, eb)]

def m11(a):
    T, et = a; r = 4*T**.55; w = [0, 0]; v = 0
    for q in (1, .5, .15, .01):
        for ph in np.linspace(0, .5, 9):
            z = q*r*np.exp(1j*np.pi*ph); Z = tup(z); t = (T, et)
            eb = abs(c_(good(lambda Z, t: b(Z, t)/(1+Z).gamma()*(Z*(2*t).log()).exp(), Z, t))-1); eh = abs(c_(good(lambda Z, t: H(Z, t)*Z.gamma()*(-Z*(2*t).log()).exp(), Z, t))-1)
            w = [max(w[0], eb), max(w[1], eh)]; v = max(v, max(eb, eh)*T**2/(1+abs(z))**3)
    return ['(M11), T=%g, Im t=%+g, |z|<=4T^.55: largest relative error %.4f (b), %.4f (H); largest error*T^2/(1+|z|)^3 = %.3f' % (T, et, w[0], w[1], v)]

def nd(_):
    PP = lambda s: ((s-1.5)*(s-2.5))**2; QQ = lambda s: (s+.5)**4
    def C(s, t):
        k = QQ(s)/PP(s)*np.exp(-s*np.log(4)); E = lambda x: np.exp(1j*np.pi*x)
        k1 = k*(-np.log(4)+4/(s+.5)-2/(s-1.5)-2/(s-2.5))
        c = (E(2*s+t)-E(-t))*(1+k)+k*(E(2*s)-1)
        return c, 2j*np.pi*E(2*s+t)*(1+k)+(E(2*s+t)-E(-t))*k1+k1*(E(2*s)-1)+k*2j*np.pi*E(2*s)
    out = []; y = np.concatenate([np.linspace(0, 12, 3001), np.linspace(12, 400, 4001)])[:, None]; x = np.linspace(0, 2, 401)[None, :]
    for et in (0, 1/16, -1/16, 1/8, -1/8):
        c, d = C(1j*y, x+1j*et); v = np.abs(c)+np.abs(d); i = np.unravel_index(v.argmin(), v.shape)
        out.append('%.3f (Im t=%+.4f, y=%.2f)' % (v[i], et, y[i[0], 0]))
    u = mp.findroot(lambda u: (u+2.25)*(u+6.25)-2*(u+.25)**2, 9)
    g = mp.log(4)-3/(u+2.25)-5/(u+6.25)-2/(u+.25)
    return ['(ND): min(|C_0|+|dC_0/ds|) on s=iy, 0<=y<=400, 0<=Re t<=2: '+', '.join(out), '      |R|<=2 only for u=y^2>=%s, y>=%s; Re R\'/R=%s there, 2pi/sinh(2 pi y)=%s' % tuple(mp.nstr(x, 6) for x in (u, mp.sqrt(u), g, 2*mp.pi/mp.sinh(2*mp.pi*mp.sqrt(u))))]

def beta(y, T): return -np.pi*y/2+(0 if y <= T else y*np.arccos(T/y)-T*np.log(y/T+np.sqrt((y/T)**2-1)))
def at(y, T): return y*np.arctan(y/T)-T/2*np.log1p((y/T)**2)        # int_0^y arctan(eta/T)
def bounds(T):
    w = [0]*3
    for et in (0, .25, -.25):
        for y in np.concatenate([np.linspace(.05, 1, 6), np.linspace(1.1, 3, 6), [5, 10, 30]])*T:
            z = (0, float(y)); L = lambda f, t=(T, et): float(abs(good(f, z, t)).log())
            bb = max(L(b), L(b, (T+1, et)))
            w[0] = max(w[0], np.exp(bb-beta(y, T))/T)
            w[1] = max(w[1], np.exp(max(L(u1), L(u3))-np.pi*y/2+at(y, T/2))/T**.5)
            w[2] = max(w[2], np.exp(max(L(u2), L(u4))-np.pi*y/4+at(y, 2*T)/2)/T**.5)
    v = 0
    for et in (0, .5, -.5):
        for x in (-.5, 0, .5):
            for y in np.linspace(.02, 1, 8)*(T+1): v = max(v, np.exp(float(abs(good(b, (x, float(y)), (T, et))).log())+np.pi*y/2)/T, np.exp(float(abs(good(b, (-x, -float(y)), (T, et))).log())+np.pi*y/2)/T)
    return ['T=%g, 0.05<=y/T<=30: largest ratio of the two sides without the constant C: (M18) %.3f, (M19) %.3f and %.3f; |b|/(t e^{-pi y/2}) in (M21): %.3f' % (T, *w, v)]

def axis(t):
    """zeros of N near the imaginary axis for real t, compared with the zeros of mu(y)=m(iy,t)"""
    y0 = t**.55
    def mu(y, tau):
        v = good(m, (0, float(y)), float(tau), bits=40); return v.real
    f = lambda y: float((mu(y, t)*(arb.pi()*y/2).exp()))
    Y = np.arange(y0, t, .08); v = np.array([f(y) for y in Y]); z = []
    for i in np.nonzero(v[:-1]*v[1:] < 0)[0]:
        a, c, fa = Y[i], Y[i+1], v[i]
        for _ in range(44):
            d = (a+c)/2; fd = f(d); a, c, fa = (d, c, fd) if fa*fd > 0 else (a, d, fa)
        z.append((a+c)/2)
    z0 = np.array(z); y0 = (z0[0]+y0)/2                # lower edge of the box between two zeros of mu
    prec(1200)
    def N(s, tt): return M3(s, tt)*(1-s).rgamma()*(1-tt).rgamma()
    res = []; hh = acb(arb(2)**-150); T = acb(t)
    for y in z:
        s = acb(0, y)
        for _ in range(12):
            d = N(s, T)*2*hh/(N(s+hh, T)-N(s-hh, T)); s = s-d; s = acb(s.real.mid(), s.imag.mid())
            if abs(c_(d)) < 1e-30: break
        sp = -(N(s, T+hh)-N(s, T-hh))/(N(s+hh, T)-N(s-hh, T))
        taus = np.arange(t, 1, -1.)[1:]; mm = [float(mu(y, tau)*(arb.pi()*y/2).exp()) for tau in taus]
        S1 = sum(a*a/x for a, x in zip(mm, taus)); S2 = sum(a*a/x/x for a, x in zip(mm, taus))
        res.append((c_(s), c_(sp), y, y*S2/S1))
    # number of zeros of N in |Re s|<1/2, y0<Im s<t+4 by the argument principle
    e = acb(0, 0); k = 12; st = lambda p, q: p+(q-p)*np.arange(int(abs(q-p)*k)+1)/(int(abs(q-p)*k)+1)
    c = [(-.5, y0), (.5, y0), (.5, t+4), (-.5, t+4)]; path = np.concatenate([st(complex(*c[i]), complex(*c[(i+1) % 4])) for i in range(4)])
    g = []
    for s in path: x = good(N, tup(s), t, bits=30); g.append(c_(x/acb(abs(x))))
    g = np.array(g); dphi = np.angle(np.roll(g, -1)/g); cnt = dphi.sum()/2/np.pi
    def dev(lo): q = [r for r in res if r[2] > lo]; return max(abs(r[0]-1j*r[2]) for r in q), max(abs(abs(r[1])-r[3]) for r in q)
    return ['t=%g: mu has %d zeros with t^.55=%.1f<y<t, N has %.3f zeros with |Re s|<1/2, %.1f<Im s<t+4 (largest phase step %.2f); largest y/t=%.3f; max |f\'|=%.4f, max y S_2/S_1=%.4f' % (t, len(z), t**.55, cnt, y0, abs(dphi).max(), max(r[2] for r in res)/t, max(abs(r[1]) for r in res), max(r[3] for r in res)),
            '      largest |s-iy| and largest ||f\'|-y S_2/S_1|: %.1e, %.1e for all these zeros; %.1e, %.1e for y>t/3; %.1e, %.1e for y>t/2' % (*dev(0), *dev(t/3), *dev(t/2))]

def lattice(t):
    """zeros near s=k-t, k-t>=t^.55"""
    prec(1500); T = acb(t); hh = acb(arb(2)**-150); N = lambda s, tt: M3(s, tt)*(1-s).rgamma()*(1-tt).rgamma(); w = d0 = 0
    ks = [int(t+t**.55)+1+j for j in (0, 1, 3, 10, 30, 100)]
    for k in ks:
        s = acb(k)-T
        for _ in range(12):
            d = N(s, T)*2*hh/(N(s+hh, T)-N(s-hh, T)); s = s-d; s = acb(s.real.mid(), s.imag.mid())
            if abs(c_(d)) < 1e-40: break
        sp = -(N(s, T+hh)-N(s, T-hh))/(N(s+hh, T)-N(s-hh, T)); w = max(w, abs(c_(sp+1))); d0 = max(d0, abs(c_(s-k+T)))
    return ['t=%g: zeros near s=k-t, k-t=%.1f...%.1f: largest |s-(k-t)| %.1e, largest |f\'+1| %.1e' % (t, ks[0]-t, ks[-1]-t, d0, w)]

def job(a): return a[0](a[1])
if __name__ == '__main__':
    J = [(identities, 0), (quadrature, 0)]+[(m10, R) for R in (30, 100, 300, 1000)]+[(m11, (T, e)) for T in (30., 100., 300., 1000.) for e in (0., 1.)]+[(nd, 0)]
    J += [(bounds, T) for T in (10., 30., 100., 300.)]+[(axis, t) for t in (80.3, 60.5, 40.25, 20.6)]+[(lattice, t) for t in (20.6, 80.3, 160.3)]
    with Pool(14) as p: R = p.map(job, J[::-1], chunksize=1)[::-1]
    print('\n'.join(x for r in R for x in r))

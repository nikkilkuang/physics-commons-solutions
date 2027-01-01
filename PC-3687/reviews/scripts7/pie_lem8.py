"""Lemma 8, (M18), (M19), (M21), (M22) and the type (L) lower bound, independent evaluation (ball arithmetic).
b(z,t) = Gamma(1+z)Gamma(1+t)/Gamma(1+z+t) 2^-z 2F1(z,z+1;1+z+t;1/2) (checked in pie_m11.py), summed term by term.
usage: pie_lem8.py axis T | arc T | typeL T | m22 T"""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, math, random
from flint import acb, arb, ctx
def C(z): z = complex(z); return acb(z.real, z.imag)
def F(a, b, c):
    s = acb(1); u = acb(1); k = 0; eps = arb(2)**(-(ctx.prec-20))
    while True:
        r = (a+k)*(b+k)/((c+k)*(2*(k+1))); u = u*r; s = s+u; k += 1
        if k > 20 and abs(complex(r)) < .9 and abs(u) < eps: break
        if k > 300000: raise RuntimeError
    return s
def ok(x):
    if not x.is_finite() or x.rel_accuracy_bits() < 30: raise RuntimeError('inaccurate %s' % x)
    return x
def lb(z, t): return (1+z).lgamma()+(1+t).lgamma()-(1+z+t).lgamma()-z*acb(2).log()
def L(x): return float(abs(ok(x)).log())                     # log|x|
def logabs_b(z, t):
    p0 = ctx.prec
    while True:                                              # raise the precision until the ball is accurate
        try: v = float(lb(z, t).real)+L(F(z, z+1, 1+z+t)); ctx.prec = p0; return v
        except RuntimeError:
            ctx.prec *= 2
            if ctx.prec > 200000: ctx.prec = p0; raise
def lg(x): return float(x.lgamma().real)
pi = math.pi
def lsin(x):                                                 # log|sin(pi x)|
    return L((acb.pi()*x).sin())
def logu(i, z, t):
    """log|u_i| from the formulas for u_1..u_4 (u_1,u_2 after reflection)"""
    if i == 1: return lg(1+z)+lg(t/2-z)-lg(t/2)+lsin(t/2-z)-math.log(pi)
    if i == 2: return lg(1+z/2)+lg(t-z/2)-lg(t)+lsin(t-z/2)-math.log(pi)
    if i == 3: return lg(z+t/2)-lg(z)-lg(t/2)
    if i == 4: return lg(z/2+t)-lg(z/2)-lg(t)
def beta(y, T): return -pi*y/2+(0 if y <= T else y*math.acos(T/y)-T*math.log(y/T+math.sqrt((y/T)**2-1)))
def at(y, T): return y*math.atan(y/T)-T/2*math.log1p((y/T)**2)          # int_0^y arctan(eta/T) d eta
mode, T = sys.argv[1], float(sys.argv[2]); X = .5*T**.55; R = random.Random(11)
if mode == 'axis':
    ctx.prec = int(400+2*T); w = [-1e9]*6; E = [1e9]*4
    for et in (0, .25, -.25):
        t = acb(T, et)
        ys = [X*1.0]+[X*(3*T/X)**(k/24) for k in range(1, 25)]
        for y in ys:
            z = acb(0, y); lB = max(logabs_b(z, t), logabs_b(z, t+1)); U = [logu(i, z, t) for i in (1, 2, 3, 4)]
            w[0] = max(w[0], lB-beta(y, T)-math.log(T)); w[1] = max(w[1], max(U[0], U[2])-(pi*y/2-at(y, T/2))-.5*math.log(T)); w[2] = max(w[2], max(U[1], U[3])-(pi*y/4-at(y, 2*T)/2)-.5*math.log(T))
            E13 = at(y, T/2)-(beta(y, T)+pi*y/2); E24 = pi*y/4+at(y, 2*T)/2-(beta(y, T)+pi*y/2)
            E = [min(E[0], E13-.5*X*X/T), min(E[1], E24-pi*X/4), min(E[2], -pi*X-2*beta(y, T)), 0]
            w[3] = max(w[3], max(U[0], U[2])+lB+E13-1.5*math.log(T)); w[4] = max(w[4], max(U[1], U[3])+lB+E24-1.5*math.log(T)); w[5] = max(w[5], max(U)+lB, logabs_b(z, t)+lB)
    print('T=%g, axis, X=%.1f<=y<=3T: constants C needed in (M18) %.3f, (M19) %.3f and %.3f, in |u b|<=C T^1.5 e^-E %.3f, %.3f; min of E_13-X^2/2T: %.2g, E_24-pi X/4: %.2g, -2beta-pi X: %.2g; max log|product|=%.2f' % (T, X, *[math.exp(v) for v in w[:5]], *E[:3], w[5]))
elif mode == 'arc':
    ctx.prec = int(300+4*X); r = [-1e9]*5
    for et in (0, .25, -.25):
        t = acb(T, et)
        for k in range(25):
            a = pi/2*k/24; z = acb(X*math.cos(a) if k < 24 else 0, X*math.sin(a)); lB = max(logabs_b(z, t), logabs_b(z, t+1))
            for i in (1, 2, 3, 4): r[i-1] = max(r[i-1], logu(i, z, t)+lB)
            r[4] = max(r[4], logabs_b(z, t)+lB)
    print('T=%g, arc |z|=X=%.1f: max log(|u_i| B), i=1..4: %s; log(|b|B) %.2f;  -T^0.09=%.2f, -X^2/2T=%.2f' % (T, X, ' '.join('%.2f' % v for v in r[:4]), r[4], -T**.09, -X*X/2/T))
elif mode == 'typeL':
    # |n| B >= 2|s'|/(1+|q|), Re q >= |s'/tau|, on the polydisc around real s>=t^.55/2;  n,b by their three-term recurrences from tau_0' (n: upwards) and closed form for b
    ctx.prec = 300; mn = 1e9; mq = 1e9; id8 = 0; mlow = 1e9
    for _ in range(60):
        t0 = T*(1+R.random()); s0 = .5*t0**.55*10**R.uniform(0, 2.2 if T < 500 else 1.); s = C(s0+R.uniform(0, 1)*.125*complex(math.cos(R.uniform(0, 6.3)), math.sin(R.uniform(0, 6.3)))*.7); t = C(t0+.08*complex(R.uniform(-1, 1), R.uniform(-1, 1)))
        K = math.floor(float(t.real)-1); K = K if float(t.real)-K > 1 else K-1; tau = t-K
        N_ = lambda x: (s*acb(2).log()).exp()*0
        # n(s,tau) for 1<Re tau<=2 from n = H + sin(pi(tau-s)) b/pi with H = 2^s Gamma(1+tau)/(Gamma(s)Gamma(1+tau-s)) 2F1(-s,1-s;1+tau-s;1/2): cancellation for large s, so use (M6): n = sin(pi tau)A_-(-s,tau)/pi = Gamma(1+s)/(Gamma(tau)Gamma(1+s-tau)) 2F1(s,-tau;1+s-tau;-1)
        nn = lambda x: (1+s).gamma()*x.rgamma()*acb(-1).hypgeom_2f1(s, -x, 1+s-x, regularized=True)
        a, b_ = ok(nn(tau)), ok(nn(tau+1)); q = b_/a; x = tau; mq = min(mq, float(q.real)/float(abs(s/x)))
        while float(x.real) < t0-.5: x = x+1; a, b_ = b_, a+2*s/x*b_; q = b_/a; mq = min(mq, float(ok(q).real)/float(abs(s/x)))
        ba, bb = ok((lb(s, x)).exp()*F(s, s+1, 1+s+x)), ok((lb(s, x+1)).exp()*F(s, s+1, 2+s+x))
        id8 = max(id8, abs(complex((b_*ba+a*bb)/(2*s))-1))
        B = max(float(abs(ba)), float(abs(bb))); v = float(abs(a)*max(abs(ba), abs(bb))); mn = min(mn, v); mlow = min(mlow, v*(1+float(abs(q)))/(2*float(abs(s))))
    print('T=%g, type (L), 60 random points of polydiscs: min Re q(tau)/|s\'/tau| over all tau: %.4f (claim >=1); min |n|B = %.3f (claim >=1); min |n|B(1+|q|)/(2|s\'|)=%.4f (claim >=1); (M8) after the recurrence up to %.0e' % (T, mq, mn, mlow, id8))
elif mode == 'm22':
    # |b(+-s,t')| <= C t e^{-pi y/2}; |eta| = |F-m| against e^{-pi y}(...) bound, with F computed from the left side of (M13)
    ctx.prec = int(300+12*T); I = acb(0, 1); PI = acb.pi(); cb = 0; ce = 0; hf = acb(1)/2
    P = lambda x: ((x-3*hf)*(x-5*hf))**2; Q = lambda x: (x+hf)**4; sn = lambda x: (PI*x).sin(); E_ = lambda x: (I*PI*x).exp()
    bcl = lambda z, t: lb(z, t).exp()*F(z, z+1, 1+z+t)
    for _ in range(60):
        t = C(complex(T+R.uniform(-2, 2), R.uniform(-.5, .5))); y = R.uniform(T**.55/3, float(t.real)+1); s = C(complex(R.uniform(-.5, .5), y)); b1, b2 = ok(bcl(s, t)), ok(bcl(-s, t)); m = (E_(t/2)*b1-E_(-t/2)*b2)/(2*I)
        cb = max(cb, float(max(abs(b1), abs(b2)).log())+pi*y/2-math.log(T))
        A = (1-s).gamma()*(1-t).gamma()*acb(-1).hypgeom_2f1(-s, -t, 1-s-t, regularized=True); V = lambda a, c: (1-a).gamma()*(1-c).gamma()*(1-a-c).rgamma()
        M = P(s)*P(t)*A+Q(s)*Q(t)*(V(s, t/2)+V(s/2, t)); lhs = sn(s)*sn(t)*M/(PI*P(s)*P(t)); Fv = lhs*PI/(E_(t/2-s)*sn(s+t)); eta = ok(Fv-m)
        u3 = (s+t/2).gamma()*s.rgamma()*(t/2).rgamma(); u4 = (s/2+t).gamma()*(s/2).rgamma()*t.rgamma()
        bd = math.exp(-pi*y)*float(abs(b1)+abs(b2))+float(abs(u3)+abs(u4)); ce = max(ce, math.exp(float(abs(eta).log())+pi*y-math.log(bd)))
    print('T=%g: largest |b(+-s,t\')|/(t e^{-pi y/2}) = %.3f; largest |eta|/(e^{-pi y}[e^{-pi y}(|b|+|b|)+|u3|+|u4|]) = %.3f  (constants C in (M21), (M22))' % (T, math.exp(cb), ce))

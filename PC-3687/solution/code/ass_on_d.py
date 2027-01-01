"""Section 6.6: M_III=P(s)P(t)A_-(s,t)+Q(s)Q(t)[V(s,t/2)+V(s/2,t)], P(x)=(x-3/2)^2(x-5/2)^2, Q(x)=(x+1/2)^4, V=G(1-s)G(1-t)/G(1-s-t),
A_-=V*2F1(-s,-t;1-s-t;-1).  Checks: residues (exact), positivity, no constant zeros, large-s form (M2) and the limit for Re s<=0, expansion of Phi,
two real zeros around every large odd n at t=3/2 and t=5/2, branch points t*_n -> 3/2, t**_n -> 5/2, loops, and the motion of g_k over [3/2,5/2]."""
import sympy as sp, mpmath as mp
from multiprocessing import Pool
from flint import acb, arb, ctx
mp.mp.dps = 30
q = mp.mpf(1)/2; T = sp.symbols('t'); H = sp.Rational(1, 2)
def P(x): return ((x-3*q)*(x-5*q))**2
def Q(x): return (x+q)**4
def r(n, x): return sp.rf(x, n)/sp.factorial(n-1)
def gpoly(N):
    """[x^n]((1+x)/(1-x))^t, n<=N, from n g_n = 2t g_{n-1}+(n-2) g_{n-2}"""
    g = [sp.Poly(1, T), sp.Poly(2*T, T)]
    for n in range(2, N+1): g.append((sp.Poly(2*T, T)*g[n-1]+sp.Poly(n-2, T)*g[n-2])*sp.Rational(1, n))
    return g
PP = lambda x: ((x-3*H)*(x-5*H))**2; QQ = lambda x: (x+H)**4
GP = gpoly(24)
def R(n): return sp.Poly(sp.expand(PP(n)*PP(T)*n*GP[n].as_expr()+QQ(n)*QQ(T)*(r(n, T/2)+(2*r(n//2, T) if n % 2 == 0 else 0))), T)
def exact(_):
    out = []; X = sp.symbols('x'); ser = sp.series(sp.exp(T*(sp.log(1+X)-sp.log(1-X))), X, 0, 7).removeO()
    out.append('g_n from the recurrence = Taylor coefficients of ((1+x)/(1-x))^t, n<=6: %s; coefficients of g_n non-negative, degree n, n<=24: %s' % (all(sp.expand(ser.coeff(X, n)-GP[n].as_expr()) == 0 for n in range(7)), all(GP[n].degree() == n and all(c >= 0 for c in GP[n].all_coeffs()) for n in range(1, 25))))
    Rn = {n: R(n) for n in range(1, 25)}
    out.append('deg R_n=n+4: %s; R_n>0 on [1/2,infinity) (no real root there), n<=24: %s' % (all(Rn[n].degree() == n+4 for n in Rn), all(Rn[n].count_roots(H, None) == 0 and Rn[n].eval(1) > 0 for n in Rn)))
    b1 = sp.quo(Rn[1], sp.Poly(T, T)); b2 = sp.quo(Rn[2], sp.Poly(T, T))
    out.append('R_1=(9/8)t[P+(9/4)Q]: %s; R_2=(t/64)[16tP+625(t+10)Q]: %s; resultant of R_1/t, R_2/t: %s; M_III(s,0)=(225/16)P(s)+Q(s)/8: %s' % (
        sp.expand(Rn[1].as_expr()-sp.Rational(9, 8)*T*(PP(T)+sp.Rational(9, 4)*QQ(T))) == 0, sp.expand(Rn[2].as_expr()-T/64*(16*T*PP(T)+625*(T+10)*QQ(T))) == 0, sp.resultant(b1, b2) != 0,
        max(abs(NV(s, mp.mpf(10)**-25)*mp.gamma(1-s)-(mp.mpf(225)/16*P(s)+Q(s)/8)) for s in (mp.mpf('-1.3'), mp.mpc('2.2', '.7'))) < 1e-18))
    x, tau, e = sp.symbols('x tau e')
    for t0 in (3*H, 5*H):
        tt = t0+e*tau; qq = QQ(tt)*2**(-tt); pp = 2**tt*PP(tt)+qq; q0 = QQ(t0)*2**(-t0)
        Phi = pp*sp.cos(sp.pi*e*(x+tau))-qq*sp.cos(sp.pi*e*tau); c0 = 2**(t0+1)/sp.pi**2/q0
        out.append('t0=%s: expansion of Phi to second order: %s; c_0=%.6f' % (t0, sp.simplify(sp.series(Phi, e, 0, 3).removeO()+e**2*sp.pi**2*q0/2*(x**2+2*tau*x-c0*tau**2)) == 0, float(c0)))
    for n in (1, 2, 3, 6):
        t = mp.mpc('0.7', '0.3'); d = mp.mpf(10)**-12; ex = mp.polyval([mp.mpf(c.p)/c.q for c in Rn[n].all_coeffs()], t)
        out.append('n=%d residue: relative error %s' % (n, mp.nstr(abs((M(n+d, t)-M(n-d, t))*d/2-ex)/abs(ex), 3)))
    return out
rg = mp.rgamma; g = mp.gamma
def f21(s, t, z=-1):                                # 2F1(-s,-t;1-s-t;-1)/G(1-s-t) by ball arithmetic
    p = 200
    while True:
        ctx.prec = p; S, TT = (acb(arb(mp.nstr(mp.re(x), 40)), arb(mp.nstr(mp.im(x), 40))) for x in (s, t))
        y = acb(-1).hypgeom_2f1(-S, -TT, 1-S-TT, regularized=True)
        if y.rel_accuracy_bits() > 110 or p > 50000: break
        p *= 2
    return mp.mpc(mp.mpf(y.real.mid().str(40, radius=False)), mp.mpf(y.imag.mid().str(40, radius=False)))
def NV(s, t):                                       # entire numerator N=M/(G(1-s)G(1-t))
    h = lambda x: mp.sqrt(mp.pi)*mp.mpf(2)**x*rg((1-x)/2)      # = G(1-x/2)/G(1-x)
    return P(s)*P(t)*f21(s, t)+Q(s)*Q(t)*(h(t)*rg(1-s-t/2)+h(s)*rg(1-t-s/2))
def M(s, t): return NV(s, t)*g(1-s)*g(1-t)
def pq(t): b = mp.mpf(2)**(-t)*Q(t); return mp.mpf(2)**t*P(t)+b, b
def Z(s, t): return mp.pi*NV(s, t)*rg(s)/s**(t+4)   # = sin(pi s) M/(G(1-t) s^(t+4)), no pole at s=n
def E(s, t): a, b = pq(t); return a*mp.sin(mp.pi*(s+t))+b*mp.sin(mp.pi*t)
def asym(S):
    ts = (mp.mpf('1.3'), mp.mpc('1.6', '0.2'), mp.mpf('2.5'))
    m = max(abs(NV(s, t)*g(1-s)/((-s)**t*s**4)-pq(t)[0]) for s in (-mp.mpf(S), mp.mpc(0, S), S*mp.expjpi(0.75)) for t in ts)
    k = max(abs(Z(S+x, t)-E(S+x, t)) for x in (mp.mpc('0.3', '0.2'), mp.mpf('0.77')) for t in ts)
    return ['|s|=%d: max|M/(G(1-t)(-s)^t s^4)-p|*|s|^0.65 = %s for Re s<=0; max|Z-p sin pi(s+t)-q sin pi t|*|s|^0.65 = %s near the positive axis' % (S, mp.nstr(m*mp.mpf(S)**0.65, 4), mp.nstr(k*mp.mpf(S)**0.65, 4))]
def real_zero(t, a, b):
    f = lambda s: mp.re(Z(s, t)); return mp.findroot(f, (a, b), solver='anderson', tol=1e-36, verify=False)
def two(n, t): return real_zero(t, n-mp.mpf('0.49'), mp.mpf(n)), real_zero(t, mp.mpf(n), n+mp.mpf('0.49'))
def branch(t0, n):
    """square-root branch point near t0 that belongs to s=n: zero of N and dN/ds"""
    d = mp.mpf(10)**-9; c0 = mp.mpf(2)**(t0+1)/mp.pi**2/pq(t0)[1]; z = two(n, t0); gap = z[1]-z[0]
    F = lambda s, t: (Z(s, t), (Z(s+d, t)-Z(s-d, t))/(2*d))
    tau = gap/2/mp.sqrt(1+c0)
    for a in (1j, mp.mpc('-0.3', 1), mp.mpc('-0.1', '.7')):
        try: s, t = mp.findroot(F, (n-a*tau, t0+a*tau), tol=1e-22, maxsteps=40); break
        except ValueError: pass
    # loop: continue both zeros from the real point t0 to the branch point and once around it
    def newton(s, t):
        for _ in range(30):
            ds = Z(s, t)*2*d/(Z(s+d, t)-Z(s-d, t)); s -= ds
            if abs(ds) < 1e-20: return s
    u = t0-t; path = [t+u*(1-mp.mpf(k)/20*mp.mpf('.7')) for k in range(21)]; path += [t+u*mp.mpf('.3')*mp.expjpi(2*mp.mpf(k)/48) for k in range(1, 49)]; path += path[:21][::-1]
    a = list(z)
    for x in path: a = [newton(w, x) for w in a]
    ex = abs(a[0]-z[1])+abs(a[1]-z[0]) < 1e-12
    return ['n=%4d, t0=%s: zeros at t0: n%+.6f, n%+.6f; branch point t=%s, |t-t0|=%s, |t-t0| n^(t0/4)=%s, s-n=%s; loop exchanges the two zeros: %s' % (n, mp.nstr(t0, 3), z[0]-n, z[1]-n, mp.nstr(t, 9), mp.nstr(abs(t-t0), 5), mp.nstr(abs(t-t0)*mp.mpf(n)**(t0/4), 5), mp.nstr(s-n, 5), ex)]
def motion(k):
    """g_k(t)-k on [3/2,5/2], g_k(2)=k"""
    v = []
    for j in range(21):
        t = mp.mpf(3)/2+mp.mpf(j)/20
        v.append(mp.mpf(0) if j == 10 else real_zero(t, mp.mpf(k)+mp.mpf(10)**-12, k+1-mp.mpf(10)**-12)-k if j < 10 else real_zero(t, k-1+mp.mpf(10)**-12, k-mp.mpf(10)**-12)-k)
    return ['g_%d(t)-%d at t=1.5,1.6,...,2.5: %s; decreasing: %s' % (k, k, ' '.join('%.4f' % x for x in v[::2]), all(v[i] > v[i+1] for i in range(20)))]
def job(a): return a[0](*a[1:])
if __name__ == '__main__':
    J = [(exact, 0)]+[(asym, S) for S in (50, 200, 800, 3200)]+[(branch, mp.mpf(t0), n) for t0 in ('1.5', '2.5') for n in (5, 9, 17, 33, 65, 129, 257, 513)]+[(motion, k) for k in (8, 9, 10, 11, 40, 41)]
    with Pool(12) as p: print('\n'.join(x for r in p.map(job, J, chunksize=1) for x in r))

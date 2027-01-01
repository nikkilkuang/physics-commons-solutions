"""The bound (PIE) for M_III (Section 6.6/6.7), numerically: for real t all zeros s=f(t) of N with -2.6<Re s<2.7, -0.31<Im s<1.12 t+4 (roughly; non-real zeros come in conjugate pairs), f'(t),
and |f'| min(1,d), d = distance to the next zero over the same t.   usage: python3 miii_pie.py T0 T1 number_of_values processes
Evaluation: G(s,t)=sin(pi t) M_III(s,t) 2i e^{i pi s} e^{pi Im s/2}/t^4 for Im s>=0 from sin(pi t)A_-(s,t)=sin pi(s+t) b(-s,t)-sin(pi s) b(s,t), b from (M5) by
the trapezoidal rule on a steepest-descent path and the recurrence z b(z)=t/... in z; compared with ball arithmetic at the start.
Zeros: argument principle on the boundary (edges are shifted until the count is reliable) and on the cells of a grid, then Newton's method."""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, time, numpy as np
from multiprocessing import Pool
from scipy.special import loggamma
PI = np.pi
def kdirect(z, t, shift):
    """int_0^inf tanh(v/2)^z e^{-tv}dv * exp(shift), Re z>=1, Im z>=0; path v=p+i th(1-exp(-p c/th)), p=e^u, th=Im arcsinh(z/t)"""
    z = np.asarray(z, complex).ravel(); out = np.empty(z.shape, complex)
    th = np.maximum(np.arcsinh(z/t).imag, 1e-6); c = np.minimum(np.tan(np.minimum(np.angle(z), 1.52)), 12.0)
    h = min(0.06, 1.4/(z.imag.max()+12)) if len(z) else 0.05
    u = np.arange(-np.log(t)-18, np.log(60/t)+0.6, h); p = np.exp(u)[None, :]
    for a in range(0, len(z), 256):
        zz = z[a:a+256, None]; T = th[a:a+256, None]; C = c[a:a+256, None]
        x = np.exp(-p*C/T); v = p-1j*T*np.expm1(-p*C/T); dv = (1+1j*C*x)*p
        out[a:a+256] = h*np.sum(np.exp(zz*np.log(np.tanh(v/2))-t*v+shift[a:a+256, None])*dv, axis=1)
    return out
def kall(z, t, shift):
    """the same for Re z>=-3, by k(z-1)=(2t/z)k(z)+k(z+1) from z+4, z+5"""
    k1 = kdirect(z+5, t, shift); k0 = kdirect(z+4, t, shift)
    for j in (4, 3, 2, 1): s = z+j; k0, k1 = (2*t/s)*k0+k1, k0
    return k0
def Gup(s, t):
    s = np.asarray(s, complex); sh = s.shape; s = s.ravel(); t = float(t); shift = PI*s.imag/2
    k = kall(s, t, shift); K = np.conj(kall(-np.conj(s), t, shift))
    e2 = np.exp(2j*PI*s); em = np.exp(-1j*PI*t); ep = np.exp(1j*PI*t); S1 = e2*ep-em; S0 = e2-1
    P = ((s-1.5)*(s-2.5)*(t-1.5)*(t-2.5))**2; Q = ((s+.5)*(t+.5))**4
    L1 = np.exp(loggamma(1-s)+loggamma(s+t/2)-loggamma(t/2)+shift)
    L2 = np.exp(loggamma(1-s/2)+loggamma(s/2+t)-loggamma(t)+shift+1j*PI*s/2)
    return ((P*t*(S1*K-S0*k)+Q*(L1*(S1+S0)+L2*(np.exp(1j*PI*s)*ep-em)))/t**4).reshape(sh)
def G(s, t):
    """the same for all Im s, times (s-1)(s-2) (poles of Gamma(1-s) in the box removed)"""
    s = np.asarray(s, complex); lo = s.imag < 0; u = np.where(lo, np.conj(s), s); g = Gup(u, t)
    return np.where(lo, 2j*np.exp(1j*PI*s)*np.conj(g/(2j*np.exp(1j*PI*u))), g)*(s-1)*(s-2)
def count(t, a, b, y0, h, d=0.05):
    def edge(p, q): n = int(abs(q-p)/d)+1; return p+(q-p)*np.arange(n)/n
    z = np.concatenate([edge(a+1j*y0, b+1j*y0), edge(b+1j*y0, b+1j*h), edge(b+1j*h, a+1j*h), edge(a+1j*h, a+1j*y0)])
    g = G(z, t); r = np.angle(np.roll(g, -1)/g); return r.sum()/(2*PI), np.abs(r).max()
def Gs(s, t, e=1e-4): return (8*(G(s+e, t)-G(s-e, t))-(G(s+2*e, t)-G(s-2*e, t)))/(12*e)
def Gt(s, t, e=1e-4): return (8*(G(s, t+e)-G(s, t-e))-(G(s, t+2*e)-G(s, t-2*e)))/(12*e)
def zeros(t, a, b, y0, h, step):
    nx = int(np.ceil((b-a)/step)); ny = int(np.ceil((h-y0)/step)); X = a+(b-a)*np.arange(nx+1)/nx; Y = y0+(h-y0)*np.arange(ny+1)/ny
    S = X[:, None]+1j*Y[None, :]; g = np.concatenate([G(c, t) for c in np.array_split(S, max(1, ny//40), axis=1)], axis=1)
    A = lambda p, q: np.angle(q/p)
    w = A(g[:-1, :-1], g[1:, :-1])+A(g[1:, :-1], g[1:, 1:])+A(g[1:, 1:], g[:-1, 1:])+A(g[:-1, 1:], g[:-1, :-1]); w = np.rint(w/(2*PI)).astype(int)
    start = []
    for p, q in zip(*np.nonzero(w)):
        c = (X[p]+X[p+1])/2+1j*(Y[q]+Y[q+1])/2; m = abs(w[p, q])
        start += [c] if m == 1 else [c+0.06*step*np.exp(2j*PI*(k+0.3)/(2*m)) for k in range(2*m)]
    s = np.array(start, complex)
    for k in range(40):
        ds = Gs(s, t); dz = np.where(ds == 0, 0, G(s, t)/np.where(ds == 0, 1, ds)); m = np.abs(dz); dz = np.where(m > step/2, dz*step/2/np.maximum(m, 1e-300), dz); s = s-dz
        if np.all(m < 1e-10): break
    out = []
    for z in s[m < 1e-7]:
        if all(abs(z-o) > 1e-6 for o in out) and a < z.real < b and y0 < z.imag < h: out.append(z)
    return np.array(out)
def work(t):
    h = 1.12*t+4
    for k in range(6):                                    # shift the vertical edges until the phase steps are small and both counts agree
        a, b, y0 = -2.6-.07*k, 2.7-.06*k, -.31-.05*k; c, mx = count(t, a, b, y0, h)
        if mx > 1.6: continue
        z = zeros(t, a, b, y0, h, 0.2)
        if len(z) != round(c): z = zeros(t, a, b, y0, h, 0.11)
        if len(z) == round(c): break
    v = np.abs(Gt(z, t)/Gs(z, t)); D = np.abs(z[:, None]-z[None, :])+10*np.eye(len(z)); d = np.minimum(1, D.min(1))
    i = np.argmax(v*d); far = np.abs(z) >= max(t, 1)**.55
    return t, c, mx, len(z), v[i]*d[i], z[i], v[far].max() if far.any() else 0, z[far][np.argmax(v[far])] if far.any() else 0
def check():
    from flint import acb, ctx
    ctx.prec = 400; rng = np.random.default_rng(1); pi = acb.pi(); I = acb(0, 1); q = acb(1)/2; out = 0
    def M(s, t):
        A = (1-s).gamma()*(1-t).gamma()*acb(-1).hypgeom_2f1(-s, -t, 1-s-t, regularized=True)
        V = lambda x, y: (1-x).gamma()*(1-y).gamma()*(1-x-y).rgamma()
        return ((s-3*q)*(s-5*q)*(t-3*q)*(t-5*q))**2*A+((s+q)*(t+q))**4*(V(s, t/2)+V(s/2, t))
    for t in (1.37, 3.3, 12.7, 41.2, 80.6):
        s = rng.uniform(-2.9, 2.9, 12)+1j*rng.uniform(0, 1.1*t, 12)
        for a, b in zip(s, Gup(s, t)):
            S = acb(a.real, a.imag); T = acb(t); ex = complex(M(S, T)*(pi*T).sin()*2*I*(pi*S*I).exp()*(pi*a.imag/2).exp()/T**4); out = max(out, abs(ex-b)/abs(ex))
    return out
if __name__ == '__main__':
    T0, T1, n, P = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    print('largest relative difference between G and ball arithmetic at 60 points: %.1e' % check())
    with Pool(P) as p: res = p.map(work, [T0+(T1-T0)*(i+0.5)/n for i in range(n)][::-1], chunksize=1)
    bad = [(round(r[0], 4), round(float(r[1]), 2), r[3]) for r in res if r[3] != round(r[1]) or r[2] > 1.6]
    b = max(res, key=lambda r: r[4]); c = max(res, key=lambda r: r[6]); f = lambda z: '%.3f%+.3fi' % (z.real, z.imag)
    print('t in [%g,%g], %d values: %d zeros, unreliable counts: %s; max |f\'|min(1,d)=%.3f at t=%.4f, s=%s; max |f\'| for |s|>=t^.55: %.3f at t=%.4f, s=%s' % (T0, T1, n, sum(r[3] for r in res), bad, b[4], b[0], f(b[5]), c[6], c[0], f(c[7])))

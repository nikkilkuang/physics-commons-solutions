"""Independent check of (M6)-(M9), (M12), (M13), (M16) of Section 6.7.
b, n, m from their DEFINITIONS (M5) by tanh-sinh quadrature (mpmath), A_- and M_III from the definition (Gauss series at -1, mpmath hyp2f1).
H from its definition H = n - sin(pi(t-z)) b / pi.   usage: pie_ident.py seed npoints"""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, random
import mpmath as mp
mp.mp.dps = 30
pi = mp.pi; I = mp.mpc(0, 1)
def lt(w):                       # log tanh(w/2), Re tanh > 0 (principal)
    return mp.log(mp.tanh(w/2))
def b(z, t):                     # Re t > 0, Re z > -1
    V = 75/mp.re(t)
    return t*mp.quad(lambda v: mp.exp(z*lt(v)-t*v), [0, V/64, V/16, V/4, V])
def n(z, t):                     # path -i pi -> 1 -> i pi ; near the ends w = v -+ i pi, coth(v/2) = tanh(w/2)
    c1 = mp.mpc(1, pi); c2 = mp.mpc(1, -pi)
    f1 = lambda x: mp.exp(z*lt(x*c1)+t*(x*c1-I*pi))*c1
    f2 = lambda x: mp.exp(z*lt(x*c2)+t*(x*c2+I*pi))*c2
    return t/(2j*pi)*(mp.quad(f1, [0, .25, .5, .75, 1])-mp.quad(f2, [0, .25, .5, .75, 1]))
def m_int(z, t):                 # second expression for m in Lemma 6(c)
    f = lambda th: mp.exp(z*mp.log(mp.tan(th/2))-I*t*th)
    g = lambda th: mp.exp(-z*mp.log(mp.tan(th/2))-I*t*(pi-th))          # theta -> pi - theta near the end pi
    return t/2*mp.exp(I*pi*(z+t)/2)*(mp.quad(f, [0, .4, .8, pi/2])+mp.quad(g, [0, .4, .8, pi/2]))
def H(z, t): return n(z, t)-mp.sin(pi*(t-z))*b(z, t)/pi
def V(x, y): return mp.gamma(1-x)*mp.gamma(1-y)*mp.rgamma(1-x-y)
def Am(s, t): return V(s, t)*mp.hyp2f1(-s, -t, 1-s-t, -1)
def P(x): return (x-1.5)**2*(x-2.5)**2
def Q(x): return (x+mp.mpf(1)/2)**4
def M3(s, t): return P(s)*P(t)*Am(s, t)+Q(s)*Q(t)*(V(s, t/2)+V(s/2, t))
def sn(x): return mp.sin(pi*x)
def E(x): return mp.exp(I*pi*x)
def rel(a, c): return float(abs(a-c)/(abs(a)+abs(c)))
seed, N = int(sys.argv[1]), int(sys.argv[2]); R = random.Random(seed); e = {}
def put(k, v, where):
    if v > e.get(k, (0, 0))[0]: e[k] = (v, where)
for _ in range(N):
    z = mp.mpc(R.uniform(-.7, 4), R.uniform(-6, 6)); t = mp.mpc(R.uniform(1.15, 6), R.uniform(-.8, .8)); w = mp.mpc(R.uniform(-.7, .7), R.uniform(-5, 5)); s = mp.mpc(R.uniform(-.7, 4), R.uniform(-5, 5))
    W = (mp.nstr(z, 4), mp.nstr(t, 4), mp.nstr(w, 4), mp.nstr(s, 4))
    nz, bz = n(z, t), b(z, t)
    put('M6a  sin(pi t)A(-z,t)/pi=n(z,t)', rel(sn(t)*Am(-z, t)/pi, nz), W)
    ns, bs = n(s, t), b(s, t); Hs = ns-sn(t-s)*bs/pi
    lhs = sn(s)*sn(t)*Am(s, t)/pi
    put('M6b  with n', rel(lhs, sn(s+t)*ns-sn(t)**2/pi*bs), W)
    put('M6c  with H', rel(lhs, sn(s+t)*Hs-sn(s)**2/pi*bs), W)
    nw, bw, bmw = n(w, t), b(w, t), b(-w, t)
    put('H=sin(pi z)b(-z,t)/pi', rel(nw-sn(t-w)*bw/pi, sn(w)*bmw/pi), W)
    np1, nm1, bp1, bm1 = n(z, t+1), n(z, t-1), b(z, t+1), b(z, t-1)
    put('M7n', rel(np1-nm1, 2*z/t*nz), W); put('M7b', rel(bp1-bm1, -2*z/t*bz), W)
    put('M8', rel(np1*bz+nz*bp1, 2*z), W)
    mw = (E(t/2)*bw-E(-t/2)*bmw)/(2*I); mi, mp1, mm1 = m_int(w, t), m_int(w, t+1), m_int(w, t-1)
    put('m: two expressions', rel(mw, mi), W)
    put('M9 recurrence', rel(mp1+mm1, -2*I*w/t*mi), W)
    put('M9 n by m', rel(nw, E(t/2-w)*mi/pi+(E(w)*bmw-E(w-t)*bw)/(2j*pi)), W)
    y = R.uniform(-5, 5); tr = R.uniform(1.15, 6); mr = m_int(mp.mpc(0, y), mp.mpf(tr)); put('m(iy,t) real', float(abs(mr.imag)/abs(mr)), W)
    # (M12), z=-s
    sm = -z; rho = Q(sm)*Q(t)/P(sm)/P(t)
    u1 = mp.gamma(1+z)*mp.rgamma(t/2)*mp.rgamma(1+z-t/2); u2 = mp.gamma(1+z/2)*mp.rgamma(t)*mp.rgamma(1+z/2-t)
    put('M12', rel(sn(t)*M3(sm, t)/(pi*P(sm)*P(t)), nz+rho*(2*mp.cos(pi*t/2)*u1+u2)), W)
    rho = Q(s)*Q(t)/P(s)/P(t); u3 = mp.gamma(s+t/2)*mp.rgamma(s)*mp.rgamma(t/2); u4 = mp.gamma(s/2+t)*mp.rgamma(s/2)*mp.rgamma(t)
    L = sn(s)*sn(t)*M3(s, t)/(pi*P(s)*P(t)); br = rho*(u3*(sn(s+t)+sn(s))+u4*(sn(s+t)+sn(t)))
    put('M13 with n', rel(L, sn(s+t)*ns-sn(t)**2/pi*bs+br), W); put('M13 with H', rel(L, sn(s+t)*Hs-sn(s)**2/pi*bs+br), W)
    # (M16)
    s_ = w; rho = Q(s_)*Q(t)/P(s_)/P(t)
    w1 = E(s_/2)*rho*mp.gamma(1-s_/2)*mp.gamma(s_/2+t)*mp.rgamma(t)/bmw; w2 = -bw/bmw; Y = mp.gamma(1-s_)*mp.gamma(s_+t/2)*mp.rgamma(t/2)/bmw
    C0 = (E(2*s_+t)-E(-t))*(1+rho*Y)+rho*Y*(E(2*s_)-1); C1 = E(s_+t)-E(-t); C2 = E(2*s_)-1
    full = sn(s_)*sn(t)*M3(s_, t)/(pi*P(s_)*P(t))*2j*pi*E(s_)/(sn(s_)*bmw)
    put('M16', rel(C0+C1*w1+C2*w2, full), W)
for k, v in e.items(): print('%-34s max rel. err %.1e   at (z,t,w,s)=%s' % (k, v[0], v[1]))

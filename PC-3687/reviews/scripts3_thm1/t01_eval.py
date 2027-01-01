"""T1: cross-check of my evaluation: own series vs flint 2F1 vs mpmath vs Euler integrals (2.1),(2.2);
recurrences (R1)-(R3); identity (2.6), (2.8); derivative formulas (2.13)."""
import random, mpmath as mp
from flint import acb, arb, ctx
from nz import NA, NB, NI, jets
random.seed(12345)
ctx.dps = 50
mp.mp.dps = 50
def tomp(z): 
    return mp.mpc(mp.mpf(z.real.mid().str(50, radius=False)), mp.mpf(z.imag.mid().str(50, radius=False)))
def fl(z): return acb(arb(mp.nstr(z.real, 50)), arb(mp.nstr(z.imag, 50)))
mx = dict(flintA=0, flintB=0, mpA=0, mpB=0, eulA=0, eulB=0, R1=0, R2=0, R3=0)
def rel(a, b): 
    d = abs(a - b); m = max(abs(a), abs(b), mp.mpf(10)**(-40))
    return d / m
for it in range(60):
    s = mp.mpc(random.uniform(-12, 25), random.uniform(-4, 4)); t = mp.mpc(random.uniform(-3, 3), random.uniform(-2, 2))
    S, T = fl(s), fl(t)
    a, b = tomp(NA(S, T)), tomp(NB(S, T))
    a2 = tomp(acb(arb(1)/4).hypgeom_2f1(-S, -T, 1 - S - T, regularized=True))
    b2 = tomp(acb(arb(1)/4).hypgeom_2f1(1 - S, 1 - T, 2 - S - T, regularized=True) * 3 / 4)
    a3 = mp.hyp2f1(-s, -t, 1 - s - t, mp.mpf(1)/4) * mp.rgamma(1 - s - t)
    b3 = mp.mpf(3)/4 * mp.hyp2f1(1 - s, 1 - t, 2 - s - t, mp.mpf(1)/4) * mp.rgamma(2 - s - t)
    mx['flintA'] = max(mx['flintA'], rel(a, a2)); mx['flintB'] = max(mx['flintB'], rel(b, b2))
    mx['mpA'] = max(mx['mpA'], rel(a, a3)); mx['mpB'] = max(mx['mpB'], rel(b, b3))
    # recurrences in terms of A,B
    g = lambda z: mp.gamma(1 - z)
    A = lambda s, t: g(s) * g(t) * tomp(NA(fl(s), fl(t)))
    B = lambda s, t: g(s) * g(t) * tomp(NB(fl(s), fl(t)))
    mx['R1'] = max(mx['R1'], rel(s * B(s, t), A(s, t - 1) - A(s, t)))
    mx['R2'] = max(mx['R2'], rel(A(s, t), -4 * t / 3 * (B(s, t + 1) - B(s, t) / 4)))
    mx['R3'] = max(mx['R3'], rel(A(s, t + 1) + A(s, t - 1) / 4, (mp.mpf(5)/4 + 3 * s / (4 * t)) * A(s, t)))
for it in range(6):
    s = mp.mpc(random.uniform(-3, -0.2), random.uniform(-2, 2)); t = mp.mpc(random.uniform(-3, 0.5), random.uniform(-2, 2))
    u = lambda v: (1 - v) / (1 - v / 4)
    mp.mp.dps = 25
    I1 = -s * mp.quad(lambda v: u(v)**(-t) * v**(-s - 1), [0, 0.01, 0.5, 0.99, 1])
    I2 = mp.mpf(3)/4 * mp.quad(lambda v: u(v)**(-t) * v**(-s) / (1 - v / 4), [0, 0.01, 0.5, 0.99, 1])
    mx['eulA'] = max(mx['eulA'], rel(I1, mp.gamma(1 - s) * mp.gamma(1 - t) * tomp(NA(fl(s), fl(t)))))
    mx['eulB'] = max(mx['eulB'], rel(I2, mp.gamma(1 - s) * mp.gamma(1 - t) * tomp(NB(fl(s), fl(t)))))
    mp.mp.dps = 50
for k, v in mx.items(): print(k, mp.nstr(v, 3))

# (2.6), (2.8), (2.13) by explicit vectors in l^2 truncated at K
print('--- (2.6),(2.8),(2.13)')
K = 220
mp.mp.dps = 50
def psi(s, t):
    out = []; p = mp.mpf(1)   # (1-t)_{k-1}
    for k in range(1, K + 1):
        if k > 1: p = p * (1 - t + k - 2)
        out.append(mp.mpf(2)**(-k) * p * tomp(NA(fl(s), fl(t - k))))
    return out
gv = [mp.mpf(2)**(1 - k) for k in range(1, K + 1)]
def L(v):
    return [mp.mpf(5)/4 * v[i] - ((v[i-1] if i else 0) + (v[i+1] if i + 1 < K else 0)) / 2 for i in range(K)]
worst = [0]*6
for it in range(8):
    s = mp.mpc(random.uniform(-3, 9), random.uniform(-1, 1)); t = mp.mpc(random.uniform(-1.2, 1.9), random.uniform(-1, 1))
    ps = psi(s, t)
    na, nb = tomp(NA(fl(s), fl(t))), tomp(NB(fl(s), fl(t)))
    # L(Lambda-t)psi - N_A e1/2 = 3/4 s psi
    lt = L([(k - t) * ps[k - 1] for k in range(1, K + 1)])
    res = [lt[i] - (na / 2 if i == 0 else 0) - mp.mpf(3)/4 * s * ps[i] for i in range(K - 2)]
    worst[0] = max(worst[0], max(abs(r) for r in res) / max(abs(x) for x in ps))
    worst[1] = max(worst[1], rel(mp.fsum(g_ * p_ for g_, p_ in zip(gv, ps)), 2 * nb / 3))
print('L-form of (2.6):', mp.nstr(worst[0], 3), ' <g,psi>=2/3 N_B:', mp.nstr(worst[1], 3))
# derivative formulas (2.13) for real s,t<0, compare with series derivatives of G=N_B/N_A
import itertools
w1 = w2 = w3 = 0
def solveL(v):  # solve L x = v (tridiagonal) for C = 3/4 L^{-1}
    a = [mp.mpf(5)/4] * K; b = [-mp.mpf(1)/2] * (K - 1)
    c_, d_ = [0]*K, [0]*K
    c_[0] = b[0]/a[0]; d_[0] = v[0]/a[0]
    for i in range(1, K):
        m = a[i] - b[i-1]*c_[i-1]
        c_[i] = b[i]/m if i < K-1 else 0
        d_[i] = (v[i] - b[i-1]*d_[i-1])/m
    x = [0]*K; x[-1] = d_[-1]
    for i in range(K-2, -1, -1): x[i] = d_[i] - c_[i]*x[i+1]
    return x
for it in range(6):
    s = mp.mpf(random.uniform(-6, 14)); t = mp.mpf(random.uniform(-0.99, -0.02))
    ps = psi(s, t); na = tomp(NA(fl(s+0j), fl(t+0j))).real
    chi = [2 * p.real / na for p in ps]
    a = jets(NA, fl(s+0j), fl(t+0j)); b = jets(NB, fl(s+0j), fl(t+0j))
    a = [tomp(x) for x in a]; b = [tomp(x) for x in b]
    Gs = (b[1]*a[0] - b[0]*a[1]) / a[0]**2; Gt = (b[2]*a[0] - b[0]*a[2]) / a[0]**2
    Cchi = [mp.mpf(3)/4 * x for x in solveL(chi)]
    w1 = max(w1, rel(Gs.real, mp.mpf(3)/4 * mp.fsum(x*y for x, y in zip(chi, Cchi))))
    w2 = max(w2, rel(Gt.real, mp.mpf(3)/4 * mp.fsum(x*x for x in chi)))
print('dG/ds = 3/4<chi,C chi>:', mp.nstr(w1, 3), ' dG/dt = 3/4|chi|^2:', mp.nstr(w2, 3))

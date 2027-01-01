"""Exact-enumeration checks of the ingredients of the monotonicity theorem B[D_{l+1}] <= B[D_l] on a small model (p=4 or 5, few message types, Poisson degree with small mean, truncated at KM).
 1. dB: d/ds B(P^s) = -2 alpha [L(Q,P)-L(Q,P')-L(Q',P)+L(Q',P')], Q=P^s=(1-s)P+sP', Q'=F(P^s)  (finite differences against the right hand side)
 2. sign: the second difference is >=0 whenever Q' is a degradation of Q and P' of P (random channels), and equals I(Y1;Y2|Y1',Y2')
 3. B(P_0)=alpha D(f)-E log Z[delta] = I(x;Y)-alpha D(f), and B(P_0)>=B(P_1)>=B(P_2) by enumeration."""
import numpy as np
from math import exp, factorial
rng = np.random.default_rng(5)
xl = lambda z: np.where(z > 0, z*np.log(np.maximum(z, 1e-300)), 0)
def covariant(types, w):                       # law under planted value 0 of the centered message: type k rotated by r with prob. w_k nu_k(r)
    p = types.shape[1]; W = []; V = []
    for k in range(len(w)):
        for r in range(p):
            if types[k, r] > 0: W.append(w[k]*types[k, r]); V.append(np.roll(types[k], -r))
    return np.array(W), np.array(V)
def mix(P, Q, s): return np.r_[(1-s)*P[0], s*Q[0]], np.r_[P[1], Q[1]]
def conv(V, f):   # H(a)=sum_b f(b-a) nu(b)
    p = len(f); M = np.array([[f[(b-a) % p] for b in range(p)] for a in range(p)]); return V@M.T
def edge_atoms(P, f):
    p = len(f); H = conv(P[1], f); W = []; V = []
    for b in range(p):
        if f[b] > 0: W.append(P[0]*f[b]/p); V.append(np.roll(H, b, axis=1))     # H(a-b)
    return np.concatenate(W), np.concatenate(V)
def products(P, f, KM):
    p = len(f); We, Ve = edge_atoms(P, f); W = np.ones(1); V = np.ones((1, p)); yield 0, W, V
    for K in range(1, KM+1): W = (W[:, None]*We[None]).ravel(); V = (V[:, None, :]*Ve[None]).reshape(-1, p); k = W > 1e-15; W, V = W[k], V[k]; yield K, W, V
def F_and_logZ(P, f, c, KM):
    p = len(f); lz = 0; WW = []; VV = []
    for K, W, V in products(P, f, KM): pk = exp(-c)*c**K/factorial(K); Z = V.sum(1)/p; ok = Z > 0; lz += pk*np.sum(W[ok]*np.log(Z[ok])); WW.append(pk*W[ok]); VV.append(V[ok]/V[ok].sum(1)[:, None])
    return (np.concatenate(WW), np.concatenate(VV)), lz
def merge(P, dec=10):
    V, inv = np.unique(np.round(P[1], dec), axis=0, return_inverse=True); return np.bincount(inv.ravel(), P[0]), V
def L(P, Q, f):                                # E log Z_ij
    p = len(f); We, Ve = edge_atoms(Q, f); Z = P[1]@Ve.T; W = P[0][:, None]*We[None]; ok = Z > 0; return float(np.sum(W[ok]*np.log(Z[ok])))
def B(P, f, al, KM): return al*L(P, P, f)-F_and_logZ(P, f, 2*al, KM)[1]
def degrade(types, w, m):                      # random channel acting on the type label together with extra noise on the position: returns a covariant law that is a degradation
    p = types.shape[1]; R = rng.dirichlet(np.ones(m), len(w)); S = rng.dirichlet(3*np.ones(p)); T = []; u = []
    for j in range(m):
        q = w*R[:, j]; v = (q[:, None]*types).sum(0); s = v.sum(); v = v/s; T.append(np.real(np.fft.ifft(np.fft.fft(v)*np.fft.fft(S)))); u.append(s)
    return np.array(T), np.array(u)
bad = 0; worst = 9
for trial in range(400):
    p = int(rng.integers(3, 7)); f = np.r_[0 if rng.random() < .7 else rng.random(), rng.random(p-1)+.05]; f = (f+np.r_[f[0], f[1:][::-1]])/2; f /= f.mean()
    a = [rng.dirichlet(np.ones(p)*rng.choice([.2, 1])) for _ in range(6)]; T1, w1 = np.array(a[:3]), rng.dirichlet(np.ones(3)); T2, w2 = np.array(a[3:]), rng.dirichlet(np.ones(3)); D1, u1 = degrade(T1, w1, 2); D2, u2 = degrade(T2, w2, 2)
    Q, Qp, P, Pp = covariant(T1, w1), covariant(D1, u1), covariant(T2, w2), covariant(D2, u2); x = L(Q, P, f)-L(Q, Pp, f)-L(Qp, P, f)+L(Qp, Pp, f); worst = min(worst, x); bad += x < -1e-12
print("second differences of L for 400 random pairs of degraded experiments: min %.3e, negative: %d" % (worst, bad))
for p in (4, 5):
    f = np.r_[0, 1.7, 1, 1, 1.7][:p] if p == 5 else np.array([0, 1.7, .6, 1.7]); f = f/f.mean(); al = .06; KM = 4
    T = np.array([rng.dirichlet(np.ones(p)*.5), rng.dirichlet(np.ones(p)*2)]); w = np.array([.4, .6]); P = covariant(T, w); Td, wd = degrade(T, w, 2); Pd = covariant(Td, wd); s = .37; h = 1e-3
    num = (B(mix(P, Pd, s+h), f, al, 3)-B(mix(P, Pd, s-h), f, al, 3))/(2*h); Q = mix(P, Pd, s); Qp = F_and_logZ(Q, f, 2*al, 2)[0]
    print("p=%d derivative of B along a degradation path: finite difference %.8f, formula %.8f" % (p, num, -2*al*(L(Q, P, f)-L(Q, Pd, f)-L(Qp, P, f)+L(Qp, Pd, f))))
for p, f, al, KM in ((4, [0, 1.7, .6, 1.7], .10, 5), (3, [.1, 1, 1], .15, 5), (3, [0, 1, 1], .25, 6)):
    f = np.array(f, float); f /= f.mean(); D = float(np.mean(xl(f))); P0 = (np.ones(1), np.eye(p)[:1]); (P1, lz) = F_and_logZ(P0, f, 2*al, 9); P1 = merge(P1); h = np.sum(P1[0]*(-xl(P1[1]).sum(1)))
    b0 = al*D-lz; b0i = np.log(p)*P1[0].sum()-h-al*D; b1 = B(P1, f, al, 3 if len(P1[0]) > 60 else 4); print("p=%d alpha=%.2f: B0=%.8f (information form %.8f), atoms of P1 %d, B1=%.8f, B0>=B1: %s" % (p, al, b0, b0i, len(P1[0]), b1, b0 >= b1))
# 3b. information form (2') of solution.md: B(P) = log p - E H(nu') - alpha [2 L(delta_0,P) - L(P,P)], nu' ~ F(P)
for p, f, al, KM in ((3, [.1, 1, 1], .12, 5), (4, [0, 1.7, .6, 1.7], .08, 5), (5, [0, 1.7, 1, 1, 1.7], .06, 4)):
    f = np.array(f, float); f /= f.mean(); T = np.array([rng.dirichlet(np.ones(p)*.5), rng.dirichlet(np.ones(p)*2)]); P = covariant(T, np.array([.4, .6])); d0 = (np.ones(1), np.eye(p)[:1]); (W, V), lz = F_and_logZ(P, f, 2*al, KM if len(P[0]) <= 10 else 3)
    print("p=%d: B(P)=%.7f, information form %.7f" % (p, al*L(P, P, f)-lz, np.log(p)-np.sum(W*(-xl(V).sum(1)))/W.sum()-al*(2*L(d0, P, f)-L(P, P, f))))
# 4. dependence on the density (inequality (4) of solution.md): at fixed law P, d/da B_a(P) = L(P,P)-2 L(F_a(P),P); if F_{a'}(P) is a degradation of P and a<a', then L(F_a(P),P)<=L(P,P), so B_a(P) <= B_{a'}(P)+(a'-a) L(P,P)
print("density dependence at fixed P:")
for p, f, a0, a1 in ((3, [.1, 1, 1], .10, .16), (3, [0, 1, 1], .10, .20), (4, [0, 1.7, .6, 1.7], .06, .10)):
    f = np.array(f, float); f /= f.mean(); P0 = (np.ones(1), np.eye(p)[:1]); P1 = merge(F_and_logZ(P0, f, 2*a1, 6)[0]); keep = P1[0] > 1e-7; P1 = (P1[0][keep]/P1[0][keep].sum(), P1[1][keep])
    KM = 3 if len(P1[0]) > 12 else 4; h = 2e-3; am = (a0+a1)/2; num = (B(P1, f, am+h, KM)-B(P1, f, am-h, KM))/(2*h); LPP = L(P1, P1, f); LF = L(merge(F_and_logZ(P1, f, 2*am, KM-1)[0]), P1, f)
    print("p=%d: atoms %d, dB/da finite difference %.5f, formula %.5f | L(F(P),P)=%.5f <= L(P,P)=%.5f: %s | B_a=%.6f <= B_a'+(a'-a)L=%.6f: %s" % (p, len(P1[0]), num, LPP-2*LF, LF, LPP, LF <= LPP, B(P1, f, a0, KM), B(P1, f, a1, KM)+(a1-a0)*LPP, B(P1, f, a0, KM) <= B(P1, f, a1, KM)+(a1-a0)*LPP))
# 5. dependence of B_0 on the density (inequality (6) of solution.md): d/da E log Z[delta_0] = 2 L(P_1(a),delta_0), increasing in a; hence B_0 is concave in a and B_0(a)/a does not increase
print("density dependence of B_0:")
for p, f in ((3, [.1, 1, 1]), (3, [0, 1, 1]), (4, [0, 1.7, .6, 1.7]), (5, [0, 2.5, 1, 1, 2.5])):
    f = np.array(f, float); f /= f.mean(); D = float(np.mean(xl(f))); P0 = (np.ones(1), np.eye(p)[:1]); KM = {3: 10, 4: 9, 5: 8}[p]; A = np.array([.1, .2, .3, .4, .5]); h = 1e-3
    lz = lambda a: F_and_logZ(P0, f, 2*a, KM)[1]; num = np.array([(lz(a+h)-lz(a-h))/(2*h) for a in A]); form = np.array([2*L(merge(F_and_logZ(P0, f, 2*a, KM-1)[0]), P0, f) for a in A]); b = np.array([a*D-lz(a) for a in A])
    print("p=%d: derivative of E log Z, finite difference %s, formula %s, increasing: %s | B_0/a: %s, decreasing: %s" % (p, num.round(5), form.round(5), bool(np.all(np.diff(form) > 0)), (b/A).round(5), bool(np.all(np.diff(b/A) < 0))))
# 6. ingredient of the lower bound (3') of solution.md: 2 L(delta_0,P) - L(P,P) <= D(f) for every law P of posteriors, so B(P) >= log p - alpha D(f) - E H(F(P))
low = 9
for trial in range(400):
    p = int(rng.integers(3, 8)); f = np.r_[0 if rng.random() < .7 else rng.random(), rng.random(p-1)*(rng.random(p-1) < .8)+1e-3]; f = (f+np.r_[f[0], f[1:][::-1]])/2; f /= f.mean(); D = float(np.mean(xl(f)))
    P = covariant(np.array([rng.dirichlet(np.ones(p)*rng.choice([.05, .3, 1])) for _ in range(3)]), rng.dirichlet(np.ones(3))); d0 = (np.ones(1), np.eye(p)[:1]); low = min(low, D-2*L(d0, P, f)+L(P, P, f))
print("D(f) - 2 L(delta_0,P) + L(P,P) for 400 random laws P: min %.3e (>= 0 required)" % low)

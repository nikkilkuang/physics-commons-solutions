#!/usr/bin/env python3
"""Checks for Section 3 (fill-in of the small sphere, compactly supported solver, arithmetic of the dichotomy).

 (1) sympy: boosted static weak field on the hyperplane t=0: L(h3)=16 pi gamma^2 rho, D(k3)=8 pi gamma^2 rho v.
 (2) sympy: depletion tensors u ds^2 and k'': sources 16 pi a (chi1-1) and 8 pi b (chi1-1), fluxes.
 (3) numpy: exact constraints of the zone 0.7<=s<=1 (gauge f=zeta q, depletion) for random data: error O(r^3), DEC margin.
 (4) numpy: exact constraints of a tilted slice T=tau(X) of the static metric: mu, J, error O(r^4), margin 1/(1+|grad tau|);
     linearisation (h3,k3) of the pulled-back slice (fixes the sign of K).
 (5) numpy: gluing annulus: the ten moments of the commutator terms F0, F1 vanish when m_1 is chosen by (3.1); size of m_1.
 (6) numpy: slope bound of the logarithmic bend.
 (7) numpy: conformal change (u^4 g, u^2 K): formulas for mu and J.
 (8) sympy: arithmetic of the two cases of the dichotomy.
 (9) sympy: algebra of the compactly supported solver (Lemma 3.4).
Units: G=c=1, 16 pi mu = R + (tr K)^2 - |K|^2, 8 pi J = div(K - (tr K) g).
"""
import sys, time
import numpy as np
import sympy as sp

t0 = time.time()
FAIL = 0
def report(name, ok, info=""):
    global FAIL
    if not ok:
        FAIL += 1
    print(("PASS " if ok else "FAIL ") + name + ("   " + info if info else ""), flush=True)

PI = np.pi
I3 = np.eye(3)
rng = np.random.default_rng(9560)

# ----------------------------------------------------------------------------------------------- (1)
x = sp.symbols('x1:4', real=True); t = sp.symbols('t', real=True)
p = sp.symbols('p1:4', real=True); v = sp.symbols('v', real=True)
g = 1/sp.sqrt(1 - v**2)
T = g*(t + v*x[0]); X = [g*(x[0] + v*t), x[1], x[2]]
U = sp.exp(sum(pi*Xi for pi, Xi in zip(p, X)))          # plane wave: enough by linearity; Delta_X U = |p|^2 U
co = [t, *x]
def hmunu(mu, nu):                                       # 2U(dT^2 + |dX|^2)
    return 2*U*(sp.diff(T, co[mu])*sp.diff(T, co[nu]) + sum(sp.diff(Xi, co[mu])*sp.diff(Xi, co[nu]) for Xi in X))
h4 = [[hmunu(m, n) for n in range(4)] for m in range(4)]
hs = [[h4[i+1][j+1] for j in range(3)] for i in range(3)]
trh = sum(hs[i][i] for i in range(3))
Lh = sum(sp.diff(hs[i][j], x[i], x[j]) for i in range(3) for j in range(3)) - sum(sp.diff(trh, xi, 2) for xi in x)
ks = [[(sp.diff(h4[i+1][j+1], t) - sp.diff(h4[0][j+1], x[i]) - sp.diff(h4[0][i+1], x[j]))/2 for j in range(3)] for i in range(3)]
trk = sum(ks[i][i] for i in range(3))
Dk = [sum(sp.diff(ks[i][j], x[j]) for j in range(3)) - sp.diff(trk, x[i]) for i in range(3)]
rho4pi = -sum(pi**2 for pi in p)*U                       # 4 pi rho = -Delta U
ok1 = sp.simplify((Lh - 4*g**2*rho4pi)/U) == 0           # 16 pi gamma^2 rho
ok2 = all(sp.simplify((Dk[i] - 2*g**2*rho4pi*[v, 0, 0][i])/U) == 0 for i in range(3))
report("(1) L(h3) = 16 pi gamma^2 rho(L_v y)", ok1)
report("(1) D(k3) = 8 pi gamma^2 rho(L_v y) v", ok2)

# ----------------------------------------------------------------------------------------------- (2)
s = sp.sqrt(sum(xi**2 for xi in x)); S = sp.symbols('S', positive=True)
a_, b1, b2, b3 = sp.symbols('a b1 b2 b3', real=True); bv = [b1, b2, b3]
c0, c1, c2 = sp.symbols('c0 c1 c2', real=True)
Mpoly = c0 + c1*S**3 + c2*S**7                            # M(s) = 4 pi int_s^1 (1-chi1) t^2 dt, test functions of s
F1m = sp.diff(Mpoly, S)/(4*sp.pi*S**2)                    # chi1 - 1
usd = 2*a_*Mpoly/S                                        # u
n = [xi/s for xi in x]
def rad(expr): return expr.subs(S, s)
hd = [[rad(usd)*n[i]*n[j] for j in range(3)] for i in range(3)]
trd = sum(hd[i][i] for i in range(3))
Ld = sum(sp.diff(hd[i][j], x[i], x[j]) for i in range(3) for j in range(3)) - sum(sp.diff(trd, xi, 2) for xi in x)
Bc = 3*Mpoly/S**2; Cc = 4*sp.pi*S*F1m + Bc                # k'' = (C.n) nn + B^T n + n B^T, B = Bc b, C = Cc b
bn = sum(bv[i]*n[i] for i in range(3))
kd = [[rad(Cc)*bn*n[i]*n[j] + rad(Bc)*((bv[i]-bn*n[i])*n[j] + n[i]*(bv[j]-bn*n[j])) for j in range(3)] for i in range(3)]
trkd = sum(kd[i][i] for i in range(3))
Dkd = [sum(sp.diff(kd[i][j], x[j]) for j in range(3)) - sp.diff(trkd, x[i]) for i in range(3)]
pt = {x[0]: sp.Rational(3, 10), x[1]: sp.Rational(-2, 5), x[2]: sp.Rational(1, 5)}
e1 = sp.simplify((Ld - 16*sp.pi*a_*rad(F1m)).subs(pt))
e2 = [sp.simplify((Dkd[i] - 8*sp.pi*bv[i]*rad(F1m)).subs(pt)) for i in range(3)]
report("(2) L(u ds^2) = 16 pi a (chi1-1), s u = 2 a M", e1 == 0)
report("(2) D(k'') = 8 pi b (chi1-1), B = 3 b M/s^2, C = 4 pi s (chi1-1) b + B", all(e == 0 for e in e2))
report("(2) fluxes: 8 pi s u = 16 pi a M and (8 pi/3) s^2 B = 8 pi b M",
       sp.simplify(8*sp.pi*S*usd - 16*sp.pi*a_*Mpoly) == 0 and sp.simplify(8*sp.pi/3*S**2*Bc - 8*sp.pi*Mpoly) == 0)

# ----------------------------------------------------------------------- numerical constraint operator (6th order FD)
W1 = np.array([-1/60, 3/20, -3/4, 0, 3/4, -3/20, 1/60]); OFF = np.arange(-3, 4)
def dfun(fun, y, h):
    """first derivatives of a tensor-valued function; returns array [k, ...]"""
    out = []
    for k in range(3):
        e = np.zeros(3); e[k] = h
        out.append(sum(w*fun(y + o*e) for w, o in zip(W1, OFF) if w != 0)/h)
    return np.array(out)
def christoffel(gf, y, h):
    dg = dfun(gf, y, h); gi = np.linalg.inv(gf(y))         # Gamma_{l,ij} = (d_i g_lj + d_j g_li - d_l g_ij)/2
    Gl = 0.5*(np.einsum('ilj->lij', dg) + np.einsum('jli->lij', dg) - dg)
    return np.einsum('kl,lij->kij', gi, Gl)
def constraints(gf, Kf, y, h):
    """returns (16 pi mu, 8 pi J_i, g) by nested finite differences"""
    G = gf(y); gi = np.linalg.inv(G)
    Gam = christoffel(gf, y, h)
    dGam = dfun(lambda z: christoffel(gf, z, h), y, h)      # [m, k, i, j]
    Ric = (np.einsum('kkij->ij', dGam) - np.einsum('jkik->ij', dGam)
           + np.einsum('kkl,lij->ij', Gam, Gam) - np.einsum('kjl,lik->ij', Gam, Gam))
    R = np.einsum('ij,ij->', gi, Ric)
    K = Kf(y); trK = np.einsum('ij,ij->', gi, K); K2 = np.einsum('ia,jb,ij,ab->', gi, gi, K, K)
    dK = dfun(Kf, y, h)
    DK = dK - np.einsum('lki,lj->kij', Gam, K) - np.einsum('lkj,il->kij', Gam, K)
    dtr = dfun(lambda z: np.einsum('ij,ij->', np.linalg.inv(gf(z)), Kf(z)), y, h)
    J8 = np.einsum('kj,kij->i', gi, DK) - dtr
    return R + trK**2 - K2, J8, G
gs = lambda z: 4/(1 + z@z)**2*I3
val = constraints(gs, lambda z: 0*I3, np.array([0.3, -0.2, 0.1]), 0.02)[0]
report("(3) finite-difference scalar curvature on S^3 (exact 6)", abs(val - 6) < 1e-7, f"R = {val:.10f}")

def step(z):
    """C^infinity step (0 for z<=0, 1 for z>=1) with first and second derivative; max slope is 2"""
    if z <= 1e-3: return 0.0, 0.0, 0.0
    if z >= 1 - 1e-3: return 1.0, 0.0, 0.0
    f = 1/z - 1/(1 - z); f1 = -1/z**2 - 1/(1 - z)**2; f2 = 2/z**3 - 2/(1 - z)**3
    if f > 600: return 0.0, 0.0, 0.0
    if f < -600: return 1.0, 0.0, 0.0
    s0 = 1/(1 + np.exp(f)); s1 = -f1*s0*(1 - s0); return s0, s1, -f2*s0*(1 - s0) - f1*s1*(1 - 2*s0)

# ----------------------------------------------------------------------------------------------- (3)
def random_data(ratio, a=0.2):
    """random curvature data with mu(p) = a, |J(p)| = ratio*a"""
    Q = rng.normal(size=(3, 3)); Ric = (Q + Q.T)/2; Q = rng.normal(size=(3, 3)); K0 = (Q + Q.T)/2
    dK = rng.normal(size=(3, 3, 3)); dK = (dK + dK.transpose(0, 2, 1))/2       # dK[m,i,j] = nabla_m K_ij
    J = lambda D_: (np.einsum('jij->i', D_) - np.einsum('ijj->i', D_))/(8*PI)
    dK *= ratio*a/np.linalg.norm(J(dK)); b = J(dK)
    Ric += (16*PI*a - np.trace(K0)**2 + np.sum(K0**2) - np.trace(Ric))/3*I3
    return Ric, K0, dK, a, b
def g2(y, Ric):
    s2 = y@y; Ry = Ric@y; R = np.trace(Ric)
    return -(Ric*s2 - np.outer(Ry, y) - np.outer(y, Ry) + (y@Ry)*I3 - R/2*(s2*I3 - np.outer(y, y)))/3
lam, kap = 0.1, 0.05
def chi1(s): return kap + (1 - kap)*step((s - 1 + lam)/(lam/2))[0]                # 1 for s>=1-lam/2, kap for s<=1-lam
sg, wg = np.polynomial.legendre.leggauss(60)
def Mfun(s):                                                                       # M(s) = 4 pi int_s^1 (1-chi1) t^2 dt
    tot = 0.0
    if s < 1 - lam: tot += (1 - kap)*((1 - lam)**3 - s**3)/3
    A, B = max(s, 1 - lam), 1 - lam/2
    if B > A: tot += (B - A)/2*sum(w*(1 - chi1(q))*q*q for w, q in zip(wg, (A+B)/2 + (B-A)/2*sg))
    return 4*PI*tot
errs3, marg3 = [], []
for ratio in (0.0, 0.4, 0.8, 0.95):
    Ric, K0, dK, a, b = random_data(ratio)
    cub = rng.normal(size=(3, 3, 3, 3, 3)); cub = (cub + cub.transpose(0, 1, 2, 4, 3))/20    # random O(r^3) remainders
    qua = rng.normal(size=(3, 3, 3, 3)); qua = (qua + qua.transpose(0, 1, 3, 2))/20
    def fgauge(y):                                             # f = zeta q: gradient and Hessian; zeta = 1 for s>=.9, 0 for s<=.7
        s = np.sqrt(y@y); ny = y/s; z0, z1, z2 = step((s - 0.7)/0.2); z1 /= 0.2; z2 /= 0.04
        q = 0.5*y@K0@y; Kq = K0@y; nn = np.outer(ny, ny)
        return z0, z1*q*ny + z0*Kq, z2*q*nn + z1*(q*(I3 - nn)/s + np.outer(ny, Kq) + np.outer(Kq, ny)) + z0*K0
    def gf(y, r):
        s = np.sqrt(y@y); Kq = K0@y; z0, d, _ = fgauge(y)
        return (I3 + r**2*(g2(y, Ric) + np.outer(Kq, Kq) - np.outer(d, d) + 2*a*Mfun(s)/s**3*np.outer(y, y))
                + r**3*z0*np.einsum('i,j,k,ijkab->ab', y, y, y, cub))
    def Kf(y, r):
        s = np.sqrt(y@y); ny = y/s; z0, _, H = fgauge(y)
        Bv = 3*b*Mfun(s)/s**2; Cv = 4*PI*s*(chi1(s) - 1)*b + Bv; BT = Bv - (Bv@ny)*ny
        return (r*H + r**2*(np.einsum('m,mij->ij', y, dK) + (Cv@ny)*np.outer(ny, ny) + np.outer(BT, ny) + np.outer(ny, BT))
                + r**3*z0*np.einsum('i,j,ijab->ab', y, y, qua))
    for srad in (0.97, 0.925, 0.8):
        w = rng.normal(size=3); y = srad*w/np.linalg.norm(w); ee = []; c = chi1(srad)
        for r in (0.02, 0.01):
            m16, J8, G = constraints(lambda z: gf(z, r), lambda z: Kf(z, r), y, 2e-3)
            ee.append(max(abs(m16/(16*PI) - r**2*a*c), np.max(abs(J8/(8*PI) - r**2*b*c)))/r**2)
        errs3.append(ee)
errs3 = np.array(errs3); rate = np.log2(errs3[:, 0]/np.maximum(errs3[:, 1], 1e-9))
report("(3) zone .7<=s<=1: (mu,J) = r^2 chi1 (a,b) + O(r^3) for 4 random data sets, 3 radii",
       np.all(errs3[:, 1] < 0.7*errs3[:, 0] + 1e-5), f"error/r^2: {errs3[:,0].max():.2e} -> {errs3[:,1].max():.2e}; median rate {np.median(rate):.2f}")

# ----------------------------------------------------------------------------------------------- (4)
def static_slice(mD, cD, kp, vv, s1, s2, r):
    """U = mD/sqrt(R^2+cD^2) - (2 pi/3) kp R^2 + 10 kp  =>  rho = Plummer density + kp"""
    Uf = lambda X: mD/np.sqrt(X@X + cD**2) - 2*PI/3*kp*(X@X) + 10*kp
    rho = lambda X: 3*mD*cD**2/(4*PI)*(X@X + cD**2)**-2.5 + kp
    dU = lambda X: -mD*X*(X@X + cD**2)**-1.5 - 4*PI/3*kp*X
    def tau12(X):                                              # gradient and Hessian of tau = beta(|X|) v.X
        if s1 is None: return vv, 0*I3
        R = np.sqrt(X@X); N_ = X/R; ell = np.log(s2/s1); b0, b1_, b2_ = step(np.log(R/s1)/ell)
        bp = b1_/(ell*R); bpp = b2_/(ell*R)**2 - b1_/(ell*R*R); vX = vv@X; NN = np.outer(N_, N_)
        return b0*vv + bp*vX*N_, bpp*vX*NN + bp*(vX*(I3 - NN)/R + np.outer(N_, vv) + np.outer(vv, N_))
    def gt(X):
        d = tau12(X)[0]; return (1 + r*r*Uf(X)/2)**4*I3 - (1 - 2*r*r*Uf(X))*np.outer(d, d)
    def Kt(X):                                                 # K_ij = <D_i n, e_j>, n the future unit normal
        u, du = Uf(X), dU(X); N2 = 1 - 2*r*r*u; ps = 1 + r*r*u/2
        dN_N = -r*r*du/N2; NdN = -r*r*du; dlp = r*r*du/2/ps     # dN/N, N dN, d log psi
        d, H = tau12(X)
        Gd = 2*(np.outer(dlp, d) + np.outer(d, dlp) - I3*(dlp@d))
        nrm = 1/np.sqrt(1/N2 - (d@d)/ps**4)
        return nrm*(H + np.outer(d, dN_N) + np.outer(dN_N, d) - Gd - (NdN@d)/ps**4*np.outer(d, d))
    return Uf, rho, dU, tau12, gt, Kt
errs4, marg4 = [], []
vv = np.array([0.3, 0.1, -0.15]); av = np.linalg.norm(vv)
for (s1, s2) in ((0.1, 0.5), (None, None)):
    for rad_ in (0.08, 0.15, 0.25, 0.4, 0.6):
        w = rng.normal(size=3); X0 = rad_*w/np.linalg.norm(w); ee = []
        for r in (0.04, 0.02):
            Uf, rho, dU, tau12, gt, Kt = static_slice(0.7, 0.12, 0.08, vv, s1, s2, r)
            m16, J8, G = constraints(gt, Kt, X0, 2e-3)
            d = tau12(X0)[0]; sl2 = d@d; rr = r*r*rho(X0); mu_ex, J_ex = m16/(16*PI), J8/(8*PI)
            ee.append(max(abs(mu_ex - rr/(1 - sl2)), np.max(abs(J_ex - rr*d/np.sqrt(1 - sl2))))/r**2)
            if r == 0.02: marg4.append((mu_ex - np.sqrt(J_ex@np.linalg.solve(G, J_ex)))/rr*(1 + np.sqrt(sl2)))
        errs4.append(ee)
errs4 = np.array(errs4)
report("(4) tilted static slice: mu = r^2 rho/(1-|dtau|^2), J_i = +r^2 rho d_i tau/sqrt(1-|dtau|^2), error O(r^4)",
       np.all(errs4[:, 1] < 0.35*errs4[:, 0] + 1e-6), f"error/r^2: {errs4[:,0].max():.2e} -> {errs4[:,1].max():.2e}")
report("(4) margin: (mu-|J|)(1+|dtau|)/(r^2 rho) -> 1", max(abs(np.array(marg4) - 1)) < 0.03,
       f"range [{min(marg4):.4f}, {max(marg4):.4f}] at r=0.02")
gam = 1/np.sqrt(1 - av**2); Lv = I3 + (gam - 1)*np.outer(vv, vv)/av**2
def lin3(y):
    Uf, rho, dU, *_ = static_slice(0.7, 0.12, 0.08, vv, None, None, 0.0)
    XX = Lv@y; u, du = Uf(XX), dU(XX)
    dT = np.concatenate(([gam], gam*vv)); dX = np.concatenate(((gam*vv)[:, None], Lv), axis=1)    # d/d(t,y)
    Q = np.outer(dT, dT) + dX.T@dX                                  # h = 2U Q
    dUc = np.concatenate(([gam*vv@du], Lv.T@du))                    # d_t U, d_i U
    return 2*u*Q[1:, 1:], dUc[0]*Q[1:, 1:] - np.outer(dUc[1:], Q[0, 1:]) - np.outer(Q[0, 1:], dUc[1:])
er = []
for r in (0.04, 0.02):
    gt, Kt = static_slice(0.7, 0.12, 0.08, vv, None, None, r)[-2:]; m = 0
    for _ in range(6):
        y = rng.normal(size=3); y *= 0.6/np.linalg.norm(y); h3, k3 = lin3(y)
        m = max(m, np.max(abs((Lv.T@gt(Lv@y)@Lv - I3)/r**2 - h3)), np.max(abs(Lv.T@Kt(Lv@y)@Lv/r**2 - k3)))
    er.append(m)
report("(4) pulled-back slice = (delta,0) + r^2 (h3,k3) + O(r^4)", er[1] < 0.4*er[0], f"error/r^2: {er[0]:.2e} -> {er[1]:.2e}")

# ----------------------------------------------------------------------------------------------- (5)
V = 4*PI/3
def chi_d(s):                                                       # cutoff chi: 0 for s<=.59, 1 for s>=.66
    z0, z1, z2 = step((s - 0.59)/0.07); return z0, z1/0.07, z2/0.07**2
def quad1(fun, A, B, n):
    z, w = np.polynomial.legendre.leggauss(n); q = (A+B)/2 + (B-A)/2*z
    return (B-A)/2*sum(wi*fun(qi) for wi, qi in zip(w, q))
zc, wc = np.polynomial.legendre.leggauss(24); ph = 2*PI*np.arange(48)/48
NN = np.array([[np.sqrt(1-c*c)*np.cos(f_), np.sqrt(1-c*c)*np.sin(f_), c] for c in zc for f_ in ph]); WS = np.repeat(wc, 48)*2*PI/48
worst = 0; m1r = []
for ratio in (0.2, 0.6, 0.9):
    Ric, K0, dK, a, b = random_data(ratio); vel = b/a; gm = 1/np.sqrt(1 - vel@vel)
    Lm = I3 + (gm - 1)*np.outer(vel, vel)/(vel@vel)
    lam, kap = 0.005, 0.002*min(1, a/gm**2); mstar = V*a/gm
    I1 = 4*PI*(kap*((1-lam)**3 - .343)/3 + quad1(lambda q: chi1(q)*q*q, 1-lam, 1-lam/2, 80) + (1 - (1-lam/2)**3)/3)
    Vchi = 4*PI*(quad1(lambda q: chi_d(q)[0]*q*q, 0.59, 0.66, 80) + (0.343 - 0.66**3)/3)
    m1 = (a*(V - I1 - kap*Vchi) - gm**2*kap*(0.343*V - Vchi))/gm    # formula (3.1)
    m1r.append(m1/mstar); cU = 0.7                                  # cU: an additive constant in U (its value is irrelevant)
    M07 = V - I1 - 0.343*V                                          # M(.7) = 4 pi int_.7^1 (1-chi1) t^2 dt
    Qs = gm**2*np.outer(vel, vel) + Lm.T@Lm; Q0 = 2*gm**2*vel       # h = 2U(dT^2+|dX|^2) at t=0: h_ij = 2U Qs, h_0i = 2U Q0
    R3 = np.trace(Ric); K02 = K0@K0
    tot = np.zeros(10); size0 = size1 = 0.0
    zz, ww = np.polynomial.legendre.leggauss(80)
    for qz, qw in zip(zz, ww):
        s_ = 0.625 + 0.035*qz; _, c1_, c2_ = chi_d(s_); Y = s_*NN; W = WS*qw*0.035*s_**2
        Ms = M07 + 4*PI*(1 - kap)*(0.343 - s_**3)/3; dMs = -4*PI*(1 - kap)*s_**2
        RY = Y@Ric; YRY = np.sum(Y*RY, 1); KY = Y@K0
        # h_(ii) = g2 + dq dq + u ds^2, u ds^2 = w(s) y y, w = 2 a M/s^3
        w0 = 2*a*Ms/s_**3; w1 = 2*a*dMs/s_**3 - 3*w0/s_
        h = (-(Ric[None]*s_**2 - np.einsum('ni,nj->nij', RY, Y) - np.einsum('ni,nj->nij', Y, RY) + YRY[:, None, None]*I3
               - R3/2*(s_**2*I3 - np.einsum('ni,nj->nij', Y, Y)))/3 + np.einsum('ni,nj->nij', KY, KY) + w0*np.einsum('ni,nj->nij', Y, Y))
        E = lambda A_, B_: np.einsum('ki,nj->nkij', A_, B_)         # helper: d_k(P y)_i = P_ki
        dg2 = -(2*np.einsum('nk,ij->nkij', Y, Ric) - E(Ric, Y) - np.einsum('ni,kj->nkij', RY, I3) - E(I3, RY) - np.einsum('ni,kj->nkij', Y, Ric)
                + 2*np.einsum('nk,ij->nkij', RY, I3) - R3/2*(2*np.einsum('nk,ij->nkij', Y, I3) - E(I3, Y) - np.einsum('ni,kj->nkij', Y, I3)))/3
        dh = (dg2 + E(K0, KY) + np.einsum('ni,kj->nkij', KY, K0)
              + w1*np.einsum('nk,ni,nj->nkij', NN, Y, Y) + w0*(E(I3, Y) + np.einsum('ni,kj->nkij', Y, I3)))
        XX = Y@Lm; RR = np.sqrt(np.sum(XX**2, 1)); U3 = m1/RR - 2*PI/3*kap*RR**2 + cU
        dU3 = (-m1/RR**3 - 4*PI/3*kap)[:, None]*XX; dUs = dU3@Lm; dUt = gm*dU3@vel
        H = h - 2*U3[:, None, None]*Qs; dH = dh - 2*np.einsum('nk,ij->nkij', dUs, Qs)
        gc = c1_*NN; nnn = np.einsum('ni,nj->nij', NN, NN); hc = c2_*nnn + c1_/s_*(I3 - nnn)
        f0 = (2*np.einsum('ni,njij->n', gc, dH) + np.einsum('nij,nij->n', hc, H) - np.einsum('nii->n', hc)*np.einsum('nii->n', H)
              - 2*np.einsum('nk,nkii->n', gc, dH))
        Bv = 3*b*Ms/s_**2; Cv = 4*PI*s_*(kap - 1)*b + Bv; BT = Bv - (NN@Bv)[:, None]*NN
        kii = (np.einsum('nm,mij->nij', Y, dK) + (NN@Cv)[:, None, None]*nnn + np.einsum('ni,nj->nij', BT, NN) + np.einsum('ni,nj->nij', NN, BT))
        k3 = dUt[:, None, None]*Qs - np.einsum('ni,j->nij', dUs, Q0) - np.einsum('i,nj->nij', Q0, dUs)
        dk = kii - k3; f1 = np.einsum('nij,nj->ni', dk, gc) - np.einsum('nii->n', dk)[:, None]*gc
        tot += np.concatenate(([W@f0], W@(f0[:, None]*Y), W@f1, W@np.cross(Y, f1)))
        size0 += W@abs(f0); size1 += W@np.linalg.norm(f1, axis=1)
    worst = max(worst, np.max(abs(tot[:4]))/size0, np.max(abs(tot[4:]))/size1)
report("(5) moments of F0 (1,y_i) and F1 (translations, rotations) vanish", worst < 1e-7, f"largest moment / L1 norm = {worst:.1e}")
report("(5) m_1/m_* (lambda=0.005, small kappa) is < 1 and close to 1", all(0.97 < z < 1 for z in m1r), " ".join(f"{z:.4f}" for z in m1r))

# ----------------------------------------------------------------------------------------------- (6)
zs = np.linspace(0, 1, 4001); st = np.array([step(z)[:2] for z in zs])
report("(6) a C^infinity step with 0 <= theta_0' <= 2 exists", 0 <= st[:, 1].min() and st[:, 1].max() <= 2 + 1e-9, f"max slope {st[:,1].max():.6f}")
bad = -1
for av_ in (0.1, 0.5, 0.9, 0.99):
    c_ = np.linspace(-1, 1, 41)[:, None]*av_; th, tp = st[:, 0], st[:, 1]*(1 - av_)/4      # tp = rho beta'
    bad = max(bad, np.max(np.sqrt((av_*th)**2 + 2*th*tp*c_**2 + (tp*c_)**2)) - (1 + av_)/2)
report("(6) |grad tau| <= (1+|v|)/2 for the logarithmic bend", bad <= 1e-9, f"max excess {bad:.3f}")

# ----------------------------------------------------------------------------------------------- (7)
A1 = rng.normal(size=(3, 3, 3)); A1 = (A1 + A1.transpose(0, 2, 1))/20; A2 = rng.normal(size=(3, 3, 3)); A2 = (A2 + A2.transpose(0, 2, 1))/4
w0 = rng.normal(size=3)/4
gg = lambda z: I3 + np.einsum('i,iab->ab', np.sin(z + 0.3), A1); KK = lambda z: np.einsum('i,iab->ab', np.cos(z - 0.2), A2)
uu = lambda z: 1 + 0.3*np.sin(w0@z + 0.4) + 0.1*z[0]*z[1]
y = np.array([0.2, -0.3, 0.4]); hh = 0.01
m16, J8, G = constraints(gg, KK, y, hh)
m16c, J8c, _ = constraints(lambda z: uu(z)**4*gg(z), lambda z: uu(z)**2*KK(z), y, hh)
gi = np.linalg.inv(G); du = dfun(uu, y, hh); H = dfun(lambda z: dfun(uu, z, hh), y, hh); Gam = christoffel(gg, y, hh)
lap = np.sum(gi*(H - np.einsum('kij,k->ij', Gam, du))); u0 = uu(y)
e1 = abs(m16c - (u0**-4*m16 - 8*u0**-5*lap)); e2 = np.max(abs(J8c - (u0**-2*J8 + 4*u0**-3*KK(y)@gi@du)))
report("(7) conformal formulas for 16 pi mu and 8 pi J", e1 < 1e-7 and e2 < 1e-7, f"errors {e1:.1e}, {e2:.1e}")

# ----------------------------------------------------------------------------------------------- (8)
d = sp.symbols('d', positive=True)
gap = sp.expand((1 - d/8)*((1 - d/8)*(1 - d/16) - d/32) - (1 - sp.Rational(5, 8)*d))
rts = [r_ for r_ in sp.Poly(gap/d, d).nroots() if abs(sp.im(r_)) < 1e-12 and 0 < sp.re(r_) <= sp.Rational(1, 4)]
report("(8) Case 1 contradiction: (1-d/8)((1-d/8)(1-d/16)-d/32) > 1-5d/8 on (0,1/4]", len(rts) == 0 and gap.subs(d, sp.Rational(1, 8)) > 0)
c1_, A0_ = sp.symbols('c1 A0', positive=True)
report("(8) Case 2 area: B1 = (2 c1 + 12) A0 + 4", sp.expand(6*A0_ + (2*(c1_*A0_ + 1) + 6*A0_ + 1) + 1 - ((2*c1_ + 12)*A0_ + 4)) == 0)
al = sp.symbols('al', positive=True)
report("(8) 1-((1+|v|)/2)^2 = (3+|v|)(1-|v|)/4", sp.expand(1 - ((1 + al)/2)**2 - (3 + al)*(1 - al)/4) == 0)

# ----------------------------------------------------------------------------------------------- (9)
m_ = sp.symbols('m0:9'); q_ = sp.symbols('q1:4'); wv = sp.exp(sum(qi*xi for qi, xi in zip(q_, x)))      # plane waves suffice (linear identities)
Mm = [[m_[3*k+l]*wv for l in range(3)] for k in range(3)]; trM = sum(Mm[k][k] for k in range(3)); eps = sp.LeviCivita
Wm = [[-2*Mm[k][l] + (trM if k == l else 0) for k in range(3)] for l in range(3)]                        # W[l][k]
Cm = [[sum(eps(j, l, m)*sp.diff(Wm[i][m], x[l]) for l in range(3) for m in range(3)) for j in range(3)] for i in range(3)]
okc = all(sp.expand(sum(sp.diff(Cm[i][j], x[j]) for j in range(3))) == 0 for i in range(3))
oka = all(sp.expand(sum(eps(k, i, j)*Cm[i][j] for i in range(3) for j in range(3))/2 - sum(sp.diff(Mm[k][l], x[l]) for l in range(3))) == 0 for k in range(3))
hh_ = [[m_[min(i, j)*3 + max(i, j)]*wv for j in range(3)] for i in range(3)]; trt = sum(hh_[i][i] for i in range(3))
hq = [[hh_[i][j] - (trt/2 if i == j else 0) for j in range(3)] for i in range(3)]; trq = sum(hq[i][i] for i in range(3))
okL = sp.expand(sum(sp.diff(hq[i][j], x[i], x[j]) for i in range(3) for j in range(3)) - sum(sp.diff(trq, xi, 2) for xi in x)
                - sum(sp.diff(hh_[i][j], x[i], x[j]) for i in range(3) for j in range(3))) == 0
report("(9) solver algebra: div C = 0, skew part of C is div M, L(h - tr h/2 delta) = d_i d_j h_ij", okc and oka and okL)
print(f"{'ALL PASS' if FAIL == 0 else str(FAIL) + ' FAILED'}   ({time.time()-t0:.1f} s)")
sys.exit(1 if FAIL else 0)

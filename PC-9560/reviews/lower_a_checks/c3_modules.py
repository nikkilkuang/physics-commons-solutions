#!/usr/bin/env python3
"""Referee check C3: key formulas behind the imported modules (I1), (I2), (I4), (I5); all with exact jets (no finite differences).
 (I1) R, J of N(s)^2 ds^2+gamma_s; (I2) mollified corner: 16 pi mu^s = 2(H_- - H_+)phi_s + convex combination + O(s phi_s + s), same for J without delta term;
 (I4) ADM flux of the slice T=v.X of isotropic Schwarzschild: (E,P) = gamma m (1,v), sign of K = g(Dn,.);
 (I5) Schoen-Yau identity for solutions of Jang's equation; normalisation 16 pi m = int |D^2u|^2/|Du| + R|Du| on radial metrics."""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jets import *
from scipy.integrate import solve_ivp, quad
PI = np.pi; rng = np.random.default_rng(5); ok = True; R3 = range(3)
def rep(name, good, info=""):
    global ok; ok &= bool(good); print(("PASS " if good else "FAIL ")+name+"   "+info, flush=True)
def sym(A): return (A+np.swapaxes(A, 0, 1))/2
# ------------------------------------------------------------------ (I2)
phi_c = 1/quad(lambda t: np.exp(-1/(1-t*t)), -1, 1, epsabs=1e-14)[0]
def ph(t): return np.where(abs(t) < 1, phi_c*np.exp(-1/np.maximum(1-t*t, 1e-300)), 0.0)
gx, gw = np.polynomial.legendre.leggauss(400)
def poly2(c, y1, y2):                    # random quadratic polynomial in (y1,y2)
    return c[0]+c[1]*y1+c[2]*y2+c[3]*y1*y1+c[4]*y1*y2+c[5]*y2*y2
def rc(*sh): return rng.normal(size=sh+(6,))*0.3
g0c = rc(2, 2); g0c = (g0c+g0c.transpose(1, 0, 2))/2; g0c[0, 0, 0] += 1.5; g0c[1, 1, 0] += 1.5
side = {}
for sd in "-+":
    II = rc(2, 2); II = (II+II.transpose(1, 0, 2))/2; Q = rc(2, 2); Q = (Q+Q.transpose(1, 0, 2))/2; T = rc(2, 2); T = (T+T.transpose(1, 0, 2))/2
    side[sd] = dict(II=II, Q=Q, p1=rc(), w1=rc(2), k0=rc(), k1=rc(), T=T, T1=(lambda A: (A+A.transpose(1, 0, 2))/2)(rc(2, 2)))
p0c, w0c = rc(), rc(2)
def corner_data(S, Y, blend):
    """blend(list of s-coefficients on - side, on + side) -> jet; S = values of s, Y = (N,2)"""
    N = len(S); P = np.column_stack([S, Y]); s, y1, y2 = [J.var(P, i) for i in R3]
    pol = lambda c: poly2(c, y1, y2); AB = range(2)
    gam = [[blend([pol(g0c[a, b]), 2*pol(side['-']['II'][a, b]), pol(side['-']['Q'][a, b])], [pol(g0c[a, b]), 2*pol(side['+']['II'][a, b]), pol(side['+']['Q'][a, b])], s) for b in AB] for a in AB]
    p = blend([pol(p0c), pol(side['-']['p1'])], [pol(p0c), pol(side['+']['p1'])], s)
    om = [blend([pol(w0c[a]), pol(side['-']['w1'][a])], [pol(w0c[a]), pol(side['+']['w1'][a])], s) for a in AB]
    ka = blend([pol(side['-']['k0']), pol(side['-']['k1'])], [pol(side['+']['k0']), pol(side['+']['k1'])], s)
    # trace-free parts: T - (tr_gamma0 T/2) gamma0 at s=0 on each side (plus an s-linear term), then projected again as in [B]
    det = pol(g0c[0, 0])*pol(g0c[1, 1])-pol(g0c[0, 1])*pol(g0c[0, 1]); gi0 = [[pol(g0c[1, 1])/det, -pol(g0c[0, 1])/det], [-pol(g0c[0, 1])/det, pol(g0c[0, 0])/det]]
    def tf(sd):
        Tm = [[pol(side[sd]['T'][a, b]) for b in AB] for a in AB]; tr = sum(gi0[a][b]*Tm[a][b] for a in AB for b in AB)
        return [[Tm[a][b]-0.5*tr*pol(g0c[a, b]) for b in AB] for a in AB]
    tm, tp = tf('-'), tf('+')
    Ko = [[blend([tm[a][b], pol(side['-']['T1'][a, b])], [tp[a][b], pol(side['+']['T1'][a, b])], s) for b in AB] for a in AB]
    dt = gam[0][0]*gam[1][1]-gam[0][1]*gam[0][1]; gi = [[gam[1][1]/dt, -gam[0][1]/dt], [-gam[0][1]/dt, gam[0][0]/dt]]
    trK = sum(gi[a][b]*Ko[a][b] for a in AB for b in AB)
    KAB = [[0.5*p*gam[a][b]+Ko[a][b]-0.5*trK*gam[a][b] for b in AB] for a in AB]
    one, zero = J.const(1, N), J.const(0, N)
    return [[one, zero, zero], [zero, gam[0][0], gam[0][1]], [zero, gam[1][0], gam[1][1]]], [[ka, om[0], om[1]], [om[0], KAB[0][0], KAB[0][1]], [om[1], KAB[1][0], KAB[1][1]]]
def one_side(sd):
    return lambda m, p, s: sum((c if k == 0 else c*(s if k == 1 else s*s)) for k, c in enumerate(m if sd == '-' else p))
def moll(sig):
    def b(m, p, s):
        t = s.v/sig; x = (t[:, None]+1)/2*(gx+1)-1; w = (t[:, None]+1)/2*gw                    # tau/sigma from -1 to t
        F = [np.sum(w*(s.v[:, None]-sig*x)**k*ph(x), 1) for k in range(3)]; f = ph(t)/sig      # Phi_k, phi_sigma
        m2 = quad(lambda z: z*z*float(ph(np.array(z))), -1, 1)[0]*sig**2; one = np.ones_like(t)
        fp = np.where(abs(t) < 1, -2*t/(1-t*t+1e-300)**2, 0)*f/sig
        PhiJ = [s.f(F[0], f, fp), s.f(F[1], F[0], f), s.f(F[2], 2*F[1], 2*F[0])]
        TJ = [J.const(1, len(t)), s, s*s+m2]
        return sum(p[k]*PhiJ[k]+m[k]*(TJ[k]-PhiJ[k]) for k in range(len(m)))
    return b
Yp = rng.normal(size=(40, 2))*0.2; tt = np.linspace(-0.97, 0.97, 40); worst = []; delta_ok = []
for sig in (1e-2, 1e-3, 1e-4):
    S = sig*tt; g, K = corner_data(S, Yp, moll(sig)); m16, J8, G, gi = constraints(g, K)
    th = np.array([quad(lambda z: float(ph(np.array(z))), -1, t, epsabs=1e-13)[0] for t in tt]); f = ph(tt)/sig; Z = 0*S
    side_v = {}
    for sd in "-+": gg, KK = corner_data(Z, Yp, one_side(sd)); side_v[sd] = constraints(gg, KK)[:2]+(gg,)
    def Hof(sd): g0 = np.array([[side_v['-'][2][a+1][b+1].v for b in range(2)] for a in range(2)]).transpose(2, 0, 1); I = np.array([[side_v[sd][2][a+1][b+1].g[:, 0]/2 for b in range(2)] for a in range(2)]).transpose(2, 0, 1); return np.einsum('nab,nab->n', np.linalg.inv(g0), I)
    dH = Hof('-')-Hof('+')
    Em = m16-(2*dH*f+(1-th)*side_v['-'][0]+th*side_v['+'][0]); EJ = J8-((1-th)[:, None]*side_v['-'][1]+th[:, None]*side_v['+'][1])
    worst.append((np.max(abs(Em)/(sig*f+sig)), np.max(np.abs(EJ)/(sig*f+sig)[:, None])))
rep("(I2) corner formula with error O(sigma phi_sigma + sigma), J without delta term", worst[2][0] < 1.5*worst[1][0] and worst[2][1] < 1.5*worst[1][1], "sup |E|/(sigma phi+sigma) = "+str(["%.1f/%.1f" % w for w in worst])+" for sigma=1e-2,1e-3,1e-4")
# ------------------------------------------------------------------ (I1)
sd = '-'; S = -0.05*rng.random(40); eta, s2 = 0.3, 0.1
Pm = np.column_stack([S, Yp]); g, K = corner_data(S, Yp, one_side(sd)); m0, J0, G0, _ = constraints(g, K); s = J.var(Pm, 0)
Nn = 1+eta*exp(-1.0/(s+s2)); g1 = [[g[i][j] for j in R3] for i in R3]; K1 = [[K[i][j] for j in R3] for i in R3]
g1[0][0] = Nn*Nn; K1[0][0] = Nn*Nn*K[0][0]
for a in (1, 2): K1[0][a] = K1[a][0] = Nn*K[0][a]
m1, J1, G1, _ = constraints(g1, K1); gam = G0[:, 1:, 1:]; gi = np.linalg.inv(gam)
dg = np.array([[g[a+1][b+1].g[:, 0] for b in range(2)] for a in range(2)]).transpose(2, 0, 1); H = 0.5*np.einsum('nab,nab->n', gi, dg)
gain = 2*Nn.v**-3*Nn.g[:, 0]*H; res = abs(m1-m0-gain)/(Nn.v-1); resJ = np.max(abs(J1-J0), 1)/(Nn.v-1)
rep("(I1) N(s)ds: gain 2 N^-3 N' H, all other changes bounded by C(N-1); N-1 = (s+s2)^2 N'", np.max(res) < 1e3 and np.max(abs((Nn.v-1)/((S+s2)**2*Nn.g[:, 0])-1)) < 1e-4, "max C = %.1f (mu), %.1f (J)" % (res.max(), resJ.max()))
# ------------------------------------------------------------------ (I4)
def boosted(Y, m, v):
    v = np.array(v); v2 = v@v; gm = 1/np.sqrt(1-v2); Lm = np.eye(3)+(gm-1)*np.outer(v, v)/v2; y = [J.var(Y, i) for i in R3]
    X = [sum(Lm[i, j]*y[j] for j in R3) for i in R3]; rh = (X[0]*X[0]+X[1]*X[1]+X[2]*X[2])**0.5
    ps = 1+m/(2*rh); N = (1-m/(2*rh))/ps; ps4 = ps**4; N2 = N*N; e = gm*v; Rr = rh.v
    # metric g_ij = ps^4 (L^T L)_ij - N^2 e_i e_j ; K_ij = -n_mu (Gamma^mu_ab e_i^a e_j^b), embedding is linear
    LL = Lm.T@Lm; g = [[ps4*LL[i, j]-N2*(e[i]*e[j]) for j in R3] for i in R3]
    nn = [X[i]/rh for i in R3]; dps = (-m/2)*rh**-2.0; dN = m*rh**-2.0/(ps*ps)                         # dN/drho = (m/rho^2)/psi^2
    # Gamma^T_{Ti} = N_i/N, Gamma^i_{TT} = N N_i/ps^4, Gamma^k_{ij} = 2(psi_i d_jk+psi_j d_ik-psi_k d_ij)/psi
    dNX = [dN*nn[i] for i in R3]; dpX = [dps*nn[i] for i in R3]; nrm = (1/N2-v2/ps4)**-0.5             # n_mu = nrm*(-1, v)
    def Kij(i, j):
        t = -1.0*(sum((dNX[k]/N)*(e[i]*Lm[k, j]+e[j]*Lm[k, i]) for k in R3))
        sp = sum(v[k]*(N*dNX[k]/ps4*(e[i]*e[j])+2*sum(dpX[a]/ps*(Lm[a, i]*Lm[k, j]+Lm[a, j]*Lm[k, i]) for a in R3)-2*dpX[k]/ps*LL[i, j]) for k in R3)
        return -1.0*(nrm*(t+sp))
    return g, [[Kij(i, j) for j in R3] for i in R3]
m, v = 0.7, [0.5, -0.35, 0.2]; c, w = np.polynomial.legendre.leggauss(40); f_ = 2*PI*np.arange(80)/80
A = np.array([[np.sqrt(1-a*a)*np.cos(p), np.sqrt(1-a*a)*np.sin(p), a] for a in c for p in f_]); WA = np.repeat(w, 80)*2*PI/80
Rb = 1e6; g, K = boosted(Rb*A, m, v); m16, J8, G, gi = constraints(g, K)
E = Rb**2*WA@sum((g[i][j].g[:, j]-g[j][j].g[:, i])*A[:, i] for i in R3 for j in R3)/(16*PI)
tr = sum(K[j][j].v for j in R3); P = [Rb**2*WA@(sum(K[i][j].v*A[:, j] for j in R3)-tr*A[:, i])/(8*PI) for i in R3]; gm = 1/np.sqrt(1-np.dot(v, v))
g, K = boosted(3*A, m, v); mv, Jv, *_ = constraints(g, K)
rep("(I4) slice T=v.X: vacuum, (E,P) = gamma m (1,v)", abs(E-gm*m) < 1e-5 and np.max(abs(np.array(P)-gm*m*np.array(v))) < 1e-5 and np.max(abs(mv)) < 1e-11 and np.max(abs(Jv)) < 1e-11, "E/(gamma m)=%.7f, P/(gamma m)=%s, v=%s; |constraints| at |y|=3: %.0e" % (E/gm/m, np.round(np.array(P)/gm/m, 6), v, max(np.max(abs(mv)), np.max(abs(Jv)))))
# ------------------------------------------------------------------ (I5a) Schoen-Yau identity
def SY(seed, signJ=1):
    r = np.random.default_rng(seed); G1 = r.normal(size=(3, 3, 3))*0.4; G1 = (G1+G1.transpose(1, 0, 2))/2; G2 = r.normal(size=(3, 3, 3, 3))*0.4; G2 = (G2+G2.transpose(1, 0, 2, 3))/2; G2 = (G2+G2.transpose(0, 1, 3, 2))/2
    K0 = sym(r.normal(size=(3, 3))); K1 = r.normal(size=(3, 3, 3)); K1 = (K1+K1.transpose(1, 0, 2))/2
    f1 = r.normal(size=3)*0.6; f2 = sym(r.normal(size=(3, 3))); f3 = r.normal(size=(3, 3, 3)); f3 = sum(f3.transpose(p) for p in [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)])/6
    x = [J.var(np.zeros((1, 3)), i) for i in R3]; d = np.eye(3); con = lambda c: J.const(c, 1)
    g = [[d[i, j]+sum(G1[i, j, k]*x[k] for k in R3)+sum(0.5*G2[i, j, k, l]*(x[k]*x[l]) for k in R3 for l in R3) for j in R3] for i in R3]
    dg = [[[con(G1[i, j, k])+sum(G2[i, j, k, l]*x[l] for l in R3) for j in R3] for i in R3] for k in R3]
    K = [[con(K0[i, j])+sum(K1[i, j, k]*x[k] for k in R3) for j in R3] for i in R3]
    def cof(M):
        c = [[M[(i+1) % 3][(j+1) % 3]*M[(i+2) % 3][(j+2) % 3]-M[(i+1) % 3][(j+2) % 3]*M[(i+2) % 3][(j+1) % 3] for j in R3] for i in R3]; dt = sum(M[0][j]*c[0][j] for j in R3)
        return [[c[j][i]/dt for j in R3] for i in R3]
    gi = cof(g); Gam = [[[sum(0.5*gi[k][l]*(dg[i][l][j]+dg[j][l][i]-dg[l][i][j]) for l in R3) for j in R3] for i in R3] for k in R3]
    def build(lam, c):
        F2 = f2+lam*d; F3 = f3+sum(np.einsum(p, c, d) for p in ('i,jk->ijk', 'j,ik->ijk', 'k,ij->ijk'))
        df = [con(f1[i])+sum(F2[i, j]*x[j] for j in R3)+sum(0.5*F3[i, j, k]*(x[j]*x[k]) for j in R3 for k in R3) for i in R3]
        dd = [[con(F2[i, j])+sum(F3[i, j, k]*x[k] for k in R3) for j in R3] for i in R3]
        up = [sum(gi[i][j]*df[j] for j in R3) for i in R3]; W = (1+sum(df[i]*up[i] for i in R3))**0.5; wv = [up[i]/W for i in R3]
        h = [[(dd[i][j]-sum(Gam[k][i][j]*df[k] for k in R3))/W for j in R3] for i in R3]
        gbi = [[gi[i][j]-wv[i]*wv[j] for j in R3] for i in R3]; Ja = sum(gbi[i][j]*(h[i][j]-K[i][j]) for i in R3 for j in R3)
        return df, wv, h, gbi, Ja
    A0 = build(0, np.zeros(3))[-1].v[0]; A1 = build(1, np.zeros(3))[-1].v[0]; lam = -A0/(A1-A0)
    b0 = build(lam, np.zeros(3))[-1].g[0]; Mx = np.array([build(lam, d[k])[-1].g[0]-b0 for k in R3]).T; c = np.linalg.solve(Mx, -b0)
    df, wv, h, gbi, Ja = build(lam, c); gb = [[g[i][j]+df[i]*df[j] for j in R3] for i in R3]
    Rb, *_ = constraints(gb, [[0.0*g[i][j] for j in R3] for i in R3]); m16, J8, *_ = constraints(g, K)
    q = [sum((h[i][j]-K[i][j])*wv[j] for j in R3) for i in R3]; qu = [sum(gbi[i][j]*q[j] for j in R3) for i in R3]
    det = lambda M: M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0])
    sq = det(gb)**0.5; dv = sum((sq*qu[i]).g[0, i] for i in R3)/sq.v[0]
    S = np.array([[h[i][j].v[0]-K[i][j].v[0] for j in R3] for i in R3]); B = np.array([[gbi[i][j].v[0] for j in R3] for i in R3]); hk = np.einsum('ia,jb,ij,ab->', B, B, S, S); q2 = sum(q[i].v[0]*qu[i].v[0] for i in R3); wv0 = np.array([z.v[0] for z in wv])
    return Rb[0]-(m16[0]-signJ*2*J8[0]@wv0+hk+2*q2-2*dv), abs(Rb[0]), abs(Ja.v[0])+np.max(abs(Ja.g))
r1 = [SY(k) for k in range(6)]; r2 = [SY(k, -1) for k in range(6)]
rep("(I5) Schoen-Yau identity R_bar = 16 pi(mu - J(w)) + |h-K|^2 + 2|q|^2 - 2 div q for Jang solutions (6 random jets)", max(abs(z[0])/z[1] for z in r1) < 1e-10 and min(abs(z[0]) for z in r2) > 1e-3, "max rel. residual %.1e (Jang residual %.0e); with the wrong sign of J: >= %.2f" % (max(abs(z[0])/z[1] for z in r1), max(z[2] for z in r1), min(abs(z[0]) for z in r2)))
# ------------------------------------------------------------------ (I5b) normalisation of the mass inequality, radial conformally flat metrics (R of both signs)
def bkks(ps, dps, ddps, m, Rmax=4000.0):
    rhs = lambda t, y: [y[1], 2*y[0]/t**2-(2/t+2*dps(t)/ps(t))*y[1]]; t0 = 1e-4
    sol = solve_ivp(rhs, (t0, Rmax), [t0, 1.0], rtol=1e-11, atol=1e-13, dense_output=True); fs = sol.sol
    lam = fs(Rmax)[1]                       # f' -> const (error O(m^2/R^2))
    c, wc = np.polynomial.legendre.leggauss(60)
    def integrand(t):
        f, f1 = fs(t)/lam; p, p1, p2 = ps(t), dps(t), ddps(t); f2 = 2*f/t**2-(2/t+2*p1/p)*f1; S = np.sqrt(1-c*c)
        # orthonormal (flat) frame: u_r = f' c, u_th = -f S/t ; flat Hessian, then conformal correction for psi^4 delta: Gam^k_ij = 2(psi_i d_jk+...)/psi
        ur, ut = f1*c, -f*S/t; a = 2*p1/p
        Hrr = f2*c-(2*a*ur-a*ur); Hrt = -(f1/t-f/t**2)*S-a*ut; Htt = -f*c/t**2+f1*c/t+a*ur; Hpp = f1*c/t-f*c/t**2+a*ur
        g2 = np.sqrt(ur**2+ut**2); H2 = Hrr**2+2*Hrt**2+Htt**2+Hpp**2; lapd = p2+2*p1/t; Rs = -8*lapd/p**5
        return 2*PI*t*t*np.sum(wc*(H2*p**-8/(g2*p**-2)+Rs*g2*p**-2))*p**6
    I = quad(integrand, t0, 5, limit=400, epsrel=1e-9)[0]+quad(integrand, 5, 100, limit=400, epsrel=1e-9)[0]+quad(integrand, 100, Rmax, limit=400, epsrel=1e-9)[0]
    return I, 16*PI*m
for nm, a, b_ in (("Plummer end of the text, m=0.8", 0.4, 0.0), ("R changes sign, m=0.6", 0.3, 0.35)):
    ps = lambda t: 1+a/np.sqrt(t*t+1)+b_*np.exp(-t*t); d1 = lambda t: -a*t*(t*t+1)**-1.5-2*b_*t*np.exp(-t*t); d2 = lambda t: a*(2*t*t-1)*(t*t+1)**-2.5+b_*(4*t*t-2)*np.exp(-t*t)
    I, M16 = bkks(ps, d1, d2, 2*a); rep("(I5) 16 pi m = int(|D^2u|^2/|Du| + R|Du|) when all level sets are planes: "+nm, abs(I/M16-1) < 2e-3, "integral/16 pi m = %.5f" % (I/M16))
print("ALL PASS" if ok else "SOME FAILED"); sys.exit(0 if ok else 1)

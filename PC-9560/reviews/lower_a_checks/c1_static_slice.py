#!/usr/bin/env python3
"""Referee check C1 (Prop. 3.3, inner zone), independent of the authors' script.
Everything is computed from the 4-metric  -(1-2 r^2 U) dT^2 + (1+r^2 U/2)^4 |dX|^2  with a NON-radial U:
 (a) full Einstein tensor G_{mu nu} by 50-digit finite differences:  G - 8 pi r^2 rho dT^2 = O(r^4)
 (b) slice T = tau(X), any tau: K_ij = g(D_i n, e_j) = -g(n, D_{e_i} e_j) from the 4D connection; then the intrinsic
     constraint quantities 16 pi mu = R+(tr K)^2-|K|^2, 8 pi J = div(K-(tr K)g) are compared with 2G(n,n), G(n,.) (sign and factor)
     and with (3.3).
 (c) boost: slice T = v.X in coordinates X = L_v y: g = delta + r^2 h3, K = r^2 k3 + O(r^4), L(h3) = 16 pi gamma^2 rho, D(k3) = 8 pi gamma^2 rho v.
"""
import mpmath as mp, random, itertools, sys, time
mp.mp.dps = 50
t0 = time.time()
random.seed(11)
PI = mp.pi
H = mp.mpf(10)**-11
def E(n, i):
    return [mp.mpf(1) if k == i else mp.mpf(0) for k in range(n)]
def shift(x, i, h):
    y = list(x); y[i] += h; return y
def shift2(x, i, h, j, k):
    y = list(x); y[i] += h; y[j] += k; return y
def d1(f, x, i):                       # central first derivative of a list-of-lists valued function
    A, B = f(shift(x, i, H)), f(shift(x, i, -H)); n = len(A)
    return [[(A[a][b]-B[a][b])/(2*H) for b in range(n)] for a in range(n)]
def d2(f, x, i, j):
    n = None
    if i == j:
        A, B, C = f(shift(x, i, H)), f(x), f(shift(x, i, -H)); n = len(A)
        return [[(A[a][b]-2*B[a][b]+C[a][b])/H**2 for b in range(n)] for a in range(n)]
    A, B, C, D = f(shift2(x, i, H, j, H)), f(shift2(x, i, H, j, -H)), f(shift2(x, i, -H, j, H)), f(shift2(x, i, -H, j, -H)); n = len(A)
    return [[(A[a][b]-B[a][b]-C[a][b]+D[a][b])/(4*H**2) for b in range(n)] for a in range(n)]
def inv(M):
    n = len(M); A = mp.matrix(M)**-1; return [[A[i, j] for j in range(n)] for i in range(n)]
def geom(gf, x):
    """metric, inverse, Christoffel Gam[k][i][j], Ricci, scalar"""
    n = len(x); R_ = range(n)
    g = gf(x); gi = inv(g); dg = [d1(gf, x, k) for k in R_]      # dg[k][i][j]
    ddg = {}
    for i in R_:
        for j in range(i, n):
            ddg[(i, j)] = d2(gf, x, i, j); ddg[(j, i)] = ddg[(i, j)]
    Gl = [[[ (dg[i][l][j]+dg[j][l][i]-dg[l][i][j])/2 for j in R_] for i in R_] for l in R_]     # Gl[l][i][j]
    Gam = [[[mp.fsum(gi[k][l]*Gl[l][i][j] for l in R_) for j in R_] for i in R_] for k in R_]
    dgi = [[[-mp.fsum(gi[a][c]*dg[m][c][d]*gi[d][b] for c in R_ for d in R_) for b in R_] for a in R_] for m in R_]
    dGl = [[[[ (ddg[(m, i)][l][j]+ddg[(m, j)][l][i]-ddg[(m, l)][i][j])/2 for j in R_] for i in R_] for l in R_] for m in R_]
    dGam = [[[[mp.fsum(dgi[m][k][l]*Gl[l][i][j]+gi[k][l]*dGl[m][l][i][j] for l in R_) for j in R_] for i in R_] for k in R_] for m in R_]
    Ric = [[mp.fsum(dGam[k][k][i][j]-dGam[j][k][i][k] for k in R_)
            + mp.fsum(Gam[k][k][l]*Gam[l][i][j]-Gam[k][j][l]*Gam[l][i][k] for k in R_ for l in R_) for j in R_] for i in R_]
    Rs = mp.fsum(gi[i][j]*Ric[i][j] for i in R_ for j in R_)
    return g, gi, Gam, Ric, Rs
def constraints(gf, Kf, x):
    n = 3; R_ = range(3)
    g, gi, Gam, Ric, Rs = geom(gf, x)
    K = Kf(x); dK = [d1(Kf, x, k) for k in R_]
    trf = lambda z: [[mp.fsum(inv(gf(z))[i][j]*Kf(z)[i][j] for i in R_ for j in R_)]]
    tr = trf(x)[0][0]; dtr = [d1(trf, x, k)[0][0] for k in R_]
    K2 = mp.fsum(gi[i][a]*gi[j][b]*K[i][j]*K[a][b] for i in R_ for j in R_ for a in R_ for b in R_)
    DK = [[[dK[k][i][j]-mp.fsum(Gam[l][k][i]*K[l][j]+Gam[l][k][j]*K[i][l] for l in R_) for j in R_] for i in R_] for k in R_]
    J8 = [mp.fsum(gi[k][j]*DK[k][i][j] for k in R_ for j in R_)-dtr[i] for i in R_]
    return Rs+tr**2-K2, J8, g, gi

# ---- data: U = sum of Plummer potentials with different centres + quadratic part (so rho is not radial and positive)
cen = [([mp.mpf('0.1'), mp.mpf('-0.05'), mp.mpf('0.07')], mp.mpf('0.6'), mp.mpf('0.3')), ([mp.mpf('-0.2'), mp.mpf('0.15'), mp.mpf('0.0')], mp.mpf('0.4'), mp.mpf('0.25'))]
kap = mp.mpf('0.08')
def U(X):
    return mp.fsum(m/mp.sqrt(mp.fsum((X[i]-c[i])**2 for i in range(3))+e**2) for c, m, e in cen)-2*PI/3*kap*mp.fsum(z*z for z in X)+10*kap
def rho(X):
    return mp.fsum(3*m*e**2/(4*PI)*(mp.fsum((X[i]-c[i])**2 for i in range(3))+e**2)**mp.mpf('-2.5') for c, m, e in cen)+kap
def g4(r):
    def f(z):                           # z=(T,X)
        u = U(z[1:]); a = -(1-2*r*r*u); b = (1+r*r*u/2)**4
        return [[a, 0, 0, 0], [0, b, 0, 0], [0, 0, b, 0], [0, 0, 0, b]]
    return lambda z: [[mp.mpf(q) for q in row] for row in f(z)]
v = [mp.mpf('0.45'), mp.mpf('-0.3'), mp.mpf('0.2')]; v2 = mp.fsum(q*q for q in v)
def step(z):
    if z <= 0: return mp.mpf(0)
    if z >= 1: return mp.mpf(1)
    return 1/(1+mp.exp(1/z-1/(1-z)))
rho0 = mp.exp(-4/(1-mp.sqrt(v2)))/2
def tau_bend(X):                        # the logarithmic bend of the text
    R = mp.sqrt(mp.fsum(q*q for q in X)); return step(mp.log(R/rho0)/mp.log(1/(2*rho0)))*mp.fsum(a*b for a, b in zip(v, X))
def slice_data(r, tau, Lin=None):
    """induced (g,K) on T=tau(X), coordinates y with X = Lin y. K from the 4D connection."""
    G4 = g4(r)
    def Xof(y): return [mp.fsum(Lin[i][j]*y[j] for j in range(3)) for i in range(3)] if Lin else list(y)
    def emb(y):
        X = Xof(y); return [tau(X)]+X
    def tang(y):                        # e_i^mu , d_j e_i^mu
        c = emb(y); p = [emb(shift(y, i, H)) for i in range(3)]; m = [emb(shift(y, i, -H)) for i in range(3)]
        e = [[(p[i][a]-m[i][a])/(2*H) for a in range(4)] for i in range(3)]
        dd = [[None]*3 for _ in range(3)]
        for i in range(3):
            for j in range(i, 3):
                if i == j: w = [(p[i][a]-2*c[a]+m[i][a])/H**2 for a in range(4)]
                else:
                    pp, pm, mp_, mm = emb(shift2(y, i, H, j, H)), emb(shift2(y, i, H, j, -H)), emb(shift2(y, i, -H, j, H)), emb(shift2(y, i, -H, j, -H))
                    w = [(pp[a]-pm[a]-mp_[a]+mm[a])/(4*H*H) for a in range(4)]
                dd[i][j] = dd[j][i] = w
        return c, e, dd
    def nrm(c, e):                       # future unit normal covector n_mu ~ -(dT - dtau)
        G = G4(c); Gi = inv(G)
        # gradient of tau w.r.t. X by differentiation in X
        X = c[1:]; dt = [(tau(shift(X, i, H))-tau(shift(X, i, -H)))/(2*H) for i in range(3)]
        nl = [mp.mpf(-1)]+dt; q = mp.fsum(Gi[a][b]*nl[a]*nl[b] for a in range(4) for b in range(4)); s = 1/mp.sqrt(-q)
        nl = [s*z for z in nl]; nu = [mp.fsum(Gi[a][b]*nl[b] for b in range(4)) for a in range(4)]
        return G, nl, nu
    def gf(y):
        c, e, _ = tang(y); G = G4(c)
        return [[mp.fsum(G[a][b]*e[i][a]*e[j][b] for a in range(4) for b in range(4)) for j in range(3)] for i in range(3)]
    def Kf(y):
        c, e, dd = tang(y); G, nl, nu = nrm(c, e)
        dg = [d1(G4, c, k) for k in range(4)]
        Gl = lambda l, i, j: (dg[i][l][j]+dg[j][l][i]-dg[l][i][j])/2
        # K_ij = g(D_i n, e_j) = - n_mu (d_i e_j^mu + Gam^mu_{ab} e_i^a e_j^b)
        return [[-(mp.fsum(nl[a]*dd[i][j][a] for a in range(4))+mp.fsum(nu[l]*Gl(l, a, b)*e[i][a]*e[j][b] for l in range(4) for a in range(4) for b in range(4) if Gl(l, a, b) != 0)) for j in range(3)] for i in range(3)]
    return gf, Kf, tang, nrm, G4, Xof
# K uses second differences of emb with step H, and is differentiated again: enlarge precision is enough (50 digits, H=1e-11)
ok = True
def rep(name, good, info=""):
    global ok; ok &= bool(good); print(("PASS " if good else "FAIL ")+name+"   "+info, flush=True)

# (a)
X0 = [mp.mpf('0.31'), mp.mpf('-0.12'), mp.mpf('0.2')]
errs = []
for r in (mp.mpf('0.02'), mp.mpf('0.01')):
    g, gi, Gam, Ric, Rs = geom(g4(r), [mp.mpf(0)]+X0)
    e = 0
    for a in range(4):
        for b in range(4):
            G = Ric[a][b]-Rs*g[a][b]/2; e = max(e, abs(G-(8*PI*r*r*rho(X0) if a == b == 0 else 0)))
    errs.append(e/r**4)
rep("(a) Einstein tensor = 8 pi r^2 rho dT^2 + O(r^4), non-radial U", abs(errs[0]/errs[1]-1) < 0.05, "max|err|/r^4 = %s, %s; 8 pi rho = %s" % (mp.nstr(errs[0], 6), mp.nstr(errs[1], 6), mp.nstr(8*PI*rho(X0), 6)))

# (b)
for name, tau, X1 in (("log bend, in the bend", tau_bend, [mp.mpf('0.02'), mp.mpf('-0.04'), mp.mpf('0.015')]), ("log bend, near |X|=0.3", tau_bend, [mp.mpf('0.2'), mp.mpf('-0.15'), mp.mpf('0.17')]),
                      ("generic tau", lambda X: mp.mpf('0.4')*mp.sin(X[0]+2*X[1])+mp.mpf('0.3')*X[2]*X[0], X0)):
    out = []
    for r in (mp.mpf('0.02'), mp.mpf('0.01')):
        gf, Kf, tang, nrm, G4, Xof = slice_data(r, tau)
        m16, J8, g3, g3i = constraints(gf, Kf, X1)
        c, e, _ = tang(X1); _, nl, nu = nrm(c, e)
        g, gi, Gam, Ric, Rs = geom(G4, c)
        G = [[Ric[a][b]-Rs*g[a][b]/2 for b in range(4)] for a in range(4)]
        Gnn = mp.fsum(G[a][b]*nu[a]*nu[b] for a in range(4) for b in range(4))
        Gni = [mp.fsum(G[a][b]*nu[a]*e[i][b] for a in range(4) for b in range(4)) for i in range(3)]
        e1 = abs(m16-2*Gnn)/abs(m16); e2 = max(abs(J8[i]-Gni[i]) for i in range(3))/max(abs(z) for z in J8)
        dt = [(tau(shift(X1, i, H))-tau(shift(X1, i, -H)))/(2*H) for i in range(3)]; s2 = mp.fsum(z*z for z in dt)
        mu = m16/(16*PI); J = [z/(8*PI) for z in J8]; Jn = mp.sqrt(mp.fsum(g3i[i][j]*J[i]*J[j] for i in range(3) for j in range(3)))
        rr = r*r*rho(X1); sgn = mp.fsum(J[i]*dt[i] for i in range(3))
        out.append((e1, e2, (mu/(rr/(1-s2))-1)/r**2, (Jn/(mp.sqrt(s2)*mu)-1)/r**2, ((mu-Jn)/(rr/(1+mp.sqrt(s2)))-1)/r**2, sgn, s2))
    good = all(o[0] < 1e-11 and o[1] < 1e-11 and o[5] > 0 for o in out) and all(abs(out[0][k]-out[1][k]) < 0.1*abs(out[0][k])+1e-3 for k in (2, 3, 4))
    rep("(b) %s: 16 pi mu = 2G(n,n), 8 pi J = +G(n,.), (3.3)" % name, good, "rel.err %s, %s; (3.3) rel.dev/r^2: %s %s %s; |dtau|=%s" % tuple(mp.nstr(z, 3) for z in (out[1][0], out[1][1], out[1][2], out[1][3], out[1][4], mp.sqrt(out[1][6]))))

# (c)
gam = 1/mp.sqrt(1-v2)
L = [[(1 if i == j else 0)+(gam-1)*v[i]*v[j]/v2 for j in range(3)] for i in range(3)]
lin = lambda X: mp.fsum(a*b for a, b in zip(v, X))
def hk3(y):                              # 𝔥 = 2U(dT^2+|dX|^2), T = gam(t+v.y), X = L y + gam v t
    dT = [gam]+[gam*q for q in v]; dX = [[gam*v[i]]+L[i] for i in range(3)]
    Q = [[dT[a]*dT[b]+mp.fsum(dX[i][a]*dX[i][b] for i in range(3)) for b in range(4)] for a in range(4)]
    Uf = lambda t, y: U([mp.fsum(L[i][j]*y[j] for j in range(3))+gam*v[i]*t for i in range(3)])
    u = Uf(0, y); dU = [(Uf(H, y)-Uf(-H, y))/(2*H)]+[(Uf(0, shift(y, i, H))-Uf(0, shift(y, i, -H)))/(2*H) for i in range(3)]
    h = [[2*u*Q[i+1][j+1] for j in range(3)] for i in range(3)]
    k = [[dU[0]*Q[i+1][j+1]-dU[i+1]*Q[0][j+1]-dU[j+1]*Q[0][i+1] for j in range(3)] for i in range(3)]
    return h, k
y0 = [mp.mpf('0.35'), mp.mpf('0.3'), mp.mpf('-0.28')]; dev = []
for r in (mp.mpf('0.02'), mp.mpf('0.01')):
    gf, Kf, *_ = slice_data(r, lin, L); h, k = hk3(y0); g = gf(y0); K = Kf(y0)
    dev.append((max(abs((g[i][j]-(i == j))/r**2-h[i][j]) for i in range(3) for j in range(3))/r**2, max(abs(K[i][j]/r**2-k[i][j]) for i in range(3) for j in range(3))/r**2))
rep("(c) pulled back slice = (delta,0)+r^2(h3,k3)+O(r^4)", all(abs(dev[0][q]/dev[1][q]-1) < 0.05 for q in (0, 1)), "dev/r^4: "+str([mp.nstr(z, 5) for q in dev for z in q]))
hf = lambda y: hk3(y)[0]; kf = lambda y: hk3(y)[1]
Lh = mp.fsum(d2(hf, y0, i, j)[i][j] for i in range(3) for j in range(3))-mp.fsum(d2(hf, y0, i, i)[j][j] for i in range(3) for j in range(3))
dk = [d1(kf, y0, m) for m in range(3)]
Dk = [mp.fsum(dk[j][i][j] for j in range(3))-mp.fsum(dk[i][j][j] for j in range(3)) for i in range(3)]
X_ = [mp.fsum(L[i][j]*y0[j] for j in range(3)) for i in range(3)]
rep("(c) L(h3)=16 pi gamma^2 rho(Ly), D(k3)=8 pi gamma^2 rho v", abs(Lh/(16*PI*gam**2*rho(X_))-1) < 1e-12 and all(abs(Dk[i]/(8*PI*gam**2*rho(X_)*v[i])-1) < 1e-9 for i in range(3)),
    "ratios-1: %s, %s" % (mp.nstr(Lh/(16*PI*gam**2*rho(X_))-1, 3), [mp.nstr(Dk[i]/(8*PI*gam**2*rho(X_)*v[i])-1, 3) for i in range(3)]))
print("ALL PASS" if ok else "SOME FAILED", "%.1f s" % (time.time()-t0)); sys.exit(0 if ok else 1)

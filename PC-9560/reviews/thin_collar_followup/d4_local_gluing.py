"""d4: a repair for the last sentence of Remark 5: for a > |b| the corner at S_r can be smoothed WITHOUT changing X away from S_r (no conformal factor u_eta).
    s = signed distance to S_r (s > 0 in X); replace ds by N ds:
        ball side (-t < s <= 0):  N = 1 - e1 exp(-1/(s+t))   (N' < 0; the DEC is strict there because a > |b|, so a small e1 is harmless),   H_- = H_r/N(0-);
        side of X (0 <= s < t):   N = 1 - e2 exp(-1/(t-s))   (N' > 0; R gains 2 N^-3 N' H, all errors are O(1-N) = O(t^2 N')): strict DEC near dX,   H_+ = H_r/N(0+).
    e2 < e1 gives H_- > H_+; (gamma,P,omega) do not change; so (I2) applies to the ball and to X itself.
(1) brute-force check of the formulas behind (I1) for a general (non-symmetric) metric and K:  R~ = R_gamma + N^-2 (R - R_gamma) + 2 N^-3 N' H,
        8 pi J~_t = D^A omega_A + (kH - <II,kappa> - d_s P)/N,   8 pi J~_A = (d_s omega_A + H omega_A)/N + D^B kappa_AB - d_A(k+P),   (tr K)^2 - |K|^2 unchanged.
(2) a complete example with K != 0, rotationally symmetric: ball side with strict DEC; X = a slice of Schwarzschild with K != 0 (vacuum: mu = |J| = 0, the DEC is nowhere strict); then the mollification of (I2).
    Output: 16 pi (mu - |J|) >= 0 everywhere, > 0 near S_r; the data are those of the ball for s <= -t and those of X for s >= t, so (E,P) and all closed surfaces in {s >= t} are unchanged."""
import numpy as np, sympy as sp, sys
ok = True
def rep(name, good, extra=''):
    global ok; ok &= bool(good); print(('ok   ' if good else 'FAIL ')+name+('   '+extra if extra else ''))
# ---------- (1)
s, x, y = X = sp.symbols('s x y'); N0, N1, N2 = sp.symbols('N0 N1 N2', positive=True); q = sp.Rational
Nf = N0+N1*s+N2*s**2/2                                                                        # N(0) = N0, N'(0) = N1, N''(0) = N2
g11 = 1+q(1,5)*x+q(3,10)*s+q(1,7)*x*y+q(1,3)*s*s-q(1,9)*s*y; g22 = 2-q(1,4)*y+q(1,6)*s*x-q(2,5)*s+q(1,8)*x*x; g12 = q(1,10)+q(1,5)*s-q(1,11)*x+q(1,6)*s*y
k = q(1,2)+q(1,3)*x-q(1,5)*s*y; om = [q(1,3)+q(1,2)*s*x-q(1,7)*y, -q(1,4)+q(1,5)*x+q(1,3)*s]; ka = [[q(1,6)+q(1,2)*s-q(1,3)*x*y, q(1,8)*x-q(1,4)*s*y], [q(1,8)*x-q(1,4)*s*y, -q(1,3)+q(1,9)*s*x+q(1,5)*y]]
pt = {s: 0, x: q(1,7), y: -q(1,5)}
def data(N):
    g = sp.Matrix([[N**2, 0, 0], [0, g11, g12], [0, g12, g22]]); K = sp.Matrix([[k*N**2, N*om[0], N*om[1]], [N*om[0], ka[0][0], ka[0][1]], [N*om[1], ka[1][0], ka[1][1]]]); return g, K
def curv(g, K, X, pt):
    n = len(X); gi = g.inv(); dg = [[[sp.diff(g[i, j], X[l]) for l in range(n)] for j in range(n)] for i in range(n)]
    G = [[[sum(gi[i, l]*(dg[l][j][m]+dg[l][m][j]-dg[j][m][l]) for l in range(n))/2 for m in range(n)] for j in range(n)] for i in range(n)]
    ev = lambda e: sp.nsimplify(sp.together(e.subs(pt))) if not isinstance(e, (int, float)) else e
    Gp = [[[ev(G[i][j][m]) for m in range(n)] for j in range(n)] for i in range(n)]; dG = lambda i, j, m, l: ev(sp.diff(G[i][j][m], X[l])); gip = gi.subs(pt)
    R = 0
    for j in range(n):
        for m in range(j, n):
            r = sum(dG(i, j, m, i)-dG(i, j, i, m) for i in range(n))+sum(Gp[i][i][l]*Gp[l][j][m]-Gp[i][m][l]*Gp[l][j][i] for i in range(n) for l in range(n)); R += (1 if j == m else 2)*gip[j, m]*r
    if K is None: return sp.simplify(R), None, None, G
    trK = sum(gi[i, j]*K[i, j] for i in range(n) for j in range(n)); P = K-trK*g; Pp = P.subs(pt); div = []
    for i in range(n):
        div.append(sp.simplify(sum(gip[j, l]*(sp.diff(P[i, j], X[l]).subs(pt)-sum(Gp[m][l][i]*Pp[m, j]+Gp[m][l][j]*Pp[i, m] for m in range(n))) for j in range(n) for l in range(n))))
    Kp = K.subs(pt); gp = gip; q2 = sum(gp[i, j]*Kp[i, j] for i in range(n) for j in range(n))**2-sum(gp[i, a]*gp[j, b]*Kp[i, j]*Kp[a, b] for i in range(n) for j in range(n) for a in range(n) for b in range(n)); return sp.simplify(R), div, sp.simplify(q2), G
g, K = data(sp.Integer(1)); R, D, Q, _ = curv(g, K, X, pt); gt, Kt = data(Nf); Rt, Dt, Qt, _ = curv(gt, Kt, X, pt)
ga = sp.Matrix([[g11, g12], [g12, g22]]); gai = ga.inv(); Rg, _, _, Gg = curv(ga, None, (x, y), pt); II = ga.diff(s)/2; H = (gai*II).trace().subs(pt); kam = sp.Matrix(ka); P = (gai*kam).trace(); omv = sp.Matrix(om)
rep('(1) R~ = R_gamma + N^-2 (R - R_gamma) + 2 N^-3 N\' H', sp.simplify(Rt-(Rg+(R-Rg)/N0**2+2*N1*H/N0**3)) == 0)
rep('(1) (tr K)^2 - |K|^2 does not change', sp.simplify(Qt-Q) == 0)
divom = sum(gai[a, b]*(sp.diff(om[a], (x, y)[b])-sum(Gg[c][a][b]*om[c] for c in range(2))) for a in range(2) for b in range(2)).subs(pt)
IIk = sum(gai[a, c]*gai[b, d]*II[a, b]*kam[c, d] for a in range(2) for b in range(2) for c in range(2) for d in range(2)).subs(pt)
rep('(1) 8 pi J~_t = D^A omega_A + (kH - <II,kappa> - d_s P)/N', sp.simplify(Dt[0]/N0-(divom+((k*(gai*II).trace()).subs(pt)-IIk-P.diff(s).subs(pt))/N0)) == 0)
for A in range(2):
    dk = sum(gai[b, c]*(sp.diff(kam[A, b], (x, y)[c])-sum(Gg[e][c][A]*kam[e, b]+Gg[e][c][b]*kam[A, e] for e in range(2))) for b in range(2) for c in range(2)).subs(pt)
    rep(f'(1) 8 pi J~_A, A = {A+1}', sp.simplify(Dt[1+A]-((sp.diff(om[A], s).subs(pt)+H*om[A].subs(pt))/N0+dk-sp.diff(k+P, (x, y)[A]).subs(pt))) == 0)
# ---------- (2)  g = ds^2 + f^2 sigma, K = k ds^2 + lam f^2 sigma:  16 pi mu = R + 4 k lam + 2 lam^2, 8 pi J_s = H (k - lam) - 2 lam'
q2, l0 = .1, .15; c0 = np.sqrt(1-q2)                                                           # common data on S: f = 1, f' = c0, lam = l0
a0 = np.arcsin(np.sqrt(q2)); wq = np.sqrt(q2)
fm = lambda s: np.sin(wq*s+a0)/wq; dfm = lambda s: np.cos(wq*s+a0); lm = lambda s: l0+.05*s; dlm = lambda s: .05+0*s; km = lambda s: l0+.03+0*s           # ball side: R = 6 q2
mass = (1-c0**2+l0**2)/2                                                                       # X: vacuum, lam = l0/f^2, f'^2 = 1-2m/f+f^2 lam^2, k = lam + lam' f/f' = -lam
h = 2e-5; L = .6; sp_ = np.arange(0, int(L/h)+1)*h; F = np.empty_like(sp_); F[0] = 1; dF = lambda f: np.sqrt(1-2*mass/f+l0**2/f**2)
for i in range(len(sp_)-1):
    a = dF(F[i]); b = dF(F[i]+h/2*a); c = dF(F[i]+h/2*b); d = dF(F[i]+h*c); F[i+1] = F[i]+h/6*(a+2*b+2*c+d)
fp = lambda s: np.interp(s, sp_, F); lp = lambda s: l0/fp(s)**2; kp = lambda s: -lp(s)
ddF = lambda f: mass/f**2-l0**2/f**3                                                           # f''
sm = -sp_[::-1]
def dec(f, df, ddf, l, dl, k): R = -4*ddf/f+2*(1-df**2)/f**2; return R+4*k*l+2*l*l-2*np.abs(2*df/f*(k-l)-2*dl)                                             # 16 pi (mu - |J|)
Dm = dec(fm(sm), dfm(sm), -q2*fm(sm), lm(sm), dlm(sm), km(sm)); fF = F; Dp = dec(fF, dF(fF), ddF(fF), l0/fF**2, -2*l0/fF**3*dF(fF), -l0/fF**2)
rep(f'(2) before: 16 pi (mu-|J|) >= {Dm.min():.4f} on the ball side; = 0 up to {np.abs(Dp).max():.1e} on X (not strict); same f, H, lam on S', Dm.min() > .3 and np.abs(Dp).max() < 1e-12 and abs(dF(1.)-c0) < 1e-14)
t, e1, e2 = .25, .3, .12; Nm = lambda s: 1-e1*np.where(s > -t, np.exp(-1/np.maximum(s+t, 1e-9)), 0); Np = lambda s: 1-e2*np.where(s < t, np.exp(-1/np.maximum(t-s, 1e-9)), 0)
dNm = lambda s: -e1*np.where(s > -t+1e-9, np.exp(-1/np.maximum(s+t, 1e-9))/np.maximum(s+t, 1e-9)**2, 0); dNp = lambda s: e2*np.where(s < t-1e-9, np.exp(-1/np.maximum(t-s, 1e-9))/np.maximum(t-s, 1e-9)**2, 0)
def decN(f, df, ddf, l, dl, k, N, dN): return dec(f, df/N, ddf/N**2-df*dN/N**3, l, dl/N, k)
D1 = decN(fm(sm), dfm(sm), -q2*fm(sm), lm(sm), dlm(sm), km(sm), Nm(sm), dNm(sm)); D2 = decN(fF, dF(fF), ddF(fF), l0/fF**2, -2*l0/fF**3*dF(fF), -l0/fF**2, Np(sp_), dNp(sp_)); Hm, Hp = 2*c0/Nm(0.), 2*c0/Np(0.)
near = sp_ < t-.05
rep(f'(2) after ds -> N ds: ball side >= {D1.min():.4f}; X side >= {D2.min():.1e} (= 0 for s >= t), at S {D2[0]:.4f}, > 0 for 0 <= s < t; H_- = {Hm:.5f} > H_+ = {Hp:.5f}', D1.min() > .05 and D2.min() > -1e-11 and D2[near].min() > 0 and Hm > Hp)
# mollification (I2) in the arc length z = int N ds; gamma = f^2, lam (P = 2 lam), k are mollified at scale sg with a cutoff
sm_z = -np.concatenate([np.cumsum((((Nm(sm)[1:]+Nm(sm)[:-1])/2)*h)[::-1])[::-1], [0]]); sp_z = np.concatenate([[0], np.cumsum((Np(sp_)[1:]+Np(sp_)[:-1])/2*h)])
hz = 1e-5; Z = np.arange(-int(.3/hz), int(.3/hz)+1)*hz; sm_of = np.interp(Z, sm_z, sm); sp_of = np.interp(Z, sp_z, sp_); neg = Z <= 0
ff = np.where(neg, fm(np.minimum(sm_of, 0)), fp(np.maximum(sp_of, 0))); G0 = ff**2; La = np.where(neg, lm(np.minimum(sm_of, 0)), l0/ff**2); Kk = np.where(neg, km(sm_of), -l0/ff**2)
df1 = np.where(neg, dfm(np.minimum(sm_of, 0))/Nm(np.minimum(sm_of, 0)), dF(ff)/Np(np.maximum(sp_of, 0))); so = np.where(neg, sm_of, sp_of)
dd1 = np.where(neg, -q2*ff/Nm(so)**2-dfm(so)*dNm(so)/Nm(so)**3, ddF(ff)/Np(so)**2-dF(ff)*dNp(so)/Np(so)**3); G1 = 2*ff*df1; G2 = 2*df1**2+2*ff*dd1; La1 = np.where(neg, dlm(so)/Nm(so), -2*l0/ff**3*df1)
best = None
for sg in (4e-3, 2e-3, 1e-3):
    m = int(round(sg/hz)); u = np.arange(-m, m+1)/m; ph = np.where(np.abs(u) < 1, np.exp(-1/np.maximum(1-u*u, 1e-12)), 0); ph /= ph.sum()                 # weights, sum 1
    C = lambda A: np.convolve(A, ph, mode='same'); i00 = len(Z)//2; phs = np.zeros_like(Z); phs[i00-m:i00+m+1] = ph/hz
    jump = 2*(1.)*(dF(1.)/Np(0.)-dfm(0.)/Nm(0.))                                                # jump of d_z(f^2) at 0
    z0 = .12; cz = np.clip((z0-np.abs(Z))/(z0/2), 0, 1); chi = cz**3*(10-15*cz+6*cz**2); dchi = -30*cz**2*(1-cz)**2/(z0/2)*np.sign(Z)*((cz > 0) & (cz < 1)); ddchi = (60*cz-180*cz**2+120*cz**3)/(z0/2)**2*((cz > 0) & (cz < 1))
    E0, E1 = C(G0)-G0, C(G1)-G1; Gs = G0+chi*E0; Gs1 = G1+chi*E1+dchi*E0; Gs2 = np.where(np.abs(Z) <= z0/2, C(G2)+jump*phs, G2+chi*(C(G2)-G2)+2*dchi*E1+ddchi*E0)
    L0 = C(La)-La; Ls = La+chi*L0; Ls1 = La1+chi*(C(La1)-La1)+dchi*L0; Ks = Kk+chi*(C(Kk)-Kk)
    fs = np.sqrt(Gs); f1 = Gs1/(2*fs); f2 = Gs2/(2*fs)-Gs1**2/(4*fs**3); De = dec(fs, f1, f2, Ls, Ls1, Ks); inner = np.abs(Z) < .2; edge = (np.abs(Z) >= z0) & inner; b = 60*m
    print(f'       sigma = {sg:g}: min of 16 pi (mu-|J|) over |z| < 0.2: {De[inner].min():.4f} (at z = {Z[inner][De[inner].argmin()]:.4f}); over |z| < sigma: {De[np.abs(Z) < sg].min():.4f}, max {De[np.abs(Z) < sg].max():.1f}'); best = De
    good = De[inner].min() > 0
rep('(2) mollified corner: DEC strict near S for sigma <= 1e-3; data unchanged for |z| >= 0.12 (ball data for s <= -t, X itself for s >= t)', good)
print('ALL OK' if ok else 'SOME FAIL'); sys.exit(0 if ok else 1)

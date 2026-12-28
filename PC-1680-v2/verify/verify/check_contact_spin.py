"""Numerical check (own code, mpmath 50 digits) of the contact data of Part 1, from the raw PS metric (k=1):
t_*, z_*, omega_i, a; spectra of M = -2i nabla_{k#} on invariant covectors and symmetric 2-tensors; the identities
omega_1^2+omega_2^2 = 2a^2, gamma_* = 4a-(omega_1+omega_2), sigma_* = gamma_*/(-dP/dt); Ricci-flatness at a generic point.
Run: python3 check_contact_spin.py ricci & python3 check_contact_spin.py contact   (needs seed_gram.pkl)"""
import os, sys, sympy as sp, mpmath as mp, pickle, time
from ps_metric import *
mp.mp.dps = 50
t0 = time.time()
A = pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "seed_gram.pkl"), "rb"))
Hxy, Hyx = Hf(x, y), Hf(y, x); nuf = (1-nu)**2; D = Hxy*(x-y)**2*nuf
Ge = [[-Hyx/Hxy, 2*lam*s*o_phi/den_phi/Hxy, 2*lam*s*o_psi/Hxy],
      [None, A['Aphph']/(D*den_phi**2), A['Aphps']/(D*den_phi)],
      [None, None, A['Apsps']/D]]
Lam = 2*Hxy/((x-y)**2*nuf)
fn = {}
for i in range(3):
    for j in range(i, 3):
        fn[i, j] = sp.lambdify((x, y, u, w, s), Ge[i][j], 'mpmath')
fn[3, 3] = sp.lambdify((x, y, u, w, s), Lam/Gf(x), 'mpmath')
fn[4, 4] = sp.lambdify((x, y, u, w, s), -Lam/Gf(y), 'mpmath')
def metric(X, Y, U, W):
    S = mp.sqrt((1-U**2)*(1-U**2*W**4)); G = mp.zeros(5)
    for (i, j), f in fn.items():
        G[i, j] = G[j, i] = f(X, Y, U, W, S)
    return G
def u_of_t(tt):
    q = mp.sqrt(tt)                      # q(1+u^2)=2u(1+t):  u = [(1+t)-sqrt((1+t)^2-t)]/q
    return ((1+tt)-mp.sqrt((1+tt)**2-tt))/q
h = mp.mpf(10)**(-12)                    # central differences of order 4: error ~ h^4 = 1e-48 relative to 50 digits/h^2
def d1(F, X, Y, i):
    e = lambda c: F(X+c*h, Y) if i == 0 else F(X, Y+c*h)
    return (8*(e(1)-e(-1))-(e(2)-e(-2)))/(12*h)
def christoffel(X, Y, U, W):
    g = metric(X, Y, U, W); gi = g**-1
    F = lambda a, b: metric(a, b, U, W)
    dg = [mp.zeros(5)]*3+[d1(F, X, Y, 0), d1(F, X, Y, 1)]
    Gam = [[[sum(gi[c, d]*(dg[a][d, b]+dg[b][d, a]-dg[d][a, b]) for d in range(5))/2 for b in range(5)] for a in range(5)] for c in range(5)]
    return g, gi, Gam
def ricci(X, Y, U, W):
    def G3(a, b):
        G_ = christoffel(a, b, U, W)[2]
        return mp.matrix([[G_[c][i][j] for i in range(5) for j in range(5)] for c in range(5)])
    Gam = christoffel(X, Y, U, W)[2]
    dG = {3: d1(G3, X, Y, 0), 4: d1(G3, X, Y, 1)}
    R = mp.zeros(5)
    for i in range(5):
        for j in range(5):
            v = mp.mpf(0)
            for c in range(5):
                if c in dG: v += dG[c][c, 5*i+j]
                if j in dG: v -= dG[j][c, 5*i+c]
                for d in range(5):
                    v += Gam[c][c][d]*Gam[d][i][j]-Gam[c][j][d]*Gam[d][i][c]
            R[i, j] = v
    return R
def Pfun(X, Y, tt):
    U = u_of_t(tt); W = mp.sqrt(tt); g = metric(X, Y, U, W)[0:3, 0:3]; k = mp.matrix([0, 2, -1])
    return (k.T*(g**-1)*k)[0]
if 'ricci' in sys.argv[1:]:
    tt = mp.mpf('0.94'); U = u_of_t(tt); W = mp.sqrt(tt)
    Ric = ricci(mp.mpf('0.31'), mp.mpf('-1.2'), U, W)
    print("max |Ric| at a generic point:", mp.nstr(max(abs(v) for v in Ric), 5)); assert max(abs(v) for v in Ric) < 1e-15
    print('ricci part passed in %.1f s' % (time.time()-t0)); sys.exit(0)
# contact: P = P_x = P_y = 0.  coarse start by scanning, then Newton
best = None
ts = mp.mpf('0.9458505407970484632')
mp.mp.dps = 15
U15 = u_of_t(ts)
for i in range(1, 24):
    for j in range(1, 24):
        X = -1+2*mp.mpf(i)/24; J = mp.mpf(j)/24; Y = -1-J*(1-U15)/U15
        v = Pfun(X, Y, ts)
        if best is None or v < best[0]: best = (v, X, Y)
mp.mp.dps = 50
hh = mp.mpf(10)**(-10)
def grad(X, Y, T_):
    F = lambda a, b: Pfun(a, b, T_)
    return d1(F, X, Y, 0), d1(F, X, Y, 1)
sol = mp.findroot(lambda X, Y, T_: [Pfun(X, Y, T_), *grad(X, Y, T_)], (best[1], best[2], ts), tol=1e-30, maxsteps=30)
Xs, Ys, Ts = sol
print("t_* =", mp.nstr(Ts, 22), " x_* =", mp.nstr(Xs, 15), " y_* =", mp.nstr(Ys, 15))
assert mp.mpf('0.9458505407970484632') < Ts < mp.mpf('0.9458505407970484633')
U = u_of_t(Ts); W = mp.sqrt(Ts)
g, gi, Gam = christoffel(Xs, Ys, U, W)
F = lambda a, b: Pfun(a, b, Ts)
Hxx = d1(lambda a, b: d1(F, a, b, 0), Xs, Ys, 0); Hxyy = d1(lambda a, b: d1(F, a, b, 0), Xs, Ys, 1); Hyy = d1(lambda a, b: d1(F, a, b, 1), Xs, Ys, 1)
ex, ey = 1/mp.sqrt(g[3, 3]), 1/mp.sqrt(g[4, 4])
Hes = mp.matrix([[Hxx*ex*ex, Hxyy*ex*ey], [Hxyy*ex*ey, Hyy*ey*ey]])
ev = mp.eigsy(Hes, eigvals_only=True); om = [mp.sqrt(v/2) for v in ev]
k = mp.matrix([0, 2, -1, 0, 0]); ku = gi*k
# (nabla_V U)_b = -Gamma^c_{V b} U_c on invariant covectors
C1 = mp.matrix(5, 5)
for b in range(5):
    for c in range(5):
        C1[b, c] = -sum(ku[a]*Gam[c][a][b] for a in range(5))
pairs = [(i, j) for i in range(5) for j in range(i, 5)]
C2 = mp.matrix(15, 15)
for q, (i, j) in enumerate(pairs):
    B = mp.zeros(5); B[i, j] = 1; B[j, i] = 1
    N = C1*B+(C1*B).T
    for p, (a_, b_) in enumerate(pairs): C2[p, q] = N[a_, b_]
def spec(C):
    E = mp.eig(C, left=False, right=False); return sorted([(-2j*e) for e in E], key=lambda z: mp.re(z))
s1, s2 = spec(C1), spec(C2)
# a from A_i = (1/2) d_i G(L,S)
S = mp.matrix([0, 1, 2, 0, 0]); S = S/mp.sqrt((S.T*g*S)[0])
dgx = d1(lambda p, q: metric(p, q, U, W), Xs, Ys, 0); dgy = d1(lambda p, q: metric(p, q, U, W), Xs, Ys, 1)
A1 = (ku.T*dgx*S)[0]*ex/2; A2 = (ku.T*dgy*S)[0]*ey/2; a = mp.sqrt(A1**2+A2**2)
print("omega =", [mp.nstr(v, 12) for v in om], " a =", mp.nstr(a, 12), " (omega1^2+omega2^2)/(2a^2)-1 =", mp.nstr((om[0]**2+om[1]**2)/(2*a*a)-1, 3))
assert abs((om[0]**2+om[1]**2)/(2*a*a)-1) < 1e-20
print("covector spectrum of M / a:", [mp.nstr(mp.re(v/a), 6) for v in s1], " max |Im|/a:", mp.nstr(max(abs(mp.im(v/a)) for v in s1), 3))
print("tensor spectrum of M / a:", [mp.nstr(mp.re(v/a), 5) for v in s2], " max |Im|/a:", mp.nstr(max(abs(mp.im(v/a)) for v in s2), 3))
exp1 = [-2, 0, 0, 0, 2]; exp2 = [-4]+[-2]*3+[0]*7+[2]*3+[4]
assert max(abs(v/a-e) for v, e in zip(s1, exp1)) < 1e-6 and max(abs(v/a-e) for v, e in zip(s2, exp2)) < 1e-6
ht = mp.mpf(10)**(-12); Pt = (Pfun(Xs, Ys, Ts+ht)-Pfun(Xs, Ys, Ts-ht))/(2*ht)
gam = 4*a-om[0]-om[1]; print("gamma_* =", mp.nstr(gam, 12), " b = -dP/dt =", mp.nstr(-Pt, 12), " sigma_* =", mp.nstr(gam/(-Pt), 12))
assert abs(gam/(-Pt)-mp.mpf('0.5527667427')) < 1e-9
print("all contact checks passed in %.1f s" % (time.time()-t0))

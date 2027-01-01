#!/usr/bin/env python3
"""Referee check C5: (3.6) on random jets; the algebra of Lemma 3.4 on random polynomials (exact); Lemma 3.5 and (3.7) on an explicit
radial exterior with slowly decaying K (q = 0.55); the arithmetic of Steps 1-5 in exact rationals."""
import sys, os, numpy as np, sympy as sp
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jets import *
from scipy.integrate import quad
PI = np.pi; rng = np.random.default_rng(11); ok = True; R3 = range(3)
def rep(name, good, info=""):
    global ok; ok &= bool(good); print(("PASS " if good else "FAIL ")+name+"   "+info, flush=True)
# ---------------------------------------------------------------- (3.6)
N = 200
def rj(s): h = rng.normal(size=(N, 3, 3))*s; return J(rng.normal(size=N)*s, rng.normal(size=(N, 3))*s, h+h.transpose(0, 2, 1))
g = [[None]*3 for _ in R3]; K = [[None]*3 for _ in R3]
for i in R3:
    for j in range(i, 3):
        g[i][j] = g[j][i] = rj(0.12)+(1.0 if i == j else 0.0); K[i][j] = K[j][i] = rj(0.8)
u = rj(0.15)+1.3
A, B, G, gi = constraints(g, K)
u2 = u*u; u4 = u2*u2
At, Bt, Gt, git = constraints([[u4*g[i][j] for j in R3] for i in R3], [[u2*K[i][j] for j in R3] for i in R3])
dg = np.array([[g[i][j].g for j in R3] for i in R3]).transpose(2, 3, 0, 1)              # n, d, i, j
Gl = 0.5*(np.einsum('nilj->nlij', dg)+np.einsum('njli->nlij', dg)-dg); Gam = np.einsum('nkl,nlij->nkij', gi, Gl)
lap = np.einsum('nij,nij->n', gi, u.h-np.einsum('nkij,nk->nij', Gam, u.g)); up = np.einsum('nij,nj->ni', gi, u.g)
Kv = np.array([[K[i][j].v for j in R3] for i in R3]).transpose(2, 0, 1)
e1 = np.abs(At-(u.v**-4*A-8*u.v**-5*lap)).max()/np.abs(At).max()
e2 = np.abs(Bt-(u.v[:, None]**-2*B+4*u.v[:, None]**-3*np.einsum('nij,nj->ni', Kv, up))).max()/np.abs(Bt).max()
nrm = lambda w, gg: np.sqrt(np.einsum('nij,ni,nj->n', gg, w, w)); Kn = np.sqrt(np.einsum('nia,njb,nij,nab->n', gi, gi, Kv, Kv))
gap = At-2*nrm(Bt, git)-(u.v**-4*(A-2*nrm(B, gi))+8*u.v**-5*(-lap-Kn*nrm(u.g, gi)))
rep("(3.6) conformal change on 200 random jets, equality for mu and J, inequality for mu-|J|", max(e1, e2) < 1e-12 and gap.min() > -1e-10, f"rel.err {e1:.1e}, {e2:.1e}; min(lhs-rhs)={gap.min():.2e}")
# ---------------------------------------------------------------- Lemma 3.4, exact polynomial identities
y = sp.symbols('y1:4'); eps = sp.LeviCivita; mons = [sp.Integer(1), *y]+[a*b for i, a in enumerate(y) for b in y[i:]]+[y[0]*y[1]*y[2], y[0]**3, y[1]**3*y[2], y[2]**2*y[0]]
rp = lambda: sum(int(rng.integers(-5, 6))*m for m in mons); d = lambda f, i: sp.diff(f, y[i])
M = [[rp() for _ in R3] for _ in R3]; a = [sum(d(M[k][l], l) for l in R3) for k in R3]; trM = sum(M[i][i] for i in R3)
W = [[-2*M[k][l]+(trM if k == l else 0) for k in R3] for l in R3]                      # W[l][k] = -2 M_kl + tr M delta_kl as in the text
C = [[sum(eps(j, l, m)*d(W[i][m], l) for l in R3 for m in R3) for j in R3] for i in R3]
z1 = [sp.expand(sum(d(C[i][j], j) for j in R3)) for i in R3]; z2 = [sp.expand(sp.Rational(1, 2)*sum(eps(k, i, j)*C[i][j] for i in R3 for j in R3)-a[k]) for k in R3]
S = [[rp() for _ in R3] for _ in R3]; S = [[S[i][j]+S[j][i] for j in R3] for i in R3]; trS = sum(S[i][i] for i in R3)
kk = [[S[i][j]-(trS/2 if i == j else 0) for j in R3] for i in R3]; trk = sum(kk[i][i] for i in R3)
z3 = [sp.expand(sum(d(kk[i][j], j) for j in R3)-d(trk, i)-sum(d(S[i][j], j) for j in R3)) for i in R3]
z4 = sp.expand(sum(d(d(kk[i][j], i), j) for i in R3 for j in R3)-sum(d(d(trk, i), i) for i in R3)-sum(d(d(S[i][j], i), j) for i in R3 for j in R3))
rep("Lemma 3.4: div C = 0, antisymmetric part of C = a, D(pi-tr pi/2) = div pi, L(h~-tr h~/2) = div div h~", all(z == 0 for z in z1+z2+z3+[z4]), "exact")
ga = sp.exp(-sum(t*t for t in y)); cv = [2, -3, 5]; cu = [sum(eps(i, j, k)*d(cv[k]*ga, j) for j in R3 for k in R3) for i in R3]
yx = [sum(eps(i, j, k)*y[j]*cu[k] for j in R3 for k in R3) for i in R3]
I3 = lambda f: sp.integrate(sp.integrate(sp.integrate(sp.expand(f), (y[0], -sp.oo, sp.oo)), (y[1], -sp.oo, sp.oo)), (y[2], -sp.oo, sp.oo))
rep("Lemma 3.4: int y x curl(c phi) = 2 c int phi (so the vector c exists)", all(sp.simplify(I3(yx[i])-2*cv[i]*sp.pi**sp.Rational(3, 2)) == 0 for i in R3), "exact, Gaussian phi")
# ---------------------------------------------------------------- Lemma 3.5 and (3.7): N = {|y| >= 1}, g = ph^4 delta, |K|_g = kap(s) ~ s^(-1-q)
q = 0.55; q1 = min(q, 0.75); m = 0.3; E = m; ph = lambda s: 1+m/(2*s); kap = lambda s: 6*s**(-1-q); r2 = lambda s: s**(-2-2*q1)
Th = 1+max(kap(s)**2/r2(s) for s in np.geomspace(1, 1e8, 4000))
Fl = lambda s: quad(lambda t: ph(t)**6*t*t*r2(t), 1, s, epsrel=1e-12, limit=400)[0] if s < 50 else F50+quad(lambda x: ph(np.exp(x))**6*np.exp(3*x)*r2(np.exp(x)), np.log(50), np.log(s), epsrel=1e-12, limit=400)[0]
F50 = quad(lambda t: ph(t)**6*t*t*r2(t), 1, 50, epsrel=1e-12, limit=400)[0]
P = lambda s: 1/(1+m/2)-1/(1+m/(2*s))                                                  # int_1^s dt/(ph^2 t^2) = (2/m)[1/ph]_1^s
cap = lambda s: 1-(1/ph(s)-1/ph(1))/(1-1/ph(1)); dcap = lambda s: -(m/(2*s*s))/ph(s)**2/(1-1/ph(1))
# w2' = (A0 - Fl)/(ph^2 s^2), A0 fixed by w2(oo)=0
lg = np.polynomial.legendre.leggauss(40)
def tail(s):                                                                            # w2(s) = int_s^oo (Fl - A0)/(ph^2 t^2)
    xs = np.linspace(np.log(s), np.log(s)+45, 91); tot = 0
    for x0, x1 in zip(xs[:-1], xs[1:]):
        X = (x1-x0)/2*lg[0]+(x0+x1)/2; T = np.exp(X); tot += (x1-x0)/2*np.sum(lg[1]*(Fv(T)-A0)/(ph(T)**2*T))
    return tot
gridx = np.linspace(0, 85, 6801); from scipy.interpolate import CubicSpline
rhs = lambda x: ph(np.exp(x))**6*np.exp(3*x)*r2(np.exp(x)); cum = np.concatenate([[0], np.cumsum([(b-a)/6*(rhs(a)+4*rhs((a+b)/2)+rhs(b)) for a, b in zip(gridx[:-1], gridx[1:])])])
Fs = CubicSpline(gridx, cum); Fv = lambda T: Fs(np.log(T)); A0 = 0.0; I0 = tail(1.0); I1 = (1-1/ph(1))*2/m; A0 = I0/I1; Finf = float(cum[-1])+np.exp(-gridx[-1]*(2*q1-1))/(2*q1-1)
w2 = tail; dw2 = lambda s: (A0-Fv(s))/(ph(s)**2*s*s)
N0 = 1.5*max(0.0, dw2(1.0)/-dcap(1.0))+0.5
pts = np.geomspace(1, 1e6, 60); mn = np.inf; dec = []
for s in pts:
    w1 = w2(s)+N0*cap(s); dw1 = dw2(s)+N0*dcap(s); g1 = abs(dw1)/ph(s)**2; e = np.exp(-Th*w1)
    lhs = e*(r2(s)+Th*g1**2)-kap(s)*e*g1; mn = min(mn, lhs/(e*r2(s))); dec.append((1-e)/Th*s**0.75)
wb = (1-np.exp(-Th*N0))/Th; dwb = np.exp(-Th*N0)*(dw2(1.0)+N0*dcap(1.0))/ph(1)**2
rep("Lemma 3.5 on a radial exterior, q=0.55: strict inequality, w=O(|y|^-3/4), w const and d_nu w<0 on the boundary", mn > 0 and dwb < 0 and abs(w2(1.0)) < 1e-9 and max(dec[-10:]) < max(dec), f"min of (-Lap w-|K||Dw|)/(e^(-Th w1) rho_2) = {mn:.3f}, Theta={Th:.0f}, d_nu w={dwb:.1e}, w(boundary)={wb:.3e}")
# energy of u_eta^4 g: limit of -(1/2pi) flux of the full conformal factor, in the rescaled chart
cw = 4*PI*(Finf-A0+N0*(m/2)/(1-1/ph(1)))                                              # lim flux of -d_nu w (e^(-Th w1)->1, ph->1)
# the flux converges only like S^(-(2 q_1-1)) = S^(-0.1): extrapolate this tail from two radii and test the extrapolation on a third one
def Eflux(S_, eta, c0):
    w1 = w2(S_)+N0*cap(S_); w_ = (1-np.exp(-Th*w1))/Th; dw_ = np.exp(-Th*w1)*(dw2(S_)+N0*dcap(S_))
    dPhi = c0*(eta*dw_*ph(S_)+(1+eta*w_)*(-m/(2*S_**2))); return -2*S_**2*dPhi/c0*c0**2     # E of (1+E/(2 rho^))^4 in the chart rho^ = c0^2 rho
pw = 2*q1-1
for eta in (0.5, 0.01):
    c0 = 1/(1+eta*wb); Sa, Sb, Sc = 1e9, 1e12, 1e15; Ea, Eb, Ec = (Eflux(S_, eta, c0) for S_ in (Sa, Sb, Sc))
    lim = lambda E1, S1, E2, S2: (E2*S1**-pw-E1*S2**-pw)/(S1**-pw-S2**-pw)
    L1, L2 = lim(Ea, Sa, Eb, Sb), lim(Eb, Sb, Ec, Sc); form = c0**2*(E+eta*cw/(2*PI))
    rep(f"(3.7) energy, eta={eta}", abs(L1/L2-1) < 1e-5 and abs(L2/form-1) < 1e-5, f"neglected Th*w1(1e9) = {Th*(w2(Sa)+N0*cap(Sa)):.0e}; flux at 1e9,1e12,1e15: {Ea:.5f} {Eb:.5f} {Ec:.5f}; limits {L1:.6f} {L2:.6f}, formula {form:.6f} (rel. diff {L2/form-1:.0e}); H_eta-H = {4*eta*dwb*c0:.2e} < 0")
# ---------------------------------------------------------------- arithmetic of 3.4 (exact)
bad = 0
for n in range(1, 2000):
    ep = Fr(n, 8000); lhs = (1-ep/8)*((1-ep/8)*(1-ep/16)-ep/32); bad += not (lhs > 1-5*ep/8 and lhs == 1-11*ep/32+9*ep**2/256-ep**3/1024)
    t0 = (ep/8)**2/5; bad += not (t0 <= Fr(1, 80) and 5*t0 == (ep/8)**2)
A0s, c1 = sp.symbols('A0 c1', positive=True)
B1 = 6*A0s+(2*(1+c1*A0s)+6*A0s+1)+1; bad += sp.expand(B1-((2*c1+12)*A0s+4)) != 0; bad += sp.expand(12*B1+1-(12*(2*c1+12)*A0s+49)) != 0
bad += not (Fr(9, 10)**2 >= Fr(1, 2) and Fr(9, 10)*Fr(3, 4) >= Fr(1, 2) and Fr(11, 10)**3 <= 2 and 3*Fr(10, 9)*Fr(1, 4) <= 1 and Fr(20, 3)*Fr(3, 40) == Fr(1, 2) and Fr(2, 5)-Fr(1, 4) == Fr(3, 20))
bad += not (162*np.sqrt(3)*(24000*PI)**2 < 2e12 and (36*PI)**(-1/3) < 0.5)
rep("Steps 1-5: Case 1 inequality for 1999 values of eps in (0,1/4), t_0, B_1, C_eps, factors of (b), (I6) constant", bad == 0, f"162 sqrt3 (24000 pi)^2 = {162*np.sqrt(3)*(24000*PI)**2:.3e}")
print("ALL PASS" if ok else "SOME FAILED"); sys.exit(not ok)

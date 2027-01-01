#!/usr/bin/env python3
"""a2: A.4, Step 1, "The outer barrier": signs on explicit data with strict DEC, two consecutive applications, both kept sides.
Data: g = ds^2 + rho(s)^2 dOmega, K = k ds^2 + kap rho^2 dOmega on {0 <= s <= L}.  All signs are computed from (g,K):
H for +d_s is d/ds log(area) (finite difference), tr_Sigma K = 2 kap.   theta(nu) := H_nu + tr_Sigma K.
[AM, Thm 5.1] needs theta(nu into D) <= 0 on the inner boundary, theta(nu out of D) > 0 on the outer boundary.
16 pi mu = 2/rho^2 - 4 rho''/rho - 2 rho'^2/rho^2 + 4 k kap + 2 kap^2,   8 pi J_s = 2 (rho'/rho)(k-kap) - 2 kap'."""
import numpy as np
from scipy.optimize import brentq
L, c, k0 = 1.0, 0.1, 0.03
rho  = lambda s: 1+0.02*s+0.01*s*s
r1, r2 = (lambda s: 0.02+0.02*s), (lambda s: 0.02+0*s)
kap0 = lambda s: -r1(s)/rho(s)-c*(L-s)/2                # so theta(+d_s) = -c(L-s): < 0 inside, = 0 at s = L
def step(x):                                            # smooth, 0 for x<=0, 1 for x>=1
    x = np.clip(x, 1e-9, 1-1e-9); a, b = np.exp(-1/x), np.exp(-1/(1-x)); return a/(a+b)
def bump(center, w):  return lambda s: step((w-np.abs(s-center))/(w/2))     # =1 for |s-center|<=w/2, =0 for >=w
Hs = lambda s, h=1e-5: (np.log(4*np.pi*rho(s+h)**2)-np.log(4*np.pi*rho(s-h)**2))/(2*h)       # mean curvature for +d_s
def margin(kap, k, s, h=1e-5):                          # 16 pi (mu-|J|)
    dk = (kap(s+h)-kap(s-h))/(2*h)
    return 2/rho(s)**2-4*r2(s)/rho(s)-2*(r1(s)/rho(s))**2+4*k(s)*kap(s)+2*kap(s)**2-2*np.abs(2*r1(s)/rho(s)*(k(s)-kap(s))-2*dk)
S = np.linspace(0, L, 40001)
ok = True
def rep(name, val, cond):
    global ok; ok &= bool(cond); print(f"  {name:74s} {val:+.6f}  {'ok' if cond else 'FAIL'}")
kK = lambda s: k0+0*s
print("Stage 0 (exact MITS component at s = L, D = [0,L], K unchanged)")
rep("min 16pi(mu-|J|)", margin(kap0, kK, S).min(), margin(kap0, kK, S).min() > 0)
rep("s=0, normal into D: theta (needed <= 0)", Hs(0)+2*kap0(0), Hs(0)+2*kap0(0) < 0)
rep("s=L, H_in - trK (MITS: 0)", -Hs(L)-2*kap0(L), abs(-Hs(L)-2*kap0(L)) < 1e-9)
print(f"  s=L, normal out of D: theta = {Hs(L)+2*kap0(L):+.1e}: NOT > 0, so the hypothesis of [AM, 5.1] fails; theta < 0 in the interior, no MOTS there")
def stage(kap, k, center, eta, w):
    z = bump(center, w); return (lambda s: kap(s)+eta*z(s)), (lambda s: k(s)+eta*z(s))
eta1, w1 = 0.004, 0.2
kap1, k1 = stage(kap0, kK, L, eta1, w1)
print("Stage 1: K1 = K + eta1 zeta g near s = L")
rep("min 16pi(mu-|J|) stays > 0", margin(kap1, k1, S[:-1]).min(), margin(kap1, k1, S[:-1]).min() > 0)
rep("s=L, normal out: theta = 2 eta1 > 0", Hs(L)+2*kap1(L), abs(Hs(L)+2*kap1(L)-2*eta1) < 1e-9)
th1 = lambda s: Hs(s)+2*kap1(s)
v = th1(S); i = np.where((v[:-1] <= 0) & (v[1:] > 0))[0][-1]; s0 = brentq(th1, S[i], S[i+1])
rep("outermost MOTS s0 (inside the collar where K was changed)", s0, L-w1 < s0 < L)
print("  kept side = OUTER side [s0,L]:")
rep("  s0, normal into kept side: H_in + trK1 = 0 (type d_+)", Hs(s0)+2*kap1(s0), abs(Hs(s0)+2*kap1(s0)) < 1e-8)
rep("  s=L, normal into kept side: H_in - trK1 = -2 eta1 (type d_-)", -Hs(L)-2*kap1(L), abs(-Hs(L)-2*kap1(L)+2*eta1) < 1e-9)
print("  kept side = INNER side [0,s0]:")
rep("  s0, normal into kept side: H_in - trK1 = 0 (MITS, type d_-)", -Hs(s0)-2*kap1(s0), abs(-Hs(s0)-2*kap1(s0)) < 1e-8)
rep("  s0, unchanged K1, normal out: theta = 0, so a NEW change is needed", Hs(s0)+2*kap1(s0), abs(Hs(s0)+2*kap1(s0)) < 1e-8)
eta2, w2 = 0.002, 0.05
kap2, k2 = stage(kap1, k1, s0, eta2, w2); T = S[S <= s0]
print("Stage 2, inner side kept: K2 = K1 + eta2 zeta2 g near s0")
rep("min 16pi(mu-|J|) stays > 0", margin(kap2, k2, T).min(), margin(kap2, k2, T).min() > 0)
rep("s0, normal out: theta = 2 eta2 > 0", Hs(s0)+2*kap2(s0), abs(Hs(s0)+2*kap2(s0)-2*eta2) < 1e-8)
kap2b, k2b = stage(kap1, k1, L, eta2, w2)
print("Stage 2, outer side kept: K2 = K1 + eta2 zeta2 g near s = L (changed a second time)")
rep("s=L, normal out: theta = 2 eta1 + 2 eta2 (text: '= 2 eta')", Hs(L)+2*kap2b(L), abs(Hs(L)+2*kap2b(L)-2*eta1-2*eta2) < 1e-9)
rep("s0 (type d_+) unchanged: H_in + trK2 = 0", Hs(s0)+2*kap2b(s0), abs(Hs(s0)+2*kap2b(s0)) < 1e-8)
print("'Strictly trapped boundary': K' = K_* - eta zeta_+ g + eta zeta_- g, eta = 0.001")
e = 1e-3
rep("d_+ (s0, equality):    H_out - trK' >= 2 eta", -Hs(s0)-2*(kap2b(s0)-e), -Hs(s0)-2*(kap2b(s0)-e) >= 2*e-1e-8)
rep("d_- (s=L, changed):    H_out + trK' >= 2 eta", Hs(L)+2*(kap2b(L)+e), Hs(L)+2*(kap2b(L)+e) >= 2*e)
rep("d_- (s0, inner side kept, equality): H_out + trK' >= 2 eta", Hs(s0)+2*(kap1(s0)+e), Hs(s0)+2*(kap1(s0)+e) >= 2*e-1e-8)
print("Component with H = tr_Sigma K = 0 (both MOTS and MITS):")
H, P = 0.0, 0.0
rep("inner boundary, K unchanged:   H_in + trK = 0  (<= 0 needed)", H+P, H+P <= 0)
rep("outer boundary, K + eta g:     H_out + trK = 2 eta (> 0 needed)", -H+P+2*e, -H+P+2*e > 0)
bad = H+P+2*e
print(f"  inner boundary but changed 'because it is a MITS': H_in + trK = {bad:+.6f} > 0: WRONG sign -> the change must be restricted to the components put into the OUTER boundary")
print("L^1 size of the change of 16pi(mu-|J|) for eta = 0.002 and collar widths w:")
for w in (0.4, 0.2, 0.1, 0.05):
    ka, kb = stage(kap0, kK, L, 0.002, w)
    d = np.abs(margin(ka, kb, S[:-1])-margin(kap0, kK, S[:-1]))*4*np.pi*rho(S[:-1])**2
    print(f"   w = {w:4.2f}:  L1 = {d.sum()*(S[1]-S[0]):.5f}   min margin = {margin(ka, kb, S[:-1]).min():.3f}")
print("ALL OK" if ok else "CHECK FAILED")

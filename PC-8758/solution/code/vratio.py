#!/usr/bin/env python3
"""alpha-free comparison of the finite-size velocities of two models: if both have the same relative corrections, v_a(L) is a linear function of v_b(L): v_a = A + r v_b.
 With different corrections: v_a(L) = v_a0 + r (v_b(L) - v_b0) (1 + D L^-q). Prints chi2 of the linear relation and D for several q. true v_b(L) are fitted (errors in both). usage: vratio.py D a b Lmin,.. [Lmax]"""
import sys,numpy as np
from scipy.optimize import least_squares
D,a,b=int(sys.argv[1]),sys.argv[2],sys.argv[3]; LM=[int(x) for x in sys.argv[4].split(',')]; Lx=int(sys.argv[5]) if len(sys.argv)>5 else 10**9
T={m:{int(r[0]):(r[1],r[2]) for r in np.atleast_2d(np.loadtxt(f'./data/v/d{D}m{m}.txt'))} for m in (a,b)}
for Lm in LM:
    L=np.array(sorted(x for x in T[a] if x in T[b] and Lm<=x<=Lx),float); ya,ea=np.array([T[a][int(x)] for x in L]).T; yb,eb=np.array([T[b][int(x)] for x in L]).T; n=len(L)
    p=np.polyfit(yb,ya,1); sc=1e-3
    def r0(z): t=yb+z[2:]*eb; return np.concatenate([(z[0]+z[1]*(t-yb[-1])-ya)/ea,z[2:]])
    s=least_squares(r0,np.concatenate([[p[1]+p[0]*yb[-1],p[0]],np.zeros(n)]),x_scale='jac',xtol=1e-15,ftol=1e-15,gtol=1e-15); print(f'd={D} v({a}) against v({b}), L={int(L[0])}..{int(L[-1])} ({n} sizes): linear: chi2/ndf={2*s.cost:.1f}/{n-2} slope={s.x[1]:.4f}')
    if n<5: continue
    # reference: infinite-size values from the shift with exponent 1.6 are weakly needed only in the correction term: v_b0 free
    for q in (.5,1.0,1.6,2.0,3.2):
        # v_b0 is only weakly constrained by the relation itself; take it from a fit v_b = v_b0 + c L^-(2-2/D) (1+ b L^-1.6)
        X=np.array([np.ones(n),L**-(2-2/D),L**-(4-4/D)]).T/eb[:,None]; v0=np.linalg.lstsq(X,yb/eb,rcond=None)[0][0]
        def r1(z): t=yb+z[3:]*eb; return np.concatenate([(z[0]+z[1]*(t-v0)*(1+z[2]*(L/10)**-q)-ya)/ea,z[3:]])
        s1=least_squares(r1,np.concatenate([[p[1]+p[0]*v0,p[0],0.0],np.zeros(n)]),x_scale='jac',xtol=1e-15,ftol=1e-15,gtol=1e-15); C=np.linalg.pinv(s1.jac.T@s1.jac); print(f'     correction difference D (L/10)^-{q}: D={s1.x[2]:+.4f}({np.sqrt(C[2,2]):.4f}) chi2/ndf={2*s1.cost:.1f}/{n-3} slope={s1.x[1]:.4f}')

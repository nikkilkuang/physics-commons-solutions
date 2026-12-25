#!/usr/bin/env python3
# Written by an independent reviewing agent during this run; pass criteria and file names adapted.
"""Check G2: EXACT boosted Kerr metric in coordinates (t=t_*+r,x) of the source paper (t_* outgoing EF-type), Lorentz boost of these coordinates,
tetrad adapted to gbar as in Section 5.1; orders of Psi_i as r->oo at fixed (t_*,omega).  Tests: Psi0[g_K] in O[5], Psi1[g_K] in O[4]; also vacuum residual."""
import mpmath as mp, sys
from jets import *
mp.mp.dps=80
M,a=mp.mpf(1),mp.mpf('0.8'); Cc=mp.mpf(3)     # C: t_* = ttilde + C'-C/r
beta=[mp.mpf('0.25'),mp.mpf('-0.15'),mp.mpf('0.3')]; b2=sum(b*b for b in beta); gam=1/mp.sqrt(1-b2)
Lam=[[gam]+[-gam*b for b in beta]]+[[-gam*beta[i]]+[(1 if i==j else 0)+(gam-1)*beta[i]*beta[j]/b2 for j in range(3)] for i in range(3)]
def kerr_cart(y):
    """metric components (jets) in rest-frame coordinates y=(t,x,y,z), t=t_*+r, spin along a tilted axis handled by choice of boost direction"""
    t,x1,x2,x3=y
    r=sqrt(x1*x1+x2*x2+x3*x3); ct=x3/r; st2=1-ct*ct
    # one-forms in the basis dy: dr, dt_*, r^2 sin^2 dphi = x1dx2-x2dx1 , dtheta: r^2 dth^2 = dx^2 - dr^2 - (r sin dphi)^2
    z=J(mp.mpf(0)); o=J(mp.mpf(1))
    dr=[z,x1/r,x2/r,x3/r]; dt=[o,z,z,z]
    dts=[p-q for p,q in zip(dt,dr)]                       # dt_*
    dtt=[p-q*(Cc/(r*r)) for p,q in zip(dts,dr)]           # d ttilde = dt_* - C/r^2 dr
    mu=r*r-r*(2*M)+a*a; rho2=r*r+ct*ct*(a*a)
    dBL=[p+q*((r*r+a*a)/mu) for p,q in zip(dtt,dr)]
    s2dphi=[z,-x2/(r*r),x1/(r*r),z]                       # sin^2(theta) dphi
    w1=[p-q*a for p,q in zip(dBL,s2dphi)]                 # dt - a sin^2 dphi
    # sin^2/rho2 ((r^2+a^2)dphi - a dt)^2 = 1/(rho2 sin^2) ((r^2+a^2) s2dphi - a sin^2 dt)^2 : regular away from the axis
    w2=[q*(r*r+a*a)-p*st2*a for p,q in zip(dBL,s2dphi)]
    G=[[None]*4 for _ in range(4)]
    delta=lambda i,j: J(mp.mpf(1 if i==j and i>0 else 0))
    for i in range(4):
        for j in range(4):
            dth2=(delta(i,j)-dr[i]*dr[j]-s2dphi[i]*s2dphi[j]*r*r/st2)/(r*r)
            G[i][j]=-(mu/rho2)*w1[i]*w1[j]+rho2*(dr[i]*dr[j]/mu+dth2)+w2[i]*w2[j]/(rho2*st2)
    return G
def boosted(X):
    y=[sum((X[j]*Lam[i][j] for j in range(4)),J(mp.mpf(0))) for i in range(4)]
    g=kerr_cart(y)
    return [[sum((g[i][j]*(Lam[i][m]*Lam[j][n]) for i in range(4) for j in range(4)),J(mp.mpf(0))) for n in range(4)] for m in range(4)]
def psis(us,R0,om,boost=True):
    X=[J.var(us+R0,0)]+[J.var(R0*c,i+1) for i,c in enumerate(om)]
    G=boosted(X) if boost else kerr_cart(X)
    x=X[1:]; r=sqrt(x[0]*x[0]+x[1]*x[1]+x[2]*x[2]); n_=[c/r for c in x]
    rh=sqrt(x[0]*x[0]+x[1]*x[1]); z=J(mp.mpf(0)); half=J(mp.mpf(1)/2)
    e0=[half]+[c*(mp.mpf(1)/2) for c in n_]; e1=[half]+[c*(-mp.mpf(1)/2) for c in n_]
    eth=[z,x[0]*x[2]/(r*rh),x[1]*x[2]/(r*rh),-rh/r]; eph=[z,-x[1]/rh,x[0]/rh,z]
    E=[e0,e1,eth,eph]; etam=[-1,1,1,1]
    K=[[sum((E[i][m]*E[j][n]*(G[m][n]-(etam[m] if m==n else 0)) for m in range(4) for n in range(4)),J(mp.mpf(0))) for j in range(4)] for i in range(4)]
    toc=lambda w:[sum((cx(w[q])*E[q][m] for q in range(4)),J(mp.mpf(0))) for m in range(4)]
    l,n,m=[[c.v for c in toc(w)] for w in adapted(K)]; mb=[mp.conj(c) for c in m]
    Rm,Gu,gi=riemann(G)
    ric=max(abs(mp.fsum([gi[p,q]*Rm[p][b][q][d] for p in range(4) for q in range(4)])) for b in range(4) for d in range(4))
    big=max(abs(Rm[p][q][s][t]) for p in range(4) for q in range(4) for s in range(4) for t in range(4))
    return [abs(contract(Rm,l,m,l,m)),abs(contract(Rm,l,n,l,m)),abs(contract(Rm,l,m,mb,n)),abs(contract(Rm,l,n,mb,n)),abs(contract(Rm,n,mb,n,mb)),ric/big]
om=[mp.mpf(2)/7,mp.mpf(3)/7,mp.mpf(6)/7]; ok=True
sl=lambda A,B:[float(-mp.log(q/p)/mp.log(mp.mpf(10)**3)) for p,q in zip(A[:5],B[:5])]
for us in ('-2.5','4.0'):
    A=psis(mp.mpf(us),mp.mpf(10)**7,om); B=psis(mp.mpf(us),mp.mpf(10)**10,om)
    ok&=all(abs(x-y)<1e-3 for x,y in zip(sl(A,B),(5,4,3,3,3))) and B[5]<mp.mpf(10)**-60
    print("t_*=%s boosted Kerr a=0.8 |v|=%s: orders (Psi0..Psi4) ="%(us,mp.nstr(mp.sqrt(b2),4)),[mp.nstr(-mp.log(q/p)/mp.log(mp.mpf(10)**3),6) for p,q in zip(A[:5],B[:5])]," |r^5 Psi0|=%s |r^4 Psi1|=%s |r^3 Psi2|=%s, Ricci/Riem=%s"%(mp.nstr(B[0]*mp.mpf(10)**50,6),mp.nstr(B[1]*mp.mpf(10)**40,6),mp.nstr(B[2]*mp.mpf(10)**30,6),mp.nstr(B[5],2)))
# order-3 part of Psi0[g_K] at spacelike infinity vanishes to second order at the light cone: r^3 Psi0 ~ (|t_*|/r)^2
for v in ('-0.1','-0.01','-0.001'):
    R0=mp.mpf(10)**12; P=psis(mp.mpf(v)*R0,R0,om); ok&=bool(0.5<P[0]*R0**3/mp.mpf(v)**2<2); print("  I0 regime t_*/r=%s: r^3|Psi0|/(t_*/r)^2 = %s"%(v,mp.nstr(P[0]*R0**3/mp.mpf(v)**2,8)))
A=psis(mp.mpf(1),mp.mpf(10)**7,om,False); B=psis(mp.mpf(1),mp.mpf(10)**10,om,False)
ok&=all(abs(x-y)<1e-3 for x,y in zip(sl(A,B),(5,4,3,4,5)))
print("unboosted Kerr: orders",[mp.nstr(-mp.log(q/p)/mp.log(mp.mpf(10)**3),6) for p,q in zip(A[:5],B[:5])])
print("ALL OK" if ok else "FAIL"); sys.exit(0 if ok else 1)

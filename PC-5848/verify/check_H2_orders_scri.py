#!/usr/bin/env python3
"""Check H2 (orders of the spin coefficients in the proof of Lemma 11.3): orders at scri+ in the tetrad adapted to gbar if k_00, k_0a = O(r^-2) and all other k_mu nu = O(1/r) (generic coefficients
depending on (u,theta,phi), no field equations).  Claimed: kappa 3; sigma, epsilon, rho+1/r 2; tau, pi, nu, lambda, gamma, mu+1/(2r), alpha-flat, beta-flat 1;
l^u, m^u 2;  Psi_0 >= 3 (no field equations here)."""
import sys, mpmath as mp
from jets import *
mp.mp.dps=60; R4=range(4); half=mp.mpf(1)/2; one=J(mp.mpf(1)); z=J(mp.mpf(0)); out=[]
for R0 in (mp.mpf(10)**8,mp.mpf(10)**12):
    u,r,th,ph=J.var(mp.mpf('0.37'),0),J.var(R0,1),J.var(mp.mpf('1.13'),2),J.var(mp.mpf('0.71'),3)
    def F(i,p):
        a,b,c,d=[mp.mpf(x)/7 for x in ((i*3)%5+1,(i*5)%7+2,(i*2)%3+1,(i*11)%6+1)]
        return (sin(u*b+c*i)*cos(th*c+ph)+cos(u*d)*sin(th*2+ph*(i%3)+a)+a/3)*r**(-mp.mpf(p))*half
    idx=[(0,0),(0,1),(0,2),(0,3),(1,1),(1,2),(1,3),(2,2),(2,3),(3,3)]; K=[[None]*4 for _ in R4]
    for q,(i,j) in enumerate(idx): K[i][j]=K[j][i]=F(q+1,2 if (i,j) in ((0,0),(0,2),(0,3)) else 1)
    eta=[[0,-half,0,0],[-half,0,0,0],[0,0,1,0],[0,0,0,1]]; c4=[[one,one*2,z,z],[one,z,z,z],[z,z,r,z],[z,z,z,r*sin(th)]]
    G=[[sum(((K[a][b]+eta[a][b])*c4[a][m]*c4[b][n] for a in R4 for b in R4),z) for n in R4] for m in R4]
    fr=[[z,one*half,z,z],[one,one*(-half),z,z],[z,z,1/r,z],[z,z,z,1/(r*sin(th))]]
    toc=lambda w:[sum((cx(w[a])*cx(fr[a][m]) for a in R4),z) for m in R4]
    l,n,m=[toc(w) for w in adapted(K)]; mb=[x.conj() for x in m]
    Rm,Gu,gin=riemann(G)
    def nab(X,Y,Z):     # g(nabla_X Y, Z)
        t=mp.mpf(0)
        for a in R4:
            w=mp.fsum([X[b].v*(Y[a].g[b]+mp.fsum([Gu[a][b][c]*Y[c].v for c in R4])) for b in R4])
            t+=w*mp.fsum([G[a][d].v*Z[d].v for d in R4])
        return t
    # conventions of check B1 for signature (-+++), g(l,n)=-1, g(m,mb)=1 (so that rho=-1/r, mu=-1/(2r) in flat space)
    P={'kappa':-nab(l,l,m),'sigma':-nab(m,l,m),'rho+1/r':-nab(mb,l,m)+1/R0,'tau':-nab(n,l,m),'nu':nab(n,n,mb),'lambda':nab(mb,n,mb),'mu+1/2r':nab(m,n,mb)+1/(2*R0),'pi':nab(l,n,mb),
       'epsilon':-(nab(l,l,n)-nab(l,m,mb))/2,'gamma':-(nab(n,l,n)-nab(n,m,mb))/2,'alpha':-(nab(mb,l,n)-nab(mb,m,mb))/2+mp.cot(th.v)/(2*mp.sqrt(2)*R0),'beta':-(nab(m,l,n)-nab(m,m,mb))/2-mp.cot(th.v)/(2*mp.sqrt(2)*R0),
       'l^u':l[0].v,'m^u':m[0].v,'Psi0':contract(Rm,[x.v for x in l],[x.v for x in m],[x.v for x in l],[x.v for x in m])}
    out.append(P)
claim={'kappa':3,'sigma':2,'rho+1/r':2,'epsilon':2,'tau':1,'pi':1,'nu':1,'lambda':1,'mu+1/2r':1,'gamma':1,'alpha':1,'beta':1,'l^u':2,'m^u':2,'Psi0':3}; ok=True
for q,c in claim.items():
    a,b=abs(out[0][q]),abs(out[1][q]); sl=-mp.log(b/a)/mp.log(mp.mpf(10)**4); g=sl>c-mp.mpf('0.01'); ok&=bool(g)
    # for alpha,beta the subtraction of the flat value must leave exactly one more order only if k contributes: flat part is O(1/r) itself, so print the size too
    print("  %-8s slope %-8s claimed >= %d   (r*|value| at r=1e8: %s)"%(q,mp.nstr(sl,6),c,mp.nstr(a*mp.mpf(10)**8,3)))
print("ALL OK" if ok else "FAIL"); sys.exit(0 if ok else 1)

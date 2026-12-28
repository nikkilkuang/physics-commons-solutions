#!/usr/bin/env python3
"""Closed trapped surface S = boundary of a round ball in the slice {r=r1} inside the planar black brane
   g = -(r^2-1/r)dv^2+2dvdr+r^2(dx^2+dy^2)  (r_h=1).   Slice {r=r1}: flat metric |f1|dv^2+r1^2(dx^2+dy^2).
 Part 1: exact formula  theta_pm = tr_S K +- 2/rho.
 Part 2: independent numerical evaluation theta = -<H, l> from second derivatives of the embedding and finite-difference
         Christoffel symbols, for (a) the exact black brane, (b) the numerical kicked solution (delta=0.05).
"""
import numpy as np, sympy as sp, sys
r=sp.symbols('r',positive=True); f=r**2-1/r
k=sp.sqrt(-f)/r                      # contraction rate of x,y directions
a=sp.diff(f,r)/(2*sp.sqrt(-f))       # expansion rate of the v direction
r1=sp.Rational(2,5); rho=2
k1,a1,f1=[float(q.subs(r,r1)) for q in (k,a,f)]
print(f'Part 1: r1=2/5: f={f1:.6f}, k={k1:.6f}, a={a1:.6f}; tr_S K ranges in [{-2*k1:.4f},{a1-k1:.4f}]')
print(f'  need 2/rho < k-a = {k1-a1:.6f}, i.e. rho > {2/(k1-a1):.4f}; chosen rho={rho}: max theta_pm = {a1-k1+2/rho:.6f}')
print(f'  extents: |x|<=rho/r1={rho/float(r1)}, v-width 2 rho/sqrt|f|={2*rho/np.sqrt(-f1):.4f}')
print('  condition k>a holds iff r^3<1/4: solve ->', sp.nsolve(k-a,r,0.6), ' (1/4)^(1/3)=',0.25**(1/3))
z1=1/float(r1); vc=1.45
def gbrane(X):
    v,z,x,y=X; F=1-z**3
    g=np.zeros((4,4)); g[0,0]=-F; g[0,1]=g[1,0]=-1; g[2,2]=g[3,3]=1
    return g/z**2
def make_num(delta):
    import planar_collapse as pc
    s1,s2=pc.run(delta)
    from numpy.polynomial import chebyshev as Ch
    cache={}
    def fld(v):
        if v not in cache:
            U=s2.sol(v); Z,z,be,q,w,chi,F,_,_=pc.fields(max(v,delta*(1+1e-14)),U[:-1],U[-1],delta)
            cache[v]=[Ch.chebfit(2*pc.ze-1,u,pc.N) for u in (chi,F,z**3*q)]
        return cache[v]
    def g(X):
        v,z,x,y=X; c=fld(v); chi,F,B=[Ch.chebval(2*z/pc.zstar-1,ci) for ci in c]
        G=np.zeros((4,4)); G[0,0]=-np.exp(chi)*F; G[0,1]=G[1,0]=-np.exp(chi); G[2,2]=np.exp(2*B); G[3,3]=np.exp(-2*B)
        return G/z**2
    return g
def christoffel(gf,X,h=1e-4):
    dg=np.zeros((4,4,4))
    for i in (0,1):
        e=np.zeros(4); e[i]=h
        dg[i]=(gf(X+e)-gf(X-e))/(2*h)
    gi=np.linalg.inv(gf(X))
    return 0.5*np.einsum('ad,dbc->abc',gi,np.einsum('bdc->dbc',dg)+np.einsum('cdb->dbc',dg)-dg)
def expansions(gf,th,ph):
    sf=np.sqrt(-f1); r_1=1/z1
    st,ct,sp_,cp=np.sin(th),np.cos(th),np.sin(ph),np.cos(ph)
    X=np.array([vc+rho*ct/sf,z1,rho*st*cp/r_1,rho*st*sp_/r_1])
    e1=np.array([-rho*st/sf,0,rho*ct*cp/r_1,rho*ct*sp_/r_1]); e2=np.array([0,0,-rho*st*sp_/r_1,rho*st*cp/r_1])
    d11=np.array([-rho*ct/sf,0,-rho*st*cp/r_1,-rho*st*sp_/r_1]); d22=np.array([0,0,-rho*st*cp/r_1,-rho*st*sp_/r_1])
    d12=np.array([0,0,-rho*ct*sp_/r_1,rho*ct*cp/r_1])
    g=gf(X); Gm=christoffel(gf,X); E=np.array([e1,e2]); h=E@g@E.T; hi=np.linalg.inv(h)
    dd=[[d11,d12],[d12,d22]]
    H=sum(hi[i,j]*(dd[i][j]+np.einsum('abc,b,c->a',Gm,E[i],E[j])) for i in range(2) for j in range(2))   # tangential part irrelevant below
    # future unit normal n to {z=z1} (z increasing to the future) and outward normal nu tangent to slice
    gi=np.linalg.inv(g); nup=gi @ np.array([0,1,0,0]); nup/=np.sqrt(-(nup@g@nup));  nup*= np.sign(nup[1])
    out=np.array([ct/sf,0,st*cp/r_1,st*sp_/r_1])
    nu=out-(out@g@E.T)@hi@E+ (out@g@nup)*nup; nu/=np.sqrt(nu@g@nu)
    return -(H@g@(nup+nu)),-(H@g@(nup-nu))
def scan(gf,name):
    T=np.linspace(0.02,np.pi-0.02,41); P=np.linspace(0,2*np.pi,13)[:-1]
    A=np.array([[expansions(gf,t,p) for p in P] for t in T])
    print(f'Part 2 ({name}): max theta_+ = {A[...,0].max():.6f}, max theta_- = {A[...,1].max():.6f}  (both must be <0)')
scan(gbrane,'exact black brane')
d=0.05; print('   v-range of S: [%.3f,%.3f], kick over at v=%.3f'%(vc-rho/np.sqrt(-f1),vc+rho/np.sqrt(-f1),d))
scan(make_num(d),'numerical kicked solution, delta=0.05')

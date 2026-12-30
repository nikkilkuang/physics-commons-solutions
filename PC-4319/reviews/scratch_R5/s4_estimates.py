import numpy as np, sys
from glue import *
rng=np.random.default_rng(1)
def sph(n):
    v=rng.normal(size=(n,3)); return (v/np.sqrt((v**2).sum(1))[:,None]).astype(LD)
def run(name,P,m,s):
    S=Glue(P,m,s)
    nu=LD(-0.1); eps=S.D*S.r1**(1-nu)
    res={}
    # annulus
    n=4000; rho=S.r1*(1+rng.random(n).astype(LD)); x=S.q[0]+rho[:,None]*sph(n); X=coord(x)
    N2,U=S.metric(X); Et,E=ein3(N2,U); ne=normE(Et,E,N2,U)
    res['ann |E| r1/D']=(ne*S.r1/S.D).max()
    # Lemma 5.1(b): e' sizes
    No,Uo=S.outer(X); Ni,Ui=S.inner(X,0); zp=((x-S.q[0])*S.P[0]).sum(1)
    e_t=No.v-Ni.v-2*S.B**2*S.gamma*zp
    l1=-S.A**2*(S.R/S.Phiq+2*S.mu*S.sigma/S.R**2); e_s=Uo.v-Ui.v-l1*zp
    res["5.1b |e'_tt|/r1^2"]=np.abs(e_t).max()/S.r1**2; res["5.1b |e'_ij|/r1^2"]=np.abs(e_s).max()/S.r1**2
    gp=(No.g-Ni.g)-2*S.B**2*S.gamma*S.P[0]; res["5.1b |d e'|/r1"]=np.abs(gp).max()/S.r1
    res["5.1b |d2 e'|"]=max(np.abs(No.h-Ni.h).max(),np.abs(Uo.h-Ui.h).max())
    # inside check: E=3g_in for rho<r1
    rho=S.mu*(0.5+rng.random(200).astype(LD))*3; rho=np.maximum(rho,0.6*S.mu); xi=S.q[0]+rho[:,None]*sph(200); Xi=coord(xi); N2,U=S.metric(Xi); Et,E=ein3(N2,U)
    res['inner E-3g']=max(np.abs(Et/N2.v-3).max(),np.abs(E/U.v[:,None,None]-3*np.eye(3)).max())
    # outside region: sample log-uniform distance around each centre, plus uniform in |x|<1
    rho=2*S.r1*np.exp(rng.random(6000).astype(LD)*np.log(LD(1)/(2*S.r1))); xo=S.q[0]+rho[:,None]*sph(6000)
    xo=np.concatenate([xo,(rng.random(3000)**(1/3)).astype(LD)[:,None]*sph(3000), S.D*3*(rng.random(4000)).astype(LD)[:,None]*sph(4000)])
    d=np.sqrt(((xo[:,None,:]-S.q[None])**2).sum(2)).min(1); keep=(d>=2*S.r1)&(np.sqrt((xo**2).sum(1))<0.9999)
    xo,d=xo[keep],d[keep]; Xo=coord(xo); N2,U=S.metric(Xo); Et,E=ein3(N2,U); ne=normE(Et,E,N2,U); w=np.minimum(1,S.m+d)
    res['out |E|/(m(D/w^2+1/w))']=(ne/(S.m*(S.D/w**2+1/w))).max()
    res['||E||_{nu-2}/eps']=max((ne*w**(2-nu)).max()/eps, res['ann |E| r1/D']*S.D/S.r1*(S.m+2*S.r1)**(2-nu)/eps)
    # 5.1(a): |z| from 4mu to 2 beta D
    rho=4*S.mu*np.exp(rng.random(6000).astype(LD)*np.log(2*S.beta*S.D/(4*S.mu))); xa=S.q[0]+rho[:,None]*sph(6000); Xa=coord(xa)
    No,Uo=S.outer(Xa); Ni,Ui=S.inner(Xa,0)
    res['5.1a j=0']=max((np.abs(No.v-Ni.v)/(S.D*rho)).max(),(np.abs(Uo.v-Ui.v)/(S.D*rho)).max())
    res['5.1a j=1']=max((np.abs(No.g-Ni.g).max(1)/S.D).max(),(np.abs(Uo.g-Ui.g).max(1)/S.D).max())
    res['5.1a j=2']=max((np.abs(No.h-Ni.h).max((1,2))*rho/S.D).max(),(np.abs(Uo.h-Ui.h).max((1,2))*rho/S.D).max())
    # 5.1(c)
    rho=4*S.mu*np.exp(rng.random(6000).astype(LD)*np.log(LD(0.45)/(4*S.mu))); xc=S.q[0]+rho[:,None]*sph(6000)
    d=np.sqrt(((xc[:,None,:]-S.q[None])**2).sum(2)).min(1); ax=np.sqrt((xc**2).sum(1)); keep=(d>=4*S.mu)&(ax<=0.5); xc,d,ax=xc[keep],d[keep],ax[keep]
    N2,U=S.metric(coord(xc)); w=S.m+d; den=S.m/w+(ax+w)**2
    res['5.1c j=0,1,2']=tuple(float(v) for v in (max((np.abs(N2.v-1)/den).max(),(np.abs(U.v-1)/den).max()),max((w*np.abs(N2.g).max(1)/den).max(),(w*np.abs(U.g).max(1)/den).max()),max((w**2*np.abs(N2.h).max((1,2))/den).max(),(w**2*np.abs(U.h).max((1,2))/den).max())))
    print(name,'m=%.0e s=%.2f'%(m,s),'assumptions',S.ok,{k:(round(float(v),4) if not isinstance(v,tuple) else tuple(round(t,3) for t in v)) for k,v in res.items()},flush=True)
C=configs()
for name in ['3-gon','octa','icosa']:
    for m in (1e-10,1e-12,1e-15):
        for s in (0.5,1.0,2.0): run(name,C[name],m,s)

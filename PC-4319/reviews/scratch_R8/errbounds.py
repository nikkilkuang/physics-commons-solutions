# sampling test of Lemma 5.1(a),(b) and Lemma 5.2(b),(c),(d), including first derivatives of E by differences
import numpy as np
from glued import *
rng=np.random.default_rng(1)
nu=LD(-1)/10
def dirs(n):
    v=rng.normal(size=(n,3)); return (v/np.sqrt((v**2).sum(1))[:,None]).astype(LD)
def normE(S,x,a=0):
    X,rr,U,W,Ui,Wi,Hs=S.metric(x,a)
    Ett,Eij=S.E(U,W)
    n=np.sqrt((Ett/W.v)**2+((Eij/U.v[...,None,None])**2).sum((-1,-2)))
    w=np.minimum(1,S.m+np.min(np.stack([h[0].v for h in Hs]),0))
    return n,w,Ett,Eij
def nearest_ok(S,x):
    d=np.stack([np.sqrt(((x-q)**2).sum(-1)) for q in S.q]); return d.argmin(0)==0
print('config m s | sup |E| r1/D on annulus | sup |E|/(m(D/w^2+1/w)) outside | sup w^{2-nu}|E|/eps_m | 5.1a: sup|e|/(D|z|), |de|/D, |d2e||z|/D | 5.1b: sup |e-k|/r1^2, r1|d|, r1^2|d2| | l1/D')
for name in ('gon3','gon5','octa','icosa'):
    for m in (1e-9,1e-12,1e-15):
        for s in (0.5,1.0,2.0):
            S=Setup(name,m,s)
            if 4*S.r1>S.beta*S.D: continue
            eps=S.D*S.r1**(1-nu)
            q=S.q[0]
            # annulus
            r=S.r1*(1+rng.random(4000).astype(LD)); x=q+r[:,None]*dirs(4000)
            n,w,_,_=normE(S,x); A1=(n*S.r1/S.D).max(); d1=(w**(2-nu)*n/eps).max()
            # outside, near hole and up to |x|=1
            lr=np.exp(rng.uniform(np.log(float(2*S.r1)),np.log(1.2),60000)).astype(LD); x=q+lr[:,None]*dirs(60000)
            R=np.sqrt((x**2).sum(1)); ok=(R<0.9999)
            x=x[ok]; dd=np.stack([np.sqrt(((x-qq)**2).sum(-1)) for qq in S.q]).min(0); x=x[dd>=2*S.r1]
            n,w,_,_=normE(S,x); C1=(n/(S.m*(S.D/w**2+1/w))).max(); d2=(w**(2-nu)*n/eps).max()
            # Lemma 5.1 (a)
            z=np.exp(rng.uniform(np.log(float(4*S.mu)),np.log(float(2*S.beta*S.D)),20000)).astype(LD); x=q+z[:,None]*dirs(20000)
            X,rr,Ha,Uo,Wo,Ui,Wi,Hs=S.parts(x)
            de=[Uo-Ui,Wo-Wi]
            a0=max((np.abs(e.v)/(S.D*z)).max() for e in de); a1=max((np.abs(e.g).max(-1)/S.D).max() for e in de); a2=max((np.abs(e.h).max((-1,-2))*z/S.D).max() for e in de)
            # Lemma 5.1 (b)
            z=S.r1*(1+rng.random(4000).astype(LD)); x=q+z[:,None]*dirs(4000)
            X,rr,Ha,Uo,Wo,Ui,Wi,Hs=S.parts(x); p=S.P[0]
            zp=(X[0]-q[0])*p[0]+(X[1]-q[1])*p[1]+(X[2]-q[2])*p[2]
            l1=-(S.R/S.Phiq+2*S.mu*S.sigma/S.R**2)
            ep=[Uo-Ui-zp*l1, Wo-Wi-zp*(2*S.B**2*S.gamma)]
            b0=max((np.abs(e.v)/S.r1**2).max() for e in ep); b1=max((np.abs(e.g).max(-1)/S.r1).max() for e in ep); b2=max((np.abs(e.h).max((-1,-2))).max() for e in ep)
            print('%-5s %6.0e %3.1f | %7.3f | %7.3f | %7.3f %7.3f | %6.2f %6.2f %6.2f | %6.2f %6.2f %6.2f | %6.2f'%tuple([name,m,s]+[float(q_) for q_ in (A1,C1,d1,d2,a0,a1,a2,b0,b1,b2,l1/S.D)]))

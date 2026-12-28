"""K-fold wedge solver for the auxiliary family Ric = (24/M) dphi^2 + V ghat (Einstein frame), M = 4 physical.
usage: wedgeM.py K nx nc tmax [phimin]  -> follows the branch born at M=K(K+2) with phi(T1) as parameter, M free."""
import os; os.environ.setdefault('OMP_NUM_THREADS','1')
import sys, time, pickle, numpy as np
from wedge import *
from res3_gen import res3
from trace2 import refit
class WedgeM(Wedge):
    def _res(s,c,M,G,k,m,lam):
        F,_=res3(s.fields(c,M),G,k,m,lam); return np.concatenate([s.rw*np.broadcast_to(f,s.rw.shape) for f in F])
    def jac(s,c,k,m,lam):
        F,J=res3(s.fields(c),s.G,k,m,lam); npt=len(s.rw)
        r=np.concatenate([s.rw*np.broadcast_to(f,s.rw.shape) for f in F]); Jm=np.zeros((5*npt,3*s.nb+3))
        for (i,v),val in J.items():
            val=np.broadcast_to(val,s.rw.shape)*s.rw
            if v>=18: Jm[i*npt:(i+1)*npt,3*s.nb+v-18]=val
            else:
                f,d=divmod(v,6); Jm[i*npt:(i+1)*npt,f*s.nb:(f+1)*s.nb]+=val[:,None]*s.M[d]
        return r,Jm
    def like(s,K):
        d=WedgeM.__new__(WedgeM); d.__dict__.update(s.__dict__); d.K=float(K); d.M,d.G=d.basis(d.S,d.C); return d
def tipexp(M):
    """conformal tip radius ~ exp(phi_tip*tipexp): cone dR^2+al^2 R^2 dOmega, e^phi~R^(1/3), al=(1-beta/9)^(-1/2), beta=24/M"""
    return 3*np.sqrt(max(1-24.0/M/9,0.05))
def follow(K,nx,nc,tmax,phimin=-3.0,out=None,verbose=True,step0=0.05):
    t0=time.time(); apex=(6,5,1) if abs(K-round(K))>1e-9 else ((8,14,0) if K>2 else (5,5,0))
    D=WedgeM(K=K,nx=nx,nc=nc,kap=0.5,skew=0.3,apex=apex); p=dict(k=1.,m=2.,lam=K*(K+2.0)); hist=[]
    # null mode: phi = r_*^K cos(K psi) with r_* = sin(polar) -> in disk coordinate r: (2r/(1+r^2))^K cos(psi)
    def mode(S,C):
        G,(L,psi,g,dg,r)=D.geom(S,C); return (1/np.cosh(L))**K*np.cos(psi)
    f1=D.fit(lambda S,C:0*S,mode); row=D.row(np.inf,0,1); f1=f1/(row@f1); prev=None; cur=(D,0*f1,p['lam'],0.0); t=-0.03; step=step0
    while time.time()-t0<tmax and t>phimin:
        D,c0,M0,tc=cur
        if prev is None: g=t*f1; Mg=M0
        else: s=(t-tc)/(tc-prev[3]); g=c0+s*(c0-prev[1]); Mg=M0+s*(M0-prev[2])
        q=dict(p); q['lam']=Mg; row=D.row(np.inf,0,1)
        D1,c,q,h,ok=newton_K(D,g,q,[row],[t],free='lam',maxit=14)
        if (ok or (len(h)>8 and h[-1]<2e-3 and abs(h[-1]/h[-3]-1)<1e-3)) and h[-1]<2e-2:
            prev,cur=cur,(D,c,q['lam'],t); hist.append((t,q['lam'],h[-1],float(D.row(-np.inf,0,1)@c),float(D.row(1e-9,1e-9,1)@c)))
            if verbose: print('K %g phi_T1 %.4f M %.7f res %.1e phi_T2 %.4f phi_O %.4f it %d'%(K,*hist[-1],len(h)),flush=True)
            if out: pickle.dump((K,hist,c,dict(nx=nx,nc=nc,kap=D.kap,skew=D.skew,apex=D.apex),q),open(out,'wb'))
            step=min(step*1.35,0.12) if len(h)<8 else step
            a1=1.0+0.62*tipexp(q['lam'])*max(-t,0); kap=0.5*(a1+1); skew=0.25*(a1-1)
            if abs(kap-D.kap)>0.2:
                N=WedgeM(K=K,nx=nx,nc=nc,kap=kap,skew=skew,apex=apex); cur=(N,refit(N,D,c),q['lam'],t); prev=(N,refit(N,prev[0],prev[1]),prev[2],prev[3])
        else:
            step/=2; t=tc
            if step<0.004:
                if verbose: print('stop',h[-2:]); 
                break
        t-=step
    return hist
if __name__=='__main__':
    K=float(sys.argv[1]); follow(K,int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]) if len(sys.argv)>5 else -3.0,out='../scratch/wM_%g_%s.pkl'%(K,sys.argv[2]))

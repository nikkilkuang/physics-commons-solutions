"""Trace a one-parameter family (K free) from a stored solution, by secant continuation in (ln uT1, ln uT2, K)."""
import os; os.environ.setdefault('OMP_NUM_THREADS','2')
import numpy as np, sys, time, pickle
from wedge import *
def refit(D2,D,c):
    """transfer fields to another basis by weighted least squares on D2's grid"""
    M,_=D.basis(D2.S,D2.C); c=c.reshape(3,D.nb); w=D2.w[:,None]
    sc=np.sqrt(((D2.M[0]*w)**2).sum(0)); 
    Y=np.stack([(M[0]@c[f])*D2.w for f in range(3)],1)
    X=np.linalg.lstsq(D2.M[0]*w/sc,Y,rcond=1e-11)[0]/sc[:,None]
    return X.T.ravel()
def trace(D,c,p,direction,ds,tmax,out,nmax=400,verbose=True,adapt=True,stop=None):
    """direction: initial tangent guess in (lnT1,lnT2,K)"""
    t0=time.time(); hist=[]
    def q(D,c): return np.array([D.row(np.inf,0,1)@c,D.row(-np.inf,0,1)@c,D.K])
    prev=None; cur=(D,c,q(D,c)); tan=np.array(direction,float); tan/=np.linalg.norm(tan)
    hist.append((*cur[2],0.0))
    while time.time()-t0<tmax and len(hist)<nmax:
        D,c,q0=cur
        if prev is None: g=c.copy(); Kg=D.K+ds*tan[2]
        else:
            dq=q0-prev[2]; L=np.linalg.norm(dq); tan=dq/L; g=c+(c-prev[1])*ds/L; Kg=D.K+ds*tan[2]
        r1,r2=D.row(np.inf,0,1),D.row(-np.inf,0,1)
        # condition: tan . (q-q0) = ds, with the K part treated through the extra unknown
        ok=False
        try:
            Dn=D.like(Kg); cn=g; hh=[]
            for it in range(14):
                r,Jm=Dn.jac(cn,p['k'],p['m'],p['lam']); nr=np.linalg.norm(r); hh.append(nr)
                qn=np.array([r1@cn,r2@cn,Dn.K]); gg=tan@(qn-q0)-ds; n=3*Dn.nb
                Q=np.zeros((len(r)+1,n+1)); Q[:-1,:n]=Jm[:,:n]; Q[:-1,n]=Dn.dK(cn,p['k'],p['m'],p['lam']); W=30.
                Q[-1,:n]=W*(tan[0]*r1+tan[1]*r2); Q[-1,n]=W*tan[2]
                dx,_=solve_ls(Q,-np.concatenate([r,[W*gg]]),1e-13)
                mx=max(np.abs(Dn.M[0]@dx[f*Dn.nb:(f+1)*Dn.nb]).max() for f in range(2))
                if not np.isfinite(mx) or mx>2: break
                cn=cn+dx[:n]; Dn=Dn.like(Dn.K+dx[n])
                if mx<1e-7: ok=True; break
        except Exception as e: ok=False
        if not ok or hh[-1]>5e-3:
            ds/=2
            if ds<2e-3: 
                if verbose: print('stop: step too small',hh[-2:]); 
                break
            continue
        qn=np.array([r1@cn,r2@cn,Dn.K]); prev,cur=(D,c,q0),(Dn,cn,qn); hist.append((*qn,hh[-1]))
        i=info(Dn,cn,p)
        if verbose: print('lnT1 %.4f lnT2 %.4f K %.6f uO %.4f Z2E %.1e res %.1e it %d ds %.3f'%(*qn,i['uO'],i['Z2E'],hh[-1],len(hh),ds),flush=True)
        pickle.dump((hist,Dn.K,cn,dict(nx=Dn.nx,nc=Dn.nc,kap=Dn.kap,skew=Dn.skew,apex=Dn.apex),p),open(out,'wb'))
        if len(hh)<=5: ds=min(ds*1.3,0.12)
        if stop and stop(qn): break
        if adapt:
            # resolution: S-stretch should follow the tip depths ( e^{-s} ~ (u_tip/uh)^{1.7} )
            uh=np.log(np.sqrt((p['m']-1)/p['lam'])); a1=1.0+1.0*max(uh-qn[0],0); a2=1.0+1.0*max(uh-qn[1],0)
            kap=0.5*(a1+a2); skew=0.25*(a1-a2)
            if abs(kap-Dn.kap)>0.25 or abs(skew-Dn.skew)>0.15:
                N=Wedge(K=Dn.K,nx=Dn.nx,nc=Dn.nc,kap=kap,skew=skew,apex=Dn.apex)
                cc=refit(N,Dn,cn); cp=refit(N,prev[0],prev[1])
                cur=(N,cc,qn); prev=(N.like(prev[0].K),cp,prev[2])
    return hist,cur
if __name__=='__main__':
    f,idx,nx,nc,sgn,tmax,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6]),sys.argv[7]
    S=pickle.load(open(f,'rb'))[idx]; K,i,res,kap,skew,c=S; k,m=float(f.split('_')[-3]),float(f.split('_')[-2]); p=dict(k=k,m=m,lam=k+1)
    D0=Wedge(K=K,nx=22,nc=8,kap=kap,skew=skew,apex=(5,4,1)); assert 3*D0.nb==len(c)
    D=Wedge(K=K,nx=nx,nc=nc,kap=kap,skew=skew,apex=(6,5,1)); c=refit(D,D0,c)
    row=D.row(np.inf,0,1); D,c,_,h,ok=newton_K(D,c,p,[row],[row@c],free='K',maxit=10); print('start',D.K,h[-1],ok,flush=True)
    trace(D,c,p,[sgn*0.3,sgn*1.0,0],0.04,tmax,out)

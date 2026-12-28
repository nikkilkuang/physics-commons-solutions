"""R4: K-bead (necklace) branches born on the exact M=8 ring family.  Finds the ring amplitude c_K of the cos(K chi) zero mode, then follows the
branch in the wedge solver with M free, parameter d = phi(T2)-phi(T1) (bead contrast), later phi(T1).
usage: bead_branch.py K nx nc tmax [phimin apexN]"""
import os; os.environ.setdefault('OMP_NUM_THREADS','1')
import sys; _a=sys.argv; sys.argv=['x']
from wedgeM import *
from ring_modes import Ring
from ring_modes1d import Bead
from scipy.optimize import minimize_scalar
sys.argv=_a
def cK(K,lo=0.0,hi=0.5,n=26):
    """ring amplitude with a cos(K chi) zero mode (K>2)"""
    cs=np.linspace(0.004,0.16,40); v=[Bead(c,n+int(60*c)).smin(K)[0] for c in cs]; i=int(np.argmin(v[1:-1]))+1
    r=minimize_scalar(lambda c:Bead(c,n+int(60*c)).smin(K)[0],bounds=(cs[i-1],cs[i+1]),method='bounded',options=dict(xatol=1e-10)); return r.x,r.fun
def tipkap(D,M,t1,floor=1.0): a1=max(floor,1.0+0.62*tipexp(M)*max(-t1,0)); return 0.5*(a1+1),0.25*(a1-1)
if __name__=='__main__':
    K=float(sys.argv[1]); nx,nc,tmax=int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]); phimin=float(sys.argv[5]) if len(sys.argv)>5 else -3.0; aN=int(sys.argv[6]) if len(sys.argv)>6 else 12; t0=time.time()
    c0,sm=cK(K); print('K %g: zero mode at c=%.8f, phi_ring=%.6f (smin %.1e)'%(K,c0,-2*c0,sm),flush=True)
    apex=(7,aN,0) if abs(K-round(K))<1e-9 else (6,6,1); R=Ring(c0)
    D=WedgeM(K=K,nx=nx,nc=nc,kap=0.6,skew=0.0,apex=apex); G,(L,psi,g,dg,r)=D.geom(D.S,D.C); ph,A,B=R.fields(L); Z=G[0]
    wt=D.w[:,None]; f=lambda v,w=1.0: np.linalg.lstsq(D.M[0]*wt*(w[:,None] if np.ndim(w) else 1),v*D.w,rcond=1e-12)[0]
    c=np.concatenate([f(B),f(ph),f(A-B,Z**2)]); r1,r2=D.row(np.inf,0,1),D.row(-np.inf,0,1); p=dict(k=1.,m=2.,lam=8.0); print('ring in wedge basis: residual %.1e'%np.linalg.norm(D.residual(c,1.,2.,8.0)),flush=True)
    # first point: contrast d prescribed, start from ring + small cos(K chi) bump
    hist=[]; prev=None; cur=(D,c,8.0,0.0); d=0.02; step=0.02; mode='d'; bump=f((1-Z**2)*0+(1/np.cosh(L))**K*np.cos(psi))
    while time.time()-t0<tmax:
        D,cc,Mc,dc=cur; r1,r2=D.row(np.inf,0,1),D.row(-np.inf,0,1); row=(r2-r1) if mode=='d' else r1
        if prev is None: g=cc.copy(); g[D.nb:2*D.nb]-=0.5*d*bump; Mg=Mc
        else: s=(d-dc)/(dc-prev[3]); g=cc+s*(cc-prev[1]); Mg=Mc+s*(Mc-prev[2])
        q=dict(p); q['lam']=Mg; D1,cn,q,h,ok=newton_K(D,g,q,[row],[d],free='lam',maxit=16)
        if (ok or (len(h)>8 and h[-1]<3e-3 and abs(h[-1]/h[-3]-1)<1e-3)) and h[-1]<2e-2:
            prev,cur=cur,(D,cn,q['lam'],d); t1,t2=float(r1@cn),float(r2@cn); hist.append((t1,t2,q['lam'],h[-1],float(D.row(1e-9,1e-9,1)@cn)))
            print('K %g phi_T1 %.4f phi_T2 %.4f M %.6f phi_O %.4f res %.1e it %d'%(K,t1,t2,q['lam'],hist[-1][4],h[-1],len(h)),flush=True)
            pickle.dump((K,hist,cn,dict(nx=nx,nc=nc,kap=D.kap,skew=D.skew,apex=D.apex),q),open('../scratch/bead_%g_%d.pkl'%(K,nx),'wb'))
            step=min(step*1.35,0.10) if len(h)<8 else step
            if t1<phimin: break
            if mode=='d' and d>0.25:      # switch to phi(T1) as parameter
                mode='t'; tp=float(prev[0].row(np.inf,0,1)@prev[1]); prev=(prev[0],prev[1],prev[2],tp); cur=(D,cn,q['lam'],t1); d=t1; step=-0.04 if t1<tp else 0.04
            kap,skew=tipkap(D,q['lam'],t1)
            if abs(kap-D.kap)>0.25 and mode=='t':
                N=WedgeM(K=K,nx=nx,nc=nc,kap=kap,skew=skew,apex=apex); cur=(N,refit(N,D,cn),q['lam'],d); prev=(N,refit(N,prev[0],prev[1]),prev[2],prev[3])
            if mode=='t': step=-min(abs(step),0.10)
        else:
            step/=2; d=dc
            if abs(step)<0.002: print('stop',h[-2:]); break
        d=cur[3]+step

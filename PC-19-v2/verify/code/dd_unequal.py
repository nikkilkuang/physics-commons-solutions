"""R3: two-tip wedge family at M=4 (both corners T1,T2 are tips), K free; its symmetry-breaking point and the unequal-tip branch to its end.
usage: dd_unequal.py sym OUT tmax | dd_unequal.py asym IN OUT tmax [lev]"""
import os; os.environ.setdefault('OMP_NUM_THREADS','1')
import sys, time, pickle
_a=sys.argv; sys.argv=['x']
from dd_K import *
sys.argv=_a
def solve2(K,ev,rowsf,targets,t1,t2,lev=0,maxit=9,free='K',M=4.0):
    D=DD(K,**gridK(K,min(t1,-0.3),min(t2,-0.3),lev)); c=D.refit(ev); r1,r2=D.row(np.inf,0,1),D.row(-np.inf,0,1); R=rowsf(D,r1,r2)
    D,c,M,H,ok=newtonD(D,c,M,R,targets,free=free,maxit=maxit); return D,c,M,H,ok
def null2(D,c,free=True):
    """two smallest singular values and vectors of the Jacobian (c,K) in an L2-orthonormal basis"""
    n=3*D.nb; r,J=D.jac(c,1.,2.,4.0); A=J[:,:n]; W=np.zeros((3*len(D.S),n)); 
    for q in range(3): W[q*len(D.S):(q+1)*len(D.S),q*D.nb:(q+1)*D.nb]=D.M[0]*D.w[:,None]
    u,s,v=np.linalg.svd(W,full_matrices=False); k=s>1e-7*s[0]; P=v[k].T/s[k]; Q=np.hstack([A@P,D.dK(c,1.,2.,4.0)[:,None]]); u,s,v=np.linalg.svd(Q,full_matrices=False); return s[-3:],[np.concatenate([P@x[:-1],x[-1:]]) for x in v[-2:]]
if __name__=='__main__':
    if sys.argv[1]=='sym':
        out,tmax=sys.argv[2],float(sys.argv[3]); t0=time.time(); import glob
        best=None
        for f in glob.glob('../scratch/ds_near_1_*.pkl'):
            for s in pickle.load(open(f,'rb')):
                if abs(s['q']['T1']-s['q']['T2'])<1e-3 and s['q']['T1']<-0.5 and (best is None or s['q']['T1']<best['q']['T1']): best=s
        D=DD(**best['spec']); c=best['c']; ev=lambda S,C:D.at(c,S,C); phi=best['q']['T1']; M=best['M']; print('start',phi,M,flush=True)
        while phi>-1.4457:         # K=1, M free, down to Boehm's first solution
            phi=max(phi-0.15,-1.4457); D2,c2,M,H,ok=solve2(1.0,ev,lambda D,a,b:[a,b],[phi,phi],phi,phi,free='lam',M=M); print('K=1 phi %.4f M %.7f res %.1e %s'%(phi,M,H[-1],ok),flush=True); ev=(lambda D,c:(lambda S,C:D.at(c,S,C)))(D2,c2)
        ev0=ev; H_=[]
        for d in (1,-1):
            ev,phi,K,prev=ev0,-1.4457,1.0,None; st=0.05
            while time.time()-t0<tmax and -3.2<phi<-0.05:
                ph=phi+d*st; Kg=K if prev is None else K+(K-prev[1])*(ph-phi)/(phi-prev[0]); D,c,_,h,ok=solve2(Kg,ev,lambda D,a,b:[a,b],[ph,ph],ph,ph)
                if not ok or h[-1]>5e-3: st/=2; print('  retry',ph,h[-2:]); 
                if (not ok or h[-1]>5e-3):
                    if st<0.004: break
                    continue
                s,v=null2(D,c); prev=(phi,K); phi,K=ph,D.K; ev=(lambda D,c:(lambda S,C:D.at(c,S,C)))(D,c); q=describe(D,c,4.); H_.append((phi,K,float(s[-2]),q['O'],q['Z2E'],h[-1])); print('sym phi %.4f K %.6f O %.4f Z2E %.2e sing %.1e %.1e %.1e res %.1e'%(phi,K,q['O'],q['Z2E'],*s,h[-1]),flush=True)
                pickle.dump(dict(K=K,c=c,M=4.0,phi=phi,spec=D.spec,hist=H_),open(out+'_%s_%.3f.pkl'%('u' if d>0 else 'd',phi),'wb')); st=min(st*1.2,0.08)
    else:
        s=pickle.load(open(sys.argv[2],'rb')); D=DD(**s['spec']); c=s['c']; K,phi=s['K'],s['phi']; sv,v=null2(D,c); print('from K %.5f phi %.4f sing'%(K,phi),sv,flush=True); lev=int(sys.argv[5]) if len(sys.argv)>5 else 0
        r1,r2=D.row(np.inf,0,1),D.row(-np.inf,0,1); a=max(v,key=lambda x:abs((r1-r2)@x[:-1])/(1e-9+abs((r1+r2)@x[:-1]))); a=a/((r1-r2)@a[:-1]); ds=0.06; D1=D; ev=lambda S,C:D1.at(c+ds*a[:-1],S,C)
        D2,c2,_,h,ok=solve2(K+ds*a[-1],ev,lambda D,p,q:[p-q],[ds],phi,phi,lev); q0=describe(D,c,4.); q0['K']=K; q1=describe(D2,c2,4.); q1['K']=D2.K; print('asym start',ok,h[-1],q1,flush=True)
        e0=lambda S,C:D1.at(c,S,C); e1=lambda S,C:D2.at(c2,S,C); follow(D2.K,e1,q1,'T1',1,0.05,float(sys.argv[4]),sys.argv[3],lev,pts=[(q0,e0),(q1,e1)])

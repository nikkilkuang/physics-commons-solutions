"""Follow necklace branches with the domain-decomposed solver, coupling M free, phi(T1) prescribed and decreasing.
usage: dd_branch.py START.pkl OUT.pkl phimin step tmax [level]     START: old wedge pickle (bead_*.pkl, wM_*.pkl) or a previous OUT"""
import os; os.environ.setdefault('OMP_NUM_THREADS','1')
import sys, time, pickle
from ddwedge import *
def layout(phi,M,lev,K):
    St=0.62*tipexp(M)*max(-phi,0); a=max(0.6,0.75*St); n=int(round(14+3.2*St))+2*lev
    ap=(5+lev,8+2*lev,0) if abs(K-round(K))<1e-9 else (4+lev//2,5+lev,1)
    return dict(base=(16+4*lev,7+lev),apex=ap,tip1=(n,6+lev,1.0,a),na=(ap[1]+4,2*ap[0]+6))
def load(fn):
    o=pickle.load(open(fn,'rb'))
    if isinstance(o,dict): D=DD(**{k:v for k,v in o['spec'].items()}); return o['K'],o['c'],o['M'],o['phi'],(lambda S,C:D.at(o['c'],S,C))
    K,hist,c,b,q=o; D=WedgeM(K=K,**b); return K,c,float(q['lam']),hist[-1][0],evold(D,c)
def solve_at(K,phi,M,ev,lev,ev2=None,s=0.,maxit=8):
    D=DD(K,**layout(phi,M,lev,K)); e=ev if ev2 is None else (lambda S,C:(1+s)*ev(S,C)-s*ev2(S,C)); c=D.refit(e)
    D,c,M,H,ok=newtonD(D,c,M,[D.row(np.inf,0,1)],[phi],maxit=maxit); return D,c,M,H,ok
def follow(K,phi,M,ev,phimin,step,tmax,lev,out,verbose=True):
    t0=time.time(); H=[]; p1=None; cur=None; ph=phi; st=step
    while time.time()-t0<tmax:
        if cur is None: D,c,Mn,h,ok=solve_at(K,ph,M,ev,lev)
        elif p1 is None: D,c,Mn,h,ok=solve_at(K,ph,cur[2],cur[3],lev)
        else: s=(ph-cur[0])/(cur[0]-p1[0]); D,c,Mn,h,ok=solve_at(K,ph,cur[2]+s*(cur[2]-p1[2]),cur[3],lev,p1[3],s)
        if ok and h[-1]<3e-3:
            ev_=(lambda D,c:(lambda S,C:D.at(c,S,C)))(D,c); p1,cur=cur,(ph,c,Mn,ev_)
            rec=(ph,Mn,float(D.row(-np.inf,0,1)@c),float(D.row(0.,1e-9,1)@c),h[-1]); H.append(rec)
            if verbose: print('K %g phi_T1 %.4f M %.7f phi_T2 %.5f phi_O %.5f res %.1e nb %d it %d t %.0f'%(K,*rec,D.nb,len(h),time.time()-t0),flush=True)
            if out: pickle.dump(dict(K=K,c=c,M=Mn,phi=ph,spec=D.spec,hist=H),open(out,'wb'))
            if ph<=phimin+1e-9: break
            st=min(st*1.3,step*2)
        else:
            if verbose: print('  fail at %.4f'%ph,['%.1e'%x for x in h[-3:]],flush=True)
            if cur is None: break
            st/=2; 
            if st<0.004: break
            ph=cur[0]
        ph=max(cur[0]-st,phimin)
    return H
if __name__=='__main__':
    K,c,M,phi,ev=load(sys.argv[1]); lev=int(sys.argv[6]) if len(sys.argv)>6 else 0
    follow(K,phi,M,ev,float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),lev,sys.argv[2])

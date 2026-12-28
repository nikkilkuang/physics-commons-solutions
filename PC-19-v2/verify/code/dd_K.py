"""R3: wedge families at the PHYSICAL coupling M=4 with the wedge order K free (smooth D_K-symmetric solutions on S^3 <-> K integer).
usage: dd_K.py START.pkl K0 PARAM(T1|T2|O|D) DIR step tmax OUT [lev]     parameters followed: K, T1, T2, O with automatic choice"""
import os; os.environ.setdefault('OMP_NUM_THREADS','1')
import sys, time, pickle
_a=sys.argv; sys.argv=['x']
from ddwedge import *
from ddsearch import describe
sys.argv=_a
def gridK(K,t1,t2,lev=0,M=4.):
    e=0.62*tipexp(M); f=lambda t: (int(round(14+3.2*e*max(-t,0)))+2*lev,6+lev,1.0,max(0.6,0.75*e*max(-t,0)))
    ap=(3,4,0) if K==1 else ((4+lev//2,7+lev,0) if abs(K-round(K))<0.03 else (4+lev//2,5+lev,1))     # near integer K r^(2K) and r^(2n) are almost equal
    return dict(base=(13+3*lev,7+lev),apex=ap,tip1=f(t1),tip2=f(t2),na=(ap[1]+6,2*ap[0]+8))
def solve(K,ev,par,val,t1,t2,lev,maxit=9,asym=None):
    D=DD(K,**gridK(K,min(t1,-0.3),min(t2,-0.3),lev)); c=D.refit(ev); R=dict(T1=D.row(np.inf,0,1),T2=D.row(-np.inf,0,1),O=D.row(0.,1e-9,1)); rows,tg=[],[]
    if par!='K': rows.append(R[par]); tg.append(val)
    if abs(K-1)<1e-12 or asym=='gauge': rows.append(D.row(np.inf,0,0)-D.row(-np.inf,0,0)); tg.append(0.)
    D,c,M,H,ok=newtonD(D,c,4.0,rows,tg,free=None if par=='K' else 'K',maxit=maxit); return D,c,H,ok
def follow(K,ev,q,par,d,step,tmax,out=None,lev=0,verbose=True,stop=lambda r:False,sc=dict(K=.5,T1=1.,T2=1.,O=1.),resmax=5e-3,pts=None):
    t0=time.time(); hist=[]; st=step; pts=pts or []; q=dict(q,K=K)
    while time.time()-t0<tmax:
        if len(pts)<2: v=q[par]+(d*st*sc[par] if pts else 0); p_=par; e_=ev; Kg=q['K']; t1,t2=q['T1'],q['T2']
        else:
            a,b=pts[-2],pts[-1]; dv={k:(b[0][k]-a[0][k])/sc[k] for k in sc}; p_=max(dv,key=lambda k:abs(dv[k])); L=np.sqrt(sum(x*x for x in dv.values())); s=st/L; pr={k:b[0][k]+s*(b[0][k]-a[0][k]) for k in sc}; v=pr[p_]; Kg=pr['K']; t1,t2=pr['T1'],pr['T2']; e_=(lambda ea,eb,s:(lambda S,C:(1+s)*eb(S,C)-s*ea(S,C)))(a[1],b[1],s)
        try: D,c,H,ok=solve(Kg if p_!='K' else v,e_,p_,v,t1,t2,lev)
        except Exception as ex: ok=False; H=[9.]; print('exc',repr(ex)[:90])
        if ok and H[-1]<resmax:
            r=describe(D,c,4.0); r['K']=D.K; r['res']=H[-1]
            if pts and max(abs(r[k]-pts[-1][0][k])/sc[k] for k in sc)>4*st+0.02: ok=False
        if ok and H[-1]<resmax:
            evn=(lambda D,c:(lambda S,C:D.at(c,S,C)))(D,c); pts=(pts+[(r,evn)])[-2:]; hist.append(r); q=r; ev=evn
            if verbose: print('K %.6f T1 %.4f T2 %.4f O %.4f Z2E %.2e res %.1e par %s nb %d it %d t %.0f'%(D.K,r['T1'],r['T2'],r['O'],r['Z2E'],H[-1],p_,D.nb,len(H),time.time()-t0),flush=True)
            if out: pickle.dump(dict(K=D.K,c=c,M=4.0,phi=r['T1'],spec=D.spec,hist=hist),open(out,'wb'))
            st=min(st*1.3,2.5*step) if len(H)<8 else st
            if stop(r) or r['mn']<-4.2: break
        else:
            st/=2
            if verbose: print('  retry par',p_,'val %.4f'%v,['%.1e'%h for h in H[-2:]],flush=True)
            if st<step/30: break
    return hist
if __name__=='__main__':
    from dd_branch import load
    K,c,M,phi,ev=load(sys.argv[1]); K=float(sys.argv[2]); o=ev(np.array([200.,-200.,0.]),np.array([1e-9]*3))[1,0]; q=dict(T1=o[0],T2=o[1],O=o[2]); print('start',q,'M',M,flush=True)
    follow(K,ev,q,sys.argv[3],float(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6]),sys.argv[7],int(sys.argv[8]) if len(sys.argv)>8 else 0)

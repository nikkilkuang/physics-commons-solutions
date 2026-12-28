"""R3b: does the family with two EQUAL tips per wedge (M = 4, wedge order K free) have further points where states with two UNEQUAL tips branch off?  (The first one, K = 0.905, is part C of wedge_table.py.)
For a state with tip depth phi let  R(phi) = min |J x|  over perturbations x (coefficients, K and M fixed) that are odd under exchange of the tips, S -> -S, with x(T1) = 1, x(T2) = -1 for the field log u.  J is the Jacobian of the residual (equations and matching).
R vanishes exactly at a branch point.
usage: sym_break.py prim DIR phi_end step            primary branch (one tip per wedge, order Kp) from K = 2, M = 4 (Boehm's first solution); states written to DIR/prim_<phi>.pkl
       sym_break.py ind DIR fine phi1 phi2 ...       two equal tips (order Kp/2), solved again on a fine grid; prints K, R; states written to DIR/two_<phi>.pkl"""
import os; os.environ.setdefault('OMP_NUM_THREADS','1')
import sys, time, pickle, scipy.linalg as sla
_a=sys.argv; sys.argv=['x']
from dd_K import *
from wedge_table import square
from dd_branch import solve_at, load
sys.argv=_a
mk=lambda D,c:(lambda S,C:D.at(c,S,C))
def grid2(K,t1,t2,fine=1,M=4.):
    e=0.62*tipexp(M)
    if fine>=2: f=lambda t:(int(round(16+3.6*e*max(-t,0)))+3*fine,6+fine,1.4,max(0.8,0.72*e*max(-t,0))); return dict(base=(20+3*fine,8+fine),apex=(3+fine//2,5+fine,1),tip1=f(t1),tip2=f(t2),na=(11+fine,17+fine))
    f=lambda t:(int(round(16+3.6*e*max(-t,0)))+3*fine,7+fine,1.0,max(0.6,0.75*e*max(-t,0))); return dict(base=(17+3*fine,8+fine),apex=(4+fine//2,6+fine,1),tip1=f(t1),tip2=f(t2),na=(12+fine,18+fine))
def solve2f(K,ev,rowsf,targets,t1,t2,fine,free='K',M=4.,maxit=16):
    D=DD(K,**grid2(K,min(t1,-0.3),min(t2,-0.3),fine)); c=D.refit(ev); return newtonD(D,c,M,rowsf(D,D.row(np.inf,0,1),D.row(-np.inf,0,1)),targets,free=free,maxit=maxit)
def oddbasis(D):
    """coefficient vectors (per field) of an L2-orthonormal basis of the functions odd under S -> -S"""
    V=D.M[0]; S,C=D.S,D.C; Vm=np.zeros_like(V); w=D.w[:,None]; o=D.which(-S)
    for i in range(len(D.P)):
        q=o==i
        if q.any(): Vm[q,D.off[i]:D.off[i+1]]=D.pb(i,-S[q],C[q])[0]
    u,s,v=np.linalg.svd(V*w,full_matrices=False); k=s>1e-7*s[0]; P=v[k].T/s[k]; uu,ss,vv=np.linalg.svd(((Vm+V)*w)@P,full_matrices=False); return P@vv[ss<1e-6].T
def indicator(D,c):
    """R and the minimising odd perturbation"""
    Po=oddbasis(D); r,J=D.jac(c,1.,2.,4.); nb=D.nb; k=Po.shape[1]; A=np.hstack([J[:,q*nb:(q+1)*nb]@Po for q in range(3)]); t=D.row(np.inf,0,1)[nb:2*nb]@Po; j=k+int(np.argmax(np.abs(t))); t3=np.concatenate([0*t,t,0*t])
    # eliminate the coefficient j with t3.x = 1
    B=A-np.outer(A[:,j],t3/t3[j]); B=np.delete(B,j,1); b=-A[:,j]/t3[j]; y=qrp(B,b,1e-11); x=np.insert(y,j,0.); x[j]=(1-t3@x)/t3[j]; X=np.concatenate([Po@x[q*k:(q+1)*k] for q in range(3)]); return float(np.linalg.norm(A@x)),X
if __name__=='__main__':
    t0=time.time(); d=sys.argv[2]
    if sys.argv[1]=='prim':
        p1,st=float(sys.argv[3]),float(sys.argv[4]); lev=0; K,c,M,phi,ev=load('../data/start_K2.pkl'); pv=None
        while phi>-1.4457+1e-9:                                                  # K = 2, M free, down to M = 4
            p=max(phi-0.08,-1.4457); s=(p-phi)/(phi-pv[0]) if pv else 0.; D,c,M1,h,ok=solve_at(2.,p,M+s*(M-pv[1]) if pv else M,ev,lev,pv[2] if pv else None,s); assert ok and h[-1]<1e-3,(p,h); pv,phi,M,ev=(phi,M,ev),p,M1,mk(D,c)
        print('K = 2: phi %.4f M %.7f (Boehm: 4)'%(phi,M),flush=True); Kp=2.; ph=phi; hK=[]; ds=0.02; tg=round(np.sign(st)*np.ceil(abs(ph)/abs(st))*abs(st)*(1 if st>0 else 1),6) if False else (-1.5 if st<0 else -1.4)
        while (tg>=p1-1e-9 if st<0 else tg<=p1+1e-9):
            while abs(ph-tg)>1e-9:
                p=ph+np.sign(tg-ph)*min(ds,abs(tg-ph)); Kg=Kp+(hK[-1][1]-hK[-2][1])/(hK[-1][0]-hK[-2][0])*(p-ph) if len(hK)>1 else Kp
                try: D2,c2,h,ok=solve(Kg,ev,'T1',p,p,-0.3,lev)
                except Exception: ok=False; h=[9.]
                if ok and h[-1]<4e-3: ph,Kp,ev=p,D2.K,mk(D2,c2); hK.append((ph,Kp)); ds=min(ds*1.5,0.1)
                else: ds/=2; assert ds>5e-4,(p,h)
            pickle.dump(dict(K=Kp,c=c2,M=4.,phi=ph,spec=D2.spec,res=h[-1]),open('%s/prim_%.3f.pkl'%(d,ph),'wb')); print('primary phi %.3f Kp %.6f res %.1e %.0fs'%(ph,Kp,h[-1],time.time()-t0),flush=True); tg=round(tg+st,6)
    else:
        fine=int(sys.argv[3])
        for a in sys.argv[4:]:
            ph=float(a); s=pickle.load(open('%s/prim_%.3f.pkl'%(d,ph),'rb')); D=DD(**s['spec']); D,c,_,h,ok=solve2f(s['K']/2,square(mk(D,s['c'])),lambda D,a,b:[a,b],[ph,ph],ph,ph,fine); R,x=indicator(D,c); z=D.at(x,np.array([200.,0.8,0.4,-0.4,-200.]),np.full(5,1e-3))[1,0]
            print('phi %.3f K %.6f (primary/2 %.6f) res %.1e %s | R %.3e  odd mode log u at S = inf, .8, .4, -.4, -inf: %s  nb %d %.0fs'%(ph,D.K,s['K']/2,h[-1],ok,R,np.round(z,3),D.nb,time.time()-t0),flush=True); pickle.dump(dict(K=D.K,c=c,M=4.,phi=ph,spec=D.spec,mode=x,R=R,res=h[-1]),open('%s/two_%.3f.pkl'%(d,ph),'wb'))

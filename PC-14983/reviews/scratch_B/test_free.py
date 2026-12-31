"""Free separatrices (3.4): angle at which they leave the disc |z-p|=r0 (|z-q|=r0) compared with the separatrices L_j of p (R_j^q of q) of the double eye
(same field with beta=0), and exit from the big region; several eps."""
import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, multiprocessing as mp
import test_prop3 as T
from model import *
rng=np.random.default_rng(5)
m=Model(c=(-1.,.3,1.5),l=(3.,1.,4.),d=0.05,pert={'P':rng.normal(size=6)*3,'Q':rng.normal(size=9)*3})
def path(f,z0,v,sgn,section,d0,Tm=120.):
    def rhs(t,s):
        a=f(t,s,sgn); n=np.hypot(*a); r=np.hypot(*(s-z0)); return a/n*min(max(r,d0),1.)
    ev=lambda t,s: section(s); ev.terminal=True
    s=solve_ivp(rhs,(0,Tm),z0+d0*v,method='DOP853',rtol=1e-11,atol=1e-14,events=ev); return s.y_events[0][0] if len(s.t_events[0]) else None
def job(eps):
    eT,JD,res=T.solve_T(m); th0=np.zeros(11); th0[8:]=eT
    lp,kp=T.residues(m,th0,'p'); lq,kq=T.residues(m,th0,'q')
    out=[]; r0=0.1
    f0=m.field(th0)
    # double eye: separatrices L_j (left of p), R_j^q (right of q)
    ref={}
    for j in range(3):
        z=np.array([0.,0.]); v=np.array([-1.,-kp[j]]); v/=np.hypot(*v); sg=(-1.,1.,-1.)[j]
        ref[('p',j)]=[path(f0,z,v,sg,lambda s: np.hypot(*(s-z))-r0,1e-5),path(f0,z,v,sg,lambda s:(s[0]-.5)**2+abs(s[1])-12,1e-5)]
        zq=np.array([1.,0.]); v=np.array([1.,kq[j]]); v/=np.hypot(*v); sg=(1.,-1.,1.)[j]
        ref[('q',j)]=[path(f0,zq,v,sg,lambda s: np.hypot(*(s-zq))-r0,1e-5),path(f0,zq,v,sg,lambda s:(s[0]-.5)**2+abs(s[1])-12,1e-5)]
    th,S,J,w,g=T.find_Tprime(m,eps,eps,eT,lp*8,lq*8,-np.array(kp),np.array(kq),verbose=False)
    f=m.field(th)
    who={('p',0):('M','in'),('p',1):('M','out'),('p',2):('S1','in'),('q',0):('S2','out'),('q',1):('Mp','in'),('q',2):('Mp','out')}
    for key,(s,typ) in who.items():
        side,j=key; c0=np.array([0.,0.]) if side=='p' else np.array([1.,0.]); hv=-1. if side=='p' else 1.
        vec=orient(S[s].u if typ=='out' else S[s].s,np.array([hv,0.])); sg=1. if typ=='out' else -1.
        a=path(f,S[s].z,vec,sg,lambda z: np.hypot(*(z-c0))-r0,1e-6*eps); b=path(f,S[s].z,vec,sg,lambda z:(z[0]-.5)**2+abs(z[1])-12,1e-6*eps)
        out.append((key,s+'/'+typ,None if a is None else np.linalg.norm(a-ref[key][0])/r0,None if b is None else np.linalg.norm(b-ref[key][1])))
    return eps,np.abs(g).max(),out
if __name__=='__main__':
    import sys
    for e in [float(sys.argv[1])]:
        eps,gm,out=job(e); print('eps',eps,'max gap %.1e'%gm); print('   ',[(k,s,'angle dev %.1e'%x if x is not None else None,'exit dev %.1e'%y if y is not None else 'STAYS') for k,s,x,y in out],flush=True)

"""Prop 3 (4): with the adapted base point beta_hat_p(alpha) (depends on the quadratic part, i.e. on e), check
   d g^p/d e -> 0 , g^p(w=0) -> 0,  Delta^eps -> Delta(d,e) in C^1 (also d Delta^eps/d w -> 0)."""
import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, multiprocessing as mp
import test_prop3 as T
from model import *
np.set_printoptions(precision=6, suppress=True, linewidth=160)
rng=np.random.default_rng(5)
m=Model(c=(-1.,.3,1.5),l=(3.,1.,4.),d=0.05,pert={'P':rng.normal(size=6)*3,'Q':rng.normal(size=9)*3})
eT,JD,res=T.solve_T(m); L=np.sum(m.l)
def adapted(e,ep,eq):
    th=np.zeros(11); th[8:]=e
    lp,kp=T.residues(m,th,'p'); lq,kq=T.residues(m,th,'q')
    f=m.field(th); hh=1e-3
    Lp=(f(0,np.array([0.,hh]))[0]+f(0,np.array([0.,-hh]))[0])/2/hh**2; Lq=(f(0,np.array([1.,hh]))[0]+f(0,np.array([1.,-hh]))[0])/2/hh**2
    bp,vp=local_triangle(-np.array(kp),lp*Lp,'p',ep); bq,vq=local_triangle(np.array(kq),lq*Lq,'q',eq)
    # unit size: normalise the homogeneous norm: here h1 (h3) fixed = eps, a smooth choice of a point of the branch
    th=np.concatenate([bp,bq,e]); guess={k:v.copy() for k,v in vp.items()}; guess.update({k:v+np.array([1.,0.]) for k,v in vq.items()})
    return gaps(m,th,ep,eq,guess)[0]
def job(a):
    e,ep,eq=a; return adapted(np.array(e),ep,eq)
if __name__=='__main__':
    print('e_T',eT); print('dDelta/de at eps=0:'); print(JD)
    h=1e-4
    for ep in (0.01,0.003,0.001,0.0003):
        args=[(eT,ep,ep)]+[(eT+s*h*np.eye(3)[k],ep,ep) for k in range(3) for s in (1,-1)]
        with mp.get_context('fork').Pool(7) as P: R=P.map(job,args)
        J=np.array([(R[1+2*k]-R[2+2*k])/(2*h) for k in range(3)]).T; J[7]*=-1  # sign convention of the gap along k2 (q-side minus p-side)
        print('eps=%g'%ep,' gaps at w=0:',R[0]); print('   d(g^p)/de, d(g^q)/de : max =',np.abs(J[:6]).max(),'   |dDelta^eps/de-dDelta/de| max =',np.abs(J[6:]-JD).max())

import os
os.environ['OMP_NUM_THREADS']='1'
import sys, numpy as np
import test_prop3 as T
from model import *
if __name__=='__main__':
    for d in (0.05,0.01,0.002):
        rng=np.random.default_rng(5)
        m=Model(c=(-1.,.3,1.5),l=(3.,1.,4.),d=d,pert={'P':rng.normal(size=6)*3,'Q':rng.normal(size=9)*3})
        eT,JD,res=T.solve_T(m); th=np.zeros(11); th[8:]=eT
        lp,kp=T.residues(m,th,'p'); lq,kq=T.residues(m,th,'q')
        thp,S,J,w,g=T.find_Tprime(m,1e-3,1e-3,eT,lp*8,lq*8,-np.array(kp),np.array(kq),verbose=False)
        a={k:np.log(S[k].lam) for k in S}; A1=np.log(16/3); A2=np.log(9/4)
        print('d=%g e_T=%s l^p=%s l^q=%s'%(d,np.round(eT,5),np.round(8*lp,4),np.round(8*lq,4)))
        s1=a['S2']+a['S1']+a['M']; s2=a['S2']+a['S1']+a['Mp']
        print('   sums (3.4): %.5f (A1=%.5f)  %.5f (-A2=%.5f)  ratio %.5f  A1/A2=%.5f  min sing.val %.3f  gap %.1e'%(s1,A1,s2,-A2,s1/abs(s2),A1/A2,np.linalg.svd(J)[1][-1],np.abs(g).max()))

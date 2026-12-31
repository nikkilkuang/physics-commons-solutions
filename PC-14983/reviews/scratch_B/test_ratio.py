import os
os.environ['OMP_NUM_THREADS']='1'
import sys, numpy as np
import test_prop3 as T
from model import *
np.set_printoptions(precision=4, suppress=True, linewidth=170)
if __name__=='__main__':
    rng=np.random.default_rng(5)
    m=Model(c=(-1.,.3,1.5),l=(3.,1.,4.),d=0.05,pert={'P':rng.normal(size=6)*3,'Q':rng.normal(size=9)*3})
    eT,JD,res=T.solve_T(m); th=np.zeros(11); th[8:]=eT
    lp,kp=T.residues(m,th,'p'); lq,kq=T.residues(m,th,'q')
    ep,eq=float(sys.argv[1]),float(sys.argv[2])
    thp,S,J,w,g=T.find_Tprime(m,ep,eq,eT,lp*8,lq*8,-np.array(kp),np.array(kq),verbose=False)
    print('eps',ep,eq,' max gap %.1e'%np.abs(g).max(),' singular values of the 9 gaps:',np.linalg.svd(J)[1])
    print('   max |d Delta/d w^p| %.2e  |d Delta/d w^q| %.2e  |d g^p/d w^q| %.2e |d g^q/d w^p| %.2e'%(np.abs(J[6:,0:3]).max(),np.abs(J[6:,3:6]).max(),np.abs(J[0:3,3:6]).max(),np.abs(J[3:6,0:3]).max()))
    print('   exponents',{k:round(float(S[k].lam),5) for k in S})

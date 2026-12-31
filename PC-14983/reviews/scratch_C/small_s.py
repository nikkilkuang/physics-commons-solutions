import os
os.environ['NUMBA_NUM_THREADS']='1'
import numpy as np
from multiprocessing import Pool
from skel import *; from solve import *; from run1 import analyse
def job(a):
    l,eta,s,X=a
    try:
        S=Skel([-1,0,1],list(l),s,s);sol=Solver(S);kap=.5
        x1=X*np.exp(-eta/l[0]);x2=X*np.exp(-eta/l[1]);y1=X*np.exp(-kap*eta/l[1]);z1=X*np.exp(-kap*eta/l[0])
        t=solve(sol,x1,x2,y1,z1,verbose=False,itmax=40)
        if t is None: return a,'no convergence'
        al,par,V,D,r=t; R=analyse(S,sol,par,V,maxev=26)
        return a,(r,{k:' '.join(ARROWS[int(e[0])][0]+ARROWS[int(e[0])][1] for e in R[k][0][:14]) for k in R})
    except Exception as e: return a,str(e)
if __name__=='__main__':
    jobs=[((2,1,2.2),12,0.05,0.01),((2,1,2.2),12,0.03,0.006),((1.5,1,1.7),12,0.04,0.01)]
    with Pool(3) as p:
        for a,r in p.map(job,jobs): 
            print(a); print('   ',r if isinstance(r,str) else r[0]); 
            if not isinstance(r,str):
                for k in r[1]: print('     ',k,':',r[1][k])

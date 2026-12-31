import os
os.environ['NUMBA_NUM_THREADS']='1'
import numpy as np
from skel import *; from solve import *; from run1 import analyse
def show(l,eta,X=0.05,s=0.15,c=(-1,0,1)):
    S=Skel(list(c),list(l),s,s); sol=Solver(S); kap=0.5
    x1=X*np.exp(-eta/l[0]);x2=X*np.exp(-eta/l[1]);y1=X*np.exp(-kap*eta/l[1]);z1=X*np.exp(-kap*eta/l[0])
    al,par,V,D,r=solve(sol,x1,x2,y1,z1,verbose=False,itmax=30)
    par2,V2,yu,ys=sol.raw(al)
    print('l',l,'eta',eta,'x1..z1',x1,x2,y1,z1,'D(IJ x1), D(I x2), D(I y1), D(IJ z1):',[float('%.3g'%t) for t in D])
    R=analyse(S,sol,par,V,maxev=30)
    for k in R:
        o,f=R[k]
        a=[ARROWS[int(e[0])] for e in o]
        print(k,f.round(2),' '.join('%s%s(%.2e,%.2e)'%(q[0],q[1],e[1]-yu[q],e[1]-ys[q]) for q,e in list(zip(a,o))[:9]))
show((3,1,4),20.); show((2,1,2.2),8.); show((2,1,2.2),14.)

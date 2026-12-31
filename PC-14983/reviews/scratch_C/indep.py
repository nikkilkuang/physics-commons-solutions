# derivatives of (g1,g4,eps,g2,g3) with respect to the gap coordinates b_{S1M},b_{M'S2},b_{I'I},b_{IS2},b_{I'M'} at points of Sigma of explicit fields
import os
os.environ['NUMBA_NUM_THREADS']='1'; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from multiprocessing import Pool
from skel import *; from solve import *
def Gfun(sol,al):
    par,V,yu,ys=sol.raw(al)
    a=('S2',"I'"); b=("I'",'I'); c=('I','S1')
    e_u=sol.image(par,a,yu[a],b)            # W^u(S2) on I'->I
    e_s=sol.image(par,c,ys[c],b,-1.0)       # W^s(S1) backwards on I'->I
    g2=sol.image(par,('M','I'),yu[('M','I')],('I','S2'))-ys[('I','S2')]
    g3=sol.image(par,('S1',"I'"),yu[('S1',"I'")],("I'","M'"))-ys[("I'","M'")]
    G=np.array([yu[('S1','M')]-ys[('S1','M')], yu[("M'",'S2')]-ys[("M'",'S2')], e_u-e_s, g2, g3])
    B=np.array([yu[q]-ys[q] for q in ARROWS])
    return G,B
def job(a):
    l,eta=a
    S=Skel([-1,0,1],list(l),0.15,0.15); sol=Solver(S); X=0.05;kap=0.5
    x1=X*np.exp(-eta/l[0]);x2=X*np.exp(-eta/l[1]);y1=X*np.exp(-kap*eta/l[1]);z1=X*np.exp(-kap*eta/l[0])
    al,par,V,D,r=solve(sol,x1,x2,y1,z1,verbose=False,itmax=30)
    h=min(x2,D[0]*50)*1e-3
    dG=np.zeros((5,15));dB=np.zeros((9,15))
    for j in range(15):
        e=np.zeros(15);e[j]=h
        Gp,Bp=Gfun(sol,al+e);Gm,Bm=Gfun(sol,al-e)
        dG[:,j]=(Gp-Gm)/(2*h);dB[:,j]=(Bp-Bm)/(2*h)
    M=dG @ np.linalg.pinv(dB)      # derivatives with respect to the nine gaps (on the row space of dB)
    idx=[AI[('S1','M')],AI[("M'",'S2')],AI[("I'",'I')],AI[('I','S2')],AI[("I'","M'")]]
    return l,eta,Gfun(sol,al)[0],M[:,idx],np.linalg.matrix_rank(dG,tol=1e-3)
if __name__=='__main__':
    jobs=[(l,e) for l in [(2,1,2.2),(1.5,1,1.7)] for e in (8,10,12)]
    with Pool(6) as p:
        for l,eta,G,M,rk in p.map(job,jobs,chunksize=1):
            print('l',l,'eta',eta,'G at the Sigma point',np.abs(G).max(),' max|M-1| =',np.abs(M-np.eye(5)).max().round(4),' det',np.linalg.det(M).round(3))

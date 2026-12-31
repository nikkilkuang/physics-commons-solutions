# phi(alpha_0) at the computed points of Sigma (explicit fields) compared with A1/A2 : first limit k->infinity of section 5
import os
os.environ['NUMBA_NUM_THREADS']='1'
import numpy as np
from skel import *; from solve import *
for l in [(2,1,2.2),(3,1,4),(1.5,1,1.7)]:
    S=Skel([-1,0,1],list(l),0.15,0.15);sol=Solver(S);J=sol.jac(np.zeros(15))
    A1=np.log(l[2]**2/(l[0]*l[1]));A2=np.log(l[0]**2/(l[1]*l[2])); out=[]
    for eta in ((8,11,14) if l[0]<3 else (11,15,19)):
        X=.05;kap=.5;x1=X*np.exp(-eta/l[0]);x2=X*np.exp(-eta/l[1]);y1=X*np.exp(-kap*eta/l[1]);z1=X*np.exp(-kap*eta/l[0])
        t=solve(sol,x1,x2,y1,z1,J=J,verbose=False,itmax=25)
        if t is None: continue
        al,par,V,D,r=t; a={}
        for n in NAMES:
            w=np.linalg.eigvals(S.jac(V[n],par)).real; a[n]=np.log(-w.min()/w.max())
        out.append((eta,round((a['S1']+a['S2']+a['M'])/abs(a['S1']+a['S2']+a["M'"]),4)))
    print('l',l,'A1/A2=%.4f'%(A1/A2),' (eta, phi(alpha_eta)):',out)

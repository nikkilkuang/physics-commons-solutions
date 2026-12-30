# Proposition 7.2 for two holes: sup w^{-nu}|u| / eps_m, eps_m=D r1^{1-nu}, nu=-1/10, from the nonlinear solution (values at quadrature points)
import sys,numpy as np,math
from sem2 import *
m=float(sys.argv[1])
for sp in (0.5,1.0,2.0):
    P=Par(m,sp,r1=min(m**.5,.2*(m/4)**(1/3)*min(sp,1.))); pr=Prob(P,7); u,lam,mx,nd=pr.nonlinear(it=12,tol=1e-10); U=pr.M.C@u; sup=0; where=0
    for e,(W1,W0,T,E,th,N,uu,dof,Pq) in enumerate(pr.dat):
        a=Pq[:,0]@U[dof].reshape(-1,5); xq,zq=pr.M.Q[e][0],pr.M.Q[e][1]; w=np.minimum(1,m+np.hypot(xq,zq)); v=w**.1*np.sqrt((a**2*np.array([1,1,1,2,1])).sum(1)); k=v.argmax()
        if v[k]>sup: sup=v[k]; where=w[k]
    print('m=%.0e s=%.1f r1=m^.5: %s  sup w^-nu|u|/eps_m = %.3f at w/r1=%.2f, w/D=%.3f;  lambda c*/(16 pi D)-(s-s^-2) = %+.1e'%(m,sp,abs(P.r1-m**.5)<1e-15,sup/(P.D*P.r1**1.1),where/P.r1,where/P.D,lam*pr.cst/(16*math.pi*P.D)-(sp-sp**-2)),flush=True)

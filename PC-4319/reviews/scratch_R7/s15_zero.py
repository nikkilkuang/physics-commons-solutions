# Two holes: find s_m with lambda(m,s_m)=0, then test A_c + sum A_a/(4m) = 3 int N dmu_h (not imposed), and max N.
import sys,time,numpy as np,math
from sem2 import *
m=float(sys.argv[1]); p=int(sys.argv[2])
def run(sp):
    P=Par(m,sp); pr=Prob(P,p); u,lam,mx,nd=pr.nonlinear(it=15,tol=1e-11); return pr,u,lam*pr.cst/(16*math.pi*P.D),mx
s0,s1=1.0,0.98; f0=run(s0)[2]; f1=run(s1)[2]
for k in range(6):
    s2=s1-f1*(s1-s0)/(f1-f0); pr,u,f2,mx=run(s2); s0,f0,s1,f1=s1,f1,s2,f2
    if abs(f2)<1e-10: break
U=(pr.M.C@u).reshape(-1,5); P=pr.P; M=pr.M; xn=M.xn; p1=len(xn); w=2/((p1-1)*p1*np.polynomial.legendre.legval(xn,np.eye(p1)[-1])**2)
volN=0; volN0=0
for (W1,W0,T,E,th,N,uu,dof,Pq) in pr.dat:
    a=np.einsum('qi,ic->qc',Pq[:,0],U.ravel()[dof].reshape(-1,5)); det=(1+a[:,0])*((1+a[:,1])*(1+a[:,2])-a[:,3]**2)*(1+a[:,4]); volN+=(W0*np.sqrt(det)).sum(); volN0+=W0.sum()
def area(which):
    A=0; A0=0
    for e in range(len(M.el)):
        X,Z=M.el[e]; r=np.hypot(X,Z); R=np.hypot(X,Z+P.R)
        for line in (0,-1):
            sel=(np.abs(r[line]/(P.mu/2)-1)<1e-6).all() if which=='h' else (np.abs(R[line]/2-1)<1e-6).all()
            if not sel: continue
            x,z=X[line],Z[line]; L,D=lagr(xn,xn); dx,dz=D@x,D@z; ds=np.hypot(dx,dz); tx,tz=dx/ds,dz/ds
            ids=M.ids[e].reshape(p1,p1)[line]; a=U[ids]
            u4=(P.A*(1+P.mu/(2*r[line]))**4*P.A) if which=='h' else np.full(p1,.25)
            ktt=a[:,1]*tx**2+a[:,2]*tz**2+2*a[:,3]*tx*tz
            A+=(w*u4*np.sqrt((1+ktt)*(1+a[:,4]))*x*ds).sum()*2*math.pi; A0+=(w*u4*x*ds).sum()*2*math.pi
    return A,A0
Ah,Ah0=area('h'); Ac,Ac0=area('c'); Ac*=2; Ac0*=2; I=3*volN*2*math.pi*2
print('m=%.0e p=%d: s_m=%.7f, c*lam/(16 pi D)=%.1e, max|u|=%.2e; A_c/4pi=%.8f, A_a/(16 pi m^2)=%.8f; A_c+2A_a/(4m)=%.9f, 3 int N=%.9f, rel.diff=%.2e'%(m,p,s1,f1,mx,Ac/4/math.pi,Ah/16/math.pi/m**2,Ac+2*Ah/4/m,I,(Ac+2*Ah/4/m)/I-1),flush=True)

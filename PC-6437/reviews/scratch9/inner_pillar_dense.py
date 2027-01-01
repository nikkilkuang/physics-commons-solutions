# dense re-check of the inner pillar (s=0.001, r0=1.1) and of the pieces of a body with H>0 everywhere (ellipsoid + walls + inner pillar)
import numpy as np
src=open('inner_pillar2.py').read().split("th=np.linspace(0,2*np.pi,241)")[0]
exec(src)
from scipy.integrate import solve_ivp
class O: pass
def dense(s,r0,n=6000):
    a=s*0.45
    for it in range(6):
        def zn(B):
            sol,_,_=run(s,r0,B,C=8.0,a_guess=a); return sol.y[1][-1] if sol.t_events[0].size else 1.0
        Bs=np.linspace(0.02,0.999,40); vals=[zn(b) for b in Bs]
        k=[i for i in range(len(Bs)-1) if vals[i]*vals[i+1]<0]; B=brentq(zn,Bs[k[0]],Bs[k[0]+1],xtol=1e-15)
        sol,h,rhs=run(s,r0,B,8.0,a); a=sol.y[0][-1]
    T=sol.t[-1]
    # nodes clustered (geometrically) at the neck
    tt=np.unique(np.concatenate([np.linspace(0,T,n//2),T-np.geomspace(a*1e-4,T*0.999,n//2),[T]]))
    w,wr=wfun(r0); y0=[r0,s*w,np.arctan(s*wr/(1+r0*r0))]
    sd=solve_ivp(rhs,[0,T],y0,method='DOP853',rtol=1e-12,atol=1e-16,t_eval=tt,max_step=0.02)
    return sd,h,rhs,B,a
th=np.linspace(0,2*np.pi,361)
for s in (0.003,0.001,0.0001):
    sd,h,rhs,B,a=dense(s,1.1)
    # process in chunks
    mins=[];rs=sd.y[0]
    class Q: pass
    H=[]
    for i in range(0,sd.y.shape[1],800):
        q=Q(); q.y=sd.y[:,i:i+800]
        if i>0:   # orientation is fixed by the first (outer) column; keep one outer node
            q.y=np.hstack([sd.y[:,:1],q.y]); H.append(exactH(q,rhs,th)[1:])
        else: H.append(exactH(q,rhs,th))
    H=np.vstack(H)
    print('s=%g beta=%.4f a=%.4e nodes=%d  min H/s=%.4f (at r=%.4f)  min over r<100a of H=%.4f  z monotone: %s, r monotone: %s, z>=0: %s'%(s,B,a,H.shape[0],H.min()/s,rs[H.min(1).argmin()],H[rs<100*a].min(),(np.diff(sd.y[1])<=1e-15).all() or 'no (w has its max inside)',(np.diff(rs)<=0).all(),(sd.y[1]>=-1e-12).all()))
# ellipsoid x^2+y^2+(4/3)z^2=R^2 : convex, H>0; walls: L w>0 up to r^2=2.6
R2=7/3*(1+7/9)**2; A=np.sqrt(R2); Cz=np.sqrt(R2*3/4)
x=np.linspace(-1,1,2001); z=Cz*x; rho=A*np.sqrt(1-x**2)
# spheroid with semi axes A,A,Cz : H = kappa1+kappa2
q=np.sqrt(rho**2/A**4+z**2/Cz**4); k_mer=1/(A**2*Cz**2*q**3); k_par=1/(A**2*q)
print('ellipsoid: min H = %.4f'%(k_mer+k_par).min())
r2=np.linspace(0,2.9,5000); c=(1-r2)/(1+r2)
print('min of L w for r^2<=2.9: %.4f'%(4/(1+r2)**4*(-18*c**4+100*c**3/3-16*c**2/9-20*c+74/9)).min())

#!/usr/bin/env python3
"""Check B5 (numerics): l=2 Regge-Wheeler equation on Schwarzschild (M=1) with slowly decaying Cauchy data
   Psi(0,r)=A r^{1-z}, Psi_t(0,r)=B r^{-z}  for large r  (metric perturbation ~ r^{-z}, z = z0 in the text),
second-order diamond scheme on a characteristic grid, Cauchy slice t=0.  Prediction from conservation of the ingoing (Psi_0) coefficient
through scri^+ and the flat regular solution:
   Psi(t,r) -> c_z r^3 t^{-2-z},  c_z = [ (3-z)(z^2-1) A + z(z-2) B ]/15   (all 1<z<3; for z=2 only A contributes).
(r^3 is the exact static solution regular at the horizon.)
Optional 6th argument J (Section 10, logarithms): data A r^{1-z}(log r)^J, B r^{-z}(log r)^J = (-d/dz)^J of the power data, hence by linearity
   Psi -> (-d/dz)^J [c_z t^{-2-z}] r^3 = r^3 t^{-2-z} sum_i binom(J,i) (-1)^i c_z^(i) (log t)^(J-i) .
Values z>=3 may also be given: then the run tests the LINEAR prediction (analytic continuation of c_z), for which the text proves nothing in the nonlinear case.
usage: check_B5_rw_evolution.py z A B h tmax [J]"""
import numpy as np, numba as nb, sys, time
from scipy.special import lambertw
from math import comb
def rofx(x):            # x = r + 2 log(r/2-1),  M=1
    x=np.asarray(x,dtype=float); w=x/2-1
    out=np.empty_like(x)
    m=w<300
    out[m]=2*(1+np.real(lambertw(np.exp(w[m]))))
    y=w[~m]; L=y-np.log(y)
    for _ in range(50): L=y-np.log(L)
    out[~m]=2*(1+L); return out
@nb.njit(fastmath=False)
def evolve(p0,p1,V,h,nsteps,iobs,nobs_every):
    """p0,p1: Psi on two successive time slices (spacing h in t and x=r*); returns samples of Psi at grid indices iobs"""
    n=len(p0); nout=nsteps//nobs_every+1
    out=np.zeros((nout,len(iobs))); tt=np.zeros(nout); k=0
    a=p0.copy(); b=p1.copy(); c=np.zeros(n)
    c2=h*h/2.0
    for s in range(1,nsteps+1):
        lo=1; hi=n-1-s if n-1-s>1 else 1
        for i in range(lo,hi):
            # Psi_N = (Psi_W+Psi_E)(1 - h^2 V/2) - Psi_S   (V at the centre column)
            c[i]=(b[i-1]+b[i+1])*(1.0-c2*V[i])-a[i]
        c[0]=b[1]                      # purely ingoing at the inner edge (V negligible there)
        a,b,c=b,c,a
        if s%nobs_every==0:
            for j in range(len(iobs)): out[k,j]=b[iobs[j]]
            tt[k]=(s+1)*h; k+=1
    return tt[:k],out[:k]
def run(z,A,B,h,tmax,J=0,xmin=-120.0,robs=(4.0,10.0,20.0)):
    xobs=[r+2*np.log(r/2-1) for r in robs]
    xmax=tmax+max(xobs)+5
    n=int(round((xmax-xmin)/h))+1; x=xmin+h*np.arange(n); r=rofx(x); f=1-2/r
    V=f*(6/r**2-6/r**3)
    cut=np.where(r>6,1-np.exp(-np.clip((r-6)/4,0,50)**4),0.0)      # data supported in r>6, smooth
    lg=np.log(r)**J if J else 1.0
    P0=A*r**(1-z)*cut*lg; Q0=B*r**(-z)*cut*lg
    P0xx=np.zeros(n); P0xx[1:-1]=(P0[2:]-2*P0[1:-1]+P0[:-2])/h**2
    Q0xx=np.zeros(n); Q0xx[1:-1]=(Q0[2:]-2*Q0[1:-1]+Q0[:-2])/h**2
    P1=P0+h*Q0+h**2/2*(P0xx-V*P0)+h**3/6*(Q0xx-V*Q0)
    iobs=np.array([int(round((xo-xmin)/h)) for xo in xobs]); rr=r[iobs]
    nst=int(tmax/h); every=max(1,int(round(tmax/400/h)))
    tt,out=evolve(P0,P1,V,h,nst,iobs,every)
    p=np.polynomial.Polynomial([-3*A,A-2*B,3*A+B,-A])/15          # c_z = [(3-z)(z^2-1)A + z(z-2)B]/15 as a polynomial in z
    cz=[float(p.deriv(i)(z)) if i else float(p(z)) for i in range(J+1)]
    return tt,out,rr,cz
def predicted(z,cz,t): J=len(cz)-1; return t**(-2-z)*sum(comb(J,i)*(-1)**i*cz[i]*np.log(t)**(J-i) for i in range(J+1))
if __name__=="__main__":
    z=float(sys.argv[1]); A=float(sys.argv[2]); B=float(sys.argv[3]); h=float(sys.argv[4]); tmax=float(sys.argv[5]); J=int(sys.argv[6]) if len(sys.argv)>6 else 0
    t0=time.time(); tt,out,rr,cz=run(z,A,B,h,tmax,J)
    print("z=%g A=%g B=%g J=%d h=%g tmax=%g  predicted c_z=%.6e, predicted rate t^-%.3f (log t)^%d   (%.1fs)"%(z,A,B,J,h,tmax,cz[0],2+z,J,time.time()-t0))
    dev=[]
    for frac in (0.1,0.2,0.4,0.7,0.999):
        i=int(frac*len(tt)); t=tt[i]
        i0=max(i-8,0); lpi=[np.log(abs(out[i,j]/out[i0,j]))/np.log(tt[i]/tt[i0]) for j in range(len(rr))]
        ratio=[out[i,j]/(rr[j]**3*predicted(z,cz,t)) for j in range(len(rr))]
        print("  t=%7.0f  ratio Psi/(predicted leading term) at r=%s : %s   local power: %s"%(t,",".join("%.3g"%q for q in rr)," ".join("%.4f"%q for q in ratio)," ".join("%.3f"%q for q in lpi)))
        dev.append(abs(ratio[1]-1)*t)
    # deviation from the predicted absolute amplitude must fall like 1/t (dev = t*|ratio-1| bounded); times >2000 are round-off limited for z>=2.5
    # with logarithms the relative correction is (a+b/log t+...)/t, so dev is only slowly varying
    ok=all(d<220 for d in dev[:3]) and (max(dev[:3])<(1.35 if J else 1.15)*min(dev[:3]) or max(dev[:3])<1)
    print("t*|ratio-1| at r=10, t=410,810,1610: %s   %s"%(" ".join("%.2f"%d for d in dev[:3]),"OK" if ok else "FAIL")); sys.exit(0 if ok else 1)

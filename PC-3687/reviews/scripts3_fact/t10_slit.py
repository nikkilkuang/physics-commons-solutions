"""M_II on the slit disc O={0<|tau|<rho} minus (-rho,0]: hypotheses of (A_O) there.  All zeros with |s|<R at t=-1/2+tau, tau on an arc |tau|=r, -pi<arg<pi, are followed;
(1) none of them is singular on the arc and the number of zeros in |s|<R is (finite-limit zeros)+(solutions of (5.4) with lambda=log tau+2 pi i j, principal log): the j-family is single-valued on the slit disc;
(2) going once around -1/2 shifts j by one (so (C_O) fails if -1/2 in O), while the finite-limit zeros return to themselves."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import cmath
from multiprocessing import Pool
from mylib import *
import t3_dichotomy as T3
def zeta(tau, lam):
    t = acb(fmpq(-1,2))+tau; bt=beta(t); ft=(f_fun(t)-f_mhalf())/(100*tau); c=((acb.pi()*acb(1).exp()).sqrt()/(25*bt)).log(); z=(-lam+c)/2
    for _ in range(300):
        s=-z*z; V=(1-s).gamma()*(1-t).gamma()*(1-s-t).rgamma(); K0=(s+HALF())*(V+beta(s)/4+bt/4)+ft
        zn=(-lam+(-f_fun(s)*(2*z).exp()/(100*K0)).log())/2; zn=acb(zn.real.mid(),zn.imag.mid()); d=abs(complex(zn-z)); z=(z+zn)/2 if d>1e-3 else zn; z=acb(z.real.mid(),z.imag.mid())
        if d<1e-35: break
    return z
def job(a):
    r,phi,Z0,R=a; setprec(330); tau=acb(r*math.cos(phi),r*math.sin(phi)); lam=acb(math.log(r),phi); F=NII_t(acb(fmpq(-1,2))+tau)
    n=round(winding(F,[R*cmath.exp(2j*math.pi*(i+0.37)/200) for i in range(200)])); cur=[complex(newton(F,acb(z),maxstep=0.2)) for z in Z0]; J=[]
    for j in range(-6,7):
        z=zeta(tau,lam+2*acb.pi()*acb(0,1)*j)
        if complex(z).real<1: continue
        s=complex(-z*z)
        if abs(s)<R: J.append((j,complex(newton(F,acb(s),maxstep=0.3)),abs(complex(F(-z*z)/ (F(-z*z+acb(1e-3))-F(-z*z)))*1e-3)))
    return phi,n,len(cur),J,max(abs(x-y) for x,y in zip(cur,Z0))
if __name__=="__main__":
    R=50.3
    with Pool(6) as p:
        _,n0,Z0,_=p.map(T3.tzero,[R])[0]
        for r in (1e-3,1e-5):
            print("|tau|=%g, |s|<%g: tau=0 has %d zeros"%(r,R,n0))
            S=p.map(job,[(r,phi,Z0,R) for phi in (-3.141,-2.2,-1.1,0.0,1.1,2.2,3.141)],chunksize=1)
            for phi,n,m,J,d in S: print("   arg tau=%+.3f: %d zeros = %d + %d: %s; j-family: %s; finite-limit zeros moved by <= %.1e"%(phi,n,m,len(J),n==m+len(J),["%d: %.2f%+.2fi"%(j,s.real,s.imag) for j,s,_ in J],d))

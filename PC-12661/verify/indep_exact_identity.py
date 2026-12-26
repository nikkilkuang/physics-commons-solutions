"""The exact identity behind Proposition 3.1 with nothing dropped, on spherical data.  Written by an independent reviewer (AI agent) of solution.md; the author only merged files, fixed the number of samples and added pass criteria.
Maximal slices K=P/r^3(3nn-g) of Reissner-Nordstroem space-times (m=1), arbitrary lapse N(r), arbitrary gauge parameters c, kappa (also with
kappa*T larger than |theta_+|), slope S(R) up to 0.5: f from (3.5), rhobar from (2.7), then every term of (2.8)+(2.4)+3.3 is integrated.
The sum divided by 16 pi must be m=1.      usage: python3 indep_exact_identity.py      Runtime: about 6 s."""
import numpy as np
from scipy.integrate import solve_ivp, quad
def run(m,Q,P,r0,R,SR,Nf,dNf,c,kap):
    F=lambda r:1-2*m/r+Q*Q/r**2+P*P/r**4
    def rhs(r,y):
        lS,f,ls=y; S=np.exp(lS); CS=np.sqrt(1+S*S); k=c/(c+S*S); N=Nf(r); sF=np.sqrt(F(r)); mS=(1-k)*CS/S
        return [-(2*sF/r-mS*2*P/r**3+CS/S*kap*f)/(k*sF)-dNf(r)/N,-S/(N*sF),CS/(sF*r)]
    sol=solve_ivp(rhs,[R,r0],[np.log(SR),0,0],rtol=1e-12,atol=1e-13,method='DOP853',dense_output=True)
    if not sol.success: return None
    ex=lambda r: np.log(r)-quad(lambda t:(1/np.sqrt(F(t))-1)/t,r,np.inf,epsabs=1e-13,epsrel=1e-12,limit=400)[0]
    lsR=ex(R); s0=np.exp(sol.sol(r0)[2]+lsR); T=sol.sol(r0)[1]
    def dens(r):
        lS,f,ls=sol.sol(r); S=np.exp(lS); CS=np.sqrt(1+S*S); tau=S/CS; k=c/(c+S*S); N=Nf(r); sF=np.sqrt(F(r)); V=N*CS
        s=np.exp(ls+lsR); q=s0*s0/s; Y=(s+q)/r; Up=(s-q)/(s+q)*CS/(sF*r)-1/r
        dlS=rhs(r,[lS,f,ls])[0]; L1=-sF*dlS; p1=-sF*dNf(r)/N; X1=-sF*Up-p1
        x=tau*(L1+p1)-2*P/r**3; Ek=kap*f
        # h22=h33=N/CS * f22, f22 = <grad f, grad log r> = f_1 e1(log r) = -(S/N) sF/r
        u=2*(tau*(-sF/r)+P/r**3)
        gauge=k*x+u-Ek
        QK=x*x+u*u/2-(x+u)**2
        B=2*Q*Q/r**4+QK-2*tau*X1*u+2*Ek*((1-k)*x+Ek)+2*kap*S*S/V+2*tau*Ek*X1
        vol=4*np.pi*r*r/sF
        return (2*F(r)*Up**2/CS*Y+Y/N*V*B)*vol, gauge
    x,w=np.polynomial.legendre.leggauss(14); pts=r0*(R/r0)**np.linspace(0,1,61); I=0; gmax=0
    for i in range(60):
        rr=0.5*(pts[i+1]-pts[i])*x+0.5*(pts[i+1]+pts[i]); d=[dens(t) for t in rr]; I+=0.5*(pts[i+1]-pts[i])*np.dot(w,[a[0] for a in d]); gmax=max(gmax,max(abs(a[1]) for a in d))
    def out(r):
        s=np.exp(ex(r)); q=s0*s0/s; Y=(s+q)/r; sF=np.sqrt(F(r)); Up=(s-q)/(s+q)/(sF*r)-1/r
        return Y*4*np.pi*r*r/sF*(2*F(r)*Up**2+2*Q*Q/r**4+6*P*P/r**6)
    x2,w2=np.polynomial.legendre.leggauss(24); t=0.5/R*(x2+1); O=np.dot(w2,[out(1/tt)/tt**2 for tt in t])*0.5/R
    lS=sol.sol(r0)[0]; S=np.exp(lS); CS=np.sqrt(1+S*S); N=Nf(r0); H=2*np.sqrt(F(r0))/r0; th=H-2*P/r0**3; Y0=2*s0/r0
    bS=-2*Y0/N*((N*CS-N*S)*H+N*S*(th+kap*T))*4*np.pi*r0**2
    SRr=np.exp(sol.sol(R)[0]); HR=2*np.sqrt(F(R))/R; YR=(np.exp(lsR)+s0**2/np.exp(lsR))/R
    bR=2*YR*(HR*(np.sqrt(1+SRr**2)-1)-SRr*2*P/R**3)*4*np.pi*R*R
    return T,(I+O+bS+bR+4*np.pi**2*2*s0)/(16*np.pi),gmax,kap*T,th
def Nrand(rng):
    a,b,w,d=rng.uniform(.05,1),rng.uniform(0,2),rng.uniform(.3,3),rng.uniform(1.5,6)
    return (lambda r:a+b*np.sin(w*r)**2*np.exp(-r/d)),(lambda r:b*np.exp(-r/d)*(w*np.sin(2*w*r)-np.sin(w*r)**2/d))
if __name__=="__main__":
    ok=True; n=0
    for case,rng in (('small slope at R',np.random.default_rng(8)),('large slope at R',np.random.default_rng(77))):
        k=0
        while k<(23 if case[0]=='s' else 8):
            big=case[0]=='l'; Q=rng.uniform(0,.95); rp=1+np.sqrt(1-Q*Q); r0=rng.uniform(.8 if big else .75,1.0)*rp
            P=r0**2*np.sqrt(max(-(1-2/r0+Q*Q/r0**2),0)+rng.uniform(.1,.6)**2); R=r0*rng.uniform(1.3,1.9) if big else rng.uniform(8,30)
            Nf,dNf=Nrand(rng); c=rng.uniform(1,1.1); kap=rng.choice([0,.05,.2] if big else [.003,.01,.03]); SR=rng.uniform(.1,.5) if big else 10**rng.uniform(-4.5,-3)
            rr=np.linspace(r0,30,3000)
            if np.min(1-2/rr+Q*Q/rr**2+P*P/rr**4)<1e-3: continue
            res=run(1.,Q,P,r0,R,SR,Nf,dNf,c,kap)
            if res is None: continue
            k+=1; n+=1; ok&=abs(res[1]-1)<1e-7 and res[2]<1e-12
            print("Q=%.2f r0=%.2f P=%.2f R=%.1f S(R)=%.1e c=%.3f kappa=%.3f: T=%.3f kappa*T=%.3f theta_+=%.3f H=%.3f gauge residual %.0e  m-1= %.1e"%(Q,r0,P,R,SR,c,kap,res[0],res[3],res[4],res[4]+2*P/r0**3,res[2],res[1]-1))
    print(n,'cases:','ALL PASSED' if ok else 'FAILED')

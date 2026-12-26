# (written by an AI reviewer of Part II)
# Spherically symmetric coupled system on the slice (0.2) of extreme RN (m=Q exactly, theta_+=0, H_Sigma=2P/Q^3>0), N=Y (no clamp), kappa=0.
# Unknown S(r), psi(r) with rhobar=psi(r) sin(theta).  Checks (11.5) incl. 2P=4 pi^2 varrho, and Prop 11.4 in the one-slit case.
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
Q=1.0;P=1.0;c=1.02;Rb=40.0
F=lambda r: np.sqrt((1-Q/r)**2+P**2/r**4)
lr=quad(lambda u:(1/F(1/u)-1)/u,0,1/Rb,epsabs=1e-13)[0]   # int_R^inf (1/F-1) dr/r
ri=Rb*np.exp(-lr)                                         # isotropic radius normalised r_i ~ r - const ; r_i/r->1
def run(S0,vr,dense=False):
    # variables: S, y=x-x0, f-int, energy integrals ; psi=vr cosh y
    def rhs(r,v):
        S,y=v[0],v[1]; CS=np.sqrt(1+S*S); Fr=F(r); psi=vr*np.cosh(y); dy=CS/(Fr*r); NpN=np.tanh(y)*dy-1/r; N=psi/r
        dS=-2*S/r-2*S**3/(c*r)+2*P*CS*S*S/(c*Fr*r**3)-S*NpN
        W=np.sqrt(1+S*S/c)
        Ux=NpN/dy; on=1.0
        return [dS,dy,S/(N*Fr),4*np.pi*psi*Ux**2*dy,8*np.pi*Q**2*psi/r**2*dy]
    return solve_ivp(rhs,(Q,Rb),[S0,0,0,0,0],method='LSODA',rtol=1e-11,atol=1e-13,dense_output=dense)
def norm(lv,S0):
    s=run(S0,np.exp(lv)); return lv+s.y[1,-1]-np.log(2*ri)
H=2*P/Q**3
print("   T      varrho   int_sig rb H+ dl   X_0 (T-1<f<T)   E       (11.5): 16 pi m   lower bound     defect    defect without 2P")
rec=[]
for S0 in (0.5,2,5,10,20,40,80,160):
    a,b=np.log(1e-7),np.log(2*ri); 
    lv=brentq(norm,a,b,args=(S0,),xtol=1e-12); vr=np.exp(lv); s=run(S0,vr,True); T=s.y[2,-1]
    E=s.y[3,-1];M=s.y[4,-1]; S_R=s.y[0,-1]; psiR=vr*np.cosh(s.y[1,-1])
    # outside R: f=0
    def out(r,v):
        y=v[0];Fr=F(r);psi=vr*np.cosh(y);dy=1/(Fr*r);NpN=np.tanh(y)*dy-1/r; return [dy,4*np.pi*psi*(NpN/dy)**2*dy,8*np.pi*Q**2*psi/r**2*dy]
    o=solve_ivp(out,(Rb,4e6),[s.y[1,-1],0,0],method='LSODA',rtol=1e-11,atol=1e-14); E+=o.y[1,-1]; M+=o.y[2,-1]+8*np.pi*Q**2/4e6
    I=2*vr*H*Q                                # int rhobar H dl = varrho H Q int sin
    # err_R exactly: 2 int e^U [H_R(C_S-1)+S tr K] dA, negative part
    CSR=np.sqrt(1+S_R**2); err=2*(psiR/Rb)*(2*F(Rb)/Rb*(CSR-1)-S_R*2*P/Rb**3)*4*np.pi*Rb**2
    low=2*E+M+4*np.pi**2*vr-4*np.pi*I+min(err,0)
    # X_0 with theta=1 : int S^2/(N W) dA_q over T-1<f<T, times pi (theta-integral of r dtheta)
    rr=np.concatenate([Q+np.geomspace(1e-9,Rb-Q,60001)]); v=s.sol(rr); fi=v[2]; mk=fi<1.0
    S=v[0];Nn=vr*np.cosh(v[1])/rr; W=np.sqrt(1+S*S/c); g=np.where(mk,S*S/(Nn*W)*np.pi*rr/F(rr),0); X0=np.sum((g[1:]+g[:-1])/2*np.diff(rr))
    print("%8.3f %9.5f %12.5f %14.4f %12.5f %14.6f %14.6f %11.3e %12.3e"%(T,vr,I,X0,E,16*np.pi*Q,low,16*np.pi*Q-low,16*np.pi*Q-low+4*np.pi**2*vr)); rec.append((T,I,X0,low))
rec=np.array(rec); ok=(np.diff(rec[:,1])<0).all() and rec[-1,1]<.03 and rec[:,2].max()<3.2 and (np.diff(rec[:,3])>0).all() and rec[:,3].max()<16*np.pi*Q      # (pass criterion added by the author)
print("ALL PASSED" if ok else "FAIL")

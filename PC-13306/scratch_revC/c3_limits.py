# Limits (3.13a,b,c) for rough graphs: slopes that are genuinely 1/2-Hoelder on all scales (borderline for f''\in L^2),
# relative slope ~ delta^(1/3) at the moving point, gap delta there. r=0.5.
import os
os.environ.setdefault("OMP_NUM_THREADS","4")
import numpy as np
from numpy.polynomial.legendre import leggauss
gx,gw=leggauss(12)
r=0.5; sig=np.array([-1.,1.])
R0=2.0
# psi' for a C^infty bump psi (asymmetric)
def psi(X):
    y=X/R0; out=np.zeros_like(X); m=np.abs(y)<1
    out[m]=np.exp(-1/(1-y[m]**2))*(1+0.4*X[m]); return out
def dpsi(X):
    y=X/R0; out=np.zeros_like(X); m=np.abs(y)<1
    e=np.exp(-1/(1-y[m]**2)); out[m]=e*0.4+e*(1+0.4*X[m])*(-2*y[m]/(1-y[m]**2)**2)/R0; return out
Xg=[];Wg=[]
for a,b in zip(np.linspace(-R0,R0,9)[:-1],np.linspace(-R0,R0,9)[1:]):
    Xg.append(.5*(b-a)*gx+.5*(a+b)); Wg.append(.5*(b-a)*gw)
Xg=np.concatenate(Xg);Wg=np.concatenate(Wg)
# rough slopes: s_k(x)=A_k * sum over dyadic scales of 2^{-m/2} * osc(2^m x)
rng=np.random.default_rng(3)
Mm=45
ph=rng.uniform(0,2*np.pi,(2,Mm)); amp=rng.uniform(0.5,1,(2,Mm))*np.array([[0.05],[0.06]])
def slope_raw(k,x):
    t=0
    for m in range(Mm): t=t+amp[k,m]*2.0**(-m/2)*np.sin(2.0**m*x+ph[k,m])
    return t
def prim_raw(k,x):
    t=0
    for m in range(Mm): t=t-amp[k,m]*2.0**(-1.5*m)*np.cos(2.0**m*x+ph[k,m])
    return t
class G:
    def __init__(s,delta,rel):
        s.d=delta
        s.s0=[slope_raw(k,0.0) for k in (0,1)]; s.p0=[prim_raw(k,0.0) for k in (0,1)]
        s.rel=rel*delta**(1/3)
    def Fp(s,k,X):   # slope of graph k at x=delta X (c=0), normalised: slope1(0)=0, slope2(0)=rel*delta^{1/3}
        return slope_raw(k,s.d*X)-s.s0[k]+(s.rel if k==1 else 0)
    def F(s,k,X):
        x=s.d*X
        return (prim_raw(k,x)-s.p0[k]-s.s0[k]*x+(s.rel*x if k==1 else 0))/s.d+(1.0 if k==1 else 0.0)
def grid(X,L):
    n=[];w=[]
    for sg,Lx in ((1,L-X),(-1,L+X)):
        ed=[0.0];h=1e-6
        while h<Lx: ed.append(h); h*=1.8
        ed.append(Lx)
        # refine so that scales up to delta are resolved: ok since function smooth on scale of delta^{-1}2^{-m}
        for a,b in zip(ed[:-1],ed[1:]):
            n.append(X+sg*(.5*(b-a)*gx+.5*(a+b))); w.append(.5*(b-a)*gw)
    return np.concatenate(n),np.concatenate(w)
def run(al,th,delta,rel):
    K=lambda X,Y:(X*X+Y*Y)**(-al); KY=lambda X,Y:-2*al*Y*(X*X+Y*Y)**(-al-1)
    g=G(delta,rel); L=r/delta
    Q=np.zeros((2,2)); Qabs=np.zeros((2,2)); Lam=np.zeros((2,len(Xg)))
    dp=dpsi(Xg)
    n0,w0=grid(0.0,L); base=[np.sum(0*w0),0]
    F0=[g.F(k,n0) for k in (0,1)]
    for j,X in enumerate(Xg):
        n,w=grid(X,L)
        Fk=[g.F(k,n) for k in (0,1)]; Fpk=[g.Fp(k,n) for k in (0,1)]
        for i in (0,1):
            Fi=g.F(i,np.array([X]))[0]; Fip=g.Fp(i,np.array([X]))[0]
            for k in (0,1):
                q=delta**-0.5*np.sum(w*KY(X-n,Fi-Fk[k])*(Fpk[k]-Fip)**2)
                Q[i,k]+=Wg[j]*dp[j]*q; Qabs[i,k]=max(Qabs[i,k],abs(q))
                # Lambda: difference of two divergent-in-L sums, use same dyadic grids
                Lam[i,j]+=sig[k]*th[k]*(np.sum(w*K(X-n,Fi-Fk[k]))-np.sum(w0*K(n0,0.0-F0[k])))
    return Q,Qabs,Lam
from scipy.integrate import quad
for al in (0.05,0.1,1/6):
    a=2*(quad(lambda X:X**(-2*al)-(X*X+1)**(-al),0,1)[0]+quad(lambda X:X**(-2*al)-(X*X+1)**(-al),1,np.inf)[0])
    th=(1.3,0.7)
    print("alpha",round(al,4)," target lambda1=0, lambda2=",(th[0]+th[1])*a)
    for delta in (1e-2,1e-4,1e-6,1e-8,1e-10):
        Q,Qa,Lam=run(al,th,delta,1.0)
        print(flush=True,end="");print(f"  delta={delta:.0e} |int psi' Q_ik|={np.abs(Q).round(5).tolist()}  sup|Q_ik| (no zero mean)={Qa.round(3).tolist()}  sup|Lam1|={np.abs(Lam[0]).max():.4f} sup|Lam2-l2|={np.abs(Lam[1]-(th[0]+th[1])*a).max():.4f}")

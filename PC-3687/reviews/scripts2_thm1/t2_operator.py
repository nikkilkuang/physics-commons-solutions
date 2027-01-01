"""2.3: identities (2.6), (2.8); C_{jk} = 2^{-|j-k|} - 2^{-(j+k)} (my own closed form of (3/4)L^{-1});
   zeros of N_I(.,t) (Arb, sign changes + bisection) against eigenvalues of the truncated pencil; speed bound (2.9)."""
import numpy as np, scipy.linalg as sl, time, random
from mylib import *
t0=time.time()
setprec(300)
K=230
half=acb(1)/2
def psi(s,t,K):
    out=[]; poch=acb(1); p2=half
    for k in range(1,K+1):
        out.append(p2*poch*NA(s,t-k)); poch=poch*(1-t+(k-1)); p2=p2*half
    return out
# check closed form of C: L*C = 3/4
n=60
C=np.array([[2.0**(-abs(j-k))-2.0**(-(j+k)) for k in range(1,n+1)] for j in range(1,n+1)])
L=1.25*np.eye(n)-0.5*(np.eye(n,k=1)+np.eye(n,k=-1))
E=(L@C-0.75*np.eye(n))[:n-1,:]; print("L*C-3/4 (without last row):",abs(E).max(), " spec C:",np.linalg.eigvalsh(C)[[0,-1]])
# (2.6),(2.8) with exact sums in ball arithmetic, first few components
def apply_C(vec,jmax):
    K=len(vec); out=[]
    for j in range(1,jmax+1):
        tot=acb(0)
        for k in range(1,K+1): tot+= vec[k-1]*((half**abs(j-k))-(half**(j+k)))
        out.append(tot)
    return out
random.seed(7)
pts=[(acb(0.3,1.2),acb(-0.2,0.7)),(acb(5.5,-0.4),acb(-0.6,0.1)),(acb(-3.2),acb(-0.45)),(acb(3),acb(2)),(acb(2.2),acb(3)),(acb(7.3,2),acb(4.4,-1))]
for s,t in pts:
    ps=psi(s,t,K); na=NA(s,t); nb=NB(s,t); Cp=apply_C(ps,6)
    r=0
    for k in range(1,7):
        lhs=(k-t)*ps[k-1]-s*Cp[k-1]; rhs=half*na*(acb(2)*half**k)
        r=max(r,float(abs(lhs-rhs).mid())/max(1e-30,float(abs(lhs).mid())))
    gp=acb(0)
    for k in range(1,K+1): gp+=acb(2)*half**k*ps[k-1]
    r2=float(abs(gp-acb(2)/3*nb).mid())/max(1e-30,float(abs(nb).mid()))
    # first component of (2.8)
    tau=t+half
    y0=-(tau/3).sqrt()*na; bb=acb(3).sqrt()/2/tau.sqrt()
    first=(-half-1/tau-s)*y0+bb*gp
    r3=float(abs(first-NI(s,t)/(3*tau).sqrt()).mid())/max(1e-30,float(abs(NI(s,t)).mid()))
    print("s=%s t=%s  (2.6)a %.1e  (2.6)b %.1e  (2.8) %.1e   |psi|~%.2g N_A=%.3g"%(complex(s),complex(t),r,r2,r3,max(float(abs(q).mid()) for q in ps[:20]),float(abs(na).mid())))
print("time",time.time()-t0,flush=True)
# ---- Lemma 2
setprec(160)
def pencil(t,N):
    tau=t+0.5; k=np.arange(1,N+1)
    g=2.0**(1-k); b=np.sqrt(3)/2/np.sqrt(tau)
    LL=np.zeros((N+1,N+1)); LL[0,0]=-0.5-1/tau; LL[0,1:]=b*g; LL[1:,0]=b*g; LL[1:,1:]=np.diag(k-t)
    CC=np.zeros((N+1,N+1)); CC[0,0]=1; 
    J,KK=np.meshgrid(k,k,indexing='ij'); CC[1:,1:]=2.0**(-abs(J-KK).astype(float))-2.0**(-(J+KK).astype(float))
    return LL,CC
def f_real(s,t):
    v=NI(acb(s),acb(t)); 
    if s+t>2: v=v*norm_factor(s,t)
    return float(v.real.mid())
def zeros_real(t,lo,hi,step=0.02):
    """sign changes of N_I(.,t) on a fine grid, refined by bisection; grid shifted to avoid integers"""
    xs=np.arange(lo+0.00123,hi,step); vals=[f_real(x,t) for x in xs]; z=[]
    for i in range(len(xs)-1):
        if vals[i]*vals[i+1]<0:
            a,b=xs[i],xs[i+1]; fa=vals[i]
            for _ in range(48):
                m=0.5*(a+b); fm=f_real(m,t)
                if fa*fm<=0: b=m
                else: a=m; fa=fm
            z.append(0.5*(a+b))
    return np.array(z)
for t in (-0.42,-0.2,0.5,1.0,2.0,3.37,5.0):
    ev=sl.eigh(*pencil(t,140),eigvals_only=True)
    lo=ev[0]-0.7; hi=9.4
    z=zeros_real(t,lo,hi)
    e=ev[ev<hi]
    print("t=%6.3f: %d zeros, %d eigenvalues in (%.2f,%.2f); max diff %.2e ; lowest %.10f ; next gaps %s"%(t,len(z),len(e),lo,hi,abs(z-e).max() if len(z)==len(e) else np.nan,e[0],np.round(np.diff(e)[:5],4)),flush=True)
print("time",time.time()-t0)

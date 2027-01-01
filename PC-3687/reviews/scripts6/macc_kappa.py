"""M_acc (see macc.py): size of |f'| against r = radius of holomorphy of the germ (from the Taylor coefficients of f at t_1), for random t_1 in D={|t-1/2|<3/4}, also very close to
t*_i (zeros run to infinity), m_i^2 (branch points accumulate, some zeros run to m_inf^2=1) and 1.  Claim: |f'| <= C r^(-4/3) for ALL zero functions; away from the t*_i even |f'| <= C r^(-1/2)."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import numpy as np
from scipy.special import digamma
from scipy.optimize import brentq
g=0.5772156649015329; rng=np.random.default_rng(1)
h=lambda x: g+digamma(x/(x-1))
H=lambda x: h(x)/(x*x+1)
N=36; M=128; U=np.exp(2j*np.pi*np.arange(M)/M)
ts=[brentq(lambda x:h(x),1-1/i+1e-9*(1/i-1/(i+1)),1-1/(i+1)-1e-9*(1/i-1/(i+1)),xtol=1e-16) for i in range(1,40)]
poles=np.array([1-1/j for j in range(1,20000)]+[1.0,1j,-1j])
def tay(x):                                                    # scaled Taylor coefficients of H at x, scale = .6*distance to the singularities of H
    rho=0.6*np.abs(poles-x).min(); c=np.fft.fft(H(x+rho*U))/M
    return rho,c[:N+1]
def germ(s,t):                                                 # Taylor coefficients of f at t, f(t)=s: H(f(t'))=-H(t')
    ra,A=tay(s); rb,B=tay(t)
    if abs(A[1])<1e-7: return None
    C=np.zeros(N+1,complex); P=np.zeros((N+1,N+1),complex)     # P[j]=V^j ; B rescaled so that the coefficients do not overflow
    lam=min(1.0,abs(A[1]/B[1]),abs(A[1])**2/abs(B[1])); B=B*lam**np.arange(N+1)
    C[1]=-B[1]/A[1]; P[1,1]=C[1]
    for k in range(2,N+1):
        S=0
        for j in range(2,k+1):
            P[j,k]=sum(C[m]*P[j-1,k-m] for m in range(1,k-j+2)); S+=A[j]*P[j,k]
        C[k]=(-B[k]-S)/A[1]; P[1,k]=C[k]
    k=np.arange(N//2,N+1); a=np.abs(C[k])
    if not np.all(np.isfinite(a)) or a.max()==0: return None
    sl=np.polyfit(k,np.log(a+1e-300)+1.5*np.log(k),1)[0]       # |C_k| ~ k^{-3/2} R^{-k}
    return abs(C[1])*ra/(rb*lam), rb*lam*np.exp(-sl)           # |f'(t)|, radius
def zeros(t):
    L=H(t); out=[]
    F=lambda z:(g+digamma(z))*(z-1)**2+(2*z*z-2*z+1)*L
    def new(z):
        for _ in range(60):
            e=1e-6*(abs(z)*0+1)*min(1,abs(z-1)); d=F(z)/((F(z+e)-F(z-e))/(2*e)) if e>0 else np.nan
            if not np.isfinite(d): return None
            z=z-d
            if abs(d)<1e-12*max(1,abs(z)): return z
        return None
    st=[-k+d*np.exp(2j*np.pi*rng.random()) for k in (0,1,2,3,5,8,13,30,100) for d in (0.02,0.1,0.3)]+[1+np.exp(2j*np.pi*m/3)*(-L/1.6449+0j)**(1/3) for m in range(3)]
    w=-2*L-g
    if 0<w.real<25: st+=[np.exp(w),np.exp(w)*(1+.1j)]
    st+=list(rng.normal(size=12)*3+1j*rng.normal(size=12)*2)
    for z0 in st:
        z=new(complex(z0))
        if z is None or abs(z-1)<1e-7 or abs(z)>1e6: continue
        s=z/(z-1)
        if abs(H(s)+L)<1e-7*(1+abs(L)) and all(abs(s-u)>1e-9*abs(s-1) for u in out): out.append(s)
    return out
def sample(kind):
    if kind=="generic": return 0.5+0.75*np.sqrt(rng.random())*np.exp(2j*np.pi*rng.random())
    i=rng.integers(1,6); d=10**rng.uniform(-6,-1.3)*np.exp(2j*np.pi*rng.random())
    if kind=="t*": return ts[i-1]+d/i**2
    if kind=="m": return 1-1/i+d/i**2
    return 1+10**rng.uniform(-3,-1)*np.exp(2j*np.pi*rng.random())
for kind,n in (("generic",150),("t*",200),("m",200),("one",100)):
    R=[]
    for _ in range(n):
        t=sample(kind)
        for s in zeros(t):
            q=germ(s,t)
            if q and 0<q[1]<3: R.append((q[0],min(1,q[1]),abs(s),t,s))
    R=np.array([(a,b,c) for a,b,c,_,_ in R]); f,r,a=R.T
    big=a>3
    print("%-8s %5d germs, r from %.1e: max |f'|r^(4/3)=%.3f, max |f'|r=%.3g, max |f'|r^(1/2)=%.3g;  only |s|<=3: max |f'|r^(1/2)=%.3f"%(kind,len(R),r.min(),(f*r**(4/3)).max(),(f*r).max(),(f*r**.5).max(),(f*r**.5)[~big].max()))

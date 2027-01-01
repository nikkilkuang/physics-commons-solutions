"""M_I near t=-1/2 (Theorem 1(c)).  tau=t+1/2, w=s+t, N_I entire numerator.
 (1) for k=1..16 and both sides of w=k: real multiple zeros (s*,t*), i.e. critical points of the real curve x=w-k -> t=T(x), N_I(k+x-T,T)=0;
 (2) f_0 followed from t=3/4 along the real axis to -1/2+r, then along |tau|=r, r=|tau*|, through Im t>0 to a point next to t*: it arrives at s*;
 (3) a small circle around t* exchanges the two zeros;
 (4) number of zeros with Im s>0 for 400 random t, Im t>0, |tau|<1/2 (eigenvalues of the pencil): always 1."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import mpmath as mp, numpy as np, scipy.linalg as sl
from multiprocessing import Pool
def NA(s,t): return mp.hyp2f1(-s,-t,1-s-t,mp.mpf(1)/4)*mp.rgamma(1-s-t)
def NB(s,t): return mp.mpf(3)/4*mp.hyp2f1(1-s,1-t,2-s-t,mp.mpf(1)/4)*mp.rgamma(2-s-t)
def NI(s,t): return ((s+0.5)*(t+0.5)+1)*NA(s,t)+NB(s,t)
def newton(F,z,h,tol,it=60):
    for _ in range(it):
        d=F(z)/((F(z+h)-F(z-h))/(2*h)); z-=d
        if abs(d)<tol: return z
    raise ValueError("no convergence")
def smooth(k,x):
    f=lambda t:1+(k+x-t+0.5)*(t+0.5)-1/(k+x-t); return newton(f,mp.mpf(-1)/2-mp.mpf(1)/(k+1),mp.mpf(10)**(-mp.mp.dps//3),mp.mpf(10)**(-mp.mp.dps//2))
def T(k,x,t=None):
    t=smooth(k,x) if t is None else t; h=mp.mpf(10)**(-mp.mp.dps//3); return newton(lambda u:NI(k+x-u,u),t,h,mp.mpf(10)**(-(2*mp.mp.dps)//3))
def crit(k,sg):
    """critical point of T on the side sg of x=0: T' changes sign once as |x| decreases from 2^-1.2"""
    mp.mp.dps=50+int(1.5*k); e=mp.mpf(-1.2); t=T(k,sg*2**e); last=None
    def sl(e,t):
        x=sg*2**e; t=T(k,x,t); h=abs(x)*mp.mpf(10)**(-mp.mp.dps//4); return (T(k,x+h,t)-T(k,x-h,t))/(2*h),t
    while e>-2*k-10:
        v,t=sl(e,t)
        if v<0: break
        last=(e,t); e-=mp.mpf(1)/4
    else: return None
    if last is None: return None
    a,b=last[0],e
    for _ in range(110):
        m=(a+b)/2; v,t=sl(m,t)
        if v>0: a=m
        else: b=m
    x=sg*2**((a+b)/2); t=T(k,x,t); return k+x-t,t
def follow(s,path,h,n0=60):
    """continuation of the zero s along path(u), 0<=u<=1; adaptive step (Euler predictor, Newton); a step is accepted if the correction is < 1/5 of the move and < 0.02"""
    u=mp.mpf(0); du=mp.mpf(1)/n0; tol=mp.mpf(10)**(-mp.mp.dps//2)
    while u<1:
        du=min(du,1-u); t0,t1=path(u),path(u+du); ds=-((NI(s,t0+h)-NI(s,t0-h))/(NI(s+h,t0)-NI(s-h,t0)))*(t1-t0)
        try: n=newton(lambda z:NI(z,t1),s+ds,h,tol,12); ok=abs(n-s-ds)<=0.2*abs(ds)+tol*10 and abs(n-s-ds)<0.02
        except (ValueError,ZeroDivisionError): ok=False
        if ok: s=n; u+=du; du*=1.5
        else: du/=2
    return s
def job(a):
    k,sg=a
    try: c=crit(k,sg)
    except ValueError: c=None
    if c is None: return k,sg,None
    s,t=c; r=abs(t+0.5); gap=mp.mpf(4)**(-k)/k**2; mp.mp.dps=50+int(1.5*k); h=mp.mpf(10)**(-20-k//2)
    # (2)
    z=mp.findroot(lambda z:NI(z,mp.mpf(3)/4),(mp.mpf(-2.0),mp.mpf(-1.2))); L0=mp.log(mp.mpf(5)/4); L1=mp.log(r)
    z=follow(z,lambda u:mp.exp(L0+(L1-L0)*u)-0.5,h); z0=z
    eps=gap*mp.mpf(10)**(-6)/r; z=follow(z,lambda u:r*mp.expj(mp.pi-mp.pi*(eps/mp.pi)**u+0*u if u>0 else 0)-0.5,h); t1=r*mp.expj(mp.pi-eps)-0.5
    # (3) circle about t* through t1
    q=t1-t; z1=follow(z,lambda u:t+q*mp.expj(2*mp.pi*u),h); z2=follow(z1,lambda u:t+q*mp.expj(2*mp.pi*u),h)
    return k,sg,[mp.nstr(s,16),mp.nstr(t,16),mp.nstr(z0,8),mp.nstr(abs(z-s),3),z.imag>0,mp.nstr(abs(z1-z)/abs(z-s),5),mp.nstr(abs(z2-z)/abs(z-s),3)]
def count(t,n=140):
    A=1.25*np.eye(n)-0.5*(np.eye(n,k=1)+np.eye(n,k=-1)); A[-1,-1]=1; g=0.5**np.arange(n); tau=t+0.5
    K=np.zeros((n+1,n+1),complex); K[0,0]=-0.5-1/tau; K[0,1:]=-1.5/tau*g; K[1:,0]=-0.5*g; K[1:,1:]=np.diag(np.arange(1,n+1)-t)
    Ci=np.eye(n+1); Ci[1:,1:]=A/0.75; e=np.linalg.eigvals(Ci@K); e=e[np.abs(e)<60]; return int((e.imag>1e-9).sum()),int((e.imag<-1e-9).sum()),int((np.abs(e.imag)<=1e-9).sum())
if __name__=="__main__":
    with Pool(14) as p:
        R=p.map(job,[(k,sg) for k in range(1,17) for sg in (-1,1)],chunksize=1)
        for r in R: print(r,flush=True)
        rng=np.random.default_rng(1); ts=[-0.5+0.5*np.sqrt(a)*np.exp(1j*np.pi*b) for a,b in rng.uniform(0.0004,1,(400,2))]; C=p.map(count,ts)
        print("zeros with Im s>0 for 400 random t in the upper half disc: values",sorted(set(c[0] for c in C)),"; unresolved (|Im s|<1e-9):",max(c[2] for c in C))

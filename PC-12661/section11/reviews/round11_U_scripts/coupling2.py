# own check: which halves of (N1),(N2),(N4) need Y<=Ymax (gamma>=gamma0), which follow from (4.3) alone
import numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(11)
def smooth_c(y,M):            # concave, =y for y<=M, const (=1.5M) for y>=2M ; C^1 is enough here
    y=np.asarray(y,float)
    return np.where(y<=M,y,np.where(y>=2*M,1.5*M,y-(y-M)**2/(2*M)))
def G_log(Y,M,g):             # log G_gamma(Y), G=int gamma c^(g-1)
    if Y<=M: return g*np.log(Y)
    s=lambda y: np.exp((g-1)*(np.log(smooth_c(y,M))-np.log(1.5*M)))
    top=min(Y,2*M)
    I=quad(s,M,top,epsrel=1e-10,limit=200)[0]
    if Y>2*M: I+=Y-2*M
    a=g*np.log(M); b=np.log(g*I)+(g-1)*np.log(1.5*M)
    return np.logaddexp(a,b)
def varpi(t): return 0. if t<=0 else (t-.5 if t>=1 else t*t/2)
def dvarpi(t): return 0. if t<=0 else (1. if t>=1 else t)
def gamma0(M,Ymax):
    g=10.
    while (4*g*Ymax/M)**(1/g)>1.25: g*=1.1
    return g
bad={k:0 for k in ['N>=d','N<=3M in range','N<=3M beyond','N=d if lam>=lam1 in range','N=d if lam>=lam1 beyond','Y>d where w>0','w in[0,2]','g in(0,1]','N5']}
cnt=0
for _ in range(1200):
    M=np.exp(rng.uniform(.2,4)); d=min(np.exp(-rng.uniform(0.1,4)),.49*M,.99)
    R=np.exp(rng.uniform(1,10)); ja=rng.uniform(1,12)
    Ym=8*R*np.exp(2*ja); g=gamma0(M,Ym)*rng.choice([1,1.5,4])
    lam1=np.log(2*M/d)+1
    for beyond in (0,1):
        Y=np.exp(rng.uniform(np.log(d/10),np.log(2*Ym))) if not beyond else 2*Ym*np.exp(min(rng.uniform(0,3*g),600.))
        for lam in (0.,rng.uniform(0,lam1),lam1*rng.uniform(1,3)):
            lG=G_log(Y,M,g); lcalG=-g*np.log(d)-g*lam+lG
            t=np.exp(min(lcalG,600))-1
            if lcalG>600: lN=np.log(d)+lcalG/g; w=1.
            else: lN=np.log(d)+np.log1p(varpi(t))/g; w=dvarpi(t)*(t+1)/(1+varpi(t))
            gg=np.exp(np.log(Y)+(g-1)*np.log(float(smooth_c(Y,M)))-lG)
            cnt+=1
            bad['N>=d']+= lN<np.log(d)-1e-12
            bad['g in(0,1]']+= not(0<gg<=1+1e-7)
            bad['w in[0,2]']+= not(0<=w<=2+1e-9)
            bad['Y>d where w>0']+= (w>0 and not Y>d)
            if lam==0 and 2*d<=Y<=M: bad['N5']+= not(-1e-12<=w-1<=2.**(-g)+1e-12)
            key=' beyond' if beyond else ' in range'
            bad['N<=3M'+key]+= lN>np.log(3*M)
            if lam>=lam1: bad['N=d if lam>=lam1'+key]+= lN>np.log(d)+1e-12
print(cnt,'evaluations; violations:'); [print('  ',k,v) for k,v in bad.items()]

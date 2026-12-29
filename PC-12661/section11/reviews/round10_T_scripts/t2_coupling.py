# independent test of (N1),(N2),(N4) with gamma_0 from (4 gamma Ymax/M)^(1/gamma)<=5/4, Ymax=8 R e^{2 ja}, for 0<=Y<=2 Ymax
import math, random
from mpmath import mp, mpf, quad, log as mlog, exp as mexp
mp.dps=30
def ct(y,M): return y if y<=M else (y-(y-M)**2/(2*M) if y<=2*M else mpf(3)/2*M)   # concave C^1, =y below M, const above 2M
def logG(Y,M,g):  # log G_gamma(Y) = log int_0^Y gamma c^{g-1}
    Y=mpf(Y)
    if Y<=M: return g*mlog(Y)
    tot=mexp(g*mlog(M))
    top=min(Y,2*M)
    tot+=quad(lambda y: g*mexp((g-1)*mlog(ct(y,M))),[M,(M+top)/2,top])
    if Y>2*M: tot+=g*mexp((g-1)*mlog(mpf(3)/2*M))*(Y-2*M)
    return mlog(tot)
def varpi(t):
    if t<=0: return mpf(0)
    if t>=1: return t-mpf(1)/2
    return t*t/2
def N(Y,M,de,g,lam):
    lG=logG(Y,M,g)-g*mlog(de)-g*lam
    if lG>500: # varpi = G-1-1/2, N^g/de^g = G-1/2
        return de*mexp(lG/g)
    G=mexp(lG); return de*mexp(mlog(1+varpi(G-1))/g)
def gamma0(M,Ymax):
    g=10.0
    while (math.log(4*g)+math.log(Ymax)-math.log(M))/g>math.log(1.25): g*=1.05
    return g
random.seed(3); worst=0; bad=0; w2=0
for k in range(150):
    n=random.choice([3,4,5,8]); de=mpf(1)/n; M=mexp(n); R=10**random.uniform(1,12); ja=random.uniform(2,60)
    Ymax=8*R*math.exp(2*ja); g=mpf(gamma0(float(M),Ymax)); lam1=mlog(2*M/de)+1
    for f in [1e-6,0.3,1,2]:
        Y=mpf(2*Ymax)*f/2
        v=N(Y,M,de,g,0)/M; worst=max(worst,v)
        v2=N(Y,M,de,g,lam1)/de; w2=max(w2,v2)
        if v>3 or v2>1: bad+=1
print('max N/M (must be <=3):',mp.nstr(worst,8),'  max N/delta at lambda=lambda_1 (must be 1):',mp.nstr(w2,8),' violations:',bad)
# what happens if gamma is chosen before R,ja (order violated)
M=mexp(5);de=mpf(1)/5;g=mpf(20);lam1=mlog(2*M/de)+1
for R,ja in [(1e3,5),(1e6,40),(1e9,200)]:
    Y=mpf(8*R)*mexp(2*ja); print('gamma=20 fixed first: R=%g ja=%g  N/M=%s  N/delta at lambda_1=%s'%(R,ja,mp.nstr(N(Y,M,de,g,0)/M,6),mp.nstr(N(Y,M,de,g,lam1)/de,6)))

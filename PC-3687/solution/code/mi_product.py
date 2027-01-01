"""M_I: product formula (PF) of Section 6.3(v):  N_I(s,t) = (3/4)^t (t+1/2)(s-f_0(t)) / Gamma(1-w) * prod_{k>=1} (f_k(t)-s)/(k-w),  f_k(t) = k-t+O(1/k), w=s+t, for all t != -1/2.
Zeros f_0,...,f_K: eigenvalues of the pencil (2.8) (an identity for all complex t+1/2 != 0), written as an ordinary eigenvalue problem; N_I: series, mpmath.
The product over k<=K is compared with N_I for K, 2K, 4K with K=10 (for Re t<-1/2: K >= 1.3/|t+1/2|, because f_0 ~ -1/(t+1/2)-3/2 must be among f_0,...,f_K)."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import numpy as np, mpmath as mp
from multiprocessing import Pool
S=(-0.7+0.4j,1.3+0.4j,-3.2+0.0j)
def zeros(t,K):                                       # (4/3) L (Lambda-t) with L = 5/4-(S+S*)/2, first row and column from (2.8)
    n=int(3*K+abs(t))+80; tau=t+0.5; k=np.arange(1,n+1); A=np.zeros((n+1,n+1),complex); d=k-t
    A[0,0]=-0.5-1/tau; A[0,1:]=0.75/tau*2.0**(1-k); A[1,0]=4/3; A[k,k]=5/3*d; A[k[1:],k[:-1]]=-2/3*d[:-1]; A[k[:-1],k[1:]]=-2/3*d[1:]
    z=np.linalg.eigvals(A); return z[np.argsort(z.real)][:K+1]
def NI(s,t):
    w=s+t; a=b=mp.mpf(0); p=q=mp.mpf(1)
    for n in range(80):
        a+=p*mp.rgamma(1-w+n); b+=q*mp.rgamma(2-w+n); p*=(n-s)*(n-t)/(4*mp.mpf(n+1)); q*=(n+1-s)*(n+1-t)/(4*mp.mpf(n+1))
    return ((s+0.5)*(t+0.5)+1)*a+0.75*b
def job(t):
    tau=t+0.5; K=10
    while tau.real<0 and K*abs(tau)<1.3: K*=2
    z=zeros(t,4*K); e=[0,0,0]
    for s in S:
        w=s+t; N=complex(NI(mp.mpc(s),mp.mpc(t))); g=complex(mp.rgamma(1-w))
        for i,q in enumerate((K,2*K,4*K)):
            k=np.arange(1,q+1); e[i]=max(e[i],abs(-(0.75+0j)**t*tau*np.exp(np.sum(np.log(z[:q+1]-s))-np.sum(np.log(k-w)))*g/N-1))
    return e
if __name__=="__main__":
    rng=np.random.default_rng(3); c=lambda r,n:[complex(-0.5+r*np.exp(2j*np.pi*(j+0.5)/n)) for j in range(n)]
    sets=(("80 random t in [-4,5]+i[-2,2]",[complex(a,b) for a,b in zip(rng.uniform(-4,5,80),rng.uniform(-2,2,80))]),("circle |t+1/2|=0.0995 (crosses the real axis between the two branch points with k=7), 32 points",c(0.0995,32)),("circle |t+1/2|=0.9, 32 points",c(0.9,32)),
          ("t+1/2 = 0.1, 0.01, 0.001, 0.0001, 0.001i, -0.03, -0.0922, -0.02+0.004i, -0.01",[complex(-0.5+x) for x in (0.1,0.01,0.001,0.0001,0.001j,-0.03,-0.0922,-0.02+0.004j,-0.01)]))
    with Pool(16) as p: R=p.map(job,[t for _,T in sets for t in T],chunksize=1)
    i=0; print("max |product/N_I-1| over the t of the set and s=-0.7+0.4i, 1.3+0.4i, -3.2, for K, 2K, 4K factors f_k, k>=1 (K=10, larger near t=-1/2, Re t<-1/2):")
    for name,T in sets: r=np.array(R[i:i+len(T)]); i+=len(T); print("  %s: %.1e, %.1e, %.1e"%((name,)+tuple(r.max(axis=0))))

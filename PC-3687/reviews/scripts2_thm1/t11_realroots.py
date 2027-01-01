"""Lemma 2(2) at t=m: all zeros of N_I(.,m) are N together with the roots of R_m; so R_n must have n+1 real simple roots (<1/2).
   Exact polynomials (fmpq_poly), certified root isolation (Arb).  Also: roots of R_n = lowest n+1 eigenvalues of the pencil at t=n."""
import numpy as np, scipy.linalg as sl, time
from flint import fmpq, fmpq_poly, fmpz_poly, ctx, arb
t0=time.time(); ctx.prec=200
N=40
x=fmpq_poly([0,1]); a=[fmpq_poly([1])]
for n in range(1,N+1):
    s=fmpq_poly([0])
    for k in range(1,n+1): s+= (1-fmpq(1,4**k))*a[n-k]
    a.append(x*s/n)
def pencil(t,M):
    tau=t+0.5;k=np.arange(1,M+1);g=2.0**(1-k);b=np.sqrt(3)/2*tau**(-0.5)
    LL=np.zeros((M+1,M+1));LL[0,0]=-0.5-1/tau;LL[0,1:]=b*g;LL[1:,0]=b*g;LL[1:,1:]=np.diag(k-t)
    J,K=np.meshgrid(k,k,indexing='ij');CC=np.zeros((M+1,M+1));CC[0,0]=1
    CC[1:,1:]=2.0**(-abs(J-K).astype(float))-2.0**(-(J+K).astype(float));return LL,CC
allok=True;mxd=0;resid=[]
for n in range(1,N+1):
    b=fmpq_poly([0])
    for j in range(n): b+=fmpq(1,4**(n-1-j))*a[j]
    b=b*fmpq(3,4)
    R=((n+fmpq(1,2))*(x+fmpq(1,2))+1)*n*a[n]-b
    P=fmpz_poly([int(c*R.denom()) for c in R.coeffs()])
    rts=P.complex_roots()
    ok=len(rts)==n+1 and all(m==1 and z.imag==0 for z,m in rts) and all(z.real<arb(1)/2 for z,m in rts)
    # positivity for t>=1/2 : all coefficients of R(1/2+y) positive
    Y=R(fmpq_poly([fmpq(1,2),1])); pos=all(c>0 for c in Y.coeffs())
    allok&=ok and pos and R.degree()==n+1
    if n<=20:
        r=np.sort([float(z.real.mid()) for z,m in rts]); ev=sl.eigh(*pencil(float(n),n+110),eigvals_only=True)
        mxd=max(mxd,abs(ev[:n+1]-r).max(), abs(ev[n+1:n+16]-np.arange(1,16)).max())
print("n=1..%d: degree n+1, n+1 simple REAL roots (certified), all <1/2, coefficients of R_n(1/2+y) positive: %s"%(N,allok))
print("n<=20: spectrum of the pencil at t=n vs {roots of R_n} U N : max difference %.1e"%mxd)
print("time",time.time()-t0)

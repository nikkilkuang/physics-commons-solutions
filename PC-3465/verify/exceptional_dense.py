"""Is the exceptional set dense in D? (numerical; Sec. 14, item 1)
Random squares of side h in D.  For N=2,3,... the number n_- of negative eigenvalues of L_N (1.1) (N=2: on the complement of the constants) is computed at the four corners; if it is not the same at all of them, the curve E_N meets the square.
Printed: the smallest such N.  Matrices of L_N in the orthonormal Legendre basis, exact up to the truncation, from commutator formulas: -d(1-x^2)f d = (f L+L f-L(f))/2, L=-d(1-x^2)d.
usage: exceptional_dense.py [h number_of_squares Nmax]   (default: h=.02, 60, 60, three samples, and h=.002, 40, 90; about 5 minutes)"""
import sys, numpy as np
def k2(a,b): s=a+b; p=a*b; return -9*p*p+6*p*(s+1)**2-(s+1)**3*(s-1/3)
def mats(a,b,M):
    l=np.arange(M+8); c=l[1:]/np.sqrt((2*l[1:]-1)*(2*l[1:]+1)); X=np.diag(c,1)+np.diag(c,-1); L=np.diag(l*(l+1.)); s,d=a+b,a-b; I=np.eye(M+8)
    op=lambda f,Lf: (f@L+L@f-Lf)/2
    mA=op((s*I+d*X)/2,d*X)                                                             # -d G d ;  L(x)=2x
    mC=op(-(s*I+d*X)@(s*I+3*d*X)/2,-(8*s*d*X+3*d*d*(6*X@X-2*I))/2)                       # -d G G'' d ;  L(x^2)=6x^2-2
    return mA,mC,(1+s)*I+3*d*X
def nneg(N,t,M):
    mA,mC,T=t; n2=(N-1.)**2; I=np.eye(len(mA)); Y=n2*I-mA; S=Y@Y+mC-n2*I; Y1=Y-I; L=(S@S/2-(2/3)*n2*Y1@T@Y1)[:M,:M]
    D=1/np.sqrt(np.diag(Y)[:M]**4+N**4); L=L*D[:,None]*D[None,:]; L=L[1:,1:] if N==2 else L
    return int((np.linalg.eigvalsh((L+L.T)/2)<0).sum())
def run(h,nb,Nmax,seed=1):
    """one sample of nb squares"""
    rng=np.random.default_rng(seed); F=[]; size=lambda N,m: int(1.6*N/np.sqrt(m))+20
    while len(F)<nb:
        a,b=rng.uniform(.05,1,2); P=[(a,b),(a+h,b),(a,b+h),(a+h,b+h)]
        if min(k2(*p) for p in P)<=0 or max(max(p) for p in P)>=1: continue
        m=min(a,b); Q=[mats(*p,size(Nmax,m)) for p in P]; f=None
        for N in range(2,Nmax+1):
            M=size(N,m)
            if len({nneg(N,tuple(z[:M+8,:M+8] for z in t),M) for t in Q})>1: f=N; break
        F.append(f)
    G=[f for f in F if f]; print('sample %d, side %g: %d squares, %d of them not met for N<=%d; smallest N: median %g, maximum %d'%(seed,h,len(F),len(F)-len(G),Nmax,np.median(G),max(G)),flush=True)
if __name__=='__main__':
    a=.3; c=lambda n,l: .5*((n*n-a*l*(l+1))*(n*n-a*l*(l+1)-1)-(1+2*a)*a*l*(l+1))**2-(2/3)*(1+2*a)*(n*n-a*l*(l+1)-1)**2*n*n
    t=mats(a,a,120); v=[(nneg(N,t,120),sum(c(N-1,l)<0 for l in range(1 if N==2 else 0,120))) for N in range(2,31)]; print('a=b=0.3, N=2..30: n_- agrees with the exact eigenvalues (3.2):',all(x==y for x,y in v))
    if len(sys.argv)>3: run(float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
    else:
        for sd in (1,2,3): run(.02,60,60,sd)
        run(.002,40,90)

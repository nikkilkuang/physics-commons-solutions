# Remark after Lemma 3.5 (floating point, not used in a proof): all solutions (lambda,s) of (3.7) with 1/S<=s<=S, N<=NMAX, and for each of them
# all radii r in [1/S,S] with C(r)=C(s) (same lambda). Printed: the smallest relative difference |A(r)-A(s)|/(1+|A(s)|) over the r different from s.
# If it is not small, no other radius in the range is compatible with the same (A,C).
# usage: list_exceptional_pairs.py S NMAX
import sys, numpy as np
from scipy.special import jv, gammaln
from scipy.optimize import brentq
S=float(sys.argv[1]) if len(sys.argv)>1 else 12.0; NMAX=int(sys.argv[2]) if len(sys.argv)>2 else 40
for d in (2,3):
    p=d-2; o=0.5*p
    b=lambda n,x: jv(n+o,x)*x**(-o)                       # J_n, resp. j_n up to a constant factor
    db=lambda n,x: n/x*b(n,x)-b(n+1,x)
    dn=lambda n,x: x*db(n,x)/b(n,x)
    def F37(N,x):                                          # (3.7) without lambda, without poles; positive scaling against underflow
        c=np.exp(gammaln(N+1+o)+(N+o)*np.log(2/x)); b0,b1,c1=b(0,x),b(1,x),db(1,x); bN,cN,bM,cM=c*b(N,x),c*db(N,x),c*b(N+1,x),c*db(N+1,x)
        P,Q=b1*cN,-b0*bN                                   # lambda=1+Q/P
        return P,Q,(P+Q)*P*x*x*b1*bM-Q*((P+Q)*x*x*c1*cM+P*(N+1+p)*b1*bM)
    def A(x,l): F=1/(p+l*dn(0,x)); return np.log(x)-F if d==2 else x*(F-1)
    def C(x,l): return x**(d-1)*(d*x/(d-1+l*dn(1,x))-x)
    X=np.linspace(1/S,S,60001); sols=[]
    for N in [0]+list(range(2,NMAX+1)):
        G=F37(N,X)[2]
        for i in np.where(np.sign(G[:-1])*np.sign(G[1:])<0)[0]:
            s=brentq(lambda x:float(F37(N,x)[2]),X[i],X[i+1],xtol=1e-14); P,Q,_=F37(N,s); l=1+Q/P
            if l>0 and abs(l-1)>1e-9 and abs(b(1,s))>1e-9: sols.append((N,s,float(l)))
    print('d=%d: %d solutions (N, s, lambda) of (3.7) with 1/%g<=s<=%g, N<=%d'%(d,len(sols),S,S,NMAX)); worst=(9.,)
    for N,s,l in sols:
        A0,C0=A(s,l),C(s,l); w=lambda t:(d-1)*b(1,t)+l*t*db(1,t); h=lambda t:t**d*(d*b(1,t)-w(t))-C0*w(t)   # h(t)=0 <=> C(t)=C0
        v=h(X); R=[]
        for i in np.where(np.sign(v[:-1])*np.sign(v[1:])<0)[0]:
            t=brentq(h,X[i],X[i+1],xtol=1e-14)
            if abs(t-s)>1e-3: R.append((abs(A(t,l)-A0)/(1+abs(A0)),t))
        m=min(R) if R else (float('inf'),float('nan')); worst=min(worst,(m[0],N,s,l,m[1]))
        print('  N=%d s=%.6f lambda=%.6f: %d other radii with the same C, smallest relative difference of A: %.3g at r=%.4f'%(N,s,l,len(R),m[0],m[1]))
    print('  smallest value over all pairs: %.3g (N=%d, s=%.5f, lambda=%.5f, r=%.5f)'%worst)

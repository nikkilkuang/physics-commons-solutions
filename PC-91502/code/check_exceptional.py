# Lemma 3.5: for radii in [1/S,S] only finitely many pairs (lambda,s), lambda>0, violate (I_s).  (3.7) is necessary for a violation; for d=3 and for N=0 also sufficient, see (4).
# (1) sympy: with lambda-1=s^2/(d0*dN), d1=-s^2/d0-(d-1):  f_N*d0^2/s^2 = lambda*(d0^2+rho*(s^2+(d-1)*d0)) - rho1*d0,  rho=d_{N+1}/d_N, rho1=(N+1+p)/d_N
# (2) d=3: d0^2+d0+s^2 = s*(s-sin(2s)/2)/sin(s)^2 (>0)
# (3) floating point list of all solutions (lambda,s) of (3.7) with b_N'(s)!=0, 0.3<=s<=S, N<=NMAX. lambda=1-B/A, A=b_1 b_N', B=b_0 b_N is inserted in the second
#     equation, which is multiplied by A^2: G(s)=0 has no poles. Sign changes of G on a grid, then Brent's method.
# (4) d=2, N>=2: a violation of (I_s) needs in addition k^+_{N-1}=0 or g_n=0 for a second order n. Smallest relative size of these numbers over all solutions found.
# usage: check_exceptional.py S NMAX [d]
import sys, numpy as np
from scipy.special import jv, gammaln
from scipy.optimize import brentq
S=float(sys.argv[1]) if len(sys.argv)>1 else 12.0; NMAX=int(sys.argv[2]) if len(sys.argv)>2 else 40
dims=[int(sys.argv[3])] if len(sys.argv)>3 else [2,3]
if 2 in dims:
    import sympy as sp
    s,d,d0,dN,dN1,N=sp.symbols('s d d0 dN dN1 N')
    lam=1+s**2/(d0*dN); d1=-s**2/d0-(d-1); p=d-2
    f=lam*s**2-(lam-1)*(lam*d1*dN1+N+1+p); rho=dN1/dN; rho1=(N+1+p)/dN
    print('(1)',sp.simplify(f*d0**2/s**2-(lam*(d0**2+rho*(s**2+(d-1)*d0))-rho1*d0)))
    D0=s*sp.cos(s)/sp.sin(s)-1
    print('(2)',sp.simplify(D0**2+D0+s**2-s*(s-sp.sin(2*s)/2)/sp.sin(s)**2))
def parts(dim,n,x):
    P=dim-2; o=0.5*P
    c=np.exp(gammaln(n+1+o)+(n+o)*np.log(2/x))                 # positive factor for the functions of order n, n+1 (no underflow; G is homogeneous in them)
    b=lambda m:jv(m+o,x); db=lambda m:m/x*jv(m+o,x)-jv(m+1+o,x)  # common factor x^{-P/2} dropped
    b0,b1,db1=b(0),b(1),db(1); bn,dbn,bn1,dbn1=c*b(n),c*db(n),c*b(n+1),c*db(n+1)
    A,B=b1*dbn,b0*bn
    return A,B,(A-B)*A*x*x*b1*bn1+B*((A-B)*x*x*db1*dbn1+A*(n+1+P)*b1*bn1)
X=np.linspace(0.3,S,40001)
for dim in dims:
    tot=0; lines=[]; pairs=[]
    for n in [0]+list(range(2,NMAX+1)):
        G=parts(dim,n,X)[2]; sol=[]
        for i in np.where(np.sign(G[:-1])*np.sign(G[1:])<0)[0]:
            r=brentq(lambda x:float(parts(dim,n,x)[2]),X[i],X[i+1],xtol=1e-14)
            A,B,_=parts(dim,n,r); l=1-B/A
            if l>0 and abs(l-1)>1e-9 and abs(jv(1+0.5*(dim-2),r))>1e-9: sol.append((round(r,5),round(float(l),5))); pairs.append((n,(r,float(l))))
        if sol: lines.append('   N=%d: %s'%(n,sol)); tot+=len(sol)
    print('d=%d: solutions of (3.7) with lambda>0, 0.3<=s<=%g, N<=%d: %d'%(dim,S,NMAX,tot)); print('\n'.join(lines))
    if dim==2:
        def rel(s,l,N,M=400):
            h=l-1; u=0.; d=np.zeros(M+1)
            for n in range(M+100,-1,-1):
                u=s*s/(2*n+2-u)                                    # u_n=s b_{n+1}/b_n, d_n=n-u_n
                if n<=M: d[n]=n-u
            b0,b1=jv(0,s),jv(1,s); F,Y0,X,Y1=b0,-l*s*b1,b1,l*(s*b0-b1)   # up to the factors c_0, c_1
            n=np.arange(M+1); g=abs(l*s*s*F-h*Y0*d)/(abs(l*s*s*F)+abs(h*Y0*d)); k=abs(l*s*s*X-h*(Y1*d-n*X))/(abs(l*s*s*X)+abs(h*Y1*d)+abs(h*n*X))
            return g[N],np.delete(g,N).min(),k[N-1]
        res=[(N,)+rel(*brent,N) for N,brent in pairs if N>=2]
        print('(4) d=2, %d solutions with N>=2: g_N<=%.1e; smallest |g_n|, n!=N: %.2e; smallest |k^+_{N-1}|: %.2e (relative sizes)'%(len(res),max(r[1] for r in res),min(r[2] for r in res),min(r[3] for r in res)))

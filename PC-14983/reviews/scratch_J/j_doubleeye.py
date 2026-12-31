# Independent double eye for u_d = v* + sum beta_k N_k + d R1 + d^2 R2 (6.4, items 3 and 5): p=(0,0), q=(1,0) with zero 1-jets, three connections. Separatrices of p,q by power series y(x)
# (blow-up is a hyperbolic saddle, so the series converges), then dy/dx=Q/P to x=1/2; Newton for the three free parameters. Prints residues at p, q and the limit ratio from (3.2).
import sys, numpy as np
from scipy.integrate import solve_ivp
MX=[(a,b) for b in range(2) for a in range(4) if a+2*b<=3]; MY=[(a,b) for b in range(3) for a in range(5) if a+2*b<=4]; assert len(MX)+len(MY)==15
c=[-1.,.3,1.4]
def fieldfun(l,d):
    P={};Q={}
    for i in range(3):
        j,k=[m for m in range(3) if m!=i]
        for (a,b),v in {(0,2):1.,(2,1):-(c[j]+c[k]),(4,0):c[j]*c[k]}.items(): P[(a,b)]=P.get((a,b),0)+l[i]*v; Q[(a+1,b)]=Q.get((a+1,b),0)+2*c[i]*l[i]*v
    for w,(A,B) in ((d,({(5,0):.7,(3,1):-1.1,(1,2):.9},{(6,0):-.8,(4,1):.6,(2,2):1.2,(0,3):-.7})),(d*d,({(6,0):-.5,(2,2):.4,(0,3):.8},{(7,0):.9,(3,2):.5,(1,3):-.6}))):
        for m,v in A.items(): P[m]=P.get(m,0)+w*v
        for m,v in B.items(): Q[m]=Q.get(m,0)+w*v
    def add(beta):
        PP=dict(P);QQ=dict(Q)
        for m,b in zip(MX,beta[:6]): PP[m]=PP.get(m,0)+b
        for m,b in zip(MY,beta[6:]): QQ[m]=QQ.get(m,0)+b
        return PP,QQ
    return add
def shift(D,x0):   # coefficients in (x-x0,y)
    from math import comb
    R={}
    for (a,b),v in D.items():
        for k in range(a+1): R[(k,b)]=R.get((k,b),0)+v*comb(a,k)*x0**(a-k)
    return R
def jets(PP,QQ): return np.array([shift(D,x0).get(m,0) for D in (PP,QQ) for x0 in (0.,1.) for m in ((0,0),(1,0),(0,1))])
def quad(D): return np.array([D.get((2,0),0),D.get((1,1),0),D.get((0,2),0)])
def dirs(Ps,Qs):
    a=quad(Ps);b=quad(Qs)            # Q2(1,r)-r P2(1,r)=0
    r=np.sort(np.roots([-a[2],b[2]-a[1],b[1]-a[0],b[0]]).real); P2=lambda t:a[0]+a[1]*t+a[2]*t*t
    return r,np.array([P2(r[i])/np.prod([r[i]-r[j] for j in range(3) if j!=i]) for i in range(3)])
def ser(Ps,Qs,r,K=26):   # y=sum a_k x^k, a_1=r, solves Q(x,y)=y' P(x,y)
    a=np.zeros(K+1); a[1]=r
    def coef(D,n,a):
        pw=[np.zeros(n+1) for _ in range(4)]; pw[0][0]=1; 
        for m in range(1,4): pw[m]=np.convolve(pw[m-1],a[:n+1])[:n+1]
        s=np.zeros(n+1)
        for (i,b),v in D.items():
            if i<=n: s[i:]+=v*pw[b][:n+1-i]
        return s
    def res(n,a): p=coef(Ps,n,a); q=coef(Qs,n,a); dy=a[1:n+2]*np.arange(1,n+2) if n+2<=K+1 else np.append(a[1:]*np.arange(1,K+1),0)[:n+1]; return (q-np.convolve(p,dy)[:n+1])[n]
    for k in range(2,K):
        f0=res(k+1,a); a[k]=1.; f1=res(k+1,a); a[k]=-f0/(f1-f0)
    return a
def halves(PP,QQ,h=.04):
    out=[]; 
    f=lambda x,y:sum(v*x**a*y[0]**b for (a,b),v in QQ.items())/sum(v*x**a*y[0]**b for (a,b),v in PP.items())
    for x0,s in ((0.,1),(1.,-1)):
        Ps,Qs=shift(PP,x0),shift(QQ,x0); r,_=dirs(Ps,Qs); r=r[::-1] if x0==0 else r        # at p slope=-c_i, at q slope=c_i
        o=[]
        for ri in r:
            a=ser(Ps,Qs,ri); y0=np.polyval(a[::-1],s*h); o.append(solve_ivp(f,(x0+s*h,.5),[y0],rtol=1e-12,atol=1e-14,method='DOP853').y[0,-1])
        out.append(o)
    return np.array(out[0])-np.array(out[1])
def solve(l,d):
    add=fieldfun(l,d); J0=jets(*add(np.zeros(15))); A=np.array([jets(*add(e))-J0 for e in np.eye(15)]).T; assert np.linalg.matrix_rank(A)==12
    # start: d=0 double eye  sum l_i prod (Y-c_jZ)(1, c_i Z')
    Z={(2,0):1.,(1,0):-1.}; PP={};QQ={}
    mul=lambda A,B:{k:sum(A[u]*B[v] for u in A for v in B if (u[0]+v[0],u[1]+v[1])==k) for k in {(u[0]+v[0],u[1]+v[1]) for u in A for v in B}}
    for i in range(3):
        j,k=[m for m in range(3) if m!=i]; L=lambda q:{(0,1):1.,(2,0):-c[q],(1,0):c[q]}; pr=mul(L(j),L(k))
        for m,v in pr.items(): PP[m]=PP.get(m,0)+l[i]*v
        for m,v in mul(pr,{(1,0):2.,(0,0):-1.}).items(): QQ[m]=QQ.get(m,0)+l[i]*c[i]*v
    b=np.array([PP.get(m,0) for m in MX]+[QQ.get(m,0) for m in MY]); N=np.linalg.svd(A)[2][12:].T
    b=b-np.linalg.lstsq(A,jets(*add(b)),rcond=None)[0]
    for it in range(10):
        D0=halves(*add(b)); J=np.array([(halves(*add(b+1e-5*n))-halves(*add(b-1e-5*n)))/2e-5 for n in N.T]).T; b=b-N @ np.linalg.solve(J,D0)
        if abs(D0).max()<2e-13: break
    PP,QQ=add(b); rp,lp=dirs(shift(PP,0.),shift(QQ,0.)); rq,lq=dirs(shift(PP,1.),shift(QQ,1.)); lp=lp[::-1]; return lp/lp[1],lq/lq[1],abs(halves(PP,QQ)).max(),abs(jets(PP,QQ)).max()
for l,d in (((1.5,1.,1.7),.05),((3.,1.,4.),.02),((3.,1.,4.),.05),((3.,1.,4.),.1)):
    lp,lq,e1,e2=solve(np.array(l),d); s=np.log(lp[2]/lp[0])+np.log(lq[2]/lq[0]); num=s+np.log(lp[0]/lp[1]); den=s+np.log(lq[1]/lq[2])
    print('l=',l,' d=',d,' l^p/l_2 =',np.round(lp,5),' l^q/l_2 =',np.round(lq,5),' max|Delta| %.0e, 1-jets %.0e'%(e1,e2),' limit ratio from (3.2): %.4f'%(num/-den),' A1/A2=%.4f'%(np.log(l[2]**2/(l[0]*l[1]))/np.log(l[0]**2/(l[1]*l[2]))))

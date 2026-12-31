# End-to-end test in a non-integrable local family (rescaled by d): double eye (r10) -> T' -> Sigma
import sys,time,numpy as np
import ddtay
from ddtay import *
ORD=44
def pm(a,b):
    r={}
    for (i,j),c in a.items():
        for (k,l),e in b.items(): r[(i+k,j+l)]=r.get((i+k,j+l),mpf(0))+c*e
    return r
def pa(*Ls):
    r={}
    for a in Ls:
        for k,c in a.items(): r[k]=r.get(k,mpf(0))+c
    return {k:c for k,c in r.items() if c!=0}
def ps(a,s): return {k:c*s for k,c in a.items()}
def par(l,g):   # g: list of coefficient lists ascending in X
    f=[pa({(0,1):mpf(1)},{(k,0):-mpf(c) for k,c in enumerate(gi)}) for gi in g]; dg=[{(k-1,0):k*mpf(c) for k,c in enumerate(gi) if k>0} for gi in g]
    P={};Q={}
    for i in range(3):
        j,k=[t for t in range(3) if t!=i]; w=ps(pm(f[j],f[k]),mpf(l[i])); P=pa(P,w); Q=pa(Q,pm(w,dg[i]))
    return P,Q
mon=[(0,0),(1,0),(2,0),(3,0),(4,0),(0,1),(1,1),(2,1),(0,2)]
ARROWS={'S2J':('S2','J',0,-1),'JI':('J','I',1,-1),'IS1':('I','S1',2,-1),'S1M':('S1','M',0,-1),'MI':('M','I',1,1),'IS2':('I','S2',2,1),'S1J':('S1','J',0,1),'JN':('J','N',1,1),'NS2':('N','S2',2,-1)}
names=list(ARROWS)
SEP={'S2J':(('S2','u',-1),('J','s',1)),'JI':(('J','u',-1),('I','s',1)),'IS1':(('I','u',-1),('S1','s',1)),'S1M':(('S1','u',-1),('M','s',1)),
 'MI':(('M','u',1),('I','s',-1)),'IS2':(('I','u',1),('S2','s',-1)),'S1J':(('S1','u',1),('J','s',-1)),'JN':(('J','u',1),('N','s',-1)),'NS2':(('N','u',-1),('S2','s',1))}
class Setup:
    def __init__(s,P,Q,g,scale):
        s.P=P;s.Q=Q;s.g=g;s.scale=scale
        G=lambda i,x: sum(mpf(c)*x**k for k,c in enumerate(g[i]))
        s.G=G
        def roots(i,j):
            c=[mpf(g[i][k])-mpf(g[j][k]) for k in range(3)]; D=mp.sqrt(c[1]**2-4*c[0]*c[2]); r=sorted([(-c[1]-D)/(2*c[2]),(-c[1]+D)/(2*c[2])]); return r
        a=roots(0,1);b=roots(1,2);e=roots(0,2)
        X={'M':(a[0],0),'J':(a[1],0),'I':(b[0],1),'N':(b[1],1),'S1':(e[0],0),'S2':(e[1],0)}
        s.Z0={n:(x,G(i,x)) for n,(x,i) in X.items()}
        s.xs=[];s.ye=[];s.dr=[];s.tol=[]
        for n in names:
            v,w,i,di=ARROWS[n]; xm=mpf(float((s.Z0[v][0]+s.Z0[w][0])/2)); s.xs.append(float(xm)); s.ye.append(float(G(i,xm))); s.dr.append(float(di))
            s.tol.append(0.45*min(float(abs(G(i,xm)-G(j,xm))) for j in range(3) if j!=i))
        s.xs=np.array(s.xs);s.ye=np.array(s.ye);s.dr=np.array(s.dr);s.tol=np.array(s.tol)
        s.box=np.array([-3.,4.,-8.,8.])
@nb.njit(cache=True)
def run2(x0,y0,p,q,sgn,xs,ye,dr,tol,maxcross,box,maxsteps,out,N):
    XP=np.zeros((p.shape[0],N+1,2));YP=np.zeros((p.shape[1],N+1,2))
    P=p*sgn;Q=q*sgn; x=x0.copy();y=y0.copy(); nc=0;t=0.0
    for st in range(maxsteps):
        series(x,y,P,Q,N,XP,YP)
        X=XP[1];Y=YP[1]
        m1=max(abs(X[N-1,0]),abs(Y[N-1,0]),1e-300); m2=max(abs(X[N,0]),abs(Y[N,0]),1e-300)
        h=min((1e-34/m1)**(1.0/(N-1)),(1e-34/m2)**(1.0/N))*0.9
        K=8;xa=x[0]
        for k in range(K):
            hb=h*(k+1)/K; xb=ev1(X,hb,N)
            for i in range(xs.shape[0]):
                fa=xa-xs[i];fb=xb-xs[i]
                if (fa<0 and fb>=0) or (fa>0 and fb<=0):
                    lo=h*k/K;hi=hb
                    for _ in range(55):
                        mid=0.5*(lo+hi); fm=ev1(X,mid,N)-xs[i]
                        if (fm<0)==(fa<0): lo=mid
                        else: hi=mid
                    th=0.5*(lo+hi);tl=0.0
                    for _ in range(3):
                        a,b=ev(X,th,tl,N); a,b=add(a,b,-xs[i],0.0)
                        s=N*X[N,0]
                        for n in range(N-1,0,-1): s=s*th+n*X[n,0]
                        th,tl=add(th,tl,-a/s,-b/s)
                    a,b=ev(Y,th,tl,N)
                    s=N*X[N,0]
                    for n in range(N-1,0,-1): s=s*th+n*X[n,0]
                    if s*sgn*dr[i]<0 or abs(a-ye[i])>tol[i]: continue
                    out[nc,0]=i;out[nc,1]=a;out[nc,2]=b;out[nc,3]=t+th;out[nc,4]=s*sgn; nc+=1
                    if nc>=maxcross: return nc
            xa=xb
        a,b=ev(X,h,0.0,N); x[0]=a;x[1]=b
        a,b=ev(Y,h,0.0,N); y[0]=a;y[1]=b; t+=h
        if x[0]<box[0] or x[0]>box[1] or y[0]<box[2] or y[0]>box[3]:
            out[nc,0]=-1; return nc
    out[nc,0]=-2
    return nc
class Field:
    def __init__(s,S,mu):
        s.S=S; s.P=S.P;s.Q=dict(S.Q)
        for k,m in zip(mon,mu): s.Q[k]=s.Q.get(k,mpf(0))+m
        A=max(k[0] for k in list(s.P)+list(s.Q))+1;B=max(k[1] for k in list(s.P)+list(s.Q))+1
        s.pa=toarr(s.P,A,B);s.qa=toarr(s.Q,A,B);s.man={};s.sad={n:newton(s.P,s.Q,z) for n,z in S.Z0.items()}
    def M(s,n,wh):
        if (n,wh) not in s.man: s.man[(n,wh)]=mani(s.P,s.Q,s.sad[n][0],s.sad[n][1],wh)
        return s.man[(n,wh)]
    def expo(s,n):
        w=s.M(n,'u')[3]; return -w[0]/w[1]
    def orbit(s,n,wh,side,nc=1): 
        X,Y,lam,w=s.M(n,wh); z=start(X,Y,side,0.02*s.S.scale); return s.follow(z,1 if wh=='u' else -1,nc)
    def follow(s,z,sgn,nc=1,maxsteps=6000):
        S=s.S;out=np.zeros((nc+1,5)); k=run2(todd(z[0]),todd(z[1]),s.pa,s.qa,float(sgn),S.xs,S.ye,S.dr,S.tol,nc,S.box,maxsteps,out,ORD); s.end=out[k,0]
        return [(names[int(out[i,0])],frdd(out[i,1],out[i,2]),out[i,3]) for i in range(k)]
def mani(p,q,z,J,which,K=20):
    a,b,c,d=J; tr=a+d;de=a*d-b*c; r=mp.sqrt(tr*tr-4*de); lam=(tr+r)/2 if which=='u' else (tr-r)/2
    v1=(b,lam-a);v2=(lam-d,c); v=v1 if abs(v1[0])+abs(v1[1])>abs(v2[0])+abs(v2[1]) else v2
    n=mp.sqrt(v[0]**2+v[1]**2); v=(v[0]/n,v[1]/n)
    if v[0]<0: v=(-v[0],-v[1])
    keys=set(p)|set(q);A=max(k[0] for k in keys)+1;B=max(k[1] for k in keys)+1
    X=[z[0],v[0]]+[mpf(0)]*(K-1);Y=[z[1],v[1]]+[mpf(0)]*(K-1)
    XP=[[mpf(1)]+[mpf(0)]*K]+[[mpf(0)]*(K+1) for _ in range(A-1)];YP=[[mpf(1)]+[mpf(0)]*K]+[[mpf(0)]*(K+1) for _ in range(B-1)]
    def upd(n):
        XP[1][n]=X[n];YP[1][n]=Y[n]
        for a_ in range(2,A): XP[a_][n]=mp.fsum(XP[a_-1][k]*X[n-k] for k in range(n+1))
        for b_ in range(2,B): YP[b_][n]=mp.fsum(YP[b_-1][k]*Y[n-k] for k in range(n+1))
    upd(0);upd(1)
    for n in range(2,K+1):
        upd(n); fx=mpf(0);fy=mpf(0)
        for (a_,b_) in keys:
            s=mp.fsum(XP[a_][k]*YP[b_][n-k] for k in range(n+1)); fx+=p.get((a_,b_),0)*s;fy+=q.get((a_,b_),0)*s
        m11=n*lam-a;m12=-b;m21=-c;m22=n*lam-d;D=m11*m22-m12*m21
        X[n]=(m22*fx-m12*fy)/D;Y[n]=(-m21*fx+m11*fy)/D; upd(n)
    return X,Y,lam,((tr-r)/2,(tr+r)/2)
def first(res,nm):
    for r in res:
        if r[0]==nm: return r[1]
    return None
def sepy(F,a,who): return first(F.orbit(*SEP[a][who],1),a)
def gaps(F):
    o=[]
    for a in names:
        u,v=sepy(F,a,0),sepy(F,a,1); o.append(None if u is None or v is None else u-v)
    return o
def jac(S,mu,h):
    J=np.zeros((9,9))
    for k in range(9):
        a=gaps(Field(S,[mu[i]+(h if i==k else 0) for i in range(9)]));b=gaps(Field(S,[mu[i]-(h if i==k else 0) for i in range(9)]))
        for i in range(9): J[i,k]=float((a[i]-b[i])/(2*h))
    return J

# high precision (gmpy2) version of the explicit field computations
import gmpy2, numpy as np, math, time
from gmpy2 import mpfr, mpz
from operator import mul
from functools import reduce
PREC=260; K=64
gmpy2.get_context().precision=PREC
def setprec(bits,order):
    global PREC,K
    PREC=bits;K=order;gmpy2.get_context().precision=bits
def polymul(a,b):
    r=[mpfr(0)]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b): r[i+j]=r[i+j]+u*v
    return r
def padd(*ps):
    n=max(len(p) for p in ps); r=[mpfr(0)]*n
    for p in ps:
        for i,u in enumerate(p): r[i]=r[i]+u
    return r
def expand(l,A,B,C,p,q):
    """P=p0(x)+p1(x)y+p2 y^2 , Q=q0(x)+q1(x)y+q2(x)y^2 ; F_i=y-g_i(x), g_i=A x^2+B x+C"""
    g=[[C[i],B[i],A[i]] for i in range(3)]; dg=[[B[i],2*A[i]] for i in range(3)]
    P0=[mpfr(0)];P1=[mpfr(0)];P2=[mpfr(0)];Q0=[mpfr(0)];Q1=[mpfr(0)];Q2=[mpfr(0)]
    for i in range(3):
        j,k=[t for t in range(3) if t!=i]
        # F_jF_k = y^2 -(gj+gk) y + gj gk
        gg=polymul(g[j],g[k]); s=[-(u+v) for u,v in zip(g[j],g[k])]
        P2=padd(P2,[l[i]]);P1=padd(P1,[l[i]*t for t in s]);P0=padd(P0,[l[i]*t for t in gg])
        d=[l[i]*t for t in dg[i]]
        Q2=padd(Q2,d);Q1=padd(Q1,polymul(d,s));Q0=padd(Q0,polymul(d,gg))
    # P: 1,x,y,x^2,xy,x^3 ; Q: 1,x,x^2,x^3,x^4,y,xy,x^2y,y^2
    P0=padd(P0,[p[0],p[1],p[3],p[5]]);P1=padd(P1,[p[2],p[4]])
    Q0=padd(Q0,[q[0],q[1],q[2],q[3],q[4]]);Q1=padd(Q1,[q[5],q[6],q[7]]);Q2=padd(Q2,[q[8]])
    f=lambda a,n: a+[mpfr(0)]*(n-len(a))
    return f(P0,5),f(P1,3),f(P2,1),f(Q0,6),f(Q1,4),f(Q2,2)
def hv(c,x):
    s=mpfr(0)
    for u in reversed(c): s=s*x+u
    return s
def dv(c,x):
    s=mpfr(0)
    for k in range(len(c)-1,0,-1): s=s*x+k*c[k]
    return s
class F:
    def __init__(s,l,A,B,C,p,q):
        s.c=expand(l,A,B,C,p,q)
    def val(s,x,y):
        P0,P1,P2,Q0,Q1,Q2=s.c
        return hv(P0,x)+hv(P1,x)*y+P2[0]*y*y, hv(Q0,x)+hv(Q1,x)*y+hv(Q2,x)*y*y
    def jac(s,x,y):
        P0,P1,P2,Q0,Q1,Q2=s.c
        return ((dv(P0,x)+dv(P1,x)*y, hv(P1,x)+2*P2[0]*y),(dv(Q0,x)+dv(Q1,x)*y+dv(Q2,x)*y*y, hv(Q1,x)+2*hv(Q2,x)*y))
    def taylor(s,x0,y0,sgn,N=None):
        N=N or K
        P0,P1,P2,Q0,Q1,Q2=s.c
        X=[x0];Y=[y0];X2=[];X3=[];X4=[];X5=[];XY=[];X2Y=[];X3Y=[];Y2=[];XY2=[]
        for k in range(N-1):
            rX=X[::-1];rY=Y[::-1]
            x2=sum(map(mul,X,rX));X2.append(x2)
            x3=sum(map(mul,X2,rX));X3.append(x3)
            x4=sum(map(mul,X3,rX));X4.append(x4)
            x5=sum(map(mul,X4,rX));X5.append(x5)
            xy=sum(map(mul,X,rY));XY.append(xy)
            x2y=sum(map(mul,X2,rY));X2Y.append(x2y)
            x3y=sum(map(mul,X3,rY));X3Y.append(x3y)
            y2=sum(map(mul,Y,rY));Y2.append(y2)
            xy2=sum(map(mul,Y2,rX));XY2.append(xy2)
            x=X[k];y=Y[k]
            P=P0[1]*x+P0[2]*x2+P0[3]*x3+P0[4]*x4+P1[0]*y+P1[1]*xy+P1[2]*x2y+P2[0]*y2
            Q=Q0[1]*x+Q0[2]*x2+Q0[3]*x3+Q0[4]*x4+Q0[5]*x5+Q1[0]*y+Q1[1]*xy+Q1[2]*x2y+Q1[3]*x3y+Q2[0]*y2+Q2[1]*xy2
            if k==0: P=P+P0[0];Q=Q+Q0[0]
            X.append(sgn*P/(k+1));Y.append(sgn*Q/(k+1))
        return X,Y
def newton_vertex(f,z):
    x,y=z
    for _ in range(30):
        P,Q=f.val(x,y);(a,b),(c,d)=f.jac(x,y);D=a*d-b*c
        dx=(P*d-Q*b)/D;dy=(a*Q-c*P)/D
        x-=dx;y-=dy
        if abs(dx)+abs(dy)<mpfr(2)**(-PREC+12): break
    return x,y
def manifold(f,z,kind,towards,N=40):
    (a,b),(c,d)=f.jac(*z);T=a+d;D=a*d-b*c;R=gmpy2.sqrt(T*T/4-D)
    mu=T/2+R if kind=='u' else T/2-R
    # eigenvector
    v1=(b,mu-a);v2=(mu-d,c);v=v1 if abs(v1[0])+abs(v1[1])>abs(v2[0])+abs(v2[1]) else v2
    n=gmpy2.sqrt(v[0]**2+v[1]**2);v=(v[0]/n,v[1]/n)
    if v[0]*(towards[0]-z[0])+v[1]*(towards[1]-z[1])<0: v=(-v[0],-v[1])
    # shift the polynomials to z : compute series by Taylor coefficients of the field along the truncated curve
    P0,P1,P2,Q0,Q1,Q2=f.c
    X=[z[0],v[0]];Y=[z[1],v[1]]
    for n in range(2,N):
        Xn=X+[mpfr(0)];Yn=Y+[mpfr(0)]
        def m(u,w): 
            r=w[::-1]
            return [sum(map(mul,u[:k+1],r[len(r)-1-k:])) for k in range(n+1)]
        # only the n-th coefficient is needed, but the products need lower ones: cache
        if n==2:
            S={'x2':[],'x3':[],'x4':[],'x5':[],'xy':[],'x2y':[],'x3y':[],'y2':[],'xy2':[]}
            for k in range(2):
                _ext(S,X,Y,k)
        g=_coef(S,Xn,Yn,n,f.c)
        # (n mu - J) a = g
        A=n*mu-a;B=-b;C=-c;E=n*mu-d;De=A*E-B*C
        ax=(g[0]*E-B*g[1])/De;ay=(A*g[1]-C*g[0])/De
        X.append(ax);Y.append(ay);_ext(S,X,Y,n)
    sg=mpfr('0.05')
    while True:
        t=max(abs(X[-1]),abs(Y[-1]))*sg**(N-1)+max(abs(X[-2]),abs(Y[-2]))*sg**(N-2)
        if t<mpfr(2)**(-PREC+20): break
        sg*=mpfr('0.7')
    return hv(X,sg),hv(Y,sg)
def _conv(u,w,k): return sum(map(mul,u[:k+1],w[k::-1] if k>=0 else []))
def _ext(S,X,Y,k):
    S['x2'][k:]=[_conv(X,X,k)];S['x3'][k:]=[_conv(S['x2'],X,k)];S['x4'][k:]=[_conv(S['x3'],X,k)];S['x5'][k:]=[_conv(S['x4'],X,k)]
    S['xy'][k:]=[_conv(X,Y,k)];S['x2y'][k:]=[_conv(S['x2'],Y,k)];S['x3y'][k:]=[_conv(S['x3'],Y,k)];S['y2'][k:]=[_conv(Y,Y,k)];S['xy2'][k:]=[_conv(S['y2'],X,k)]
def _coef(S,X,Y,n,c):
    P0,P1,P2,Q0,Q1,Q2=c
    _ext(S,X,Y,n)
    s={k:S[k][n] for k in S}
    P=P0[1]*X[n]+P0[2]*s['x2']+P0[3]*s['x3']+P0[4]*s['x4']+P1[0]*Y[n]+P1[1]*s['xy']+P1[2]*s['x2y']+P2[0]*s['y2']
    Q=Q0[1]*X[n]+Q0[2]*s['x2']+Q0[3]*s['x3']+Q0[4]*s['x4']+Q0[5]*s['x5']+Q1[0]*Y[n]+Q1[1]*s['xy']+Q1[2]*s['x2y']+Q1[3]*s['x3y']+Q2[0]*s['y2']+Q2[1]*s['xy2']
    return P,Q
def flow(f,z,sgn,secs,maxev,maxstep=4000,box=5.0):
    """secs: list of (x,ylo,yhi) ; returns list of (index,y)"""
    x,y=z;ev=[];eps=mpfr(2)**(-PREC+8)
    for it in range(maxstep):
        X,Y=f.taylor(x,y,sgn)
        n1=max(abs(X[-1]),abs(Y[-1]));n2=max(abs(X[-2]),abs(Y[-2]))
        h=mpfr(10)
        if n1>0: h=min(h,gmpy2.exp(gmpy2.log(eps/n1)/(K-1)))
        if n2>0: h=min(h,gmpy2.exp(gmpy2.log(eps/n2)/(K-2)))
        sp=gmpy2.sqrt(X[1]**2+Y[1]**2)
        if sp>0: h=min(h,mpfr('0.06')/sp)
        xn=hv(X,h);yn=hv(Y,h)
        loc=[]
        for i,(sx,lo,hi) in enumerate(secs):
            f0=x-sx;f1=xn-sx
            if f0*f1<0:
                a=mpfr(0);b=h;t=h*f0/(f0-f1)
                for _ in range(80):
                    ft=hv(X,t)-sx
                    if ft==0: break
                    if ft*f0>0: a=t
                    else: b=t
                    tn=t-ft/dv(X,t)
                    if not(a<tn<b): tn=(a+b)/2
                    if abs(tn-t)<eps*h: t=tn;break
                    t=tn
                ye=hv(Y,t)
                if lo<ye<hi: loc.append((t,i,ye))
        loc.sort()
        for t,i,ye in loc:
            ev.append((i,ye))
            if len(ev)>=maxev: return ev
        x,y=xn,yn
        if abs(x-0.5)>box or abs(y)>box: return ev
    return ev

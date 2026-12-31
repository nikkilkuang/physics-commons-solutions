# Independent high-precision check of Prop. 5/6 on a real polynomial field (own Taylor integrator, gmpy2)
import gmpy2, sys, json, time
from gmpy2 import mpfr
from multiprocessing import Pool
gmpy2.get_context().precision=230
N=46; TOL=mpfr(10)**(-58)
l=[mpfr('1.5'),mpfr('1'),mpfr('1.7')]
H=mpfr('0.15')
# g_i = [a,b,c]
g=[[H,1-2*H,mpfr(-1)],[mpfr(0),mpfr(0),mpfr(0)],[H,-1-2*H,mpfr(1)]]
def pmul(a,b):
    r=[mpfr(0)]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b): r[i+j]+=u*v
    return r
def padd(a,b):
    n=max(len(a),len(b)); return [(a[i] if i<len(a) else mpfr(0))+(b[i] if i<len(b) else mpfr(0)) for i in range(n)]
# P = y^2*L + y*p1(x)+p0(x); Q = y^2*q2(x)+y*q1(x)+q0(x)
def base():
    P=[[mpfr(0)]*5,[mpfr(0)]*3,[mpfr(0)]]; Q=[[mpfr(0)]*6,[mpfr(0)]*4,[mpfr(0)]*2]
    for i in range(3):
        j,k=[m for m in range(3) if m!=i]
        # (y-gj)(y-gk)=y^2-(gj+gk)y+gj gk
        co=[pmul(g[j],g[k]),[-t for t in padd(g[j],g[k])],[mpfr(1)]]
        dg=[g[i][1],2*g[i][2]]
        for d in range(3):
            P[d]=padd(P[d],[l[i]*t for t in co[d]])
            Q[d]=padd(Q[d],[l[i]*t for t in pmul(co[d],dg)])
    return P,Q
MON=[(a,b,0) for b in range(3) for a in range(5) if a+2*b-1<=2]+[(a,b,1) for b in range(3) for a in range(5) if a+2*b-2<=2]
def field(mu):
    P,Q=base()
    P=[list(t) for t in P]; Q=[list(t) for t in Q]
    for (m,v) in mu.items():
        a,b,c=MON[m]; (P if c==0 else Q)[b][a]+=v
    return P,Q
def ev(F,x,y):
    P,Q=F
    def pol(c): 
        r=mpfr(0)
        for t in reversed(c): r=r*x+t
        return r
    return pol(P[0])+y*(pol(P[1])+y*pol(P[2])), pol(Q[0])+y*(pol(Q[1])+y*pol(Q[2]))
def jac(F,x,y):
    P,Q=F
    def pol(c):
        r=mpfr(0)
        for t in reversed(c): r=r*x+t
        return r
    def dp(c): return [k*c[k] for k in range(1,len(c))] or [mpfr(0)]
    return (pol(dp(P[0]))+y*(pol(dp(P[1]))+y*pol(dp(P[2]))), pol(P[1])+2*y*pol(P[2]),
            pol(dp(Q[0]))+y*(pol(dp(Q[1]))+y*pol(dp(Q[2]))), pol(Q[1])+2*y*pol(Q[2]))
class Ser:
    """incremental series for x,y and the products needed"""
    def __init__(s,F): s.P,s.Q=F
    def start(s,x0,y0):
        s.x=[x0]; s.y=[y0]; s.x2=[]; s.x3=[]; s.x4=[]; s.x5=[]; s.y2=[]; s.A=[];s.B=[];s.C=[];s.Dq=[]; 
    def rhs(s,n):
        """coefficient n of P(x(t),y(t)),Q(x(t),y(t)); needs x[0..n],y[0..n]"""
        x,y=s.x,s.y; R=range(n+1)
        s.x2.append(sum([x[i]*x[n-i] for i in R],mpfr(0)))
        s.x3.append(sum([s.x2[i]*x[n-i] for i in R],mpfr(0)))
        s.x4.append(sum([s.x2[i]*s.x2[n-i] for i in R],mpfr(0)))
        s.x5.append(sum([s.x4[i]*x[n-i] for i in R],mpfr(0)))
        P,Q=s.P,s.Q; one=1 if n==0 else 0
        # inner: A = p1(x)+p2*y ; P = p0(x)+y*A
        a=P[1][1]*x[n]+P[1][2]*s.x2[n]+P[2][0]*y[n]+(P[1][0] if n==0 else 0)
        s.A.append(a)
        # B = q1(x)+y*(q2(x)); q2=q20+q21 x
        s.C.append(Q[2][1]*x[n]+(Q[2][0] if n==0 else 0))
        b=Q[1][1]*x[n]+Q[1][2]*s.x2[n]+Q[1][3]*s.x3[n]+(Q[1][0] if n==0 else 0)+sum([y[i]*s.C[n-i] for i in R],mpfr(0))
        s.B.append(b)
        p=P[0][1]*x[n]+P[0][2]*s.x2[n]+P[0][3]*s.x3[n]+P[0][4]*s.x4[n]+(P[0][0] if n==0 else 0)+sum([y[i]*s.A[n-i] for i in R],mpfr(0))
        q=Q[0][1]*x[n]+Q[0][2]*s.x2[n]+Q[0][3]*s.x3[n]+Q[0][4]*s.x4[n]+Q[0][5]*s.x5[n]+(Q[0][0] if n==0 else 0)+sum([y[i]*s.B[n-i] for i in R],mpfr(0))
        return p,q
def taylor(F,x0,y0,sg):
    S=Ser(F); S.start(x0,y0)
    for n in range(N):
        p,q=S.rhs(n)
        S.x.append(sg*p/(n+1)); S.y.append(sg*q/(n+1))
    return S.x,S.y
def horner(c,h):
    r=mpfr(0)
    for t in reversed(c): r=r*h+t
    return r
def step(F,x0,y0,sg):
    X,Y=taylor(F,x0,y0,sg)
    h=None
    for k in (N-1,N):
        m=max(abs(X[k]),abs(Y[k]))
        if m>0:
            hh=gmpy2.exp(gmpy2.log(TOL/m)/k); h=hh if h is None else min(h,hh)
    return X,Y,h
def flow(F,x0,y0,sg,secs,maxstep=4000,box=mpfr(3)):
    """follow the orbit; secs = list of (name, xsec, ylo, yhi, dirsign or None). returns list generator of crossings"""
    x,y=x0,y0
    for _ in range(maxstep):
        X,Y,h=step(F,x,y,sg)
        x1,y1=horner(X,h),horner(Y,h)
        hits=[]
        for (nm,xs,ylo,yhi) in secs:
            if (x-xs)*(x1-xs)<0:
                # solve x(t)=xs on [0,h]
                a,b=mpfr(0),h; fa=x-xs
                t=h/2
                for _ in range(30):
                    fm=horner(X,t)-xs
                    if fm*fa>0: a=t
                    else: b=t
                    t=(a+b)/2
                dX=[k*X[k] for k in range(1,len(X))]
                for _ in range(8): t=t-(horner(X,t)-xs)/horner(dX,t)
                yy=horner(Y,t)
                if ylo<yy<yhi: hits.append((t,nm,yy))
        for (t,nm,yy) in sorted(hits): yield nm,yy
        x,y=x1,y1
        if abs(x)>box or abs(y)>box: return
    return
def saddle(F,x,y):
    for _ in range(12):
        a,b,c,d=jac(F,x,y); p,q=ev(F,x,y); D=a*d-b*c
        x,y=x-(d*p-b*q)/D, y-(-c*p+a*q)/D
    return x,y
def manifold(F,z,unst,dirx,s0):
    """local invariant manifold by the parametrisation method; dirx = sign of the x-direction"""
    x,y=z; a,b,c,d=jac(F,x,y); tr=a+d; D=a*d-b*c; R=gmpy2.sqrt(tr*tr-4*D)
    lam=(tr+R)/2 if unst else (tr-R)/2
    v=(b,lam-a) if abs(b)>abs(c)*mpfr('1e-3') else (lam-d,c)
    nrm=gmpy2.sqrt(v[0]**2+v[1]**2); v=(v[0]/nrm,v[1]/nrm)
    if v[0]*dirx<0: v=(-v[0],-v[1])
    v=(v[0]*s0,v[1]*s0)
    S=Ser(F); S.start(x,y); S.rhs(0); S.x.append(v[0]); S.y.append(v[1]); S.rhs(1)
    for n in range(2,N+1):
        # append zero and compute coefficient n, then solve
        S.x.append(mpfr(0)); S.y.append(mpfr(0))
        p,q=S.rhs(n)
        A,B,C,E=a-n*lam,b,c,d-n*lam; Dn=A*E-B*C
        wx,wy=-(E*p-B*q)/Dn, -(-C*p+A*q)/Dn
        S.x[n],S.y[n]=wx,wy
        # redo products with the right coefficient
        for L in (S.x2,S.x3,S.x4,S.x5,S.A,S.B,S.C): L.pop()
        S.rhs(n)
    err=max(abs(S.x[N]),abs(S.y[N]))
    return horner(S.x,mpfr(1)),horner(S.y,mpfr(1)),err
# saddles of the unperturbed field
r=gmpy2.sqrt(1+4*H*H)
Z0={'M':((1-2*H-r)/2,mpfr(0)),'J':((1-2*H+r)/2,mpfr(0)),'I':((1+2*H-r)/2,mpfr(0)),'N':((1+2*H+r)/2,mpfr(0)),'S1':(mpfr(0),H),'S2':(mpfr(1),-H)}
# arrows: name -> (start,end,xsec, sign of dx along the arrow)
AR={'S1M':('S1','M'),'S1J':('S1','J'),'S2J':('S2','J'),'MI':('M','I'),'JI':('J','I'),'JN':('J','N'),'IS1':('I','S1'),'IS2':('I','S2'),'NS2':('N','S2')}
line={'S1M':0,'S1J':0,'S2J':0,'MI':1,'JI':1,'JN':1,'IS1':2,'IS2':2,'NS2':2}
XS={a:(Z0[u][0]+Z0[v][0])/2 for a,(u,v) in AR.items()}
def secdef(a):
    xs=XS[a]; gi=g[line[a]]; yc=gi[0]+gi[1]*xs+gi[2]*xs*xs
    return (a,xs,yc-mpfr('0.045'),yc+mpfr('0.045'))
SECS=[secdef(a) for a in AR]
S0=mpfr('0.006')
def arc(args):
    F,a,which=args   # which 'u': unstable sep. of start; 's': stable sep of end
    gmpy2.get_context().precision=230
    u,v=AR[a]; dx=1 if Z0[v][0]>Z0[u][0] else -1
    if which=='u':
        z=saddle(F,*Z0[u]); x,y,e=manifold(F,z,True,dx,S0); sg=1
    else:
        z=saddle(F,*Z0[v]); x,y,e=manifold(F,z,False,-dx,S0); sg=-1
    for nm,yy in flow(F,x,y,sg,[secdef(a)]): return yy,e
def passage(args):
    """start on section a at height y, follow forward to section a2"""
    F,a,y,a2=args
    gmpy2.get_context().precision=230
    for nm,yy in flow(F,XS[a],y,1,[secdef(a2)]): return yy

# Double-double Taylor integrator (numba) for polynomial planar fields; own code of the referee
import numpy as np, numba as nb
from mpmath import mp, mpf, matrix
mp.prec=140
@nb.njit(inline='always')
def ts(a,b):
    s=a+b; bb=s-a; return s,(a-(s-bb))+(b-bb)
@nb.njit(inline='always')
def tp(a,b):
    p=a*b
    t=134217729.0*a; ah=t-(t-a); al=a-ah
    t=134217729.0*b; bh=t-(t-b); bl=b-bh
    return p,((ah*bh-p)+ah*bl+al*bh)+al*bl
@nb.njit(inline='always')
def add(ah,al,bh,bl):
    s,e=ts(ah,bh); t,f=ts(al,bl); e+=t; h=s+e; e=e-(h-s); e+=f; hh=h+e; return hh,e-(hh-h)
@nb.njit(inline='always')
def mul(ah,al,bh,bl):
    p,e=tp(ah,bh); e+=ah*bl+al*bh; h=p+e; return h,e-(h-p)
@nb.njit(inline='always')
def divs(ah,al,b):
    q=ah/b; p,e=tp(q,b); r=((ah-p)-e+al)/b; h=q+r; return h,r-(h-q)
@nb.njit(cache=True)
def conv(U,V,n):
    h=0.0;l=0.0
    for k in range(n+1):
        a,b=mul(U[k,0],U[k,1],V[n-k,0],V[n-k,1]); h,l=add(h,l,a,b)
    return h,l
@nb.njit(cache=True)
def series(x0,y0,p,q,N,XP,YP):
    # XP[a], YP[b] power series of x^a, y^b ; XP[1]=x, YP[1]=y
    A=p.shape[0];B=p.shape[1]
    XP[0,:,:]=0.0;YP[0,:,:]=0.0;XP[0,0,0]=1.0;YP[0,0,0]=1.0
    XP[1,0,0]=x0[0];XP[1,0,1]=x0[1];YP[1,0,0]=y0[0];YP[1,0,1]=y0[1]
    for n in range(N+1):
        for a in range(2,A):
            XP[a,n,0],XP[a,n,1]=conv(XP[a-1],XP[1],n)
        for b in range(2,B):
            YP[b,n,0],YP[b,n,1]=conv(YP[b-1],YP[1],n)
        if n==N: break
        fx=0.0;fxl=0.0;fy=0.0;fyl=0.0
        for a in range(A):
            for b in range(B):
                if p[a,b,0]!=0.0 or q[a,b,0]!=0.0:
                    if b==0: s=XP[a,n,0];t=XP[a,n,1]
                    elif a==0: s=YP[b,n,0];t=YP[b,n,1]
                    else: s,t=conv(XP[a],YP[b],n)
                    u,v=mul(p[a,b,0],p[a,b,1],s,t); fx,fxl=add(fx,fxl,u,v)
                    u,v=mul(q[a,b,0],q[a,b,1],s,t); fy,fyl=add(fy,fyl,u,v)
        XP[1,n+1,0],XP[1,n+1,1]=divs(fx,fxl,float(n+1)); YP[1,n+1,0],YP[1,n+1,1]=divs(fy,fyl,float(n+1))
@nb.njit(cache=True)
def ev(C,h,hl,N):
    s=C[N,0];l=C[N,1]
    for n in range(N-1,-1,-1):
        s,l=mul(s,l,h,hl); s,l=add(s,l,C[n,0],C[n,1])
    return s,l
@nb.njit(cache=True)
def ev1(C,h,N):
    s=C[N,0]
    for n in range(N-1,-1,-1): s=s*h+C[n,0]
    return s
@nb.njit(cache=True)
def run(x0,y0,p,q,sgn,xs,ye,dr,tol,maxcross,box,maxsteps,out,N):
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
                    # dd Newton
                    for _ in range(3):
                        a,b=ev(X,th,tl,N); a,b=add(a,b,-xs[i],0.0)
                        # derivative double
                        s=N*X[N,0]
                        for n in range(N-1,0,-1): s=s*th+n*X[n,0]
                        th,tl=add(th,tl,-a/s,-b/s)
                    a,b=ev(Y,th,tl,N)
                    # sign of xdot
                    s=N*X[N,0]
                    for n in range(N-1,0,-1): s=s*th+n*X[n,0]
                    if s*sgn*dr[i]<0 or abs(a-ye[i])>tol: continue
                    out[nc,0]=i;out[nc,1]=a;out[nc,2]=b;out[nc,3]=t+th;out[nc,4]=s*sgn; nc+=1
                    if nc>=maxcross: return nc
            xa=xb
        a,b=ev(X,h,0.0,N); x[0]=a;x[1]=b
        a,b=ev(Y,h,0.0,N); y[0]=a;y[1]=b; t+=h
        if x[0]<box[0] or x[0]>box[1] or y[0]<box[2] or y[0]>box[3]:
            out[nc,0]=-1; return nc
    out[nc,0]=-2
    return nc
def todd(v):
    v=mpf(v); h=float(v); return np.array([h,float(v-mpf(h))])
def frdd(a,b): return mpf(float(a))+mpf(float(b))
# --- mp part: polynomials as dict {(a,b):mpf}
def pval(p,x,y): return sum(c*x**a*y**b for (a,b),c in p.items())
def pdx(p): return {(a-1,b):a*c for (a,b),c in p.items() if a>0}
def pdy(p): return {(a,b-1):b*c for (a,b),c in p.items() if b>0}
def toarr(p,A=6,B=3):
    r=np.zeros((A,B,2))
    for (a,b),c in p.items(): r[a,b]=todd(c)
    return r
def newton(p,q,z):
    x,y=mpf(z[0]),mpf(z[1]); px,py,qx,qy=pdx(p),pdy(p),pdx(q),pdy(q)
    for _ in range(60):
        f=pval(p,x,y);g=pval(q,x,y);a,b,c,d=pval(px,x,y),pval(py,x,y),pval(qx,x,y),pval(qy,x,y)
        D=a*d-b*c; dx=(d*f-b*g)/D; dy=(-c*f+a*g)/D; x-=dx;y-=dy
        if abs(dx)+abs(dy)<mpf(2)**(-125): break
    return (x,y),(pval(px,x,y),pval(py,x,y),pval(qx,x,y),pval(qy,x,y))
def manifold(p,q,z,J,which,K=20):
    a,b,c,d=J; tr=a+d;de=a*d-b*c; r=mp.sqrt(tr*tr-4*de); lam=(tr+r)/2 if which=='u' else (tr-r)/2
    # eigenvector
    v1=(b,lam-a);v2=(lam-d,c); v=v1 if abs(v1[0])+abs(v1[1])>abs(v2[0])+abs(v2[1]) else v2
    n=mp.sqrt(v[0]**2+v[1]**2); v=(v[0]/n,v[1]/n)
    if v[0]<0: v=(-v[0],-v[1])
    A=max(k[0] for k in list(p)+list(q))+1;B=3
    X=[z[0],v[0]];Y=[z[1],v[1]]
    XP=[[mpf(1)]+[mpf(0)]*K]+[[mpf(0)]*(K+1) for _ in range(A-1)]
    YP=[[mpf(1)]+[mpf(0)]*K]+[[mpf(0)]*(K+1) for _ in range(B-1)]
    X+= [mpf(0)]*(K-1);Y+=[mpf(0)]*(K-1)
    def upd(n):
        XP[1][n]=X[n];YP[1][n]=Y[n]
        for a_ in range(2,A): XP[a_][n]=mp.fsum(XP[a_-1][k]*X[n-k] for k in range(n+1))
        for b_ in range(2,B): YP[b_][n]=mp.fsum(YP[b_-1][k]*Y[n-k] for k in range(n+1))
    upd(0);upd(1)
    keys=set(p)|set(q)
    for n in range(2,K+1):
        upd(n); fx=mpf(0);fy=mpf(0)
        for (a_,b_) in keys:
            s=mp.fsum(XP[a_][k]*YP[b_][n-k] for k in range(n+1)); fx+=p.get((a_,b_),0)*s;fy+=q.get((a_,b_),0)*s
        m11=n*lam-a;m12=-b;m21=-c;m22=n*lam-d;D=m11*m22-m12*m21
        X[n]=(m22*fx-m12*fy)/D;Y[n]=(-m21*fx+m11*fy)/D; upd(n)
    return X,Y,lam,((tr-r)/2,(tr+r)/2)
def start(X,Y,side,s=0.004):
    s=mpf(s)*side
    xx=mpf(0);yy=mpf(0)
    for k in range(len(X)-1,-1,-1): xx=xx*s+X[k];yy=yy*s+Y[k]
    return xx,yy

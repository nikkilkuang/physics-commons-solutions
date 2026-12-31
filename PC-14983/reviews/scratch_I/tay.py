# Own Taylor integrator (double precision, numba) for polynomial planar fields  P=sum p[a,b] x^a y^b, Q=sum q[a,b] x^a y^b (a<=5,b<=2)
import numpy as np, numba as nb, sympy as sp
ORD=28
@nb.njit(cache=True)
def series(x0,y0,p,q,N,X,Y):
    # fills Taylor coefficients of x(t),y(t) up to order N
    A,B=p.shape
    XP=np.zeros((A,N+1)); YP=np.zeros((B,N+1)); M=np.zeros((A,B,N+1))
    X[0]=x0;Y[0]=y0
    XP[0,0]=1.0; YP[0,0]=1.0
    for n in range(N+1):
        # powers coefficient n
        if n>0:
            XP[0,n]=0.0; YP[0,n]=0.0
        XP[1,n]=X[n]; YP[1,n]=Y[n]
        for a in range(2,A):
            s=0.0
            for k in range(n+1): s+=XP[a-1,k]*X[n-k]
            XP[a,n]=s
        for b in range(2,B):
            s=0.0
            for k in range(n+1): s+=YP[b-1,k]*Y[n-k]
            YP[b,n]=s
        if n==N: break
        fx=0.0; fy=0.0
        for a in range(A):
            for b in range(B):
                if p[a,b]!=0.0 or q[a,b]!=0.0:
                    s=0.0
                    if b==0: s=XP[a,n]
                    elif a==0: s=YP[b,n]
                    else:
                        for k in range(n+1): s+=XP[a,k]*YP[b,n-k]
                    fx+=p[a,b]*s; fy+=q[a,b]*s
        X[n+1]=fx/(n+1); Y[n+1]=fy/(n+1)
@nb.njit(cache=True)
def ev(C,h,N):
    s=C[N]
    for n in range(N-1,-1,-1): s=s*h+C[n]
    return s
@nb.njit(cache=True)
def run(x0,y0,p,q,sgn,xs,dirs,maxcross,box,maxsteps,out,N):
    """follow the orbit in time direction sgn, record crossings of the vertical lines xs[i] with x-direction dirs[i] (0=any).
       out[k]=(i,y,t). stops after maxcross crossings or when leaving box"""
    X=np.zeros(N+1);Y=np.zeros(N+1); t=0.0; nc=0
    x=x0;y=y0
    P=p*sgn;Q=q*sgn
    for st in range(maxsteps):
        series(x,y,P,Q,N,X,Y)
        m1=max(abs(X[N-1]),abs(Y[N-1]),1e-300); m2=max(abs(X[N]),abs(Y[N]),1e-300)
        sc=max(1.0,abs(x),abs(y))
        h=min((1e-17*sc/m1)**(1.0/(N-1)),(1e-17*sc/m2)**(1.0/N))*0.9
        # crossing check on subintervals
        K=8; xa=x; 
        for k in range(K):
            hb=h*(k+1)/K; xb=ev(X,hb,N)
            for i in range(xs.shape[0]):
                fa=xa-xs[i]; fb=xb-xs[i]
                if (fa<0 and fb>=0) or (fa>0 and fb<=0):
                    if dirs[i]!=0 and (fb-fa)*dirs[i]<0: continue
                    lo=h*k/K; hi=hb
                    for _ in range(80):
                        mid=0.5*(lo+hi); fm=ev(X,mid,N)-xs[i]
                        if (fm<0)==(fa<0): lo=mid
                        else: hi=mid
                    tm=0.5*(lo+hi)
                    out[nc,0]=i; out[nc,1]=ev(Y,tm,N); out[nc,2]=t+tm; nc+=1
                    if nc>=maxcross: return nc
            xa=xb
        x=ev(X,h,N); y=ev(Y,h,N); t+=h
        if x<box[0] or x>box[1] or y<box[2] or y>box[3]: return nc
    return nc
def polyarr(expr,x,y,A=6,B=3):
    p=np.zeros((A,B)); 
    for (a,b),c in sp.Poly(sp.expand(expr),x,y).terms(): p[a,b]=float(c)
    return p
def fval(p,x,y):
    A,B=p.shape; s=0.0
    for a in range(A):
        for b in range(B): s+=p[a,b]*x**a*y**b
    return s
def dx(p):
    r=np.zeros_like(p)
    for a in range(1,p.shape[0]): r[a-1]=a*p[a]
    return r
def dy(p):
    r=np.zeros_like(p)
    for b in range(1,p.shape[1]): r[:,b-1]=b*p[:,b]
    return r
def newton(p,q,z,it=30):
    z=np.array(z,float)
    for _ in range(it):
        F=np.array([fval(p,*z),fval(q,*z)])
        J=np.array([[fval(dx(p),*z),fval(dy(p),*z)],[fval(dx(q),*z),fval(dy(q),*z)]])
        dz=np.linalg.solve(J,F); z=z-dz
        if np.abs(dz).max()<1e-15: break
    J=np.array([[fval(dx(p),*z),fval(dy(p),*z)],[fval(dx(q),*z),fval(dy(q),*z)]])
    return z,J
def polymulser(a,b,n): # coefficient n of product
    return sum(a[k]*b[n-k] for k in range(n+1))
def manifold(p,q,z,J,which,K=14):
    """parametrisation z(s)=z+sum a_k s^k with s'=lam s; which='u' or 's'. returns coefficient array and lam"""
    w,V=np.linalg.eig(J); w=w.real; V=V.real
    i=np.argmax(w) if which=='u' else np.argmin(w)
    lam=w[i]; v=V[:,i]; v=v/np.linalg.norm(v)
    if v[0]<0: v=-v      # orientation: s>0 to the right
    A,B=p.shape
    X=np.zeros(K+1);Y=np.zeros(K+1);X[0],Y[0]=z;X[1],Y[1]=v
    def comp(n):
        XP=np.zeros((A,n+1));YP=np.zeros((B,n+1));XP[0,0]=1;YP[0,0]=1
        for a in range(1,A):
            XP[a]=np.convolve(XP[a-1],X[:n+1])[:n+1]
        for b in range(1,B):
            YP[b]=np.convolve(YP[b-1],Y[:n+1])[:n+1]
        fx=0;fy=0
        for a in range(A):
            for b in range(B):
                if p[a,b]!=0 or q[a,b]!=0:
                    s=float(np.dot(XP[a],YP[b][::-1])); fx+=p[a,b]*s; fy+=q[a,b]*s
        return np.array([fx,fy])
    for n in range(2,K+1):
        r=comp(n)   # with X[n]=Y[n]=0: f_n = J a_n + r  ; n lam a_n = J a_n + r
        an=np.linalg.solve(n*lam*np.eye(2)-J,r); X[n],Y[n]=an
    return X,Y,lam,w
def start(X,Y,side,s=0.02):
    s=s*side; n=len(X)
    return sum(X[k]*s**k for k in range(n)), sum(Y[k]*s**k for k in range(n))

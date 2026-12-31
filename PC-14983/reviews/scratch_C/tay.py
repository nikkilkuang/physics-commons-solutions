# double precision Taylor integrator (numba) for the field
#   P = sum l_i prod_{j!=i}F_j + dP , Q = sum l_i(2A_i x+B_i) prod_{j!=i}F_j + dQ ,  F_i=y-A_i x^2-B_i x-C_i
# par layout: l(3),A(3),B(3),C(3), p(6): 1,x,y,x^2,xy,x^3 ; q(9): 1,x,x^2,x^3,x^4,y,xy,x^2y,y^2     (27 numbers)
import numpy as np
from numba import njit
ORD=26
@njit(cache=True)
def tcoef(x0,y0,par,sgn,X,Y):
    K=ORD
    l1,l2,l3=par[0],par[1],par[2]
    A=par[3:6];B=par[6:9];C=par[9:12];p=par[12:18];q=par[18:27]
    xx=np.zeros(K);F1=np.zeros(K);F2=np.zeros(K);F3=np.zeros(K)
    G=np.zeros(K);xy=np.zeros(K);
    X[0]=x0;Y[0]=y0
    for k in range(K-1):
        s=0.0
        for j in range(k+1): s+=X[j]*X[k-j]
        xx[k]=s
        d=1.0 if k==0 else 0.0
        F1[k]=Y[k]-A[0]*s-B[0]*X[k]-C[0]*d
        F2[k]=Y[k]-A[1]*s-B[1]*X[k]-C[1]*d
        F3[k]=Y[k]-A[2]*s-B[2]*X[k]-C[2]*d
        g23=0.0;g13=0.0;g12=0.0;sxy=0.0;x3=0.0;x4=0.0;xxy=0.0;yy=0.0
        for j in range(k+1):
            g23+=F2[j]*F3[k-j]; g13+=F1[j]*F3[k-j]; g12+=F1[j]*F2[k-j]
            sxy+=X[j]*Y[k-j]; x3+=X[j]*xx[k-j]; x4+=xx[j]*xx[k-j]; xxy+=xx[j]*Y[k-j]; yy+=Y[j]*Y[k-j]
        G[k]=2*(l1*A[0]*g23+l2*A[1]*g13+l3*A[2]*g12)
        xG=0.0
        for j in range(k+1): xG+=X[j]*G[k-j]
        P=l1*g23+l2*g13+l3*g12 + p[0]*d+p[1]*X[k]+p[2]*Y[k]+p[3]*xx[k]+p[4]*sxy+p[5]*x3
        Q=xG+l1*B[0]*g23+l2*B[1]*g13+l3*B[2]*g12 + q[0]*d+q[1]*X[k]+q[2]*xx[k]+q[3]*x3+q[4]*x4+q[5]*Y[k]+q[6]*sxy+q[7]*xxy+q[8]*yy
        X[k+1]=sgn*P/(k+1);Y[k+1]=sgn*Q/(k+1)
@njit(cache=True)
def field(x,y,par):
    l1,l2,l3=par[0],par[1],par[2]
    A=par[3:6];B=par[6:9];C=par[9:12];p=par[12:18];q=par[18:27]
    F1=y-A[0]*x*x-B[0]*x-C[0];F2=y-A[1]*x*x-B[1]*x-C[1];F3=y-A[2]*x*x-B[2]*x-C[2]
    P=l1*F2*F3+l2*F1*F3+l3*F1*F2+p[0]+p[1]*x+p[2]*y+p[3]*x*x+p[4]*x*y+p[5]*x**3
    Q=l1*(2*A[0]*x+B[0])*F2*F3+l2*(2*A[1]*x+B[1])*F1*F3+l3*(2*A[2]*x+B[2])*F1*F2+q[0]+q[1]*x+q[2]*x*x+q[3]*x**3+q[4]*x**4+q[5]*y+q[6]*x*y+q[7]*x*x*y+q[8]*y*y
    return P,Q
@njit(cache=True)
def horner(c,t):
    s=0.0
    for k in range(len(c)-1,-1,-1): s=s*t+c[k]
    return s
@njit(cache=True)
def dhorner(c,t):
    s=0.0
    for k in range(len(c)-1,0,-1): s=s*t+k*c[k]
    return s
@njit(cache=True)
def stepsize(X,Y,tol):
    K=ORD
    n1=max(abs(X[K-1]),abs(Y[K-1])); n2=max(abs(X[K-2]),abs(Y[K-2]))
    h=1e9
    if n1>0: h=min(h,(tol/n1)**(1.0/(K-1)))
    if n2>0: h=min(h,(tol/n2)**(1.0/(K-2)))
    return h
@njit(cache=True)
def flow_events(x0,y0,par,sgn,secx,ylo,yhi,maxev,maxstep,box,out,fin):
    """follow orbit; record every crossing of the vertical segments x=secx[a], ylo[a]<y<yhi[a].
       out[k]=(a,y,direction sign, time). fin = final point. returns number of events, status in fin[3]"""
    X=np.zeros(ORD);Y=np.zeros(ORD)
    x,y=x0,y0; n=0; t=0.0; ns=len(secx)
    status=0
    for it in range(maxstep):
        tcoef(x,y,par,sgn,X,Y)
        h=stepsize(X,Y,1e-17)
        # limit displacement so that at most one crossing per section and per step
        sp=np.sqrt(X[1]**2+Y[1]**2)
        if sp>0: h=min(h,0.04/sp)
        xn=horner(X,h); yn=horner(Y,h)
        # events, ordered by time within the step
        evt=np.zeros((ns,3)); m=0
        for a in range(ns):
            f0=x-secx[a]; f1=xn-secx[a]
            if f0*f1<0 or (f1==0 and f0!=0):
                lo=0.0;hi=h
                th=h*f0/(f0-f1)
                for _ in range(60):
                    ft=horner(X,th)-secx[a]
                    if ft==0: break
                    if ft*f0>0: lo=th
                    else: hi=th
                    d=dhorner(X,th)
                    tn=th-ft/d if d!=0 else 0.5*(lo+hi)
                    if not (lo<tn<hi): tn=0.5*(lo+hi)
                    if abs(tn-th)<1e-17*h: 
                        th=tn;break
                    th=tn
                ye=horner(Y,th)
                if ylo[a]<ye<yhi[a]:
                    evt[m,0]=th;evt[m,1]=a;evt[m,2]=ye;m+=1
        # sort
        for i in range(m):
            for j in range(i+1,m):
                if evt[j,0]<evt[i,0]:
                    for kk in range(3):
                        tmp=evt[i,kk];evt[i,kk]=evt[j,kk];evt[j,kk]=tmp
        for i in range(m):
            out[n,0]=evt[i,1];out[n,1]=evt[i,2];out[n,2]=np.sign(xn-x);out[n,3]=t+evt[i,0];n+=1
            if n>=maxev:
                status=1;fin[0]=xn;fin[1]=yn;fin[2]=t+h;fin[3]=status;return n
        x,y=xn,yn;t+=h
        if abs(x-0.5)>box or abs(y)>box:
            status=2;break
        if sp<1e-13:
            status=3;break
    fin[0]=x;fin[1]=y;fin[2]=t;fin[3]=status
    return n

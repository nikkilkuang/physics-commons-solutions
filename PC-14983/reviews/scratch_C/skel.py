import numpy as np, math
from tay import *
from darboux import make
NAMES=['M','S1','I',"I'",'S2',"M'"]
ARROWS=[('S1','M'),('M','I'),('S1',"I'"),('I','S2'),("I'","M'"),("M'",'S2'),('I','S1'),("I'",'I'),('S2',"I'")]
LINE={('S1','M'):0,('S1',"I'"):0,('S2',"I'"):0,('M','I'):1,("I'",'I'):1,("I'","M'"):1,('I','S1'):2,('I','S2'):2,("M'",'S2'):2}
class Skel:
    def __init__(s,c,l,sp,sq,asym=(1,1,1,1)):
        s.c=np.array(c,float);s.l=np.array(l,float)
        hp,hq=make(c,l,sp,sq,asym)
        par=np.zeros(27)
        par[0:3]=l
        # F_i=y-c x(x-1)-hp-(hq-hp)x = y - c x^2 -(hq-hp-c) x - hp
        par[3:6]=s.c; par[6:9]=hq-hp-s.c; par[9:12]=hp
        s.par0=par
        # vertices
        def inter(i,j):
            r=np.sort(np.roots([par[3+i]-par[3+j],par[6+i]-par[6+j],par[9+i]-par[9+j]]).real); return r
        a=inter(0,1);b=inter(0,2);cc=inter(1,2)
        cur=lambda i,x: par[3+i]*x*x+par[6+i]*x+par[9+i]
        s.cur=cur
        X={'M':(a[0],1),"I'":(a[1],1),'S1':(b[0],0),'S2':(b[1],0),'I':(cc[0],1),"M'":(cc[1],1)}
        s.v0={n:np.array([X[n][0],cur(X[n][1],X[n][0])]) for n in NAMES}
        s.secx=np.zeros(9);s.secy=np.zeros(9)
        for k,(u,w) in enumerate(ARROWS):
            i=LINE[(u,w)]
            s.secx[k]=0.5*(s.v0[u][0]+s.v0[w][0]); s.secy[k]=cur(i,s.secx[k])
        # section windows : nearest curves above and below at the same x -> window half-width
        s.win=np.zeros(9)
        for k,(u,w) in enumerate(ARROWS):
            i=LINE[(u,w)]
            oth=[abs(cur(j,s.secx[k])-s.secy[k]) for j in range(3) if j!=i]
            s.win[k]=0.45*min(oth)
        s.J0=None
    def full(s,al):
        p=s.par0.copy(); p[12:]+=al; return p
    def jac(s,z,par):
        h=1e-6
        J=np.zeros((2,2))
        for j in range(2):
            e=np.zeros(2);e[j]=h
            f1=np.array(field(z[0]+e[0],z[1]+e[1],par));f2=np.array(field(z[0]-e[0],z[1]-e[1],par))
            J[:,j]=(f1-f2)/(2*h)
        return J
    def vertices(s,par):
        V={}
        for n in NAMES:
            z=s.v0[n].copy()
            for _ in range(50):
                f=np.array(field(z[0],z[1],par)); J=s.jac(z,par)
                dz=np.linalg.solve(J,f); z=z-dz
                if np.abs(dz).max()<1e-16: break
            V[n]=z
        return V
    def manifold(s,z,par,kind,towards,sig=None,N=20):
        """power series of the (un)stable manifold; returns starting point on the branch pointing towards 'towards'"""
        J=s.jac(z,par)
        # accurate Jacobian through Taylor shift : use polynomial shift by finite field? do exact derivative with complex step
        h=1e-30
        J=np.zeros((2,2))
        for j in range(2):
            zz=[complex(z[0]),complex(z[1])]; zz[j]+=1j*h
            f=field_py(zz[0],zz[1],par); J[0,j]=f[0].imag/h;J[1,j]=f[1].imag/h
        w,U=np.linalg.eig(J); w=w.real;U=U.real
        k=np.argmax(w) if kind=='u' else np.argmin(w)
        mu=w[k];xi=U[:,k]
        if xi@(np.array(towards)-z)<0: xi=-xi
        # series
        a=np.zeros((2,N)); a[:,0]=z; a[:,1]=xi*1.0
        for n in range(2,N):
            g=ncoef(a,par,n)  # n-th coefficient of the field on the partial sum (a_n=0)
            a[:,n]=np.linalg.solve(n*mu*np.eye(2)-J,g)
        # choose sigma s.t. last terms < 1e-17
        sg=0.05
        while True:
            t=max(np.abs(a[:,N-1]).max()*sg**(N-1),np.abs(a[:,N-2]).max()*sg**(N-2))
            if t<1e-18: break
            sg*=0.8
        if sig is not None: sg=min(sg,sig)
        pw=sg**np.arange(N)
        return a@pw, mu
def field_py(x,y,par):
    l1,l2,l3=par[0],par[1],par[2]
    A=par[3:6];B=par[6:9];C=par[9:12];p=par[12:18];q=par[18:27]
    F1=y-A[0]*x*x-B[0]*x-C[0];F2=y-A[1]*x*x-B[1]*x-C[1];F3=y-A[2]*x*x-B[2]*x-C[2]
    P=l1*F2*F3+l2*F1*F3+l3*F1*F2+p[0]+p[1]*x+p[2]*y+p[3]*x*x+p[4]*x*y+p[5]*x**3
    Q=l1*(2*A[0]*x+B[0])*F2*F3+l2*(2*A[1]*x+B[1])*F1*F3+l3*(2*A[2]*x+B[2])*F1*F2+q[0]+q[1]*x+q[2]*x*x+q[3]*x**3+q[4]*x**4+q[5]*y+q[6]*x*y+q[7]*x*x*y+q[8]*y*y
    return P,Q
def ncoef(a,par,n):
    # n-th Taylor coefficient of the field along x=sum a0k s^k , y=sum a1k s^k truncated (a[:,n]=0 at call)
    X=a[0,:n+1];Y=a[1,:n+1]
    m=lambda u,v: np.convolve(u,v)[:n+1]
    xx=m(X,X); one=np.zeros(n+1);one[0]=1
    A=par[3:6];B=par[6:9];C=par[9:12];p=par[12:18];q=par[18:27];l=par[0:3]
    F=[Y-A[i]*xx-B[i]*X-C[i]*one for i in range(3)]
    G=[m(F[1],F[2]),m(F[0],F[2]),m(F[0],F[1])]
    P=sum(l[i]*G[i] for i in range(3))
    Q=sum(l[i]*m(2*A[i]*X+B[i]*one,G[i]) for i in range(3))
    xy=m(X,Y);x3=m(X,xx);x4=m(xx,xx);xxy=m(xx,Y);yy=m(Y,Y)
    P=P+p[0]*one+p[1]*X+p[2]*Y+p[3]*xx+p[4]*xy+p[5]*x3
    Q=Q+q[0]*one+q[1]*X+q[2]*xx+q[3]*x3+q[4]*x4+q[5]*Y+q[6]*xy+q[7]*xxy+q[8]*yy
    return np.array([P[n],Q[n]])

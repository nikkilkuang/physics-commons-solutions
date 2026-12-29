# FD/FE test of Lemma B.7 at a pole: quarter-disc chart (P): q=dd^2+Q dt^2, qbar=q+N^2 df^2, N const, f=T-d*phi(t^2,d).
# solve int A grad u . grad phi=0, u=0 on t=0, free on d=0, data on t=1,d=1.  Y=u/(t beta~).
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
def solve(n,Afun,data):
    h=1.0/n; idx=lambda i,j:i*(n+1)+j      # i: t index, j: d index ; P1 elements on a uniform mesh, both diagonals averaged
    T,D=np.meshgrid(np.arange(n+1)*h,np.arange(n+1)*h,indexing='ij')
    rows=[];cols=[];vals=[]
    I,J=np.meshgrid(np.arange(n),np.arange(n),indexing='ij'); I=I.ravel();J=J.ravel()
    def tri(p,w):
        P=[(I+a,J+b) for a,b in p]
        X=np.array([[a*h,b*h] for a,b in p]); M=np.linalg.inv(np.c_[np.ones(3),X]); G=M[1:,:] # grads
        area=h*h/2
        ct=sum((a) for a,b in p)/3.;cd=sum((b) for a,b in p)/3.
        A11,A12,A22=Afun((I+ct)*h,(J+cd)*h)
        for r in range(3):
            for s in range(3):
                v=w*area*(A11*G[0,r]*G[0,s]+A12*(G[0,r]*G[1,s]+G[1,r]*G[0,s])+A22*G[1,r]*G[1,s])
                rows.append(idx(*P[r]));cols.append(idx(*P[s]));vals.append(v)
    for p in ([(0,0),(1,0),(1,1)],[(0,0),(1,1),(0,1)],[(0,0),(1,0),(0,1)],[(1,0),(1,1),(0,1)]): tri(p,0.5)
    N=(n+1)**2; K=sp.csr_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(N,N))
    u=np.zeros(N); t=T.ravel();d=D.ravel(); bd=(t==0)|(np.isclose(t,1))|(np.isclose(d,1)); u[bd]=data(t[bd],d[bd]); fr=~bd
    u[fr]=sla.spsolve(K[fr][:,fr].tocsc(),-(K[fr][:,bd]@u[bd])); return u.reshape(n+1,n+1),h
NN=1.3
def A_smooth(t,d):
    a=1+.3*t*t+.2*d+.1*t*t*d; b=.4-.3*t*t+.2*d; c=.5+t*t/7-d/9; Q=a+b*t*t-c*c*t**4/a
    ft=-d*(2*t/3+2*t*d/5); fd=-(1+t*t/3+d/2+2*t*t*d/5)
    gtt=Q+NN**2*ft**2; gtd=NN**2*ft*fd; gdd=1+NN**2*fd**2; det=gtt*gdd-gtd**2; s=np.sqrt(det)
    return gdd/s,-gtd/s,gtt/s
def beta(t,d): return np.sqrt(1+.3*t*t+.2*d+.1*t*t*d)
data=lambda t,d: t*(1+.5*d-.3*t*t)
print('smooth case at a pole: Y(0+,0), slope of Y in t at t->0 along sigma (must ->0), Y_tt')
for n in (40,80,160,320):
    u,h=solve(n,A_smooth,data); 
    k=lambda x:int(round(x*n)); ts=np.array([k(.05),k(.1),k(.15),k(.2)])*h
    Y=np.array([u[k(x),0]/(x*beta(x,0)) for x in (.05,.1,.15,.2)])
    c=np.polyfit(ts,Y,3)   # Y ~ c3+c2 t + c1 t^2+...
    print('n=%4d  Y0=%.6f  linear coeff=%.2e  quadratic coeff=%.4f  Y at one mesh cell=%.6f'%(n,c[3],c[2],c[1],u[1,0]/(h*beta(h,0))))
print('structure with sigma, Gamma not orthogonal at the pole (constant coefficients, cos(angle)=a): exponent of Y=rho/t')
for a in (0.5,-0.5):
    def A_c(t,d,a=a):
        s=np.sqrt(1-a*a); o=np.ones_like(t); return o/s,-a*o/s,o/s
    u,h=solve(320,A_c,lambda t,d:t*(1+.2*d))
    r=np.array([4,8,16])*h; Y=np.array([u[i,0]/(i*h) for i in (4,8,16)]); ex=np.log(Y[1:]/Y[:-1])/np.log(2); ang=np.arccos(a)
    print(' a=%+.1f angle=%.4f  measured exponent %s   predicted pi/(2 angle)-1=%.4f'%(a,ang,np.round(ex,4),np.pi/(2*ang)-1))

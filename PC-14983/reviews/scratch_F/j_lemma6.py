import numpy as np
from scipy.integrate import solve_ivp, quad
c=np.array([-1.,.3,1.4]); l=np.array([3.,1.,4.]); L=l.sum()
G=lambda z:sum(l[i]*np.prod([z-c[j] for j in range(3) if j!=i]) for i in range(3)); F=lambda z:-2*L*np.prod([z-cj for cj in c])
def epoly(e): return np.polyfit(c,e,2)
def sep(i,e,side):
    # invariant manifold of the saddle near X=0 (or 1), integrated in X: dc/dX=((X-1/2)F(c)+e(c))/(Z G(c))
    pe=epoly(e); N=lambda X,z:(X-.5)*F(z)+np.polyval(pe,z)
    X0=0. if side==0 else 1.
    z=c[i]
    for _ in range(50):
        h=1e-6; z-=N(X0,z)/((N(X0,z+h)-N(X0,z-h))/(2*h))
    h=1e-6; lam=(N(X0,z+h)-N(X0,z-h))/(2*h); dX=(2*X0-1)*G(z)  # X'=dX (X-X0)
    slope=F(z)/(dX-lam)    # (c-z)=slope*(X-X0): slope*dX=lam*slope+F(z)
    s=1e-5 if side==0 else -1e-5
    r=solve_ivp(lambda X,y:[N(X,y[0])/((X*(X-1))*G(y[0]))],(X0+s,.5),[z+slope*s],rtol=1e-12,atol=1e-14,method='LSODA')
    return r.y[0,-1]
D=lambda e:np.array([sep(i,e,0)-sep(i,e,1) for i in range(3)])
h=1e-4; M=np.array([(D(h*np.eye(3)[j])-D(-h*np.eye(3)[j]))/(2*h) for j in range(3)]).T
k=[-4**(L/l[i])*quad(lambda X:(X*(1-X))**(L/l[i]-1),0,1)[0]/G(c[i]) for i in range(3)]
print(np.round(M,6)); print('formula',np.round(k,6)); print('Delta(0)',D(np.zeros(3)))

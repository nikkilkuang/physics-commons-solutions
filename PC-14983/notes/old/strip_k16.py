"""Strip of four triangles cut out by three parabolas (J_10 rescaling chart), numerics in double precision.
A: y=0, B: y=gB(x)=(1-t)(x-x3)(x-x6), C: y=gC(x)=(x-x2)(x-x5); C-B=t(x-x1)(x-x4)."""
import numpy as np
from numpy.polynomial import polynomial as P
from scipy.optimize import fsolve
GX,GW=np.polynomial.legendre.leggauss(16)
MON=[(0,0),(1,0),(2,0),(3,0),(4,0),(0,1),(1,1),(2,1),(3,1)]   # last one is the leading term x^3 y
def geom(x1,x3,x4,x6,t):
    R=t*np.array([x1*x4,-(x1+x4),1])+(1-t)*np.array([x3*x6,-(x3+x6),1])
    r=np.roots(R[::-1]); x2,x5=min(r.real),max(r.real)
    gB=(1-t)*np.array([x3*x6,-(x3+x6),1]); gC=np.array([x2*x5,-(x2+x5),1])
    return dict(t=t,X=np.array([x1,x2,x3,x4,x5,x6]),gA=np.zeros(3),gB=gB,gC=gC)
def H(G,x,y): return y*(y-P.polyval(x,G['gB']))*(y-P.polyval(x,G['gC']))
def derivs(G,x,y):
    b=P.polyval(x,G['gB']);c=P.polyval(x,G['gC']);b1=P.polyval(x,P.polyder(G['gB']));c1=P.polyval(x,P.polyder(G['gC']))
    b2=2*G['gB'][2];c2=2*G['gC'][2]
    Hy=3*y*y-2*(b+c)*y+b*c; Hx=-(b1+c1)*y*y+(b1*c+b*c1)*y
    Hyy=6*y-2*(b+c); Hxy=-2*(b1+c1)*y+(b1*c+b*c1); Hxx=-(b2+c2)*y*y+(b2*c+2*b1*c1+b*c2)*y
    return Hx,Hy,Hxx,Hxy,Hyy
def saddles(G):
    X=G['X'];C=lambda x:P.polyval(x,G['gC'])
    return np.array([[X[0],C(X[0])],[X[1],0],[X[2],0],[X[3],C(X[3])],[X[4],0],[X[5],0]])
def cells(G):
    X=G['X'];A,B,C=G['gA'],G['gB'],G['gC']
    # list of (xa,xb,lower,upper)
    return [[(X[0],X[1],C,B),(X[1],X[2],A,B)],
            [(X[1],X[2],C,A),(X[2],X[3],C,B)],
            [(X[2],X[3],B,A),(X[3],X[4],C,A)],
            [(X[3],X[4],B,C),(X[4],X[5],B,A)]]
def integ(G,cell,f):
    s=0.
    for xa,xb,lo,up in cell:
        xm,h=(xa+xb)/2,(xb-xa)/2
        for gx,gw in zip(GX,GW):
            x=xm+h*gx; l,u=P.polyval(x,lo),P.polyval(x,up); ym,k=(l+u)/2,(u-l)/2
            y=ym+k*GX; s=s+gw*h*k*np.sum(GW*f(x,y))
    return s
def centre(G,i):
    S=saddles(G); 
    # maximise |H| in cell on grid then Newton
    best=None
    for xa,xb,lo,up in cells(G)[i]:
        xs=np.linspace(xa,xb,41)[1:-1]
        for x in xs:
            l,u=P.polyval(x,lo),P.polyval(x,up); ys=np.linspace(l,u,41)[1:-1]
            h=np.abs(H(G,x,ys)); j=h.argmax()
            if best is None or h[j]>best[0]: best=(h[j],x,ys[j])
    z=np.array(best[1:])
    for _ in range(50):
        Hx,Hy,Hxx,Hxy,Hyy=derivs(G,*z); d=np.linalg.solve([[Hxx,Hxy],[Hxy,Hyy]],[Hx,Hy]); z=z-d
        if np.abs(d).max()<1e-14*(1+np.abs(z).max()): break
    return z
def pinned(G):
    """coefficients of q (basis MON, leading coeff of x^3 y = 1) with q(A_i)=0 and int_{K_i} q = 0"""
    A=np.array([centre(G,i) for i in range(4)]); M=[]
    for i in range(4): M.append([A[i,0]**a*A[i,1]**b for a,b in MON])
    for i in range(4): 
        area=integ(G,cells(G)[i],lambda x,y:np.ones_like(y))
        M.append([integ(G,cells(G)[i],lambda x,y,a=a,b=b:x**a*y**b)/area for a,b in MON])
    M=np.array(M); sol=np.linalg.solve(M[:,:8],-M[:,8]); return np.append(sol,1.),M,A
def avals(G):
    q,M,A=pinned(G); S=saddles(G); a=[];om=[]
    for x,y in S:
        Hx,Hy,Hxx,Hxy,Hyy=derivs(G,x,y); D=Hxy**2-Hxx*Hyy; w=np.sqrt(D); om.append(w)
        a.append(sum(c*x**i*y**j for c,(i,j) in zip(q,MON))/w)
    return np.array(a),np.array(om),q,np.linalg.cond(M[:,:8]/np.linalg.norm(M[:,:8],axis=0)),A
if __name__=='__main__':
    rng=np.random.default_rng(0)
    for k in range(12):
        t=rng.uniform(.1,.9); g=rng.dirichlet([1,1,1]); x=np.cumsum([0,*g])-.5
        G=geom(x[0],x[1],x[2],x[3],t); a,om,q,c,A=avals(G)
        f=[a[i]+a[i+1]+a[i+2] for i in range(4)]
        print(f't={t:.3f} gaps={np.round(g,3)} a={np.round(a/np.abs(a).max(),4)} f={np.round(np.array(f)/np.abs(a).max(),4)} rel={np.sum(a/om)/np.sum(np.abs(a/om)):.1e} cond={c:.1e}')

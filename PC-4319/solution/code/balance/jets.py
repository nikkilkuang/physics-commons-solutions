"""Second-order jets (value, gradient, Hessian) in 3 variables, vectorised: exact derivatives without finite differences."""
import numpy as np
class Jet:
    __slots__=('f','g','h')
    def __init__(s,f,g,h): s.f,s.g,s.h=f,g,h
    @staticmethod
    def const(c,n,dt=np.longdouble): return Jet(np.full(n,c,dt),np.zeros((n,3),dt),np.zeros((n,3,3),dt))
    @staticmethod
    def coords(X):
        n=len(X); out=[]
        for i in range(3):
            g=np.zeros((n,3),X.dtype); g[:,i]=1; out.append(Jet(X[:,i].copy(),g,np.zeros((n,3,3),X.dtype)))
        return out
    def _w(s,o): return o if isinstance(o,Jet) else Jet.const(o,len(s.f),s.f.dtype)
    def __add__(s,o): o=s._w(o); return Jet(s.f+o.f,s.g+o.g,s.h+o.h)
    __radd__=__add__
    def __neg__(s): return Jet(-s.f,-s.g,-s.h)
    def __sub__(s,o): return s+(-s._w(o))
    def __rsub__(s,o): return s._w(o)-s
    def __mul__(s,o):
        o=s._w(o); c=s.g[:,:,None]*o.g[:,None,:]
        return Jet(s.f*o.f,s.f[:,None]*o.g+o.f[:,None]*s.g,s.f[:,None,None]*o.h+o.f[:,None,None]*s.h+c+np.swapaxes(c,1,2))
    __rmul__=__mul__
    def comp(s,F,F1,F2): return Jet(F,F1[:,None]*s.g,F1[:,None,None]*s.h+F2[:,None,None]*s.g[:,:,None]*s.g[:,None,:])
    def pow(s,p): return s.comp(s.f**p,p*s.f**(p-1),p*(p-1)*s.f**(p-2))
    def inv(s): return s.pow(-1)
    def __truediv__(s,o): return s*s._w(o).inv()
    def __rtruediv__(s,o): return s._w(o)*s.inv()
def smoothstep(t):
    """C^4 cut-off jet function: 1 for t<=1, 0 for t>=2 (degree-9 polynomial)"""
    x=np.clip(t.f-1,0,1); c=[126,-420,540,-315,70]
    F=1-sum(ck*x**(5+k) for k,ck in enumerate(c)); F1=-sum((5+k)*ck*x**(4+k) for k,ck in enumerate(c)); F2=-sum((5+k)*(4+k)*ck*x**(3+k) for k,ck in enumerate(c))
    return t.comp(F,F1,F2)
def dot(a,b): return np.einsum('ni,ni->n',a,b)
def einstein(N,u,Lam=3):
    """E = Ein(g4)+Lam g4 for g4 = N^2 dtau^2 + u^4 |dx|^2; returns E_tautau and E_ij"""
    n=len(N.f); I=np.eye(3,dtype=N.f.dtype)[None]; U,Nn=u.f,N.f
    lu=np.trace(u.h,axis1=1,axis2=2); lN=np.trace(N.h,axis1=1,axis2=2); uu=dot(u.g,u.g); uN=dot(u.g,N.g)
    e=lambda a:a[:,None,None]
    oo=lambda a,b:a[:,:,None]*b[:,None,:]
    Ric=-2*u.h/e(U)+6*oo(u.g,u.g)/e(U**2)-e(2*uu/U**2+2*lu/U)*I
    R=-8*lu/U**5
    HN=N.h-2/e(U)*(oo(u.g,N.g)+oo(N.g,u.g)-e(uN)*I); LN=(lN+2*uN/U)/U**4
    Eij=Ric-HN/e(Nn)+e((-R/2+LN/Nn+Lam)*U**4)*I
    return Nn**2*(-R/2+Lam),Eij
def hess4(phi,N,u):
    """2 nabla^2 phi for g4: (tautau, ij)"""
    I=np.eye(3,dtype=N.f.dtype)[None]; e=lambda a:a[:,None,None]; oo=lambda a,b:a[:,:,None]*b[:,None,:]
    H=phi.h-2/e(u.f)*(oo(u.g,phi.g)+oo(phi.g,u.g)-e(dot(u.g,phi.g))*I)
    return 2*N.f*dot(N.g,phi.g)/u.f**4,2*H

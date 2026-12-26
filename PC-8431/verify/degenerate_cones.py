"""cone factors c_-, c_+ of the two axis rods adjacent to a degenerate horizon (point zeta), from residues of the axis functions f_j (contour sums)"""
import numpy as np
from axis_solver import build,product
Cm=np.diag([-1.,1.,-1.])
def laurent(fun,z0,rad,order,M=64):
    ph=np.exp(2j*np.pi*(np.arange(M)+.5)/M); return (sum(fun(z0+rad*p)*(rad*p)**(-order) for p in ph)/M).real
def cones_degenerate(r,outer=False):
    """outer=True: also return c_1 and c_{n-1}, the cone factors of the finite axis rods next to the two semi-infinite ones (1 if there is none on that side)"""
    x,V,hor,l,chi,z=r['x'],r['V'],r['hor'],r['l'],r['chi'],r['z']; n=len(z); h=hor; eta,vec=build(x,l,chi,V,hor)
    F0=lambda k:-Cm@product(complex(k),eta,vec,z)@Cm; S=sum(.5*np.outer(eta[j],vec[j]) for j in range(n-1)); b0,b1=2*S[0,2],2*S[1,2]
    allv=np.zeros((n+1,3)); allv[0,2]=1; allv[n,1]=1
    for j in range(n-1): allv[j+1]=vec[j]
    def f(j,k):
        if j==0: return F0(k)[2,2]
        xL=2*(k-z[0]); M=np.array([[-1,0,b0/xL],[0,-1,b1/xL],[0,0,1/xL]],complex)
        for m in range(j-1): M=M@(np.eye(3)+np.outer(eta[m],vec[m])/(2*(k-z[m+1])))
        y=(allv[j]/(2*(k-z[j-1])))@np.linalg.inv(M); return y@F0(k)@y
    rad=lambda i:.3*min(abs(z[m]-z[i]) for m in range(n) if z[m]!=z[i]); cm=cp=c1=cn=1.; ok=True
    for i in range(h):
        a=laurent(lambda k:f(i,k),z[i],rad(i),-1); b=laurent(lambda k:f(i+1,k),z[i],rad(i),-1); ok&=a<0 and b>0; cm*=abs(a/b); c1=np.sqrt(cm) if i==0 else c1
    for i in range(n-1,h+1,-1):
        a=laurent(lambda k:f(i,k),z[i],rad(i),-1); b=laurent(lambda k:f(i+1,k),z[i],rad(i),-1); ok&=a<0 and b>0; cp*=abs(b/a); cn=np.sqrt(cp) if i==n-1 else cn
    q=F0(1.3j*(1+z[-1])+z[-1]); clean=abs(q-q.T).max()<1e-7
    out=np.sqrt(abs(cm)),np.sqrt(abs(cp)),bool(ok),bool(clean)
    return out+(c1,cn) if outer else out

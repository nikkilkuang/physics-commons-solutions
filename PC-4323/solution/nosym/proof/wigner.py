"""Polynomial fields on S^3 that are invariant (up to signs) under the group F of order 16, and constant matrices.
Typed function (q,p,im), degree <= n:   F = i^im * sum_c e^{i(al t1 + be t2)} sum_j v[c,j] T_{|m|,|n|,j}(x) ,   v real, (m,n)=(2al-q, 2be-al-q), al = p mod 2, degree |m|+|n|+2j,
  t1=2phi1-phi2, t2=2phi2, x=cos^2(theta) (z1=sin(theta)e^{i phi1}, z2=cos(theta)e^{i phi2}),  T_{m,n,j}=x^{n/2}(1-x)^{m/2}P_j^{(m,n)}(2x-1) normalised in L^2(0,1).
A component of charge q is the component along W=E1-iE2 (q=1), a function (q=0), ... ; real components: f_c1 = Re F, f_c2 = -Im F.  E_a acts inside every degree."""
import numpy as np
class Typ:
    """list of the charges c of a type for degree <= n"""
    cache={}
    def __new__(cls,q,p,n):
        k=(q,p%2,n)
        if k in cls.cache: return cls.cache[k]
        s=super().__new__(cls); cls.cache[k]=s; s.q,s.p,s.n=k; A=(n+abs(q))//2+1; al=np.arange(-A,A+1); al=al[(al-p)%2==0]; B=(n+A+abs(q))//2+1; be=np.arange(-B,B+1)
        a,b=np.meshgrid(al,be,indexing='ij'); a,b=a.ravel(),b.ravel(); m=2*a-q; nn=2*b-a-q; L0=abs(m)+abs(nn); ok=(L0<=n)
        s.al,s.be,s.m,s.nn=a[ok],b[ok],m[ok],nn[ok]; s.L0=L0[ok]; s.nl=(n-s.L0)//2+1; s.nc=len(s.al); s.J=(n//2+1); s.neg=None; s.idx={(int(x),int(y)):i for i,(x,y) in enumerate(zip(s.al,s.be))}
        s.deg=s.L0[:,None]+2*np.arange(s.J)[None]; s.mask=s.deg<=n; return s
def dW(T,v):
    """W=E1-iE2 : type q -> q+1, coefficient factor i (returned real array belongs to im+1)"""
    U=Typ(T.q+1,T.p,T.n); o=np.zeros((U.nc,U.J)); k=(T.m+T.nn)/2; sg=np.where(T.m>0,-1.0,1.0)
    for i in range(T.nc):
        r=U.idx.get((int(T.al[i]),int(T.be[i])))
        L=T.deg[i,:T.nl[i]]; f=2*sg[i]*np.sqrt(np.maximum((L/2+k[i])*(L/2-k[i]+1),0))*v[i,:T.nl[i]]
        if r is None: assert abs(f).max()==0; continue
        d=(U.L0[r]-T.L0[i])//2      # same degree: index shift
        if d>=0: o[r,:len(L)-d]=f[d:]; assert d==0 or abs(f[:d]).max()==0
        else: o[r,-d:-d+len(L)]=f
    return U,o
def dB(T,v):
    """Wbar=E1+iE2 : type q -> q-1"""
    U=Typ(T.q-1,T.p,T.n); o=np.zeros((U.nc,U.J)); k=(T.m+T.nn)/2; sg=np.where(T.m>=0,-1.0,1.0)
    for i in range(T.nc):
        r=U.idx.get((int(T.al[i]),int(T.be[i]))); L=T.deg[i,:T.nl[i]]; f=2*sg[i]*np.sqrt(np.maximum((L/2-k[i])*(L/2+k[i]+1),0))*v[i,:T.nl[i]]
        if r is None: assert abs(f).max()==0; continue
        d=(U.L0[r]-T.L0[i])//2
        if d>=0: o[r,:len(L)-d]=f[d:]; assert d==0 or abs(f[:d]).max()==0
        else: o[r,-d:-d+len(L)]=f
    return U,o
def d3(T,v): return T,(T.m+T.nn)[:,None]*v
def embed(T,v,n):
    """coefficients in the list for degree n (larger: zeros, smaller: truncation)"""
    U=Typ(T.q,T.p,n); o=np.zeros((U.nc,U.J))
    for i in range(U.nc):
        r=T.idx.get((int(U.al[i]),int(U.be[i])))
        if r is not None: k=min(T.nl[r],U.nl[i]); o[i,:k]=v[r,:k]
    return U,o
r2=np.sqrt(2.0); es=np.einsum; eps=np.zeros((3,3,3))
for a,b,c in ((0,1,2),(1,2,0),(2,0,1)): eps[a,b,c]=1; eps[b,a,c]=-1
OR=-1                             # orientation: (E1,E2,E3) is negative ; [E_a,E_b]=-2 eps_abc E_c
BT=np.zeros((6,3,3)); BT[0,2,2]=1; BT[1,0,0]=BT[1,1,1]=1/r2; BT[2,0,0]=1/r2; BT[2,1,1]=-1/r2; BT[3,0,1]=BT[3,1,0]=1/r2; BT[4,0,2]=BT[4,2,0]=1/r2; BT[5,1,2]=BT[5,2,1]=1/r2      # orthonormal basis of the symmetric matrices
JT=np.zeros((3,11,11))            # J_l on the 11 components (symmetric tensor in the basis BT, phi, a, q)
for l in range(3):
    for k in range(6):
        h=BT[k]; g=-np.einsum('jm,mk->jk',eps[:,:,l],h)-np.einsum('km,jm->jk',eps[:,:,l],h); JT[l,:6,k]=np.einsum('mjk,jk->m',BT,g)
    JT[l,7:10,7:10]=-eps[:,:,l]
sigm=np.zeros((3,4,4))
for i in range(3):
    for a in range(3):
        for k in range(3): sigm[i,a,k]+=OR*eps[a,i,k]
    sigm[i,i,3]+=1; sigm[i,3,i]-=1

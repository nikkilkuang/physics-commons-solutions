"""Transforms on S^3 for fields invariant (up to the sign of A) under the group of order 16.
Typed function (q,p,im): F(x,t) = i^im * sum_{al = p mod 2, be} e^{i(al t1+be t2)} sum_j v[c,j] T_{m,n,j}(x),  v real, (m,n) = (2al-q, 2be-al-q), degree |m|+|n|+2j <= n.
T_{m,n,j} = x^{|n|/2} y^{|m|/2} P_j^{(|m|,|n|)}(2x-1) normalised in L^2(dx) (y=1-x), so the functions T e^{ict} are orthonormal for the invariant measure of mass 1.
q: charge under the rotation of the frame (component along W=E1-iE2 has q=1).  Real tensor components: f_i = Re(kap_i F).  E_a acts inside every degree."""
import os,sys
NT=int(os.environ.get('NT','8')); os.environ.setdefault('OPENBLAS_NUM_THREADS',str(NT)); os.environ.setdefault('NUMBA_NUM_THREADS',str(NT))
import numpy as np, numba as nb
from scipy.special import gammaln,roots_legendre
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
@nb.njit(parallel=True,cache=True,fastmath=False)
def _syn(M,N,nl,v,lx,ly,t,lnB,G):
    nc=len(M); Nx=len(t)
    for c in nb.prange(nc):
        a=float(M[c]); b=float(N[c]); ab=a+b; p0=np.zeros(Nx); p1=np.empty(Nx); L=nl[c]
        for i in range(Nx): p1[i]=np.exp(.5*(a*ly[i]+b*lx[i]-lnB[c]))
        bl=0.0
        for l in range(L):
            vv=v[c,l]
            if vv!=0:
                for i in range(Nx): G[i,c]+=vv*p1[i]
            if l+1<L:
                al=(b*b-a*a)/((2*l+ab)*(2*l+ab+2)) if (l>0 or ab>0) else 0.0
                k=l+1.0
                bn=2/(2+ab)*np.sqrt((1+a)*(1+b)/(3+ab)) if l==0 else 2/(2*k+ab)*np.sqrt(k*(k+a)*(k+b)*(k+ab)/((2*k+ab-1)*(2*k+ab+1)))
                for i in range(Nx): q=((t[i]-al)*p1[i]-bl*p0[i])/bn; p0[i]=p1[i]; p1[i]=q
                bl=bn
@nb.njit(parallel=True,cache=True,fastmath=False)
def _ana(M,N,nl,H,lx,ly,t,lnB,w,v):
    nc=len(M); Nx=len(t)
    for c in nb.prange(nc):
        a=float(M[c]); b=float(N[c]); ab=a+b; p0=np.zeros(Nx); p1=np.empty(Nx); L=nl[c]
        for i in range(Nx): p1[i]=np.exp(.5*(a*ly[i]+b*lx[i]-lnB[c]))
        bl=0.0
        for l in range(L):
            s=0.0
            for i in range(Nx): s+=w[i]*H[i,c]*p1[i]
            v[c,l]+=s
            if l+1<L:
                al=(b*b-a*a)/((2*l+ab)*(2*l+ab+2)) if (l>0 or ab>0) else 0.0
                k=l+1.0
                bn=2/(2+ab)*np.sqrt((1+a)*(1+b)/(3+ab)) if l==0 else 2/(2*k+ab)*np.sqrt(k*(k+a)*(k+b)*(k+ab)/((2*k+ab-1)*(2*k+ab+1)))
                for i in range(Nx): q=((t[i]-al)*p1[i]-bl*p0[i])/bn; p0[i]=p1[i]; p1[i]=q
                bl=bn
class Grid:
    """quadrature exact for products of total degree <= deg ; x-nodes ix (chunk)"""
    def __init__(s,deg,ix=None,Nx=None,N1=None,N2=None):
        s.deg=deg; s.NX=Nx or deg//2+1; a=deg//2+2; b=(3*deg)//4+4; s.N1=N1 or 4*int(np.ceil((a+1)/4)); s.N2=N2 or b+1; t,w=roots_legendre(s.NX); x=(1+t)/2; ix=np.arange(s.NX) if ix is None else np.asarray(ix); s.ix=ix; s.t=t[ix]; s.x=x[ix]; s.w=w[ix]/2; s.Nx=len(ix)
        s.lx=np.log((1+s.t)/2); s.ly=np.log((1-s.t)/2); s.t1=2*np.pi*(np.arange(s.N1//4)+.5)/s.N1; s.t2=2*np.pi*(np.arange(s.N2)+.5)/s.N2; s.n1=s.N1//4; s.P=s.Nx*s.n1*s.N2; s.shape=(s.Nx,s.n1,s.N2); s.W=np.broadcast_to(s.w[:,None,None]/(s.n1*s.N2),s.shape)
    def _tab(s,T):
        key=(T.q,T.p,T.n)
        if not hasattr(s,'_c'): s._c={}
        if key not in s._c:
            als=np.unique(T.al); bes=np.arange(T.be.min(),T.be.max()+1); s._c[key]=(np.searchsorted(als,T.al),T.be-bes[0],len(als),len(bes),np.exp(1j*np.outer(s.t1,als)),np.exp(1j*np.outer(s.t2,bes)),gammaln(abs(T.m)+1)+gammaln(abs(T.nn)+1)-gammaln(abs(T.m)+abs(T.nn)+2))
        return s._c[key]
    def syn(s,T,v,im=0):
        ia,ib,na,nb_,e1,e2,lnB=s._tab(T); G=np.zeros((s.Nx,T.nc)); _syn(abs(T.m),abs(T.nn),T.nl,v,s.lx,s.ly,s.t,lnB,G); X=np.zeros((s.Nx,na,nb_)); X[:,ia,ib]=G
        Y=X@e2.T; F=np.matmul(e1[None],Y); return F*1j if im else F          # (Nx,n1,N2) complex
    def ana(s,T,F,im=0,v=None):
        """adds the contribution of the chunk to the coefficients"""
        ia,ib,na,nb_,e1,e2,lnB=s._tab(T); 
        if im: F=-1j*F
        Y=np.matmul(np.conj(e1.T)[None],F)/(s.n1*s.N2); X=np.real(Y@np.conj(e2)); H=np.ascontiguousarray(X[:,ia,ib]); 
        if v is None: v=np.zeros((T.nc,T.J))
        _ana(abs(T.m),abs(T.nn),T.nl,H,s.lx,s.ly,s.t,lnB,s.w,v); return v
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
if __name__=='__main__':
    rng=np.random.default_rng(0); n=12; G=Grid(2*n+2)
    for q,p in ((0,0),(1,1),(2,0),(-1,0),(3,1)):
        T=Typ(q,p,n); v=np.where(T.mask,rng.standard_normal((T.nc,T.J)),0); F=G.syn(T,v); u=G.ana(T,F); print(q,p,'nc',T.nc,'round trip %.1e'%abs(u-v).max(),end=' ')
        # derivative against finite differences of the true function f=F e^{-iq chi}: use commutator [W,Wbar] = 2i[E1,E2] = -4i E3
        U,a=dW(T,v); U2,b=dB(U,a); S,c=dB(T,v); S2,d=dW(S,c); print('commutator defect %.1e'%abs(-(d-b)-(-4j*1j*d3(T,v)[1]).real).max())

"""Certified evaluation of fields on S^3.

Typed function (q,p,im), degree <= n:  F(x,t) = i^im * sum_c e^{i(al t1 + be t2)} sum_j v[c,j] T_{|m|,|n|,j}(x),  (m,n)=(2al-q,2be-al-q), degree |m|+|n|+2j
(class Typ of wigner.py; T = Jacobi functions, orthonormal in L^2(0,1)).
All tables (T at the nodes, exponentials) are computed in ball arithmetic (Arb) and rounded to double, so every table entry T has an error <= 2^-52 |T| + 1e-39.
syn() returns the values and a bound for the total error (tables + rounding): K*u*sum|v||T| with K = 2*(number of terms of the longest chain of sums + 20)."""
import os,sys
if not __debug__: raise SystemExit("do not run with python -O or PYTHONOPTIMIZE: the inequalities are enforced by assert")
NT=int(os.environ.get('NT','14'))
for k in ('OPENBLAS_NUM_THREADS','NUMBA_NUM_THREADS','OMP_NUM_THREADS'): os.environ.setdefault(k,str(NT))
import numpy as np, multiprocessing as mp
from wigner import Typ,dW,dB,d3,embed
from flint import arb,ctx
U=2.0**-53; PREC=200
_NODES=None
def _rows(args):
    pairs,n=args; ctx.prec=PREC; X,Yy,Tt=_NODES; out=[]; pw={}
    def power(L,k,tag):
        if (tag,k) not in pw: pw[tag,k]=[v**k for v in L]
        return pw[tag,k]
    for a,b in pairs:          # a=|m| (power of sqrt y), b=|n| (power of sqrt x)
        J=(n-a-b)//2+1; ab=a+b; lnB=None
        c0=(arb(ab+1)*arb(ab).fac()/(arb(a).fac()*arb(b).fac())).sqrt()          # 1/sqrt(B(a+1,b+1))
        p1=[c0*u*v for u,v in zip(power(X,b,0),power(Yy,a,1))]; p0=[arb(0)]*len(X); bl=arb(0); R=np.empty((J,len(X)))
        for l in range(J):
            for i,v in enumerate(p1):
                assert v.rad()<=abs(v.mid())*arb(2)**-80+arb(10)**-40; R[l,i]=float(v.mid())
            if l+1<J:
                k=l+1; al=arb(b*b-a*a)/((2*l+ab)*(2*l+ab+2)) if (l>0 or ab>0) else arb(0)
                bn=(arb(4*k*(k+a)*(k+b)*(k+ab))/((2*k+ab-1)*(2*k+ab+1))).sqrt()/(2*k+ab) if l>0 else 2*(arb((1+a)*(1+b))/(3+ab)).sqrt()/(2+ab)
                q=[((t-al)*u-bl*v)/bn for t,u,v in zip(Tt,p1,p0)]; p0=p1; p1=q; bl=bn
        out.append(((a,b),R))
    return out
class CGrid:
    """product grid theta_i, t1=2pi(i+1/2)/(4 n1) (i<n1, quarter: the rest follows from the symmetry group), t2=2pi(k+1/2)/N2; z1=sin(theta)e^{i phi1}, z2=cos(theta)e^{i phi2}, x=cos^2 theta.
    gauss=False: theta_i=(i+1/2)pi/(2Nx) (covering); gauss=True: x_i Gauss-Legendre nodes (quadrature)."""
    def __init__(s,Nx,n1,N2,gauss=False,nmax=0,both=True):
        s.Nx,s.n1,s.N2,s.gauss=Nx,n1,N2,gauss; ctx.prec=PREC; pi=arb.pi()
        if gauss:
            nd=[arb.legendre_p_root(Nx,k,weight=True) for k in range(Nx)]; tt=[a for a,w in nd]; s.w=np.array([float((w/2).mid()) for a,w in nd]); xs=[((1+t)/2).sqrt() for t in tt]; ys=[((1-t)/2).sqrt() for t in tt]
        else: th=[(2*i+1)*pi/(4*Nx) for i in range(Nx)]; tt=[(2*t).cos() for t in th]; xs=[t.cos() for t in th]; ys=[t.sin() for t in th]; s.w=None
        s.x=np.array([float((v*v).mid()) for v in xs]); s._n=(xs,ys,tt); s.T={}; s.nmax=-1; s.shape=(Nx,n1,N2); s.P=Nx*n1*N2
        c=[(pi*j/(4*n1)) for j in range(8*n1)]; s._c1=np.array([float(v.cos().mid()) for v in c]),np.array([float(v.sin().mid()) for v in c]); c=[(pi*j/N2) for j in range(2*N2)]; s._c2=np.array([float(v.cos().mid()) for v in c]),np.array([float(v.sin().mid()) for v in c]); s._e={}
        if nmax: s.tables(nmax)
    @staticmethod
    def cover(D,r,nmax=0):
        """grid with oversampling r for honest functions of degree <= D; .loss(D) = factor sup <= loss*max over the grid"""
        Nx=int(np.ceil(D*r/2)); n1=int(np.ceil(D*r/4)); return CGrid(Nx,n1,int(np.ceil(D*r)),nmax=nmax)
    @staticmethod
    def quad(D,nmax=0):
        """exact quadrature for scalar polynomials of total degree <= D"""
        return CGrid(D//4+2,(D//2+2)//4+1,(3*D)//4+4,gauss=True,nmax=nmax)
    def loss(s,D):
        assert not s.gauss; a=[D*np.pi/(4*s.Nx),D*np.pi/(8*s.n1),D*np.pi/(2*s.N2)]; assert max(a)<1.5; return 1/np.prod(np.cos(a))*(1+1e-12)
    def tables(s,n):
        if n<=s.nmax: return
        global _NODES; _NODES=s._n; pairs=[(a,b) for a in range(n+1) for b in range(n+1-a)]; k=max(1,4*NT); ch=[pairs[i::k] for i in range(k)]
        with mp.get_context('fork').Pool(NT) as pool: res=pool.map(_rows,[(c,n) for c in ch if c],chunksize=1)
        s.T={key:R for r in res for key,R in r}; s.nmax=n
    def _exp(s,T):
        k=(T.q,T.p,T.n)
        if k not in s._e:
            als=np.unique(T.al); bes=np.arange(T.be.min(),T.be.max()+1); i1=np.outer(2*np.arange(s.n1)+1,als)%(8*s.n1); i2=np.outer(bes,2*np.arange(s.N2)+1)%(2*s.N2)
            s._e[k]=(np.searchsorted(als,T.al),T.be-bes[0],len(als),len(bes),s._c1[0][i1],s._c1[1][i1],s._c2[0][i2],s._c2[1][i2])
        return s._e[k]
    def radial(s,T,v,ix=slice(None)):
        """sum_j v T at the x-nodes: (Nx',nc) and the sum of absolute values over all charges (Nx')"""
        s.tables(T.n); nx=len(range(*ix.indices(s.Nx))); G=np.zeros((nx,T.nc)); A=np.zeros(nx)
        for c in range(T.nc):
            nl=T.nl[c]; vv=v[c,:nl]
            if not np.any(vv): continue
            t=s.T[abs(int(T.m[c])),abs(int(T.nn[c]))][:nl,ix]; G[:,c]=vv@t; A+=np.abs(vv)@np.abs(t)
        return G,A
    def syn(s,T,v,im=0,ix=slice(None),extra=0):
        """values (Nx',n1,N2) complex, error bound per x-node (Nx',1,1); extra: additional relative rounding (in u) of the coefficients"""
        ia,ib,na,nb,c1,s1,c2,s2=s._exp(T); G,A=s.radial(T,v,ix); X=np.zeros((len(G),na,nb)); X[:,ia,ib]=G; Yc=X@c2; Ys=X@s2; F=np.empty((len(G),s.n1,s.N2),complex); F.real=c1@Yc-s1@Ys; F.imag=c1@Ys+s1@Yc
        if im%4==1: F*=1j
        elif im%4==2: F=-F
        elif im%4==3: F*=-1j
        return F,(2*(T.J+na+nb+20+extra)*U*A+1e-30)[:,None,None]
    def ana(s,T,F,im=0,ix=slice(None),v=None):
        """projection (not certified; Gauss grid)"""
        ia,ib,na,nb,c1,s1,c2,s2=s._exp(T); F=F*(-1j)**im; Fr,Fi=F.real,F.imag          # sum conj(e1 e2) F, real part
        Yr=np.swapaxes(c1,0,1)@Fr+np.swapaxes(s1,0,1)@Fi; Yi=np.swapaxes(c1,0,1)@Fi-np.swapaxes(s1,0,1)@Fr; X=(Yr@c2.T+Yi@s2.T)/(s.n1*s.N2); H=X[:,ia,ib]*s.w[ix][:,None]; s.tables(T.n); v=np.zeros((T.nc,T.J)) if v is None else v
        for c in range(T.nc): nl=T.nl[c]; v[c,:nl]+=s.T[abs(int(T.m[c])),abs(int(T.nn[c]))][:nl,ix]@H[:,c]
        return v

"""Rigorous arithmetic (ARB balls) for functions
      f(S,eta) = sum_{|j|<=Jmax, j=par mod 2} sum_{n<=N} a_{jn} e^{ijS/2} T_n(w) + (error),   w = 2 eta/b - 1,   a_{-j,n} = conj(a_{jn}).
FC.a has shape (K+1,N+1); row k holds j = par+2k.  FC.err bounds sup |error| over |Im S|<=strip and eta in the closed ellipse D1 with
foci 0,b and Bernstein parameter rho1.  par=0: 2pi-periodic, par=1: 2pi-antiperiodic in S.  Every returned bound is an upper bound.
Polynomial parts are real for real (S,eta); all operations below act pointwise in S, hence the bounds hold on the whole strip."""
import numpy as np, flint
from flint import arb, acb, arb_mat, acb_poly
class X: pass
Z=acb(0)
def rho_of(b,semi):  s=arb(semi[0])/semi[1]*2/(arb(b[0])/b[1]); return s+(s*s+1).sqrt()          # (rho-1/rho)/2*b/2 = semi-minor axis
def setup(b,semi,prec=230,strip=(0,1)):
    flint.ctx.prec=prec; X.strip=arb(strip[0])/strip[1]; X.b=arb(b[0])/b[1]; X.bb=b; X.rho1=rho_of(b,semi); X.etamax=up(X.b/2*(1+(X.rho1+1/X.rho1)/2))
def up(x): return arb(x.upper()) if isinstance(x,arb) else arb(x)
def coshn(N,rho):
    out=[arb(1)]; p=arb(1)
    for n in range(1,N+1): p=p*rho; out.append((p+1/p)/2)
    return out                                                      # sup over E_rho of |T_n|
class FC:
    __slots__=('a','par','err')
    def __init__(s,a,par=0,err=0): s.a=a; s.par=par; s.err=arb(err)
    K=property(lambda s:s.a.shape[0]-1); N=property(lambda s:s.a.shape[1]-1)
    def colsum(s):
        w=[(arb(1) if (k==0 and s.par==0) else 2*(X.strip*(s.par+2*k)/2).cosh()) for k in range(s.K+1)]; return [sum((abs(s.a[k,n])*w[k] for k in range(s.K+1) if s.a[k,n] is not Z),arb(0)) for n in range(s.N+1)]
    def norm(s,rho=None,err=True):
        """upper bound of sup |f| over |Im S|<=strip and eta in E_rho (rho<=rho1; default rho1)"""
        return up(sum((c*h for c,h in zip(s.colsum(),coshn(s.N,rho if rho is not None else X.rho1))),arb(0))+(s.err if err else 0))
    def poly(s): return FC(s.a,s.par)
    def __add__(s,o):
        if not isinstance(o,FC): assert s.par==0; r=s.a.copy(); r[0,0]=r[0,0]+acb(o); return FC(r,0,s.err)
        assert s.par==o.par; K,N=max(s.K,o.K),max(s.N,o.N); r=zeros(K,N); r[:s.K+1,:s.N+1]=s.a; q=r[:o.K+1,:o.N+1]; r[:o.K+1,:o.N+1]=q+o.a; return FC(r,s.par,up(s.err+o.err))
    __radd__=__add__
    def __neg__(s): return FC(-s.a,s.par,s.err)
    def __sub__(s,o): return s+(-o)
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o):
        if isinstance(o,FC): return mul(s,o)
        c=arb(o); return FC(s.a*acb(c),s.par,up(s.err*abs(c)))
    __rmul__=__mul__
    def trunc(s,K,N):
        """drop coefficients beyond (K,N) and replace the kept ones by exact midpoints; everything dropped goes to err"""
        K,N=min(K,s.K),min(N,s.N); d=s.a.copy(); r=zeros(K,N)
        for k in range(K+1):
            for n in range(N+1):
                v=s.a[k,n]
                if v is not Z: m=acb(v.real.mid(),v.imag.mid()); r[k,n]=m; d[k,n]=v-m
        return FC(r,s.par,up(s.err+FC(d,s.par).norm()))
    def dS(s):
        assert not (s.err>0); r=s.a.copy()
        for k in range(s.K+1): r[k]=s.a[k]*acb(0,arb(s.par+2*k)/2)
        return FC(r,s.par)
    def flt(s): return np.array([[complex(float(v.real.mid()),float(v.imag.mid())) for v in r] for r in s.a])
def zeros(K,N): a=np.empty((K+1,N+1),dtype=object); a[:]=Z; return a
def mul(f,g):
    W=2*(f.N+g.N)+1; H=arb(1)/2
    def flat(h):
        jm=h.par+2*h.K; L=[Z]*((jm+1)*W); N=h.N              # index of j: (j+jm)/2
        for k in range(h.K+1):
            j=h.par+2*k; p=(j+jm)//2*W+N; m=(jm-j)//2*W+N
            for n in range(N+1):
                v=h.a[k,n]
                if v is Z: continue
                if n: v=v*H
                L[p+n]=v; L[p-n]=v
                if j: c=v.conjugate(); L[m+n]=c; L[m-n]=c
        return acb_poly(L),jm
    A,j1=flat(f); B,j2=flat(g); P=A*B; jm=j1+j2; N=f.N+g.N; par=jm%2; K=(jm-par)//2; r=zeros(K,N); dg=P.degree()
    for k in range(K+1):
        o=(par+2*k+jm)//2*W+N
        for n in range(N+1):
            if o+n<=dg: v=P[o+n]; r[k,n]=v if n==0 else v*2
    e=arb(0)
    if f.err>0 or g.err>0: e=up(f.norm(err=False)*g.err+g.norm(err=False)*f.err+f.err*g.err)
    return FC(r,par,e)
def prod(K,N,*fs):
    """product with truncation to (K,N) after every multiplication"""
    r=fs[0]
    for f in fs[1:]: r=mul(r,f).trunc(K,N)
    return r
# ---- exact operations along eta on coefficient arrays (T_n(w), w=2eta/b-1); acts on numpy object arrays (rows = harmonics)
def _int(a):                                                         # int_0^eta
    K,n=a.shape; R=np.empty((K,n+1),dtype=object); R[:]=Z
    for k in range(n):
        c=a[:,k]
        if k==0: R[:,1]=R[:,1]+c
        elif k==1: R[:,2]=R[:,2]+c*(arb(1)/4)
        else: R[:,k+1]=R[:,k+1]+c*(arb(1)/(2*(k+1))); R[:,k-1]=R[:,k-1]-c*(arb(1)/(2*(k-1)))
    R=R*acb(X.b/2); s=np.array([Z]*K,dtype=object)
    for k in range(n+1): s=s+(R[:,k] if k%2==0 else -R[:,k])
    R[:,0]=R[:,0]-s; return R
def _mul(a):                                                         # multiplication by eta=b/2(1+w)
    K,n=a.shape; R=np.empty((K,n+1),dtype=object); R[:]=Z; h=arb(1)/2; R[:,:n]=a
    for k in range(n):
        if k==0: R[:,1]=R[:,1]+a[:,0]
        else: R[:,k-1]=R[:,k-1]+a[:,k]*h; R[:,k+1]=R[:,k+1]+a[:,k]*h
    return R*acb(X.b/2)
def _div(F):
    """division by eta of a series that vanishes identically at eta=0 (w=-1).  Closed form (no unstable recursion):
       (T_m(w)-(-1)^m)/(1+w) = 2 sum'_{k<m} (-1)^{m-1-k}(m-k) T_k(w)   (' : k=0 term halved)."""
    K,n=F.shape; G=np.empty((K,n-1),dtype=object); s0=np.array([Z]*K,dtype=object); s1=s0
    for k in range(n-2,-1,-1):
        c=F[:,k+1] if (k+1)%2==0 else -F[:,k+1]; s0=s0+c; s1=s1+c*(k+1); v=s1-s0*k; G[:,k]=(v if k%2 else -v)*(2 if k else 1)
    return G*acb(2/X.b)
# averages A_m[f](eta) = eta^{-(m+1)} int_0^eta t^m f(t)dt,  |A_m[delta]| <= sup|delta|/(m+1) on domains star-shaped w.r.t. 0
def avg(f,m=0):
    a=f.a
    for _ in range(m): a=_mul(a)
    a=_int(a)
    for _ in range(m+1): a=_div(a)
    return FC(a,f.par,up(f.err/(m+1)))
def eta(): r=zeros(0,1); r[0,0]=acb(X.b/2); r[0,1]=acb(X.b/2); return FC(r)
def teta(f): return FC(mul(eta(),f.poly()).a,f.par,up(f.err*X.etamax))              # eta*f
def deta(f):
    """d/d eta of a polynomial (err must be 0)"""
    assert not (f.err>0); r=zeros(f.K,max(f.N-1,0)); c=2/X.b
    for k in range(f.K+1):
        s=[Z]*(f.N+3)
        for n in range(f.N-1,-1,-1): s[n]=s[n+2]+f.a[k,n+1]*(2*(n+1))
        for n in range(f.N): r[k,n]=s[n]*(c if n else c/2)
    return FC(r,f.par)
def chebT(N,w):
    """T_0..T_N at a real point w in [-1,1]; via cos(n arccos w) because the three-term recursion blows up in ball arithmetic"""
    if isinstance(w,int): return [arb(w)**n for n in range(N+1)]
    t=w.acos(); return [(t*n).cos() for n in range(N+1)]
def trace(f,e):
    """f(S,e) for e in {0,1} as a function constant in eta (e must lie in D1)"""
    T=chebT(f.N,-1 if e==0 else 2*arb(e)/X.b-1)
    r=zeros(f.K,0)
    for k in range(f.K+1): r[k,0]=sum((f.a[k,n]*T[n] for n in range(f.N+1)),acb(0))
    return FC(r,f.par,f.err)
def grid(K,N,par):
    """equispaced S-nodes on [0,2pi) and Gauss-Chebyshev nodes adapted to interpolation of size (K,N)"""
    M=2*K+2 if par==0 else 2*K+3; pi=arb.pi(); return [2*pi*k/M for k in range(M)],[-((pi*(2*i+1)/(2*(N+1))).cos()) for i in range(N+1)]
def values(f,S,w):
    """polynomial part on the grid S x w (real matrix of balls)"""
    js=[f.par+2*k for k in range(f.K+1)]; Er=arb_mat([[(s*j/2).cos()*(2 if j else 1) for j in js] for s in S]); Ei=arb_mat([[(s*j/2).sin()*(2 if j else 1) for j in js] for s in S])
    T=[chebT(f.N,v) for v in w]
    R=arb_mat([[f.a[k,n].real for n in range(f.N+1)] for k in range(f.K+1)]); I=arb_mat([[f.a[k,n].imag for n in range(f.N+1)] for k in range(f.K+1)]); return (Er*R-Ei*I)*arb_mat(T).transpose()
def interp(val,K,N,par):
    """exact-midpoint polynomial interpolating the table val (arb_mat on grid(K,N,par)); no error claim attached"""
    pi=arb.pi(); M=val.nrows(); n1=N+1; cs=[(pi*q/(2*n1)).cos() for q in range(4*n1)]
    c=val*arb_mat([[cs[(n*(2*i+1))%(4*n1)]*((-1)**n)*(1 if n==0 else 2)/n1 for n in range(n1)] for i in range(n1)]); js=[par+2*k for k in range(K+1)]
    R=arb_mat([[(pi*j*k/M).cos()/M for k in range(M)] for j in js])*c; I=arb_mat([[-(pi*j*k/M).sin()/M for k in range(M)] for j in js])*c; r=zeros(K,N)
    for q in range(K+1):
        for n in range(N+1): r[q,n]=acb(R[q,n].mid(),I[q,n].mid())
    return FC(r,par)
def inverse(f,K,N):
    """rigorous enclosure of 1/f (f of parity 0, zero-free on S x D1)"""
    S,w=grid(K,N,0); v=values(f,S,w); p=interp(arb_mat([[1/v[i,j] for j in range(v.ncols())] for i in range(v.nrows())]),K,N,0); d=(1-mul(p,f)).norm(); assert d<arb(1)/2; p.err=up(p.norm()*d/(1-d)); return p
def quotient(num,den,M,K,N):
    """rigorous enclosure of num/den, where den is an exact polynomial of parity 0 and M >= sup|1/den| on R x D1:
       |num/den - p| <= M sup|num - den p| for any polynomial p (here: interpolant of the pointwise quotient)."""
    S,w=grid(K,N,num.par); u,v=values(num,S,w),values(den,S,w); p=interp(arb_mat([[u[i,j]/v[i,j] for j in range(v.ncols())] for i in range(v.nrows())]),K,N,num.par); p.err=up(M*(num-mul(den,p)).norm()); return p
def expint(Gp,K,N):
    """rigorous enclosure of g=e^G, G=int_0^eta Gp.  With polynomials ga~e^G, gi~e^-G:  ga e^-G = ga(0)+int (ga'-Gp ga)e^-G, same for gi."""
    G=teta(avg(Gp)); S,w=grid(K,N,0); v=values(G,S,w); tab=lambda s:interp(arb_mat([[(s*v[i,j]).exp() for j in range(v.ncols())] for i in range(v.nrows())]),K,N,0); ga,gi=tab(1),tab(-1)
    d1,d2=(trace(ga,0)-1).norm(),(trace(gi,0)-1).norm(); r1,r2=(deta(ga)-mul(ga,Gp)).norm(),(deta(gi)+mul(gi,Gp)).norm(); P=M=G.norm().exp()       # crude bounds of sup|e^G|, sup|e^-G|
    for _ in range(4):
        e1,e2=d1+X.etamax*r1*M,d2+X.etamax*r2*P; assert e1<arb(1)/2 and e2<arb(1)/2; P,M=up(min(P,ga.norm()/(1-e1),key=lambda t:float(t.mid()))),up(min(M,gi.norm()/(1-e2),key=lambda t:float(t.mid())))
    ga.err=up(P*(d1+X.etamax*r1*M)); return ga,G

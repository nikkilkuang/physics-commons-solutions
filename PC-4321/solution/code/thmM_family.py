#!/usr/bin/env python3
"""Part M, step 1: the analytic family of zero-dipole near-horizon geometries (|lambda|=1, Lambda=-1; ball arithmetic).
  python3 thmM_family.py discs [NPROC]   certificates on 37 overlapping discs |g-g0|<=delta of the complex plane of g=Gamma(0); writes thmM_discs.json   (13 min with 13 processes)
  python3 thmM_family.py glue            the discs of each chain belong to one analytic family (reads thmM_discs.json; seconds)
  python3 thmM_family.py link            the solution of thmM_gc.json is the member g_c of the family (seconds)
  python3 thmM_family.py members         the members of Theorem B2 are members of the family (2.5 min; runs the certificates of thmB_lambda1_proof.py)
Chains: A from 0.30 to g_c=0.30-0.10i;  B from 0.30 to 0.349;  C from 0.30 to 0.28 (centres and radii: thmM_data.json, units 10^-4).

On a disc put gamma=(g-g0)/delta.  Everything is computed in Banach algebras of power series: in gamma, sum_k c_k gamma^k with norm sum|c_k| (the orders <=8 are kept, the rest is bounded),
and in the local coordinate y of a piece, sum_i a_i y^i with a_i of the first kind and norm sum_i |a_i| rho^i.  Unknowns: the 48 parameters of the matching system G=0 of thmM_ball.py (centre piece, 5 middle pieces, pole piece).
Certificate: p(gamma) polynomial of degree 8 (approximate zero), A(gamma) polynomial matrix (approximate inverse of DG), kappa=max_i sum_j |1-A DG|_ij on the set |p_j-p_j(gamma)|<=r, Y=max_i |A G(p(gamma))|_i;
kappa<1 and e=Y/(1-kappa)<=r give, by the contraction p -> p-A G(p) in the algebra, a zero p*(gamma) analytic in gamma with |p*-p(gamma)|<=e, and for every fixed |gamma|<=1 it is the only zero with |p_j-p_j(gamma)|<=r."""
if not __debug__: raise SystemExit('the assert statements of this program are part of the proof: do not run it with python -O')
import os
for v in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ.setdefault(v,'1')
os.environ.setdefault('PREC','80')
import sys,time,json,math
import numpy as np
from flint import acb,arb,acb_poly,arb_poly,arb_series,acb_mat,ctx,fmpq
import thmM_ball as T
from thmM_ball import step,mid,up,mx,U_,HERE
sys.setrecursionlimit(20000)
MG=8; NS=12; RB=1e-7; ZA=acb(0); ZR=arb(0)                # degree in gamma; number of samples; radius r of the uniqueness box
# ================================================================ approximations: Taylor coefficients by recursion (floating point, vectorised over samples and parameters); only starting values
SH=[1,1]
class Nd:
    """lazy series; c[k]: array (samples,) or (samples,keys)"""
    def __init__(s,f=None): s.c=[]; s.f=f
    def get(s,k):
        while len(s.c)<=k: s.c.append(s.f(len(s.c)))
        return s.c[k]
def conv(a,b,k):
    a.get(k); b.get(k); A=np.array(a.c[:k+1]); B=np.array(b.c[k::-1] if k+1<=len(b.c) else b.c[::-1])
    if A.ndim<B.ndim: A=A[...,None]
    if B.ndim<A.ndim: B=B[...,None]
    return (A*B).sum(0)
class V:
    """value node and derivative node (or None)"""
    def __init__(s,v,d=None): s.v,s.d=v,d
    @staticmethod
    def const(x,d=None): x=np.asarray(x,complex); z=np.zeros_like(x); return V(Nd(lambda k: x if k==0 else z),None if d is None else Nd(lambda k: d if k==0 else np.zeros_like(d)))
    def _un(a,g): return V(Nd(lambda k: g(a.v,k,(SH[0],))),None if a.d is None else Nd(lambda k: g(a.d,k,tuple(SH))))
    def __add__(a,b):
        if not isinstance(b,V): c=complex(b); return V(Nd(lambda k: a.v.get(k)+(c if k==0 else 0)),a.d)
        d=a.d if b.d is None else b.d if a.d is None else Nd(lambda k: a.d.get(k)+b.d.get(k)); return V(Nd(lambda k: a.v.get(k)+b.v.get(k)),d)
    __radd__=__add__
    def __neg__(a): return a._un(lambda u,k,h: -u.get(k))
    def __sub__(a,b): return a+(-b)
    def __mul__(a,b):
        if not isinstance(b,V): c=complex(b); return a._un(lambda u,k,h: u.get(k)*c)
        t=[(x.d,y.v) for x,y in ((a,b),(b,a)) if x.d is not None]; return V(Nd(lambda k: conv(a.v,b.v,k)),None if not t else Nd(lambda k: sum(conv(x,y,k) for x,y in t)))
    __rmul__=__mul__
    def inv(a):
        w=Nd()
        def f(k):
            if k==0: return 1/a.v.get(0)
            a.v.get(k); return -(np.array(a.v.c[1:k+1])*np.array(w.c[k-1::-1] if k>1 else w.c[:1])).sum(0)/a.v.c[0]
        w.f=f; r=V(w)
        if a.d is not None: m=-(r*r); r.d=Nd(lambda k: conv(a.d,m.v,k))
        return r
    def integ(a): return a._un(lambda u,k,h: u.get(k-1)/k if k else np.zeros(h,complex))
    def avg(a): return a._un(lambda u,k,h: u.get(k)/(k+1))
    def mulx(a): return a._un(lambda u,k,h: u.get(k-1) if k else np.zeros(h,complex))
def recursion(kind,P):
    S=[V(Nd(),Nd()) for _ in range(3)]; out,d=step(kind,tuple(S),P)
    for a,b in zip(S,out): a.v.f=(lambda k,b=b: b.v.get(k)); a.d.f=(lambda k,b=b: b.d.get(k))
    return S,d
# ================================================================ rigorous part: series in y and gamma
INVC={}; CNT=[0]                                           # approximate inverses found in the previous iteration (only guesses; the error is always bounded)
class Al:
    def __init__(s,N,rho):
        s.N,s.M,s.S,s.rho=N,MG,2*N+2,rho; s.pw=[arb(1)]
        for i in range(2*N+3): s.pw.append(s.pw[-1]*rho)
class SR:
    """sum_i a_i y^i;  P: the a_i with i<=N up to degree M in gamma, as a polynomial in z with z^(i+S k) <-> y^i gamma^k;  E[i]: norm of the rest of a_i;  t: norm of the part of order >N in y"""
    __slots__=('A','P','E','t','_n','_T')
    def __init__(s,A,P,E=None,t=None): s.A,s.P,s.E,s.t=A,P,(arb_poly([]) if E is None else E),(ZR if t is None else t); s._n=None; s._T=None
    def co(s): c=s.P.coeffs(); return c+[ZA]*(s.A.S*(s.A.M+1)-len(c))
    def norms(s):
        if s._n is None: A=s.A; c=s.co(); s._n=arb_poly([U_(sum((abs(c[A.S*k+i]) for k in range(A.M+1)),ZR)) for i in range(A.N+1)])
        return s._n
    def tot(s):
        if s._T is None: q=(s.norms()+s.E).coeffs(); s._T=U_(sum((x*w for x,w in zip(q,s.A.pw)),ZR))
        return s._T
    def __add__(s,o):
        if not isinstance(o,SR): return SR(s.A,s.P+acb_poly([acb(o)]),s.E,s.t)
        return SR(s.A,s.P+o.P,s.E+o.E,s.t+o.t)
    __radd__=__add__
    def __neg__(s): r=SR(s.A,-s.P,s.E,s.t); r._n,r._T=s._n,s._T; return r
    def __mul__(s,o):
        if not isinstance(o,SR): c=acb(o); a=U_(abs(c)); return SR(s.A,s.P*acb_poly([c]),s.E*arb_poly([a]),s.t*a)
        A=s.A; N,M,S=A.N,A.M,A.S; c=(s.P*o.P).coeffs(); keep=[]; ov=[ZR]*(N+1); z=[ZA]*(S-N-1)
        for k in range(M+1): b=c[k*S:k*S+N+1]; keep+=b+[ZA]*(N+1-len(b))+z
        for k in range(M+1,2*M+1):
            for i,x in enumerate(c[k*S:k*S+N+1]): ov[i]+=abs(x)
        na,nb=s.norms(),o.norms(); e=(na*o.E+s.E*nb+s.E*o.E+arb_poly(ov)).coeffs(); f=((na+s.E)*(nb+o.E)).coeffs(); t=sum((x*w for x,w in zip(f[N+1:],A.pw[N+1:])),ZR)+s.tot()*o.t+o.tot()*s.t+s.t*o.t
        return SR(A,acb_poly(keep),arb_poly([U_(x) for x in e[:N+1]]),U_(t))
    __rmul__=__mul__
    def _map(s,shift,div):
        """a_i y^i -> a_i/div(i) y^(i+shift)"""
        A=s.A; N,M,S=A.N,A.M,A.S; c=s.co(); E=s.E.coeffs(); E+=[ZR]*(N+1-len(E)); d=[ZA]*(S*(M+1)); e=[ZR]*(N+2)
        for i in range(N+1):
            q=div(i)
            if i+shift<=N:
                for k in range(M+1): d[S*k+i+shift]=c[S*k+i]/q
                e[i+shift]=E[i]/q
        t=s.t/div(N+1)*(A.rho if shift else 1)
        if shift: n=s.norms().coeffs(); n+=[ZR]*(N+1-len(n)); t+=(n[N]+E[N])/div(N)*A.pw[N+1]
        return SR(A,acb_poly(d),arb_poly(e[:N+1]),U_(t))
    def integ(s): return s._map(1,lambda i: i+1)
    def avg(s): return s._map(0,lambda i: i+1)
    def mulx(s): return s._map(1,lambda i: 1)
    def inv(s):
        """b approximate inverse, R=1-s b, r_i=norm of R at order i, tail included in `total`: 1/s=b(1+R+R^2+...), and the majorant 1/(1-r(z))-1 bounds R+R^2+... order by order"""
        A=s.A; N,M,S=A.N,A.M,A.S; strip=lambda P: acb_poly([mid(x) for x in P.coeffs()]); a=strip(s.P)
        def tm(p,q):                                      # truncated product, midpoints only
            c=(p*q).coeffs(); r=[]
            for k in range(M+1): u=c[k*S:k*S+N+1]; r+=u+[ZA]*(S-len(u))
            return strip(acb_poly(r))
        c_=INVC.get(CNT[0]); CNT[0]+=1; b=None if c_ is None else SR(A,c_); R=None if b is None else -(s*b)+1
        if R is None or R.norms()(arb(1)).upper()>1e-11:
            B=acb_poly([mid(1/s.P.coeffs()[0])])
            for _ in range(int(math.log2(N+M+1))+2): B=tm(B,acb_poly([2])-tm(a,B))
            INVC[CNT[0]-1]=B; b=SR(A,B); R=-(s*b)+1
        r=(R.norms()+R.E).coeffs(); r+=[ZR]*(N+1-len(r)); total=R.tot()+R.t
        if not (total<1): raise ValueError('inverse not controlled')
        old=ctx.cap; ctx.cap=N+1; v=(1/arb_series([1-r[0]]+[-x for x in r[1:]])).coeffs(); ctx.cap=old; v+=[ZR]*(N+1-len(v)); v[0]=v[0]-1
        return b+b*SR(A,acb_poly([]),arb_poly([U_(abs(x)) for x in v]),U_(total/(1-total)))
    def at(s,y):
        """value at the real point y, |y|<=rho, as an element of the algebra in gamma"""
        A=s.A; c=s.co(); q=U_(abs(y)); assert q<=A.rho; return RG(acb_poly([acb_poly(c[A.S*k:A.S*k+A.N+1])(acb(y)) for k in range(A.M+1)]),U_(s.E(q)+s.t*(q/A.rho)**(A.N+1)))
class RG:
    """element of the algebra in gamma: polynomial p of degree <=M and a rest of norm <=e"""
    __slots__=('p','e')
    def __init__(s,p,e=ZR): s.p=p if isinstance(p,acb_poly) else acb_poly(p); s.e=e
    def nrm(s): return U_(sum((abs(x) for x in s.p.coeffs()),ZR)+s.e)
    def __add__(s,o): return RG(s.p+o.p,s.e+o.e)
    def __sub__(s,o): return RG(s.p-o.p,s.e+o.e)
    def __mul__(s,o): q=(s.p*o.p).coeffs(); return RG(q[:MG+1],U_(sum((abs(x) for x in q[MG+1:]),ZR)+s.nrm()*o.e+o.nrm()*s.e))
class Du:
    """value and first derivatives, all SR"""
    __slots__=('v','d')
    def __init__(s,v,d=None): s.v=v; s.d=d or {}
    def __add__(a,b):
        if not isinstance(b,Du): return Du(a.v+b,a.d)
        d=dict(a.d)
        for k,x in b.d.items(): d[k]=d[k]+x if k in d else x
        return Du(a.v+b.v,d)
    __radd__=__add__
    def __neg__(a): return Du(-a.v,{k:-x for k,x in a.d.items()})
    def __sub__(a,b): return a+(-b)
    def __mul__(a,b):
        if not isinstance(b,Du): return Du(a.v*b,{k:x*b for k,x in a.d.items()})
        d={k:x*b.v for k,x in a.d.items()}
        for k,x in b.d.items(): t=a.v*x; d[k]=d[k]+t if k in d else t
        return Du(a.v*b.v,d)
    __rmul__=__mul__
    def inv(a): w=a.v.inv(); w2=-(w*w) if a.d else None; return Du(w,{k:x*w2 for k,x in a.d.items()})
    def lin(a,f): return Du(getattr(a.v,f)(),{k:getattr(x,f)() for k,x in a.d.items()})
    def integ(a): return a.lin('integ')
    def avg(a): return a.lin('avg')
    def mulx(a): return a.lin('mulx')
# ================================================================ pieces (units 1/1000): kind, centre, (half) length, rho, N
GEO=[('c',0,150,210,30)]+[('m',220+140*j,70,100,(20,20,20,22,28)[j]) for j in range(5)]+[('p',1000,150,220,34)]; NODES=[g[1] for g in GEO[1:-1]]
def geometry(): return [(k,arb(x)/1000,arb(y)/1000,arb(r)/1000,N) for k,x,y,r,N in GEO]
assert GEO[0][2]==GEO[1][1]-GEO[1][2] and all(a[1]+a[2]==b[1]-b[2] for a,b in zip(GEO[1:-2],GEO[2:-1])) and GEO[-2][1]+GEO[-2][2]==1000-GEO[-1][2]
def params(kind,q,ga,z): return dict(Ps=q[0],Q=q[1],Qp=z,Ga=ga,be=z,F=q[2],al=z,Phi=q[3],m=z) if kind=='c' else dict(zip(('Ps','Q1','F1','G1','f1') if kind=='p' else ('Ps','Q','Qp','Ga','be','F','al','Phi','m'),q))
def dft(v):
    """samples f(e^{2 pi i s/m}) (first axis) -> Taylor coefficients 0..M"""
    m=len(v); w=np.exp(-2j*np.pi*np.arange(m)*np.arange(MG+1)[:,None]/m); return np.tensordot(w,np.asarray(v),(1,0))/m
def num_eval(p,g,N=None):
    """approximate G, DG and Taylor coefficients for a batch of parameters p (samples,n), g (samples)"""
    geo=geometry(); k=len(geo)-2; ms,n=p.shape; val=np.zeros((ms,n),complex); J=np.zeros((ms,n,n),complex); co=[]; W=[]
    for i,(kind,x,y,rho,N0) in enumerate(geo):
        ix=T.index(k,i); keys=list(ix)+(['g'] if kind=='c' else []); SH[:]=[ms,len(keys)]; e=np.eye(len(keys),dtype=complex); c=lambda v,a: V.const(v,np.tile(e[a],(ms,1))); q=[c(p[:,j],a) for a,j in enumerate(ix)]; z=V.const(np.zeros(ms),np.zeros((ms,len(keys))))
        N1=N or N0; S,d=recursion(kind,params(kind,q,c(g,-1) if kind=='c' else None,z)); get=lambda u: (np.array([u.v.get(j) for j in range(N1+1)]),np.array([u.d.get(j) for j in range(N1+1)])); co.append((keys,[get(u) for u in S])); D=[get(u) for u in d]; w=float(y.mid())**np.arange(N1+1); wm=(-float(y.mid()))**np.arange(N1+1)
        ev=lambda D,w,s=1: (s*np.tensordot(w,D[0],(0,0)),s*np.tensordot(w,D[1],(0,0)))
        W.append((keys,[ev(u,w) for u in D] if kind=='c' else [ev(u,wm) for u in D]+[ev(u,w) for u in D] if kind=='m' else [ev(u,w,s) for s,u in zip(T.SG,D)]))
    for i in range(k+1):
        for t,(a,b) in enumerate(zip(W[i][1][-8:],W[i+1][1][:8])):
            val[:,8*i+t]=a[0]-b[0]
            for sg,ks,(v,dv) in ((1,W[i][0],a),(-1,W[i+1][0],b)):
                for q_,kk in enumerate(ks):
                    if kk!='g': J[:,8*i+t,kk]+=sg*dv[:,q_]
    return val,J,co
def newton(p,g,tol=2e-15,maxit=8):
    for it in range(maxit):
        v,J,co=num_eval(p,g,60); m=abs(v).max(); p=p-np.linalg.solve(J,v[...,None])[...,0]
        if m<tol: break
    return p,m
def start(p8,g):
    geo=geometry(); k=len(geo)-2; p=[complex(z) for z in p8[:4]]+[0j]*(8*k)+[complex(z) for z in p8[4:]]
    for i in range(k):
        kind,x,y,rho,_=geo[i]; SH[:]=[1,1]; c=lambda v: V.const(np.array([complex(v)]),np.zeros((1,1))); S,d=recursion(kind,params(kind,[c(p[j]) for j in T.index(k,i)],c(g),c(0))); t=float((geo[i+1][1]-x).mid()); p[8*i+4:8*i+12]=[sum(u.v.get(j)[0]*t**j for j in range(91)) for u in d]
    return np.array(p)
cm=lambda z: acb(float(z.real),float(z.imag))
def enclose(i,p,rad,g0,de,cs,der):
    """rigorous enclosure of the 8 functions (and derivatives) at the ends of piece i for the parameters p(gamma)+(element of norm <=rad), g=g0+de*gamma;  cs: approximate series (centres of the sets)"""
    kind,_,y,rho,N=geometry()[i]; A=Al(N,rho); ix=T.index(len(GEO)-2,i); S=A.S; one=SR(A,acb_poly([acb(1)])); nul=SR(A,acb_poly([]))
    def cst(c,e):
        v=[ZA]*(S*(MG+1))
        for t,x in enumerate(c[:MG+1]): v[S*t]=x
        return SR(A,acb_poly(v),arb_poly([e]))
    q=[Du(cst(p[j],arb(rad)),{j:one} if der else {}) for j in ix]; P=params(kind,q,Du(cst([g0,acb(de)],ZR),{'g':one} if der else {}),Du(nul)); keys=list(ix)+(['g'] if kind=='c' else []) if der else []
    def pk(bl):
        v=[ZA]*(S*(MG+1))
        for t,b in enumerate(bl):
            for n,x in enumerate(b[:N+1]): v[S*t+n]=cm(x)
        return acb_poly(v)
    base=[(pk(c[0]),{ky:pk(c[1][ky]) if ky in c[1] else acb_poly([]) for ky in keys}) for c in cs]; zero=lambda: ([0.0]*(N+1),0.0); R=[(zero(),{ky:zero() for ky in keys}) for _ in base]
    mk=lambda: tuple(Du(SR(A,b[0],arb_poly([arb(x) for x in r[0][0]]),arb(r[0][1])),{ky:SR(A,b[1][ky],arb_poly([arb(x) for x in r[1][ky][0]]),arb(r[1][ky][1])) for ky in keys}) for b,r in zip(base,R))
    def cmp(x,P0,ro):
        """is the image x contained in P0 + (rests ro)?  if not, larger rests"""
        d=SR(A,x.P-P0); n=(d.norms()+x.E).coeffs(); n+=[ZR]*(N+1-len(n)); n=[up(a) for a in n]; t=up(x.t); good=all(a<=b for a,b in zip(n,ro[0])) and t<=ro[1]
        return good,(ro if good else ([max(b,2*a) for a,b in zip(n,ro[0])],max(ro[1],1.5*t)))
    INVC.clear()
    for it in range(60):
        CNT[0]=0; st,d=step(kind,mk(),P); ok=True; new=[]
        for x,b,r in zip(st,base,R):
            g,rv=cmp(x.v,b[0],r[0]); ok&=g; rd={}
            for ky in keys: g,rd[ky]=cmp(x.d.get(ky,nul),b[1][ky],r[1][ky]); ok&=g
            new.append((rv,rd))
        if ok: break
        R=new
    else: raise ValueError('no self-map '+kind)
    scal=lambda r,s: r if s==1 else RG(-r.p,r.e); ev=lambda u,t,s=1: (scal(u.v.at(t),s),{ky:scal(x.at(t),s) for ky,x in u.d.items()})
    return [ev(u,y) for u in d] if kind=='c' else [ev(u,-y) for u in d]+[ev(u,y) for u in d] if kind=='m' else [ev(u,y,s) for s,u in zip(T.SG,d)]
def assemble(W):
    k=len(W)-2; n=8*k+8; val=[]; zero=RG([]); J=[[zero]*n for _ in range(n)]
    for i in range(k+1):
        for t,(a,b) in enumerate(zip(W[i][-8:],W[i+1][:8])):
            val.append(a[0]-b[0])
            for sg,(v,d) in ((1,a),(-1,b)):
                for kk,x in d.items():
                    if kk!='g': J[8*i+t][kk]=J[8*i+t][kk]+x if sg==1 else J[8*i+t][kk]-x
    return val,J
def disc(job):
    """certificate on |g-g0|<=delta; job=(chain, a, b, d, p8): g0=(a-ib)/10^4, delta=d/10^4, p8 = approximate solution at g0"""
    ch,a,b,d,p8=job; t0=time.time(); res=dict(chain=ch,a=a,b=b,d=d,r=RB,ok=False)
    try:
        g0=acb(arb(a)/10**4,-arb(b)/10**4); de=arb(d)/10**4; gf=complex(a/1e4,-b/1e4); n=8*(len(GEO)-2)+8; pc,m0=newton(start([complex(*z) for z in p8],gf)[None],np.array([gf])); gs=gf+d/1e4*np.exp(2j*np.pi*np.arange(NS)/NS); P,m=newton(np.repeat(pc,NS,0),gs); v,J,co=num_eval(P,gs)
        pc_=dft(P).T; pM=[[cm(z) for z in q] for q in pc_]; inv=dft(np.linalg.inv(J)); Am=[[RG([cm(z) for z in inv[:,i,j]]) for j in range(n)] for i in range(n)]; cs=[]
        for keys,L in co:                                 # approximate series of every piece as polynomials in gamma: arrays (order in gamma, order in y)
            out=[]
            for v_,d_ in L: x=dft(np.moveaxis(v_,1,0)); y=dft(np.moveaxis(d_,1,0)); out.append((x,{ky:y[:,:,q] for q,ky in enumerate(keys)}))
            cs.append(out)
        v0=assemble([enclose(i,pM,0.0,g0,de,cs[i],False) for i in range(len(GEO))])[0]; J=assemble([enclose(i,pM,RB,g0,de,cs[i],True) for i in range(len(GEO))])[1]
        nz=[[k for k in range(n) if J[k][j].nrm()>0] for j in range(n)]; K=[]; Y=[]
        for i in range(n):
            row=arb(0)
            for j in range(n):
                s=RG([acb(-1 if i==j else 0)])
                for k in nz[j]: s=s+Am[i][k]*J[k][j]
                row+=s.nrm()
            K.append(row); s=RG([])
            for k in range(n): s=s+Am[i][k]*v0[k]
            Y.append(s.nrm())
        kap=mx(K); ex=up(arb(mx(Y))/(1-arb(kap))) if kap<1 else math.inf; res.update(ok=bool(kap<1 and ex<=RB),kappa=kap,exist=ex,p=[[[z.real,z.imag] for z in q] for q in pc_])
    except Exception as e: res['error']=repr(e)[:200]
    res['time']=round(time.time()-t0); return res
# ================================================================ gluing and identification
centre=lambda D: acb(arb(D['a'])/10**4,-arb(D['b'])/10**4)
def values(D,g):
    """the 48 polynomials p_j(gamma) of the disc D at g; None if g is not proved to lie in the disc"""
    z=(g-centre(D))/(arb(D['d'])/10**4); return [acb_poly([acb(*c) for c in p])(z) for p in D['p']] if abs(z)<=1 else None
def inside(p,D,g,extra=0):
    """is |p_j-p_j(gamma)|+extra<=r for all j (so that a zero p of G(.;g), known up to `extra`, is the member g of the disc D)?"""
    q=values(D,g); 
    if q is None or not D['ok'] or len(p)!=len(q): return False,None
    d=[abs(a-b)+arb(extra) for a,b in zip(p,q)]; return all(bool(x<=arb(D['r'])) for x in d),mx(d)
def glue():
    D=json.load(open(os.path.join(HERE,'thmM_discs.json'))); good=True
    for c in 'ABC':
        L=[d for d in D if d['chain']==c]; first=[d for d in D if d['chain']=='A'][0]; L=L if c=='A' else [first]+L; G=[]
        for u,w in zip(L,L[1:]): q=values(u,centre(w)); G.append((False,None) if q is None or not u['ok'] else inside(q,w,centre(w),u['exist']))
        ok=all(d['ok'] for d in L) and all(x[0] for x in G); good&=ok
        print('chain %s: %d discs from %s to %s, max kappa %.3f, max e %.1e, max distance at the gluing points %.1e (r=%.0e): %s'%(c,len(L),*['%.4f%+.4fi'%(d['a']/1e4,-d['b']/1e4) for d in (L[0],L[-1])],mx([d['kappa'] for d in L]),mx([d['exist'] for d in L]),mx([x[1] for x in G]) if ok else -1,RB,'CERTIFIED' if ok else 'FAILED'))
    re=sorted((d['a']-d['d'],d['a']+d['d']) for d in D if d['b']==0 and d['ok']); lo_,hi_=re[0]
    for u,w in re[1:]:
        if u<hi_: hi_=max(hi_,w)
    print('real interval covered: (%.4f,%.4f)'%(lo_/1e4,hi_/1e4)); print('FAMILY','CERTIFIED' if good else 'FAILED'); return good
def link():
    ctx.prec=192; g,p=T.load_gc(); geo=T.pieces(); k=len(geo)-2; NN=[n+10 for n in T.orders(30)]; q=list(p[:4])
    for X in NODES:                                       # values at the middle nodes of the disc subdivision from the piece that contains the node
        i=min((abs(X-c)/r if kd!='p' else 9,i) for i,(kd,c,y,r) in enumerate(geo))[1]; kd,c,y,r=geo[i]; assert abs(X-c)<=y; d=T.rigorous(kd,T.params(kd,[T.Du(p[j]) for j in T.index(k,i)],T.Du(g)),NN[i],arb(r)/1000)[0]; q+=[u.v.at(arb(X-c)/1000) for u in d]
    q+=p[-4:]; D=[d for d in json.load(open(os.path.join(HERE,'thmM_discs.json'))) if d['chain']=='A'][-1]; ok,m=inside(q,D,g); print('g_c: the solution of thmM_gc.json is the member g_c of the family: %s  (max |p_j-p_j(g_c)|=%.1e, r=%.0e, largest radius %.1e)'%(ok,m,RB,mx([z.rad() for z in q]))); return ok
def members():
    from multiprocessing import Pool
    import thmB_lambda1_proof as B
    D=json.load(open(os.path.join(HERE,'thmM_discs.json'))); good=True
    with Pool(12) as pool:
        for gs in B.MEMBERS:
            NN=B.orders(gs,34,dict(c=60,m=60,p=60)); p,m=B.newton(pool,gs,NN); ok,b=B.certificate(pool,p,gs,NN); r=arb(0,1e-40); p=[acb(z.real+r) for z in p]; g=acb(arb(gs)); geo=B.geometry(gs); k=len(geo)-2; q=list(p[:4])
            for X in NODES:
                X=arb(X)/1000; i=min((float(abs(X-c)/r_) if kd!='p' else float((1-X)/r_),i) for i,(kd,c,y,r_) in enumerate(geo))[1]; kd,c,y,r_=geo[i]; t=(1-X) if kd=='p' else X-c; assert abs(t)<r_*arb('0.9'); d=B.rigorous(kd,B.params(kd,[p[j] for j in B.index(k,i)],g),NN[i],r_)[0]
                q+=[s*u.at(t) for s,u in zip(T.SG if kd=='p' else [1]*8,d)]
            q+=p[-4:]; a=int(round(float(gs)*1e4)); E=min((abs(d['a']-a),j) for j,d in enumerate(D) if d['b']==0 and d['ok']); res,m=inside(q,D[E[1]],g); good&=bool(ok and res)
            print('Gamma(0)=%s: member of Theorem B2 %s; it is the member %s of the family: %s  (max |p_j-p_j(g)|=%.1e, r=%.0e)'%(gs,'certified' if ok else 'NOT CERTIFIED',gs,res,m if m is not None else -1,RB),flush=True)
    print('MEMBERS','IDENTIFIED' if good else 'FAILED')
if __name__=='__main__':
    cmd=sys.argv[1]
    if cmd=='discs':
        from multiprocessing import Pool
        t=time.time(); J=json.load(open(os.path.join(HERE,'thmM_data.json')))['discs']; jobs=[(c,*q) for c in 'ABC' for q in J[c]]; fn=os.path.join(HERE,'thmM_discs.json'); done={}
        if len(sys.argv)>3: done={(d['chain'],d['a'],d['b'],d['d']):d for d in json.load(open(fn)) if d['ok']}      # any third argument: keep the finished discs
        with Pool(int(sys.argv[2]) if len(sys.argv)>2 else 12,maxtasksperchild=1) as pool:
            for q in pool.imap_unordered(disc,[j for j in jobs if j[:4] not in done]):
                done[q['chain'],q['a'],q['b'],q['d']]=q; print('%s %.4f%+.4fi  delta=%.4f  %s'%(q['chain'],q['a']/1e4,-q['b']/1e4,q['d']/1e4,'OK' if q['ok'] else 'FAILED'),{k:(v if isinstance(v,str) else float('%.3g'%v)) for k,v in q.items() if k in ('kappa','exist','time','error')},flush=True); json.dump([done[j[:4]] for j in jobs if j[:4] in done],open(fn,'w'))
        print('discs: %d of %d certified'%(sum(d['ok'] for d in done.values()),len(jobs)),round(time.time()-t),'s'); glue()
    elif cmd=='glue': glue()
    elif cmd=='link': link()
    elif cmd=='members': members()

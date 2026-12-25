"""Nonlinear vacuum metric near scri+ as an axisymmetric Bondi-Sachs series in x=r^(-1/2), exact rational polynomials in (u,y=cos theta); used by checks H3, H7, K1, W and X.
gamma=sin^2(theta) G, G=c/r+g_3/r^3+g_(7/2)/r^(7/2)+g_4/r^4+...;  c radiative (c_uu != 0), g_(7/2) the non-peeling term (z0=7/2).  Hierarchy as in check G3."""
import os
import mpmath as mp
from jets import *
from sympy.polys.rings import ring
from sympy import QQ
mp.mp.dps=110
R,u,y=ring("u,y",QQ); q=lambda a,b=1: R(QQ(a,b)); S2=1-y**2; ZERO=R(0)
KM=10; TR=KM+7
def add(*L):
    o={}
    for s in L:
        for k,c in s.items(): o[k]=o.get(k,ZERO)+c
    return {k:c for k,c in o.items() if c!=0}
def sc(s,c,sh=0): return {k+sh:c*v for k,v in s.items() if k+sh<=TR and c*v!=0}
def mul(a,b,sh=0):
    o={}
    for i,p in a.items():
        for j,t in b.items():
            if i+j+sh<=TR: o[i+j+sh]=o.get(i+j+sh,ZERO)+p*t
    return {k:c for k,c in o.items() if c!=0}
def dr(s): return {k+2:v*QQ(-k,2) for k,v in s.items() if k!=0 and k+2<=TR}
def dy(s): return {k:v.diff(y) for k,v in s.items() if v.diff(y)!=0}
def intr(s,name):
    o={}
    for k,v in s.items():
        if k==2: raise SystemExit("log term in "+name+" : "+str(v))
        o[k-2]=v*QQ(1)/(1-QQ(k,2))
    return o
def expo(s):
    o={0:R(1)}; t={0:R(1)}
    for n in range(1,TR+1):
        t={k:v for k,v in mul(t,sc(s,q(1,n))).items() if k<=KM}
        if not t: break
        o=add(o,t)
    return o
def intu(p):
    o=ZERO
    for (i,j),c in p.terms(): o+=R({(i+1,j):c/QQ(i+1)})
    return o
c=(1+y/2)*(u**2/7+u/3+q(1,5)); g7=q(2,3)-y/3+y**2/5              # radiative data; r^(-7/2) coefficient
if os.environ.get('BONDI_G7')=='0': g7=ZERO                     # integer powers only (check X, 'nolog')
cth=lambda f: 2*y*f-S2*f.diff(y)
def lap(f): a=cth(f); return (y*a-S2*a.diff(y))+3*y*a-2*S2*f
Mb=intu(-(S2*c.diff(u))**2+lap(c.diff(u))/2)+1+y/9
n=intu(-(-Mb.diff(y)+3*S2*c*cth(c.diff(u))+4*S2*c*c.diff(u)*y+S2*c.diff(u)*cth(c))/3)+q(1,4)+y/8
def hierarchy(G):
    gam=sc(G,S2); g1=add(sc(G,2*y),sc(dy(G),-S2)); Gr=dr(G)
    B=intr(sc(mul(Gr,Gr),S2**2/2,-2),"beta"); By=dy(B)
    e=expo(sc(add(gam,sc(B,q(-1))),q(2))); ei=expo(sc(add(gam,sc(B,q(-1))),q(-2)))
    rhs=sc(add(sc(dr(By),q(-1)),sc(dr(g1),q(-1)),sc(mul(Gr,g1),2*S2),sc(By,q(2),2),sc(Gr,-2*y)),q(2),-4)
    I=intr(rhs,"U"); W3=2*n+3*S2*c*cth(c)+4*S2*c*c*y
    def W_of(n0): return intr(mul(ei,add(I,{0:n0}),8),"W")
    w0=W_of(ZERO).get(6,ZERO); w1=W_of(R(1)).get(6,ZERO)-w0
    W=W_of((W3-w0)*QQ(1)/w1.coeff(1)); Wr=dr(W)
    t2=sc(dr(sc(dy(sc(W,S2)),q(1),-8)),q(-1,2),4)
    br=add({0:R(1)},sc(dy(sc(By,S2)),q(-1)),sc(g1,4*y),sc(dy(g1),-S2),sc(mul(By,By),-S2),sc(mul(g1,add(g1,By)),-2*S2))
    Vr=add(sc(mul(e,mul(Wr,Wr)),-S2/4,-8),t2,mul(ei,br))
    V=add(intr(Vr,"V"),{0:-2*Mb}); X=mul(Gr,W)
    main=add(dr(add(sc(mul(Gr,V),q(2),-2),sc(mul(g1,W),q(-2),-4),sc(dy(W),q(1),-4))),sc(add(sc(dy(X),S2),sc(X,-4*y)),q(2),-4),sc(mul(e,mul(Wr,Wr)),q(1,2),-8),sc(mul(ei,add(mul(By,By),dy(By))),q(2)))
    return B,W,V,main
G={2:c}
for k in range(3,KM+1):
    B,W,V,main=hierarchy(G); d=main.get(k-2,ZERO)*QQ(1)/(4*(1-QQ(k,2)))
    if k in (3,4,5): assert d==0; continue
    if k==7: assert d==0; G[7]=g7; continue            # the r^(-7/2) coefficient is conserved
    G[k]=intu(d)+{6:q(1,3)+y/7,8:q(2,11)-y/5+y**2/3}.get(k,ZERO)     # free data at u=0
B,W,V,main=hierarchy(G)
def prep(s,kmax): return [(k,[(i,j,mp.mpf(int(cf.numerator))/int(cf.denominator)) for (i,j),cf in p.terms()]) for k,p in s.items() if k<=kmax]
pG,pB,pW,pV=prep(G,KM),prep(B,KM+2),prep(W,KM+2),prep(V,KM-2)
def ev(s,upw,ypw,X):
    o=J(mp.mpf(0))
    for k,p in s:
        t=J(mp.mpf(0))
        for i,j,cf in p: t=t+upw[i]*ypw[j]*cf
        o=o+t*(X**k if k!=0 else J(mp.mpf(1)))
    return o
D=max(max((i for i,_,_ in p),default=0) for s in (pG,pB,pW,pV) for _,p in s); E_=max(max((j for _,j,_ in p),default=0) for s in (pG,pB,pW,pV) for _,p in s)
def point(u0,r0,gauge,th0=mp.mpf('1.07')):
    Un,rn,thn=J.var(mp.mpf(u0),0),J.var(mp.mpf(r0),1),J.var(th0,2); one=J(mp.mpf(1)); z=J(mp.mpf(0))
    if gauge:   # Bondi coordinates (U,r,th) as functions of the new ones (Un,rn,thn):  U=Un+a(Un,thn)/rn, r=rn+c0(thn)+c1(Un,thn)/rn, th=thn+b(Un,thn)/rn^2
        a=sin(Un*2+0.3)*cos(thn)+0.7; au=cos(Un*2+0.3)*cos(thn)*2; at=sin(Un*2+0.3)*sin(thn)*(-1)
        c0=cos(thn)*0.4+0.2; c0t=sin(thn)*(-0.4); c1=sin(Un+thn*2); c1u=cos(Un+thn*2); c1t=c1u*2
        b=sin(Un)*sin(thn)*0.9; bu=cos(Un)*sin(thn)*0.9; bt=sin(Un)*cos(thn)*0.9
        ri=1/rn; U=Un+a*ri; r=rn+c0+c1*ri; th=thn+b*ri*ri
        Jac=[[one+au*ri,a*ri*ri*(-1),at*ri],[c1u*ri,one-c1*ri*ri,c0t+c1t*ri],[bu*ri*ri,b*ri*ri*ri*(-2),one+bt*ri*ri]]   # rows: d(U,r,th), columns d/d(Un,rn,thn)
    else: U,r,th=Un,rn,thn; Jac=None
    X=r**(-0.5); Y=cos(th); s=sin(th); upw=[one]; ypw=[one]
    for _ in range(D): upw.append(upw[-1]*U)
    for _ in range(E_): ypw.append(ypw[-1]*Y)
    g=ev(pG,upw,ypw,X)*s*s; b_=ev(pB,upw,ypw,X); w=ev(pW,upw,ypw,X)*s; v=ev(pV,upw,ypw,X)
    f=lambda a_: a_.fn(mp.exp(a_.v),mp.exp(a_.v),mp.exp(a_.v))
    e2b=f(b_*2); e2g=f(g*2); em=f(g*(-2))
    guu=-(v/r)*e2b+r*r*e2g*w*w; gur=-e2b; gut=-(r*r*e2g*w); gtt=r*r*e2g; gpp=r*r*em*s*s
    M=[[guu,gur,gut,z],[gur,z,z,z],[gut,z,gtt,z],[z,z,z,gpp]]
    if gauge:
        M3=[[sum((Jac[a_][i]*Jac[b2][j]*M[a_][b2] for a_ in range(3) for b2 in range(3)),z) for j in range(3)] for i in range(3)]
        M=[M3[i]+[z] for i in range(3)]+[[z,z,z,gpp]]
    r,s=rn,sin(thn)
    Rm,Gu,gi=riemann(M)
    fr=[[z,one*mp.mpf('0.5'),z,z],[one,one*mp.mpf('-0.5'),z,z],[z,z,1/r,z],[z,z,z,1/(r*s)]]    # flat null frame e0=d_r/2, e1=d_u-d_r/2
    Mb_=[[-one,-one,z,z],[-one,z,z,z],[z,z,r*r,z],[z,z,z,r*r*s*s]]
    K=[[sum((fr[i][m]*fr[j][n_]*(M[m][n_]-Mb_[m][n_]) for m in range(4) for n_ in range(4)),z) for j in range(4)] for i in range(4)]
    toc=lambda W_:[sum((cx(W_[a_])*fr[a_][m] for a_ in range(4)),z) for m in range(4)]
    l,nn,m=[[c_.v for c_ in toc(W_)] for W_ in adapted(K)]; mb=[mp.conj(c_) for c_ in m]
    E=[[c_.v for c_ in f_] for f_ in fr]
    ric=max(abs(mp.fsum([gi[p,q_]*Rm[p][b2][q_][d_]*E[i][b2]*E[j][d_] for p in range(4) for q_ in range(4) for b2 in range(4) for d_ in range(4) if gi[p,q_]!=0])) for i in range(4) for j in range(i,4))
    return contract(Rm,l,m,l,m),contract(Rm,l,nn,l,m),ric,[[K[i][j].v for j in range(4)] for i in range(4)],[contract(Rm,l,m,mb,nn),contract(Rm,l,nn,mb,nn),contract(Rm,nn,mb,nn,mb)]

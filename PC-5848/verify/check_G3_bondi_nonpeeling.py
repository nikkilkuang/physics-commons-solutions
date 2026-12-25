#!/usr/bin/env python3
# Written by an independent reviewing agent during this run; pass criteria and file names adapted.
"""Check G3: fully nonlinear test of Lemma 5.2 (orders and conservation laws) on a vacuum metric near scri+ WITH radiation (c_uu != 0) and a non-peeling
r^(-3/2) term (z0=3/2).  Axisymmetric Bondi-Sachs hierarchy solved as a series in x=r^(-1/2) with exact rational polynomials in (u,y=cos th).
gamma = sin^2 G, U = sin W.  The equations are quoted from memory; they are validated afterwards by an AD Ricci computation of the resulting metric.
Then Psi_0..Psi_4 are computed in the adapted tetrad of Section 5.1 of the manuscript (flat frame + k)."""
import sys, functools, mpmath as mp
print=functools.partial(print,flush=True)
from jets import *
from sympy.polys.rings import ring
from sympy import QQ
mp.mp.dps=70
R,u,y=ring("u,y",QQ); q=lambda a,b=1: R(QQ(a,b)); S2=1-y**2; ZERO=R(0)
KM=int(sys.argv[1]) if len(sys.argv)>1 else 9     # highest power x^KM kept in gamma
TR=KM+3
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
def intu(p):   # integral over u from 0
    o=ZERO
    for (i,j),c in p.terms(): o+=R({(i+1,j):c/QQ(i+1)})
    return o
c=(1+y/2)*(u**2/7+u/3+q(1,5))                         # radiative free data gamma=sin^2 c/r ; c_uu != 0
g3=q(2,3)-y/3+y**2/5                                           # non-peeling coefficient, must be u-independent
gc=S2*c; cth=lambda f: 2*y*f-S2*f.diff(y)                      # d_theta(sin^2 f) = sin * cth(f)
# supplementary conditions (BVM 1962): M_u=-gc_u^2+1/2(gc_thth+3 cot gc_th-2gc)_u ; -3N_u=M_th+3 c c_uth+4 c c_u cot+c_u c_th ; N=sin*n
def lap(f): a=cth(f); return (y*a-S2*a.diff(y))+3*y*a-2*S2*f
Mb=intu(-(S2*c.diff(u))**2+lap(c.diff(u))/2)+1+y/9
n=intu(-(-Mb.diff(y)+3*S2*c*cth(c.diff(u))+4*S2*c*c.diff(u)*y+S2*c.diff(u)*cth(c))/3)+q(1,4)+y/8
def hierarchy(G):
    gam=sc(G,S2); g1=add(sc(G,2*y),sc(dy(G),-S2)); Gr=dr(G)
    B=intr(sc(mul(Gr,Gr),S2**2/2,-2),"beta"); By=dy(B)
    e=expo(sc(add(gam,sc(B,q(-1))),q(2))); ei=expo(sc(add(gam,sc(B,q(-1))),q(-2)))
    rhs=sc(add(sc(dr(By),q(-1)),sc(dr(g1),q(-1)),sc(mul(Gr,g1),2*S2),sc(By,q(2),2),sc(Gr,-2*y)),q(2),-4)
    I=intr(rhs,"U")
    # integration constant fixed by U_3=2N+3 c c_th+4c^2 cot  -> W_3 ; W_r r^4 e^{2(g-b)} = I + n0
    W3=2*n+3*S2*c*cth(c)+4*S2*c*c*y
    def W_of(n0): return intr(mul(ei,add(I,{0:n0}),8),"W")
    w0=W_of(ZERO).get(6,ZERO); w1=W_of(R(1)).get(6,ZERO)-w0
    W=W_of((W3-w0)*QQ(1)/w1.coeff(1)); Wr=dr(W)
    t2=sc(dr(sc(dy(sc(W,S2)),q(1),-8)),q(-1,2),4)
    br=add({0:R(1)},sc(dy(sc(By,S2)),q(-1)),sc(g1,4*y),sc(dy(g1),-S2),sc(mul(By,By),-S2),sc(mul(g1,add(g1,By)),-2*S2))
    Vr=add(sc(mul(e,mul(Wr,Wr)),-S2/4,-8),t2,mul(ei,br))
    V=add(intr(Vr,"V"),{0:-2*Mb})
    X=mul(Gr,W)
    main=add(dr(add(sc(mul(Gr,V),q(2),-2),sc(mul(g1,W),q(-2),-4),sc(dy(W),q(1),-4))),sc(add(sc(dy(X),S2),sc(X,-4*y)),q(2),-4),sc(mul(e,mul(Wr,Wr)),q(1,2),-8),sc(mul(ei,add(mul(By,By),dy(By))),q(2)))
    return B,W,V,main
TR=KM+7
G={2:c,3:g3}
for k in range(3,KM+1):
    B,W,V,main=hierarchy(G); d=main.get(k-2,ZERO)*QQ(1)/(4*(1-QQ(k,2)))
    if k==3: print("d_u gamma_[3/2] from the main equation:",d); assert d==0; continue
    if k==4: print("d_u gamma_[2]   from the main equation:",d); assert d==0; continue
    G[k]=intu(d)+(q(1,3)+y/7 if k==5 else ZERO)
    if k==5: print("d_u gamma_[5/2]/sin^2 =",d)
    if k==6: print("d_u gamma_[3]/sin^2 has %d terms (nonlinear in c)"%len(d.terms()))
B,W,V,main=hierarchy(G)
def ev(s,U,Y,X,kmax):
    o=J(mp.mpf(0))
    upw=[J(mp.mpf(1))]; ypw=[J(mp.mpf(1))]
    D=max(max(m[0] for m in p.monoms()) for p in s.values()); E=max(max(m[1] for m in p.monoms()) for p in s.values())
    for _ in range(D): upw.append(upw[-1]*U)
    for _ in range(E): ypw.append(ypw[-1]*Y)
    for k,p in s.items():
        if k>kmax: continue
        t=J(mp.mpf(0))
        for (i,j),cf in p.terms(): t=t+upw[i]*ypw[j]*(mp.mpf(int(cf.numerator))/int(cf.denominator))
        o=o+t*(X**k if k!=0 else J(mp.mpf(1)))
    return o
def point(u0,r0,th0=mp.mpf('1.07')):
    U,r,th=J.var(mp.mpf(u0),0),J.var(mp.mpf(r0),1),J.var(th0,2); X=r**(-0.5); Y=cos(th); s=sin(th); one=J(mp.mpf(1)); z=J(mp.mpf(0))
    g=ev(G,U,Y,X,KM)*s*s; b=ev(B,U,Y,X,KM+2); w=ev(W,U,Y,X,KM+2)*s; v=ev(V,U,Y,X,KM-2)
    f=lambda a: a.fn(mp.exp(a.v),mp.exp(a.v),mp.exp(a.v))
    e2b=f(b*2); e2g=f(g*2); em=f(g*(-2))
    guu=-(v/r)*e2b+r*r*e2g*w*w; gur=-e2b; gut=-(r*r*e2g*w); gtt=r*r*e2g; gpp=r*r*em*s*s
    M=[[guu,gur,gut,z],[gur,z,z,z],[gut,z,gtt,z],[z,z,z,gpp]]
    Rm,Gu,gi=riemann(M)
    fr=[[z,one*mp.mpf('0.5'),z,z],[one,one*mp.mpf('-0.5'),z,z],[z,z,1/r,z],[z,z,z,1/(r*s)]]    # flat null frame e0=d_r/2, e1=d_u-d_r/2
    Mb_=[[-one,-one,z,z],[-one,z,z,z],[z,z,r*r,z],[z,z,z,r*r*s*s]]
    K=[[sum((fr[i][m]*fr[j][n_]*(M[m][n_]-Mb_[m][n_]) for m in range(4) for n_ in range(4)),z) for j in range(4)] for i in range(4)]
    toc=lambda W_:[sum((cx(W_[a])*fr[a][m] for a in range(4)),z) for m in range(4)]
    l,nn,m=[[c_.v for c_ in toc(W_)] for W_ in adapted(K)]; mb=[mp.conj(c_) for c_ in m]
    # Ricci in the flat frame
    E=[[c_.v for c_ in f_] for f_ in fr]
    ric=mp.matrix(4,4)
    for i in range(4):
        for j in range(4):
            ric[i,j]=mp.fsum([gi[p,q_]*Rm[p][b_][q_][d_]*E[i][b_]*E[j][d_] for p in range(4) for q_ in range(4) for b_ in range(4) for d_ in range(4) if gi[p,q_]!=0])
    P=[contract(Rm,l,m,l,m),contract(Rm,l,nn,l,m),contract(Rm,l,m,mb,nn),contract(Rm,l,nn,mb,nn),contract(Rm,nn,mb,nn,mb)]
    return P,max(abs(ric[i,j]) for i in range(4) for j in range(4)),max(abs(K[i][j].v) for i in range(4) for j in range(4))
ra,rb=mp.mpf(10)**8,mp.mpf(10)**11
P1,ric1,k1=point('0.7',ra); P2,ric2,k2=point('0.7',rb); sl=lambda a,b: mp.nstr(-mp.log(abs(b)/abs(a))/mp.log(rb/ra),5)
print("k order",sl(k1,k2),"; Ricci residual order",sl(ric1,ric2),"(size at r=1e8: %s)"%mp.nstr(ric1,3))
print("orders Psi0..Psi4 at u=0.7:",[sl(a,b) for a,b in zip(P1,P2)],"  Lemma 5.2 with z0=3/2: >= 3 (3.5), 3 (3.5), 3, 2, 1")
print(" u      r^3.5 Psi0             r^3.5 Psi1            r^3 Psi2 (real)     r Psi4 (real)      r^4.5(Psi0 - Psi0^[3.5] r^-3.5)")
ref=None; A0=[]; A1=[]; C0=[]
for u0 in ('-3','-1','0','0.7','2'):
    P,_,_=point(u0,rb); a0=(P[0]*rb**mp.mpf('3.5')).real; a1=(P[1]*rb**mp.mpf('3.5')).real
    A0.append(a0); A1.append(a1)
    if ref is None:
        # Psi0^[3.5] by hand: -(3/4) gamma_[3/2]  (l=2e0 ~ d_r, m ~ (e_th+i e_ph)/sqrt2)
        th0=mp.mpf('1.07'); ref=-mp.mpf(3)/4*mp.sin(th0)**2*(mp.mpf(2)/3-mp.cos(th0)/3+mp.cos(th0)**2/5)*1
        print("   hand value  -p(p-1) gamma_p , p=3/2 :",mp.nstr(ref,15))
    C0.append((a0-ref)*rb)
    print("%5s  %-22s %-22s %-18s %-18s %s"%(u0,mp.nstr(a0,14),mp.nstr(a1,14),mp.nstr((P[2]*rb**3).real,8),mp.nstr((P[4]*rb).real,8),mp.nstr((a0-ref)*rb,8)))
so=[-mp.log(abs(b)/abs(a))/mp.log(rb/ra) for a,b in zip(P1,P2)]
ok=all(abs(x-y)<2e-2 for x,y in zip(so,(3.5,3.5,3,2,1)))                      # orders
ok&=max(abs(a-ref) for a in A0)<1e-9 and max(abs(a-A1[0]) for a in A1)<1e-4    # leading coefficients of Psi0, Psi1 constant along scri+
ok&=max(C0)-min(C0)>1                                                          # the next coefficient (order 3+z0=9/2) is NOT conserved
print("ALL OK" if ok else "FAIL"); sys.exit(0 if ok else 1)

#!/usr/bin/env python3
"""Independent check of the structure lemma (8.9): linearise the TRACEFREE Ricci operator E (formula (R4'), mixed
components) of a Gaussian-null metric at a random r-dependent base (mu-hat, S, h, F solving the ODEs (8.3)-(8.5)),
in the direction N = r^n Y(x) e^{i m phi}, n and M=i m SYMBOLIC (base metric depending on x and r), and compare with

   -1/2 [Delta_mu - 2 h^e nabla_e delta - f delta^2] N .

Claim: the remainder is of first order, i.e. the coefficient of d^k Y has total degree <= 1-k in (n,M) jointly.  At relative order r^0 it is
polynomial in (n,M) (a local first-order operator: no Y'', M^2, n^2, nM); at relative order r^1 the non-local terms appear, with denominators
n+c: Y''/n, M Y'/n, M^2 Y/n.  Everything is exact: coefficients in Q(n,M), the x-dependence is carried by truncated Taylor polynomials.
Usage: check_difference.py [seed]"""
import sys, random, itertools
from sympy.polys.fields import field
from sympy import QQ, Rational
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
F,n,M,*Yv=field(['n','M']+[f'Y{i}{k}' for i in (1,2) for k in range(5)],QQ); Y={(i,k):Yv[5*(i-1)+k] for i in (1,2) for k in range(5)}
D=5; KR=2                                   # x-degree truncation (mod x^D) and r-order (0..KR-1)
Z=F(0); O=F(1)
# a scalar field = (A0,A1): lists over r-order of lists over x-degree;  A0 base, A1 coefficient of tau r^n
zero=lambda: [[Z]*D for _ in range(KR)]
class S:
    def __init__(s,a=None,b=None): s.a=a or zero(); s.b=b or zero()
    def __add__(s,o): o=o if isinstance(o,S) else const(o); return S(ad(s.a,o.a),ad(s.b,o.b))
    __radd__=__add__
    def __neg__(s): return S(sc(s.a,-1),sc(s.b,-1))
    def __sub__(s,o): return s+(-(o if isinstance(o,S) else const(o)))
    def __rsub__(s,o): return const(o)-s
    def __mul__(s,o):
        if not isinstance(o,S): return S(sc(s.a,o),sc(s.b,o))
        return S(mu(s.a,o.a),ad(mu(s.a,o.b),mu(s.b,o.a)))
    __rmul__=__mul__
def ad(a,b): return [[x+y for x,y in zip(u,v)] for u,v in zip(a,b)]
def sc(a,c): c=F(QQ(Rational(c).p,Rational(c).q)) if not isinstance(c,type(O)) else c; return [[x*c for x in u] for u in a]
def mu(a,b):
    r=zero()
    for i in range(KR):
        for j in range(KR-i):
            for p,x in enumerate(a[i]):
                if x==0: continue
                for q in range(D-p):
                    y=b[j][q]
                    if y!=0: r[i+j][p+q]+=x*y
    return r
def const(c): s=S(); s.a[0][0]=F(QQ(Rational(c).p,Rational(c).q)); return s
def dx(s):
    f=lambda a:[[u[k+1]*(k+1) for k in range(D-1)]+[Z] for u in a]; return S(f(s.a),f(s.b))
def dph(s): return S(zero(),sc(s.b,M))                                       # d/dphi: M=i m on the perturbation, 0 on the base
def dl(s): return S([[x*i for x in u] for i,u in enumerate(s.a)],[[x*(n+i) for x in u] for i,u in enumerate(s.b)])     # delta=r d_r
def inv(s,c,start=0):                                                                                                  # (delta+c)^{-1}, regular solution
    return S([[(x/F(i+c) if x!=0 else Z) for x in u] if i+c!=0 else [Z]*D for i,u in enumerate(s.a)],[[x/(n+i+c) for x in u] for i,u in enumerate(s.b)])
def rec(s):                                                                                                            # 1/s
    a0=s.a[0][0]; t=S(sc(s.a,O/a0),sc(s.b,O/a0)); t.a[0][0]-=O; r=const(1); p=const(1)
    for _ in range(D+KR+1): p=-(p*t); r=r+p
    return S(sc(r.a,O/a0),sc(r.b,O/a0))
def sqrt1(s):                                                                                                          # sqrt of 1+small
    t=s-1; r=const(1); p=const(1); c=Rational(1)
    for k in range(1,D+KR+2): c=c*(Rational(1,2)-(k-1))/k; p=p*t; r=r+p*c
    return r
rnd=lambda: Rational(random.randint(-6,6),random.randint(2,7))
def poly(r0=None):                                                                                                     # random base field, order 0 given or random
    s=S()
    for i in range(KR):
        for k in range(D): s.a[i][k]=F(QQ(rnd().p,1))/F(random.randint(3,9))
    if r0 is not None: s.a[0][0]=F(r0)
    return s
R=range(2)
# base: unimodular-normalised metric muh with det muh = det gamma
g=[[poly(3),poly()],[None,poly(2)]]; g[1][0]=g[0][1]
def r0part(s): t=S(); t.a[0]=s.a[0][:]; return t
gam=[[r0part(g[i][j]) for j in R] for i in R]; det=lambda m: m[0][0]*m[1][1]-m[0][1]*m[1][0]
fac=sqrt1(det(gam)*rec(det(g))); muh=[[fac*g[i][j] for j in R] for i in R]
adj=lambda m,d: [[m[1][1]*d,-(m[0][1]*d)],[-(m[1][0]*d),m[0][0]*d]]
muhi=adj(muh,rec(det(muh)))
sig=S(); sig12=S()
for k in range(D): sig.b[0][k]=Y[1,k]/F([1,1,2,6,24][k]); sig12.b[0][k]=Y[2,k]/F([1,1,2,6,24][k])
sig22=-(muhi[0][0]*sig+2*muhi[0][1]*sig12)*rec(muhi[1][1]); sg=[[sig,sig12],[sig12,sig22]]
N=[[sum((muhi[i][k]*sg[k][j] for k in R),S()) for j in R] for i in R]                      # N^a_b, tracefree, first order in tau
muh1=[[muh[i][j]-sg[i][j] for j in R] for i in R]                                          # muhat_2=muhat_1-tau*muhat_1 N (tau^2=0)
# we differentiate E(muhat_1)-E(muhat_2): tau-coefficient of -E(muh1)
def geom(m):                                                                                # Christoffel symbols of an x-dependent 2-metric
    mi=adj(m,rec(det(m))); dm=[[[dx(m[i][j]),S()][c] if c==0 else S() for c in R] for i in R for j in R]
    d=lambda c,i,j: dx(m[i][j]) if c==0 else dph(m[i][j])
    G=[[[sum((mi[a][e]*(d(c,e,b)+d(b,e,c)-d(e,b,c)) for e in R),S())*Rational(1,2) for c in R] for b in R] for a in R]; return mi,G
def run(mh):
    mhi=adj(mh,rec(det(mh))); Bh=[[sum((mhi[i][k]*dl(mh[k][j]) for k in R),S())*Rational(1,2) for j in R] for i in R]
    B2=sum((Bh[i][j]*Bh[j][i] for i in R for j in R),S())
    Sx=const(1); Sx.a[1]=s1[:]                                                            # S=1+r s1(x)+..., solve delta(delta-1)S=-1/2|Bh|^2 S by iteration
    for _ in range(3):
        rhs=(B2*Sx)*Rational(-1,2); T=S(); 
        for i,u in enumerate(rhs.a):
            if i>=2: T.a[i]=[x/F(i*(i-1)) for x in u]
        T.b=[[x/((n+i)*(n+i-1)) for x in u] for i,u in enumerate(rhs.b)]
        Sx=T+const(1); Sx.a[1]=s1[:]
    S2=Sx*Sx; S2i=rec(S2); m=[[S2*mh[i][j] for j in R] for i in R]; mi,G=geom(m); mhi_,Gh=geom(mh)
    Hh=2*dl(Sx)*rec(Sx); Bm=[[Bh[i][j]+(Hh*Rational(1,2) if i==j else S()) for j in R] for i in R]
    d=lambda c,s: dx(s) if c==0 else dph(s)
    def dvm(T,G,extra=None): return [sum((d(b,T[b][a])+sum((G[b][b][e]*T[e][a]-G[e][b][a]*T[b][e] for e in R),S()) for b in R),S()) for a in R]
    dv=dvm([[S2*Bh[i][j] for j in R] for i in R],Gh)
    W=[inv(-2*dv[a]-Hh*d(a,S2),0) for a in R]
    for a in R: W[a].a[0]=[h0[a][k] for k in range(D)]                                      # S^2J_a-d_aS^2 = h_a(0) at r=0 (S(0)=1)
    J=[S2i*(W[a]+d(a,S2)) for a in R]
    h=[S(),S()]
    for _ in range(KR+2):
        h=[inv(J[a]+2*sum((Bm[b][a]*h[b] for b in R),S()),1) for a in R]
    dh=[J[a]+2*sum((Bm[b][a]*h[b] for b in R),S()) for a in R]                              # (delta+1)h_a
    up=lambda c:[sum((mi[a][b]*c[b] for b in R),S()) for a in R]
    div=lambda V: sum((d(a,V[a])+sum((G[a][a][e]*V[e] for e in R),S()) for a in R),S())
    P=S2i*inv(S2*(const(2)*Rational(3,7)-div(up(dh))),1); hu=up(h)
    Fv=inv(P+sum((hu[a]*dh[a] for a in R),S()),2); f=Fv-sum((hu[a]*h[a] for a in R),S())
    cov1=lambda w: [[d(a,w[b])-sum((G[e][a][b]*w[e] for e in R),S()) for b in R] for a in R]
    def covm(T): return [[[d(c,T[a][b])+sum((G[a][c][e]*T[e][b]-G[e][c][b]*T[a][e] for e in R),S()) for b in R] for a in R] for c in R]
    cJ=cov1(J); ch=cov1(h); sJ=[[(cJ[a][b]+cJ[b][a])*Rational(1,2) for b in R] for a in R]; sh=[[(ch[a][b]+ch[b][a])*Rational(1,2) for b in R] for a in R]
    curl=[[ch[a][b]-ch[b][a] for b in R] for a in R]                                        # (dh)_ab
    Bl=[[sum((m[a][e]*Bm[e][b] for e in R),S()) for b in R] for a in R]; cB=covm(Bm)
    co=f+dl(f)+div(hu)+Hh*f
    low=[[sJ[a][b]-J[a]*J[b]*Rational(1,2)+Hh*sh[a][b]+sum((Bm[c][a]*curl[b][c]+Bm[c][b]*curl[a][c] for c in R),S()) for b in R] for a in R]
    mix=[[sum((mi[a][e]*low[e][b] for e in R),S())+2*sum((hu[c]*cB[c][a][b] for c in R),S())+f*dl(Bm[a][b])+co*Bm[a][b] for b in R] for a in R]
    tr=(mix[0][0]+mix[1][1])*Rational(1,2)
    return [[mix[a][b]-(tr if a==b else S()) for b in R] for a in R],m,mi,G,hu,f
s1=[F(QQ(random.randint(-5,5),7)) for _ in range(D)]; h0=[[F(QQ(random.randint(-5,5),random.randint(2,6))) for _ in range(D)] for _ in R]
E,m,mi,G,hu,f=run(muh1)
# principal operator applied to N (base geometry)
base=lambda s: S(s.a,zero()); mi=[[base(x) for x in u] for u in mi]; G=[[[base(x) for x in u] for u in v] for v in G]; hu=[base(x) for x in hu]; f=base(f)
d=lambda c,s: dx(s) if c==0 else dph(s)
def cov(T): return [[[d(c,T[a][b])+sum((G[a][c][e]*T[e][b]-G[e][c][b]*T[a][e] for e in R),S()) for b in R] for a in R] for c in R]
c1=cov(N)
def lap(a,b):                                                                               # mu^{ce} nabla_c nabla_e N^a_b
    t=S()
    for c,e in itertools.product(R,R):
        q=d(c,c1[e][a][b])+sum((G[a][c][k]*c1[e][k][b]-G[k][c][b]*c1[e][a][k]-G[k][c][e]*c1[k][a][b] for k in R),S()); t=t+mi[c][e]*q
    return t
cd=cov([[dl(N[a][b]) for b in R] for a in R])
ok=True
for a,b in ((0,0),(0,1)):
    pr=(lap(a,b)-2*sum((hu[c]*cd[c][a][b] for c in R),S())-f*dl(dl(N[a][b])))*Rational(-1,2)
    rem=S(zero(),ad(sc(E[a][b].b,-1),sc(pr.b,-1)))
    for order in (0,1):
        v=rem.b[order][0]; res={}
        for (i,k),y in Y.items():
            c=v.diff(y)
            if c==0: continue
            td=lambda p: max(e[0]+e[1] for e in p.monoms()); res[(i,k)]=(td(c.numer)-td(c.denom),c.numer.degree(1),td(c.denom))   # total degree, degree in M, denominator
        good=all(k<=2 and g[0]<=1-k and g[1]<=(1 if order==0 else 2) for (i,k),g in res.items()) and all(v.diff(y).denom.degree(1)<=0 for y in Y.values() if v.diff(y)!=0)
        if order==0: good=good and all(k<=1 and g[2]==0 for (i,k),g in res.items())
        ok&=good; print(f'component {a}{b}, relative order r^{order}: (total degree in (n,M), degree in M, degree of denominator) of coefficients of d^k Y_i (i,k): {res}  as claimed: {good}',flush=True)
print('structure lemma (8.9), linearised, for all modes e^{i m phi}:',ok)

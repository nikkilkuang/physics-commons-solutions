"""Symbolic proof of the computations behind Theorems 1 and 2 (Lemma 3.1, Lemma 5.1, E[g_s]=0), from the definition (2.1) of E.
 Everything is polynomial: in the linear coordinates X_1=rho, X_2=rho*eta (d_1=d_rho-(eta/rho)d_eta, d_2=(1/rho)d_eta) the metric g=u(rho)+rho*ghat(eta), ghat''=1/G, has
   G_11=1/u'', G_12=eta G_11, G_22=rho G+eta^2 G_11 ;   CCLP: 1/u''=rho+s rho^2 ;  near-horizon geometry: s=0,
 and E[g] is a polynomial in the G_ij and their derivatives.  A perturbation is delta g=rho*W(rho,eta) with an arbitrary function W, whose derivatives rho^i d_rho^i d_eta^j W are independent symbols w_ij (i+j<=8).
 No random numbers, no external module except sympy.  Checked:
   (1) E[g_s]=0 for all a,b,s ;   (2) rho^3 E'[g_s](rho W)=P W, (5.1), for all a,b,s and every W ;   (3) for s=0, W=rho^(N-1)q(eta): the right side is rho^(N-1) L_N q, (1.1), for all N and every q."""
import time
from sympy.polys.rings import ring
from sympy import QQ
t0=time.time(); ORD=8
J=[(i,j) for i in range(ORD+1) for j in range(ORD+1-i)]; names=['r','x','a','b','s','n']+['w%d_%d'%q for q in J]
R,*g=ring(names,QQ); r,x,a,b,s,n=g[:6]; w={q:g[6+k] for k,q in enumerate(J)}
# a field is (p,P): rho^p * P, P polynomial in rho,eta,a,b,s and the w_ij, where w_ij = d_t^i d_eta^j W, d_t = rho d_rho
def dt(P):                                                # rho d/drho of a polynomial
    o=P.diff(r)*r
    for (i,j),v in w.items():
        c=P.diff(v)
        if c: o+=c*w[(i+1,j)]
    return o
def dx(P):
    o=P.diff(x)
    for (i,j),v in w.items():
        c=P.diff(v)
        if c: o+=c*w[(i,j+1)]
    return o
class F:
    def __init__(S,p,P): S.p=p; S.P=P
    def __add__(S,o):
        if not S.P: return o
        if not o.P: return S
        p=min(S.p,o.p); return F(p,S.P*r**(S.p-p)+o.P*r**(o.p-p))
    def __neg__(S): return F(S.p,-S.P)
    def __sub__(S,o): return S+(-o)
    def __mul__(S,o): return F(S.p+o.p,S.P*o.P) if isinstance(o,F) else F(S.p,S.P*o)
    __rmul__=__mul__
def d(i,f):
    if i==1: return F(f.p-1,f.p*f.P+dt(f.P)-x*dx(f.P))
    return F(f.p-1,dx(f.P))
half=QQ(1,2); I=(1,2)
# pairs (background, first variation)
class D:
    def __init__(S,z,e): S.z=z; S.e=e
    def __add__(S,o): return D(S.z+o.z,S.e+o.e)
    def __sub__(S,o): return D(S.z-o.z,S.e-o.e)
    def __mul__(S,o): return D(S.z*o.z,S.z*o.e+S.e*o.z) if isinstance(o,D) else D(S.z*o,S.e*o)
    __rmul__=__mul__
dd=lambda i,f: D(d(i,f.z),d(i,f.e))
def total(L):
    o=L[0]
    for q in L[1:]: o=o+q
    return o
def E_of(G):
    P={i:total([dd(j,G[i,j]) for j in I])*(-half) for i in I}
    Rs=total([dd(i,P[i]) for i in I])*2
    Ric={(i,j):total([G[j,k]*dd(k,P[i]) for k in I]) for i in I for j in I}
    gR={j:dd(j,Rs) for j in I}
    det=dd(1,P[1])*dd(2,P[2])-dd(1,P[2])*dd(2,P[1])
    lam=total([dd(i,G[i,j]*gR[j]) for i in I for j in I])*half-det*QQ(8,3)
    gl={j:dd(j,lam) for j in I}
    return total([dd(i,total([G[i,j]*gl[j]+Ric[i,j]*gR[j] for j in I])) for i in I])
Gx=(1-x**2)*((1+x)*a+(1-x)*b)*half; O=F(0,R(0))
G0={(1,1):F(1,1+s*r),(1,2):F(1,x*(1+s*r)),(2,2):F(1,Gx+x**2*(1+s*r))}; G0[2,1]=G0[1,2]
W=F(1,w[0,0]); H={(i,j):d(i,d(j,W)) for i in I for j in I}                          # Hessian of rho W
G={(i,j):D(G0[i,j],-(total([G0[i,k]*G0[j,l]*H[k,l] for k in I for l in I]))) for i in I for j in I}
E=E_of(G); assert not E.z.P; print('(1) E[g_s]=0 for all a,b,s                                            [%.0fs]'%(time.time()-t0),flush=True)
# right side of (5.1)
Gp=Gx.diff(x); Gpp=Gp.diff(x); T=1-Gpp; Ft=1+s*r
A=lambda f: dx(Gx*dx(f)); C=lambda f: dx(Gx*Gpp*dx(f)); B=lambda f: dt(Ft*dt(f)); Y=lambda f: B(f)+A(f); X=lambda f: Y(Y(f))-C(f)-B(f); Y1=lambda f: Y(f)-f
W0=w[0,0]; rhs=X(X(W0))*half-Y1(dt(Ft*T*dt(Y1(W0))))*QQ(2,3)
L=E.e; lhs=L.P*r**(L.p+3) if L.p+3>=0 else None
if lhs is None: assert not (L.P-rhs*r**(-L.p-3)); 
else: assert not (lhs-rhs)
print('(2) rho^3 E\'[g_s](rho W)=P W, (5.1), for all a,b,s and every W (%d terms)      [%.0fs]'%(len(rhs),time.time()-t0),flush=True)
# (3): s=0, w_ij -> n^i q_j (common factor rho^n, n=N-1)
q=[w[0,j] for j in range(ORD+1)]
def sub(P):
    o=R(0)
    for m,c in P.terms():
        e=list(m); k=0
        for t,(i,j) in enumerate(J):
            if e[6+t] and i: k+=i*e[6+t]; z=e[6+t]; e[6+t]=0; e[6+J.index((0,j))]+=z
        if e[4]: continue                                    # s=0
        e[5]+=k; o+=R({tuple(e):c})
    return o
n2=n**2; Yn=lambda f: n2*f+A(f); S=lambda f: Yn(Yn(f))-C(f)-n2*f; Z=lambda f: Yn(f)-f
LN=S(S(q[0]))*half-n2*Z(T*Z(q[0]))*QQ(2,3); assert not (sub(rhs)-LN)
print('(3) E\'[g_NH](rho^N q)=rho^(N-4) L_N q, (1.1), for all N,a,b and every q          [%.0fs]'%(time.time()-t0)); print('ALL CHECKS PASSED')

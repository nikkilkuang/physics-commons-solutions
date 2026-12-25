"""First order in W=rho^2 q, a=b, q'' = (2 eta q' - K q)/(1-eta^2) (Legendre), symbolic a,K.  Pairs (u,v)=u q+v q'.
Checks: (i) dLambda/deta at order rho^0 = const*K*q -> Lambda = lamc*(1-eta^2) q' vanishes on both axes;
(ii) omega correction with axis conditions; (iii) obstruction (rho^-1 term of g_rr) vanishes modulo c(1,K;a)=0."""
import sympy as sp
e,a,K,r=sp.symbols('eta a K rho'); W=1-e**2; Gf=a*W; can=sp.cancel
class L:                      # linear functional  r^p (u q + v q')
    def __init__(s,p,u,v): s.p=p; s.u=can(u); s.v=can(v)
    def __add__(s,o):
        if o==0: return s
        if s.u==0 and s.v==0: return o
        if o.u==0 and o.v==0: return s
        assert s.p==o.p,(s.p,o.p); return L(s.p,s.u+o.u,s.v+o.v)
    __radd__=__add__
    def __mul__(s,c):         # c = coefficient * r^k (sympy)
        c=sp.expand(sp.sympify(c)); k=sp.degree(sp.numer(sp.together(c)),r)-sp.degree(sp.denom(sp.together(c)),r) if c.has(r) else 0
        co=can(c/r**k); assert not co.has(r); return L(s.p+k,s.u*co,s.v*co)
    __rmul__=__mul__
    def __neg__(s): return L(s.p,-s.u,-s.v)
    def __sub__(s,o): return s+(-o)
    def de(s): return L(s.p,sp.diff(s.u,e)-K*s.v/W,sp.diff(s.v,e)+s.u+2*e*s.v/W)
    def dr(s): return L(s.p-1,s.p*s.u,s.p*s.v)
def d(i,x):
    if isinstance(x,L): return x.dr()-x.de()*(e/r) if i==0 else x.de()*(1/r)
    return sp.simplify(sp.diff(x,r)-e/r*sp.diff(x,e)) if i==0 else sp.simplify(sp.diff(x,e)/r)
R2=range(2)
G0=[[r,e*r],[e*r,e**2*r+r*Gf]]; w=L(2,1,0); H=[[d(i,d(j,w)) for j in R2] for i in R2]
dG=[[-sum((H[k][l]*(G0[i][k]*G0[l][j]) for k in R2 for l in R2),0) for j in R2] for i in R2]
P0=[sp.simplify(-sum(d(j,G0[i][j]) for j in R2)/2) for i in R2]; dP=[sum((d(j,dG[i][j]) for j in R2),0)*sp.Rational(-1,2) for i in R2]
M0=[[d(i,P0[j]) for j in R2] for i in R2]; dM=[[d(i,dP[j]) for j in R2] for i in R2]
R0=sp.simplify(2*(M0[0][0]+M0[1][1])); dR=(dM[0][0]+dM[1][1])*2
def dvg0(u): return sum(d(i,sum(G0[i][j]*d(j,u) for j in R2)) for i in R2)
l0=sp.simplify(dvg0(R0)/2-sp.Rational(8,3)*(M0[0][0]*M0[1][1]-M0[0][1]*M0[1][0]))
t=sum((d(i,sum((d(j,dR)*G0[i][j] for j in R2),0)+sum((dG[i][j]*d(j,R0) for j in R2),0)) for i in R2),0)*sp.Rational(1,2)
dl=t-(dM[0][0]*M0[1][1]+dM[1][1]*M0[0][0]-dM[0][1]*M0[1][0]-dM[1][0]*M0[0][1])*sp.Rational(8,3)
B0=sp.simplify(R0**2/4+l0); dB=dR*(R0/2)+dl
A1=d(1,dR)*M0[0][0]+dM[0][0]*d(1,R0)-d(0,dR)*M0[1][0]-dM[1][0]*d(0,R0)-d(1,dB)
A2=d(1,dR)*M0[0][1]+dM[0][1]*d(1,R0)-d(0,dR)*M0[1][1]-dM[1][1]*d(0,R0)+d(0,dB)
A10=sp.simplify(d(1,R0)*M0[0][0]-d(0,R0)*M0[1][0]-d(1,B0)); A20=sp.simplify(d(1,R0)*M0[0][1]-d(0,R0)*M0[1][1]+d(0,B0)); print('background A1,A2:',A10,A20)
lq=(A2*G0[0][0]-A1*G0[0][1])*r
print('d_eta Lambda = r^%d *('%lq.p,sp.factor(lq.u),') q + (',sp.factor(lq.v),") q'")
lamc=can(-lq.u/K)                       # Lambda=lamc*W q' ; (W q')'=-K q
dLam=L(0,0,lamc*W); assert can(dLam.de().u-lq.u)==0 and can(dLam.de().v-lq.v)==0
print('Lambda = (',sp.factor(lamc),") (1-eta^2) q' : vanishes at eta=+-1")
# d_rho Lambda must vanish (order rho^0): = A1 (G22-eta G12) - A2(G12-eta G11)
lr=A1*(G0[1][1]-e*G0[0][1])-A2*(G0[0][1]-e*G0[0][0]); c1K=sp.factor(3*K**2*a**2-12*K*a*(1+a)+8+16*a+12*a**2)
print('d_rho Lambda =',sp.factor(lr.u),sp.factor(lr.v),' (must vanish mod c1K =',c1K,')')
# omega: background om0_i = o_i/r with Lambda0=0 ; d_eta om_i = r/48 [R d^2P_i - B delta_{i2} - Lam eps^2_i], eps^2_1=-G^22, eps^2_2=G^21
Gi=[[sp.simplify(x) for x in row] for row in sp.Matrix(G0).inv().tolist()]
rhs0=[sp.simplify(r/48*(R0*M0[1][i]-(B0 if i==1 else 0))) for i in R2]
o=[sp.integrate(sp.simplify(x*r),e) for x in rhs0]; C1,C2=sp.symbols('C1 C2'); 
# axes: eta=1: om_psi-om_phi=0 ; eta=-1: om_psi+om_phi=0
sol=sp.solve([(o[0]+C1-o[1]-C2).subs(e,1),(o[0]+C1+o[1]+C2).subs(e,-1)],[C1,C2]); om0=[sp.factor((o[0]+sol[C1])/r),sp.factor((o[1]+sol[C2])/r)]
print('om0:',om0)
drh=[(dR*M0[1][i]+dM[1][i]*R0-(dB if i==1 else L(dB.p,0,0))+dLam*(Gi[1][1] if i==0 else -Gi[1][0]))*(r/48) for i in R2]
# integrate: find (u,v) polynomial with derivative = drh ; ansatz u=u0+u1 e+u2 e^2, v=W*(v0+v1 e+v2 e^2)
un=sp.symbols('u0:4 v0:4'); dom=[]
for i in R2:
    X=L(0,sum(un[j]*e**j for j in range(4)),W*sum(un[4+j]*e**j for j in range(4))); Y=X.de(); eqs=[]
    for p,qq in ((Y.u,drh[i].u),(Y.v,drh[i].v)): eqs+=sp.Poly(sp.numer(sp.together(p-qq)),e).coeffs()
    s_=sp.solve(eqs,un,dict=True); assert s_,'no antiderivative'; s_=s_[0]; dom.append(L(0,X.u.subs(s_).subs({x:0 for x in un}),X.v.subs(s_).subs({x:0 for x in un}))); print('delta om_%d = ('%(i+1),sp.factor(dom[-1].u),') q + (',sp.factor(dom[-1].v),") q'")
print('axis conditions on delta om: at eta=1:',sp.factor((dom[0].u-dom[1].u).subs(e,1)),' at -1:',sp.factor((dom[0].u+dom[1].u).subs(e,-1)))
# obstruction: g_rr new at order rho^-1. f=-24/R (l=1): f=f1 r+..., 
f0=sp.simplify(-24/R0); df=dR*(sp.simplify(24/R0**2)); fi0=1/f0; dfi=dR*sp.Rational(-1,24)
Kti0=[sp.simplify(-f0**2*x) for x in om0]; dKti=[df*(-2*f0*om0[i])-dom[i]*(f0**2) for i in R2]
Kij0=[[sp.simplify(fi0*G0[i][j]-f0**2*om0[i]*om0[j]) for j in R2] for i in R2]
dKij=[[dfi*G0[i][j]+dG[i][j]*fi0-df*(2*f0*om0[i]*om0[j])-dom[i]*(f0**2*om0[j])-dom[j]*(f0**2*om0[i]) for j in R2] for i in R2]
c2,k1,k2,y=sp.symbols('c2 k1 k2 y')      # c^2, k^i=c*kap_i
kap=sp.solve([sp.simplify(sum(Kij0[i][j]*(k1,k2)[j] for j in R2)-(f0/r)**2*om0[i]*r) for i in R2],[k1,k2],dict=True)[0]; kp=[sp.simplify(kap[k1]),sp.simplify(kap[k2])]; print('kappa=',[sp.factor(x) for x in kp])
Sp=1/r**2; T=[kp[i]/r for i in R2]
hrr0=1/r; dhrr=L(0,2,0)
q0=sp.simplify(-f0**2*Sp**2+2*sum(Kti0[i]*Sp*T[i] for i in R2)+sum(Kij0[i][j]*T[i]*T[j] for i in R2 for j in R2)); c2v=sp.factor(sp.simplify(-fi0*hrr0/q0)); print('c^2=',c2v)
ob=(df*(-2*f0*Sp**2)+sum((dKti[i]*(2*Sp*T[i]) for i in R2),0)+sum((dKij[i][j]*(T[i]*T[j]) for i in R2 for j in R2),0))*c2v+dfi*hrr0+dhrr*fi0
print('obstruction (coefficient of r^%d):'%ob.p,sp.factor(ob.u),'* q +',sp.factor(ob.v),"* q'")
print('obstruction mod c(1,K;a):',sp.rem(sp.numer(sp.together(ob.u)),c1K,K)==0, sp.rem(sp.numer(sp.together(ob.v)),c1K,K)==0)
# g_{v rho} at rho=0: with dt=dv-c(1/rho^2+..)d rho, d phi^i=d phihat^i-c kappa^i/rho d rho:  g_{v rho}=-c[-f^2/rho^2-f^2 omega_i kappa^i/rho]
gv=sp.factor(sp.simplify((f0**2*(Sp+sum(om0[i]*T[i] for i in R2))).subs(r,1))); print('g_{v rho}(0)/c =',gv); assert sp.simplify(gv-576/((1-a)**2*(3*a+1)))==0; print('PASS')

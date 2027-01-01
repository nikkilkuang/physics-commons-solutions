#!/usr/bin/env python3
"""Part L, computer algebra (sympy, exact).  Every line must end with 'True'.   mu=2 lambda/sqrt3, orientation of D.1: eps^{v r x phi1 phi2}<0
 A  rings with (S1), i.e. d_1 orthogonal to xi and d_2: products of the gradients (L1), Maxwell equations (L5), (L8), the 1-forms psi, chi of (L3), static rings,
    first-order equations (L6), their expansion at the axis of d_2, tests on two exact solutions (A8; A9 at the end of the program)
 B  near-horizon geometries (D1): purely electric data (remark in D.1); gamma_12=0: the components of the field equations used in Lemma L1
 C  leading orders (L9) of the Maxwell equations at a horizon with a purely magnetic near-horizon geometry; the throat BTZxS2 and (CS0)"""
import sympy as sp
from itertools import permutations
def out(t,ok): print('%-150s %s'%(t,bool(ok)))
def sgn(p): return (-1)**sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))
LC={p:sgn(p) for p in permutations(range(5))}; mu=sp.Symbol('mu',real=True)
def maxwell(g,gi,sg,F,X,o):
    """nabla_a F^{ab} - (lambda/(2 sqrt3)) eps^{bcdef}F_cd F_ef, lambda/(2 sqrt3)=mu/4, eps^{01234}=o/sqrt(-g)"""
    Fu=gi*F*gi.T; return [sum(sp.diff(sg*Fu[m,n],X[m]) for m in range(5))/sg-mu/4*sum(s*F[p[1],p[2]]*F[p[3],p[4]] for p,s in LC.items() if p[0]==n)*o/sg for n in range(5)]
def field(pot,X):                                        # F=dA, pot: components A_a
    return sp.Matrix(5,5,lambda i,j: sp.diff(pot[j],X[i])-sp.diff(pot[i],X[j]))
z=lambda e: sp.simplify(e)==0
# ---------------------------------------------------------------- A : coordinates (v,y1,y2,phi1,phi2), orientation as for (v,r,x,phi1,phi2)
v,y1,y2,p1,p2=X=sp.symbols('v y1 y2 phi1 phi2',real=True); f=lambda n: sp.Function(n)(y1,y2); P,Y,Z,B,nu,Av,A1,A2=[f(n) for n in ('P','Y','Z','B','nu','Av','A1','A2')]; D=Y**2-P*Z; ys=(y1,y2)
g=sp.zeros(5); g[0,0]=P; g[0,4]=g[4,0]=Y; g[4,4]=Z; g[3,3]=B; g[1,1]=g[2,2]=sp.exp(2*nu)
gi=sp.zeros(5); gi[0,0]=-Z/D; gi[0,4]=gi[4,0]=Y/D; gi[4,4]=-P/D; gi[3,3]=1/B; gi[1,1]=gi[2,2]=sp.exp(-2*nu)
F=field([Av,0,0,A1,A2],X); sq=sp.sqrt(D*B); sg=sq*sp.exp(2*nu); FF=F*gi*F.T; pr=lambda a,b: sp.exp(-2*nu)*sum(sp.diff(a,y)*sp.diff(b,y) for y in ys); br=lambda a,b: sp.diff(a,y1)*sp.diff(b,y2)-sp.diff(a,y2)*sp.diff(b,y1)
out('A0 inverse metric, determinant',(g*gi).applyfunc(sp.simplify)==sp.eye(5) and z(g.det()+sg**2))
out('A1 F_{a rho}F_b^rho = <dA_a,dA_b> for a,b in {v,1,2}',all(z(FF[i,j]-pr(a,b)) for i,a in ((0,Av),(3,A1),(4,A2)) for j,b in ((0,Av),(3,A1),(4,A2))))
M=maxwell(g,gi,sg,F,X,-1); dv=lambda cs: sum(sp.diff(sq*sum(c*sp.diff(a,y) for c,a in cs),y) for y in ys)
out('A2 (L8) and the third equation (L5): div(G^{vv}grad Av+G^{v2}grad A2) = 2mu{A1,A2}; div(G^{2v}grad Av+G^{22}grad A2) = 2mu{Av,A1}; div(grad A1/|d_1|^2) = 2mu{A2,Av}',
    z(sg*M[0]-dv([(-Z/D,Av),(Y/D,A2)])+2*mu*br(A1,A2)) and z(sg*M[4]-dv([(Y/D,Av),(-P/D,A2)])+2*mu*br(Av,A1)) and z(sg*M[3]-dv([(1/B,A1)])+2*mu*br(A2,Av)) and z(M[1]) and z(M[2]))
Fu=(gi*F*gi.T).applyfunc(sp.simplify); star=lambda a,b,c: sp.simplify(sum(s*Fu[p[0],p[1]] for p,s in LC.items() if p[2:]==(a,b,c))*sg/2); n_=sp.sqrt(B)/sp.sqrt(D)
psi=[star(3,4,c) for c in range(5)]; chi=[star(3,0,c) for c in range(5)]
rot=lambda c1,a1,c2,a2: [n_*(c1*sp.diff(a1,y2)+c2*sp.diff(a2,y2)),-n_*(c1*sp.diff(a1,y1)+c2*sp.diff(a2,y1))]      # -n *_q(c1 da1+c2 da2)
r1,r2=rot(Z,Av,-Y,A2),rot(Y,Av,-P,A2); iso=lambda e: sp.simplify(e.subs(sp.sqrt(D*B),sp.sqrt(D)*sp.sqrt(B)))
out('A3 (L3): psi=i_{d_2}i_{d_1}*F = -+(|d_1|/sqrt D) *_q(Z dAv-Y dA2), chi=i_xi i_{d_1}*F = -+(|d_1|/sqrt D) *_q(Y dAv-P dA2), no components along the Killing fields',
    all(psi[c]==0 and chi[c]==0 for c in (0,3,4)) and any(all(iso(psi[1+i]-s*r1[i])==0 for i in (0,1)) for s in (1,-1)) and any(all(iso(chi[1+i]-s*r2[i])==0 for i in (0,1)) for s in (1,-1)))
hd=lambda w: (-w[1],w[0]); gr=lambda a: (sp.diff(a,y1),sp.diff(a,y2)); ex=lambda w: sp.diff(w[1],y1)-sp.diff(w[0],y2); lin=lambda c1,w1,c2,w2: tuple(c1*w1[i]+c2*w2[i] for i in (0,1)); sm=lambda c,w: (c*w[0],c*w[1])   # hd=*_q, orientation dy1^dy2
ps,ch=[hd(sm(n_,lin(c1,gr(Av),-c2,gr(A2)))) for c1,c2 in ((Z,Y),(Y,P))]
out('A4 (L5): with psi=(|d_1|/sqrt D) *_q(Z dAv-Y dA2), chi=(|d_1|/sqrt D) *_q(Y dAv-P dA2), one orientation for both: d psi = 2mu dA2^dA1, d chi = 2mu dAv^dA1 by (L8)',
    iso(ex(ps)-2*mu*br(A2,A1)+dv([(-Z/D,Av),(Y/D,A2)])-2*mu*br(A1,A2))==0 and iso(ex(ch)-2*mu*br(Av,A1)-dv([(Y/D,Av),(-P/D,A2)])+2*mu*br(Av,A1))==0)
# static: xi orthogonal to d_1 and X; F=dAv^theta^v+dA1^theta^1, lambda=0; Killing fields in the order (xi, X, d_1)
S,a_,b_,c_=[f(n) for n in ('S','a','b','c')]; w=f('w'); G=sp.Matrix([[S,0,0],[0,a_,b_],[0,b_,c_]]); Gi=G.inv(); gg=sp.zeros(5); gg[:3,:3]=Gi; gg[3,3]=gg[4,4]=sp.exp(-2*nu); F3=sp.zeros(5)
for i,y in ((3,y1),(4,y2)):
    for j,q in ((0,Av),(2,A1)): F3[i,j]=sp.diff(q,y); F3[j,i]=-F3[i,j]
Fs=gg*F3*gg.T; mx=[sum(sp.diff(w*sp.exp(2*nu)*Fs[3+i,a],ys[i]) for i in (0,1)) for a in range(3)]
out('A5 static, F=dAv^theta^v+dA1^theta^1: the components a=X,1 of the Maxwell equation are div(G^{a1}grad A1), A_v does not enter',all(z(mx[a]-sum(sp.diff(w*Gi[a,2]*sp.diff(A1,y),y) for y in ys)) for a in (1,2)))
# (L6): ea=A_v-const, eb=A_2-const, nu1=(sqrt D/|d_1|) *_q dA1
nu1=sm(1/n_,hd(gr(A1))); e1=lin(1,lin(Z,gr(Av),-Y,gr(A2)),2*mu*A2,nu1); e2=lin(1,lin(Y,gr(Av),-P,gr(A2)),2*mu*Av,nu1)          # Av, A2 stand for ea, eb
d1,d2=lin(1,hd(sm(n_,e1)),-1,lin(1,ps,-2*mu*A2,gr(A1))),lin(1,hd(sm(n_,e2)),-1,lin(1,ch,-2*mu*Av,gr(A1)))
s1=lin(1,lin(-Y,e1,Z,e2),-1,lin(D,gr(A2),-2*mu*(Y*A2-Z*Av),nu1)); s2=lin(1,lin(-P,e1,Y,e2),-1,lin(D,gr(Av),-2*mu*(P*A2-Y*Av),nu1))
out('A6 (L6): psi=2mu eb dA1 <=> Z d ea-Y d eb=-2mu eb nu, chi=2mu ea dA1 <=> Y d ea-P d eb=-2mu ea nu; solved: D d eb=2mu(Y eb-Z ea)nu, D d ea=2mu(P eb-Y ea)nu',all(z(t) for t in d1+d2+s1+s2))
rh,s_=sp.symbols('rho s',positive=True); fs=lambda n: sp.Function(n)(s_); P0,P1,Y1,Y2,Z1,al,al1,al2,b1,b2,n0,n1=[fs(n) for n in ('P0','P1','Y1','Y2','Z1','alpha','alpha1','alpha2','b1','b2','n0','n1')]
Pe,Ye,Ze,Ee,Be,pot=P0+rh**2*P1,rh**2*Y1+rh**4*Y2,rh**2+rh**4*Z1,al+rh**2*al1+rh**4*al2,rh**2*b1+rh**4*b2,rh**2*n0/2+rh**4*n1        # nu=d(pot)
q1=lambda t: sp.expand(Ze*sp.diff(Ee,t)-Ye*sp.diff(Be,t)+2*mu*Be*sp.diff(pot,t)); q2=lambda t: sp.expand(Ye*sp.diff(Ee,t)-Pe*sp.diff(Be,t)+2*mu*Ee*sp.diff(pot,t)); cf=lambda q,m: q.coeff(rh,m)
out("A7 (L6) at the axis of d_2, leading orders: alpha'=0; P0 b1=mu alpha n0; P0 b1'=mu alpha n0' ; hence P0' b1=0",
    all(cf(q1(t),m)==0 for t in (rh,s_) for m in (0,1)) and z(cf(q1(s_),2)-sp.diff(al,s_)) and cf(q2(rh),0)==0 and z(cf(q2(rh),1)+2*(P0*b1-mu*al*n0)) and cf(q2(s_),0)==cf(q2(s_),1)==0 and z(cf(q2(s_),2)-Y1*sp.diff(al,s_)+P0*sp.diff(b1,s_)-mu*al*sp.diff(n0,s_)))
r,th,q,Qe=sp.symbols('r theta q Q',positive=True); fq=1/(1+Qe/r+q**2/(4*r**2)); om=3*q/(2*r)+3*q*Qe/(4*r**2)+q**3/(8*r**3); r3=sp.sqrt(3); Ps,Ys,Zs=-fq**2,-fq**2*om,1/fq-fq**2*om**2      # (J12), A_1=(sqrt3 q/4)cos(theta), |d_1|=r sin(theta)/sqrt f
ev,eb_=r3/2*fq,r3/2*(fq*om-q/(2*r)-Qe/q); nr=r3*q/4*fq/r**2; m1=2/r3
out('A8 test of (L6) with lambda=1 on the supersymmetric string (J12): D=f, ea and eb -> 0 at the horizon r=0, both equations hold for one orientation of the planes',
    z(Ys**2-Ps*Zs-fq) and sp.limit(ev,r,0)==0 and sp.limit(eb_,r,0)==0 and any(z(Zs*sp.diff(ev,r)-Ys*sp.diff(eb_,r)+2*m1*eb_*o*nr) and z(Ys*sp.diff(ev,r)-Ps*sp.diff(eb_,r)+2*m1*ev*o*nr) for o in (1,-1)))
# ---------------------------------------------------------------- B : coordinates (v,r,x,phi1,phi2)
def ricci(g,gi,X):
    G=[[[sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(5))/2 for c in range(5)] for b in range(5)] for a in range(5)]
    return lambda b,c: sum(sp.diff(G[a][b][c],X[a])-sp.diff(G[a][b][a],X[c])+sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for d in range(5)) for a in range(5))
v,r,x,p1,p2=X=sp.symbols('v r x phi1 phi2',positive=True); C2,k,l,e,c0=sp.symbols('C2 k l e c',real=True); Gam,Q,Zx,a1,a2=[sp.Function(n)(x) for n in ('Gamma','Q','Z','a1','a2')]; d=lambda q: sp.diff(q,x)
def nh(k1,k2):
    Bx=Q/(Gam*Zx); g=sp.zeros(5); g[0,0]=-C2*r**2*Gam+r**2*(Bx*k1**2+Zx*k2**2); g[0,1]=g[1,0]=Gam; g[0,3]=g[3,0]=Bx*k1*r; g[0,4]=g[4,0]=Zx*k2*r; g[2,2]=Gam/Q; g[3,3]=Bx; g[4,4]=Zx
    gi=g.inv().applyfunc(sp.simplify); Phi=e+k1*a1+k2*a2; F=field([Phi*r,0,0,a1,a2],X); FF=(F*gi*F.T).applyfunc(sp.simplify); Fu=gi*F*gi.T; F2=sp.simplify(sum(F[i,j]*Fu[i,j] for i in range(5) for j in range(5))); Ric=ricci(g,gi,X)
    return Phi,maxwell(g,gi,Gam,F,X,-1),lambda b,c: Ric(b,c)+l*g[b,c]-2*(FF[b,c]-g[b,c]*F2/6),g,gi
gA,gB,gC=[sp.Function(q)(x) for q in ('gA','gB','gC')]; k1,k2,q_=sp.symbols('k1 k2 Phi',real=True); gm=sp.Matrix([[gA,gB],[gB,gC]]); kv=sp.Matrix([k1,k2]); kl=gm*kv; g=sp.zeros(5); g[0,0]=-C2*r**2*Gam+(kv.T*kl)[0]*r**2; g[0,1]=g[1,0]=Gam; g[2,2]=Gam/Q
for i in range(2):
    g[0,3+i]=g[3+i,0]=r*kl[i]
    for j in range(2): g[3+i,3+j]=gm[i,j]
gi=g.inv().applyfunc(sp.simplify); F=sp.zeros(5); F[1,0]=q_; F[0,1]=-q_; Mq=[sp.simplify(m) for m in maxwell(g,gi,Gam,F,X,-1)]
out("B0 purely electric data F=Phi dr^dv in (D1), any gamma_ij(x), k: the phi^i-components of the Maxwell equation are k^i Phi/Gamma^2=0 (det gamma=Q/Gamma)",z(g.det()+Gam**2*(Gam/Q)*(gA*gC-gB**2)) and Mq[0]==Mq[1]==Mq[2]==0 and all(z(Mq[3+i]-kv[i]*q_/Gam**2) for i in range(2)))
Phi,Mx,E,g0,gi0=nh(0,k); c1={a2.diff(x,2):0,a2.diff(x):0}; q0=sp.Symbol('Phi0',real=True); fix=lambda q: sp.simplify(q.subs(c1).subs(e,q0-k*a2))      # a_2'=0, Phi=Phi0 constant
out("B1 gamma_12=0, k=(0,k): E_{12} = -2Q a1'a2'/Gamma ; Maxwell: (Gamma Z a1')'+2mu Phi a2'=0",z(E(3,4)+2*Q*d(a1)*d(a2)/Gam) and z(Mx[3]*Gam-d(Gam*Zx*d(a1))-2*mu*Phi*d(a2)))
out("B2 the same with a2'=0, Phi constant: Maxwell: Phi (k - 2mu Gamma a1') = 0",z(fix(Mx[4])-q0*(k-2*mu*Gam*d(a1))/Gam**2))
out("B3 the same: E_{22} = -(Z/(2Gamma)) [ (QZ'/Z)' - 2l Gamma + (k^2 Z + (4/3)Phi^2)/Gamma - (4/3) Gamma Z a1'^2 ]",z(fix(E(4,4))+Zx/(2*Gam)*(d(Q*d(Zx)/Zx)-2*l*Gam+(k**2*Zx+sp.Rational(4,3)*q0**2)/Gam-sp.Rational(4,3)*Gam*Zx*d(a1)**2)))
Zc=2*mu*c0/k; out("B4 so for Phi!=0: a1'=c/(Gamma Z) with Z=2mu c/k constant, and 2l Gamma^2 = k^2 Z + (4/3)Phi^2 - (4/3)c^2/Z is constant",z((k-2*mu*Gam*c0/(Gam*Zc))) and z(Gam*(-2*l*Gam+(k**2*Zc+sp.Rational(4,3)*q0**2)/Gam-sp.Rational(4,3)*Gam*Zc*(c0/(Gam*Zc))**2)-(-2*l*Gam**2+k**2*Zc+sp.Rational(4,3)*q0**2-sp.Rational(4,3)*c0**2/Zc)))
Phi,Mx1,E1,_,_=nh(k,0); fix1=lambda q: sp.simplify(q.subs({a1.diff(x,2):0,a1.diff(x):0}).subs(e,q0-k*a1))
out("B5 gamma_12=0, k=(k,0): E_{12} = -2Q a1'a2'/Gamma ; Maxwell: (Q a2'/Z)'=2mu Phi a1' ; with a1'=0: Phi (k + 2mu Gamma a2') = 0",z(E1(3,4)+2*Q*d(a1)*d(a2)/Gam) and z(Mx1[4]*Gam-d(Q*d(a2)/Zx)+2*mu*Phi*d(a1)) and z(fix1(Mx1[3])-q0*(k+2*mu*Gam*d(a2))/Gam**2))
# ---------------------------------------------------------------- C
n,x2,xv,eps=sp.symbols('n chi2 chiv epsilon',real=True); a1p=c0/(Gam*Zx); F=sp.zeros(5)
for i,j,q in ((2,3,a1p),(1,4,sp.diff(eps*x2*r**n,r)),(1,0,sp.diff(eps*xv*r**(n+1),r))): F[i,j]=q; F[j,i]=-q
Mc=[sp.simplify(sp.diff(q,eps).subs(eps,0)) for q in maxwell(g0,gi0,Gam,F,X,-1)]
out("C1 (L9), order r^{n-1} of the v-component:   k n chi2-(n+1) chiv+2mu(c/Z) chi2",z(Mc[0]*Gam**2/(n*r**(n-1))-(k*n*x2-(n+1)*xv+2*mu*c0/Zx*x2)))
out("C2 (L9), order r^n of the phi2-component:   k(n+1) chiv+(C^2 Gamma/Z-k^2) n chi2-2mu(c/Z) chiv ; the other components vanish",z(Mc[4]*Gam**2/((n+1)*r**n)-(k*(n+1)*xv+(C2*Gam/Zx-k**2)*n*x2-2*mu*c0/Zx*xv)) and all(Mc[i]==0 for i in (1,2,3)))
h,BB,Zq,Gq=sp.symbols('h B Z0 Gamma0',positive=True); sb={k:h*Gq/sp.sqrt(Zq),c0:BB*Gq*sp.sqrt(Zq)}
out("C3 BTZxS2 (k=h Gamma/sqrt Z, c=B Gamma sqrt Z, C^2 Gamma=k^2 Z): (L9) is (hn+2mu B) chi2=(sqrt Z/Gamma)(n+1) chiv, (h(n+1)-2mu B) chiv=0",z((k*n*x2-(n+1)*xv+2*mu*c0/Zq*x2).subs(sb)*sp.sqrt(Zq)/Gq-((h*n+2*mu*BB)*x2-sp.sqrt(Zq)/Gq*(n+1)*xv)) and z((k*(n+1)*xv-2*mu*c0/Zq*xv).subs(sb)*sp.sqrt(Zq)/Gq-(h*(n+1)-2*mu*BB)*xv))
# ---------------------------------------------------------------- A9 (remark after Lemma L2)
tt,r1,r2,f1,f2=Xs=sp.symbols('t r1 r2 f1 f2',positive=True); aa,gg0=sp.symbols('a g',positive=True); fi=aa+sp.Rational(2,9)*gg0**2*r2**2; wq=gg0*aa*r2**2+gg0**3*r2**4/9; r3=sp.sqrt(3)
Pq,Yq,Zq_=-1/fi**2,-wq/fi**2,fi*r2**2-wq**2/fi**2; gq=sp.zeros(5); gq[0,0]=Pq; gq[0,4]=gq[4,0]=Yq; gq[4,4]=Zq_; gq[1,1]=gq[2,2]=fi; gq[3,3]=fi*r1**2; Dq=r2**2/fi; giq=sp.zeros(5); giq[0,0]=-Zq_/Dq; giq[0,4]=giq[4,0]=Yq/Dq; giq[4,4]=-Pq/Dq; giq[1,1]=giq[2,2]=1/fi; giq[3,3]=1/(fi*r1**2)
pv,p1q,p2q=r3/2/fi,-gg0*r1**2/(2*r3),r3/2*wq/fi-gg0*r2**2/(2*r3); Fq=field([pv,0,0,p1q,p2q],Xs); sgq=fi*r1*r2; Fuq=giq*Fq*giq.T; FFq=Fq*giq*Fq.T; F2q=sp.simplify(sum(Fq[i,j]*Fuq[i,j] for i in range(5) for j in range(5))); Rq=ricci(gq,giq,Xs)
mxq=lambda o: all(z(m.subs(mu,2/r3)) for m in maxwell(gq,giq,sgq,Fq,Xs,o)); nuq=lambda o: o*sp.sqrt(Dq)/sp.sqrt(gq[3,3])*sp.diff(p1q,r1)      # nu=n0 r2 dr2 (up to the orientation)
l6=lambda o: z(Zq_*sp.diff(pv,r2)-Yq*sp.diff(p2q,r2)+2*2/r3*p2q*nuq(o)) and z(Yq*sp.diff(pv,r2)-Pq*sp.diff(p2q,r2)+2*2/r3*pv*nuq(o))
out('A9 exact solution with (S1), an axis {r2=0} of d_2 and g(xi,xi) constant on it (lambda=1, Lambda=0): Einstein, Maxwell, (L6) with ea=A_v=sqrt3/(2a) on the axis, eb=A_2',z(gq.det()+sgq**2) and (gq*giq).applyfunc(sp.simplify)==sp.eye(5) and all(z(Rq(b,c)-2*(FFq[b,c]-gq[b,c]*F2q/6)) for b in range(5) for c in range(b,5)) and any(mxq(o) for o in (1,-1)) and any(l6(o) for o in (1,-1)) and z(pv.subs(r2,0)-r3/(2*aa)) and Pq.subs(r2,0)==-1/aa**2)

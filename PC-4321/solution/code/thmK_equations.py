#!/usr/bin/env python3
"""Part K, computer algebra (sympy, exact).  Every line must end with 'True'.
 A  full 5D Ricci tensor of the purely magnetic sector: R^a_b = -(1/2) div(G^-1 grad G) for the block of the Killing fields xi, d_2; this gives (K4)-(K6)
 A6, A7  Lemma K0: the Maxwell equations (K1') for F=dA1^theta^1 in a general metric with orthogonally transitive Killing fields; the near-horizon Maxwell equations for Phi=0
 A8  null waves on magnetic strings (remark 1 in K.9)
 B  near-horizon geometry of the purely magnetic sector: the field equations give (K11); the identity (K12); y' from the leading order of (K6)
 C  Lemma K4: the identity for Y1, the cubic, its derivatives at the poles
 D  K.6: the wave operator on BTZxS2, the operator P_0 of (K15), the exponents and their relation to (P2)
 E  Corollary K6: (CS) is linear in mu; expansions at h=0; the case l=1; E6: infinitely many double coincidences for lambda=0 (K.7)"""
import sympy as sp
def out(t,ok): print('%-128s %s'%(t,bool(ok)))
def ricci(g,X):
    n=len(X); gi=g.inv().applyfunc(sp.simplify)
    G=[[[sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(n))/2 for c in range(n)] for b in range(n)] for a in range(n)]
    return gi,lambda b,c: sum(sp.diff(G[a][b][c],X[a])-sp.diff(G[a][b][a],X[c])+sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for d in range(n)) for a in range(n))
# ---------------------------------------------------------------- A
v,z,ph,y1,y2,l=sp.symbols('v z phi y1 y2 l',real=True); f=lambda n: sp.Function(n)(y1,y2)
P,Y,Z,C,nu,psi=f('P'),f('Y'),f('Z'),f('C'),f('nu'),f('psi'); D=Y**2-P*Z
g=sp.zeros(5); g[0,0]=P; g[0,1]=g[1,0]=Y; g[1,1]=Z; g[2,2]=sp.exp(2*C); g[3,3]=g[4,4]=sp.exp(2*nu)
gi,Ric=ricci(g,[v,z,ph,y1,y2]); G2=sp.Matrix([[P,Y],[Y,Z]]); G2i=sp.Matrix([[-Z,Y],[Y,-P]])/D; W=sp.sqrt(D)*sp.exp(C)      # sqrt(-g)=W e^{2nu}
R=sp.Matrix(5,5,lambda b,c: 0)
for b in range(3):
    for c in range(b,3): R[b,c]=R[c,b]=sp.together(Ric(b,c))
mixed=(G2i*R[:2,:2]); cur=[G2i*G2.diff(y) for y in (y1,y2)]; rhs=-sp.exp(-2*nu)/(2*W)*((W*cur[0]).diff(y1)+(W*cur[1]).diff(y2))
out('A1 R^a_b = -(1/2) nabla_mu (G^-1 nabla^mu G)^a_b, a,b in {xi,2}',all(sp.simplify(e)==0 for e in (mixed-rhs)))
out('A2 (G^-1 grad G)^2_xi = (Y grad P-P grad Y)/D = -(Y^2/D) grad(-P/Y); (G^-1 grad G)^xi_2 = -(Z grad Y-Y grad Z)/D',all(sp.simplify(e)==0 for y,c in zip((y1,y2),cur) for e in (c[1,0]+Y**2/D*sp.diff(-P/Y,y),c[1,0]-(Y*P.diff(y)-P*Y.diff(y))/D,c[0,1]+(Z*Y.diff(y)-Y*Z.diff(y))/D)))
out('A3 trace: G^ab grad G_ab = grad ln D',all(sp.simplify(c.trace()-sp.diff(sp.log(D),y))==0 for y,c in zip((y1,y2),cur)))
out('A4 R_{xi 1} = R_{2 1} = 0 identically',R[0,2]==0 and R[1,2]==0)
F=sp.zeros(5)
for i,y in ((3,y1),(4,y2)): F[i,2]=sp.diff(psi,y); F[2,i]=-F[i,2]
FF=(F*gi*F.T); F2=sp.simplify(sum(F[i,j]*(gi*F*gi.T)[i,j] for i in range(5) for j in range(5)))
S=lambda b,c: -l*g[b,c]+2*(FF[b,c]-g[b,c]*F2/6)
out('A5 F^2 = 2|grad psi|^2/|d_1|^2 ; field equations give R_ab = -(l+F^2/3) G_ab, a,b in {xi,2}',sp.simplify(F2-2*sp.exp(-2*C-2*nu)*(sp.diff(psi,y1)**2+sp.diff(psi,y2)**2))==0 and all(sp.simplify(S(b,c)+(l+F2/3)*g[b,c])==0 for b in (0,1) for c in (0,1)))
G3=sp.Matrix(3,3,lambda i,j: f('G%d%d'%(min(i,j),max(i,j)))); G3i=G3.inv(); gg_=sp.zeros(5); gg_[:3,:3]=G3i; gg_[3,3]=gg_[4,4]=sp.exp(-2*nu); w_=f('w')      # Killing fields in the order (xi,X,d_1); sqrt(-g)=w e^{2nu}, w kept as an independent function
F3=sp.zeros(5)
for i,y in ((3,y1),(4,y2)): F3[i,2]=sp.diff(psi,y); F3[2,i]=-F3[i,2]
Fu=gg_*F3*gg_.T; ys=(y1,y2); mx=[sum(sp.diff(w_*sp.exp(2*nu)*Fu[3+i,a],ys[i]) for i in (0,1)) for a in range(3)]; hm=-G3[:2,:2].inv()*G3[:2,2]
out('A6 F=dA1^theta^1, general Gram matrix G: nabla_mu F^{mu a} = nabla_mu(G^{a1} nabla^mu A1); h^m=G^{m1}/G^{11}=-Ghat^{mn}g_{n1}; eq.(a=m)-h^m eq.(a=1) = G^{11}<grad h^m,grad A1>',all(sp.simplify(mx[a]-sum(sp.diff(w_*G3i[a,2]*sp.diff(psi,y),y) for y in ys))==0 for a in range(3)) and all(sp.simplify(hm[m]-G3i[m,2]/G3i[2,2])==0 and sp.simplify(mx[m]-hm[m]*mx[2]-w_*G3i[2,2]*sum(sp.diff(hm[m],y)*sp.diff(psi,y) for y in ys))==0 for m in (0,1)))
r,x=sp.symbols('r x',real=True); C2=sp.Symbol('C2',real=True); Gam,Q,Pp,om,a2=[sp.Function(n)(x) for n in ('Gamma','Q','P','omega','a2')]
g=sp.zeros(5); g[0,0]=-C2*r**2*Gam+Pp*r**2; g[0,1]=g[1,0]=Gam; g[0,3]=g[3,0]=Pp*r; g[0,4]=g[4,0]=Pp*r*om; g[2,2]=Gam/Q; g[3,3]=Pp; g[3,4]=g[4,3]=Pp*om; g[4,4]=Pp*om**2+Q/(Gam*Pp); gi=g.inv().applyfunc(sp.simplify)
F3=sp.zeros(5); F3[2,4]=sp.diff(a2,x); F3[4,2]=-F3[2,4]; Fu=(gi*F3*gi.T).applyfunc(sp.simplify); Mx=[sp.simplify(sum(sp.diff(Gam*Fu[i,a],t) for i,t in ((1,r),(2,x)))) for a in range(5)]
out("A7 (D1) in the frame of D.2 with Phi=0: the Maxwell equations are (Gamma P a2')'=0 and (omega Gamma P a2')'=0",sp.simplify(g.det()+Gam**2)==0 and Mx[0]==Mx[1]==Mx[2]==0 and sp.simplify(Mx[4]-sp.diff(Gam*Pp*sp.diff(a2,x),x))==0 and sp.simplify(Mx[3]+sp.diff(om*Gam*Pp*sp.diff(a2,x),x))==0)
t_,z_,s_,th,ph=Xw=sp.symbols('t z s theta phi',real=True); Vw,Dw,ww=[sp.Function(n)(s_) for n in ('V','D','w')]; pm=sp.Symbol('p',real=True); du=sp.Matrix([1,-1,0,0,0])      # magnetic string e^{2V}(-dt^2+dz^2)+ds^2+e^{2D}dOmega^2, F=p sin(theta)dtheta^dphi, plus the wave W(dt-dz)^2, W=e^{2V}w
def Ew(w):
    g=sp.diag(-sp.exp(2*Vw),sp.exp(2*Vw),1,sp.exp(2*Dw),sp.exp(2*Dw)*sp.sin(th)**2)+sp.exp(2*Vw)*w*du*du.T; gi,Ric=ricci(g,Xw); F=sp.zeros(5); F[3,4]=pm*sp.sin(th); F[4,3]=-F[3,4]
    FF=F*gi*F.T; Fu=gi*F*gi.T; F2=sum(F[i,j]*Fu[i,j] for i in range(5) for j in range(5)); sq=sp.exp(2*Vw+2*Dw)*sp.sin(th)
    return g,sp.Matrix(5,5,lambda a,b: sp.simplify(Ric(a,b)+l*g[a,b]-2*(FF[a,b]-g[a,b]*F2/6))),all(sp.simplify(sum(sp.diff(sq*Fu[m,n],Xw[m]) for m in range(5)))==0 for n in range(5)),sp.simplify(g.det()+sq**2)==0
g0w,E0,m0,d0=Ew(sp.Integer(0)); g1w,E1,m1,d1=Ew(ww); e0=sp.simplify(E0[1,1]/g0w[1,1])
df=(E1-E0-e0*(g1w-g0w)+sp.exp(-2*Dw)/2*sp.diff(sp.exp(2*Vw+2*Dw)*sp.diff(ww,s_),s_)*du*du.T).applyfunc(sp.simplify)
out('A8 (remark 1 in K.9) magnetic string with g_tt=-g_zz plus W(dt-dz)^2, W=e^{2V}w(s): Maxwell equation and all field equations are unchanged <=> (e^{2V+2D}w\')\'=0',m0 and m1 and d0 and d1 and df==sp.zeros(5) and sp.simplify(E0[0,0]-e0*g0w[0,0])==0 and E0[0,1]==0)
# ---------------------------------------------------------------- B
r,x=sp.symbols('r x',real=True); C2,k,c0=sp.symbols('C2 k c',real=True); Gam,Q,Z,a1=[sp.Function(n)(x) for n in ('Gamma','Q','Z','a1')]; d=lambda e,n=1: sp.diff(e,x,n)
g=sp.zeros(5); g[0,0]=-C2*r**2*Gam+Z*k**2*r**2; g[0,1]=g[1,0]=Gam; g[0,4]=g[4,0]=Z*k*r; g[2,2]=Gam/Q; g[3,3]=Q/(Gam*Z); g[4,4]=Z      # (v,r,x,phi1,phi2)
gi,Ric=ricci(g,[v,r,x,ph,z]); F=sp.zeros(5); F[2,3]=d(a1); F[3,2]=-d(a1); FF=(F*gi*F.T).applyfunc(sp.simplify); F2=sp.simplify(sum(F[i,j]*(gi*F*gi.T)[i,j] for i in range(5) for j in range(5)))
E={(b,c):sp.simplify(Ric(b,c)+l*g[b,c]-2*(FF[b,c]-g[b,c]*F2/6)) for b in range(5) for c in range(b,5)}; kap=l+F2/3
eG=d(Q*d(sp.log(Gam)))-2*kap*Gam+2*C2-k**2*Z/Gam; eZ=d(Q*d(sp.log(Z)))-2*kap*Gam+k**2*Z/Gam; eQ=d(Q,2)-6*l*Gam+2*C2
out('B1 F^2 = 2 a1\'^2 Z ; sqrt(-g) F^{x phi} = -+ Gamma Z a1\'',sp.simplify(F2-2*d(a1)**2*Z)==0 and sp.simplify(sp.sqrt(-g.det())**2-Gam**2)==0 and sp.simplify((gi*F*gi.T)[2,3]*Gam-Gam*Z*d(a1))==0)
out('B2 E_22 = -(Z/(2 Gamma)) [ (QZ\'/Z)\' - 2 kappa Gamma + k^2 Z/Gamma ]',sp.simplify(E[4,4]+Z/(2*Gam)*eZ)==0)
out('B3 E_vr = -(1/2) [ (Q Gamma\'/Gamma)\' - 2 kappa Gamma + 2C^2 - k^2 Z/Gamma ]',sp.simplify(E[0,1]+eG/2)==0)
e11=sp.simplify(E[3,3]*(-2)*Gam**2*Z/Q); out('B4 E_11 = -(Q/(2 Gamma^2 Z)) [ Q\'\' - 6 l Gamma + 2C^2 - (B2) - (B3) ]',sp.simplify(e11-(eQ-eG-eZ))==0)
t,q,G_=sp.Function('tau')(x),sp.Function('q')(x),sp.Function('g')(x); y=q*d(t); tpp=sp.solve(d(y)+2*C2-2*k**2*sp.exp(-t),d(t,2))[0]
red=lambda e: sp.simplify(sp.simplify(e.doit().subs(d(t,3),d(tpp)).subs(d(t,2),tpp)).subs(d(q,2),6*l*G_-2*C2))
out('B5 y=Q(ln(Gamma/Z))\': y\' = -2C^2+2k^2 Z/Gamma',sp.simplify(d(Q*d(sp.log(Gam/Z)))+2*C2-2*k**2*Z/Gam-(eG-eZ))==0)
out('B6 identity (Q y\' - Q\' y + y^2/2)\' = -6 l Gamma y',red(sp.expand(d(q*d(y)-d(q)*y+y**2/2)+6*l*G_*y))==0)
U=sp.Function('U')(x); rp=sp.Symbol('r',positive=True); gn=sp.zeros(5); gn[0,0]=-C2*rp**2*Gam+Z*k**2*rp**2; gn[0,1]=gn[1,0]=Gam; gn[0,4]=gn[4,0]=Z*k*rp; gn[2,2]=Gam/Q; gn[3,3]=Q/(Gam*Z); gn[4,4]=Z; gi=gn.inv().applyfunc(sp.simplify)
c_=sp.simplify(gn[0,4]**2/(gn[0,4]**2-gn[0,0]*gn[4,4])); w6=(sp.diff(Gam*gi[1,1]*c_*sp.diff(rp*U,rp),rp)+sp.diff(Gam*gi[2,2]*c_*sp.diff(rp*U,x),x))/Gam      # sqrt(-g)=Gamma; g^{rx}=0
Us=(C2*Gam-k**2*Z)/(k*Z); yG=Q*d(sp.log(Gam/Z)); out('B7 first equation (K6) on (D1) with u=rU: (Q(Z/Gamma)U\')\' = -2C^2(Z/Gamma)U ; with U=(C^2 Gamma-k^2 Z)/(kZ): y\' = -(2kZ/Gamma)U',gi[1,2]==0 and sp.simplify(w6*Gam*C2/(k**2*rp)-(d(Q*Z/Gam*d(U))+2*C2*Z/Gam*U))==0 and sp.simplify(Q*Z/Gam*d(Us)-C2/k*yG)==0 and sp.simplify(-2*k*Z/Gam*Us-(-2*C2+2*k**2*Z/Gam))==0)
# ---------------------------------------------------------------- C
T,c1,C3,X,X1,X2,X3=sp.symbols('T c_1 C_3 X X_1 X_2 X_3',positive=True); Zf,Qf=sp.Function('Zf')(x),sp.Function('Qf')(x)
rh=2*l*T*Zf+4*c0**2/(3*T*Zf**2)-C2; out('C1 Gamma=TZ, Gamma Z a1\'=c, C^2=k^2/T: 2 kappa Gamma - k^2 Z/Gamma = 2lTZ+4c^2/(3TZ^2)-C^2',sp.simplify((2*(l+2*(c0/(T*Zf**2))**2*Zf/3)*T*Zf-C2)-rh)==0)
Y1=Qf*d(Zf)/Zf; Zpp=sp.solve(d(Y1)-rh,d(Zf,2))[0]; red=lambda e: sp.simplify(sp.simplify(e.doit().subs(d(Zf,3),d(Zpp)).subs(d(Zf,2),Zpp)).subs(d(Qf,2),6*l*T*Zf-2*C2))
out('C2 Y1=QZ\'/Z: (Q Y1\' - Q\' Y1 + Y1^2)\' = 0',red(sp.expand(d(Qf*d(Y1)-d(Qf)*Y1+Y1**2)))==0)
Qc=l*T*c1*X**3-C2*X**2+C3*X-4*c0**2/(3*T*c1**2); out('C3 Z=c_1 X: the cubic Q solves (QZ\'/Z)\' = 2lTZ+4c^2/(3TZ^2)-C^2 and Q\'\'=6lTZ-2C^2',sp.simplify(sp.diff(Qc/X,X)-(2*l*T*c1*X+4*c0**2/(3*T*c1**2*X**2)-C2))==0 and sp.simplify(sp.diff(Qc,X,2)-6*l*T*c1*X+2*C2)==0)
Qr=l*T*c1*(X-X1)*(X-X2)*(X-X3); s=lambda a: sp.factor(sp.diff(Qr,X).subs(X,a)); out('C4 Q\'(X1) = lTc_1 (X2-X1)(X3-X1), Q\'(X2) = -lTc_1 (X2-X1)(X3-X2)',sp.simplify(s(X1)-l*T*c1*(X2-X1)*(X3-X1))==0 and sp.simplify(s(X2)+l*T*c1*(X2-X1)*(X3-X2))==0)
# ---------------------------------------------------------------- D
h,th,m,L=sp.symbols('h theta m L',positive=True); a=sp.Symbol('a',positive=True); g=sp.zeros(5); g[0,1]=g[1,0]=1; g[0,2]=g[2,0]=h*r; g[2,2]=1; g[3,3]=a**2; g[4,4]=a**2*sp.sin(th)**2; gi=g.inv().applyfunc(sp.simplify); rp=sp.Symbol('r',positive=True)
ff=sp.Function('f')(th); w=a**2*sp.sin(th); box=(sp.diff(w*gi[1,1].subs(r,rp)*sp.diff(rp**m*ff,rp),rp)+sp.diff(w*gi[3,3]*sp.diff(rp**m*ff,th),th))/w
out('D1 BTZxS2: g^{rr}=h^2 r^2 ; box(r^m f) = r^m [h^2 m(m+1) f + a^-2 Delta f]',gi[1,1]==h**2*r**2 and sp.simplify(box-rp**m*(h**2*m*(m+1)*ff+sp.diff(sp.sin(th)*sp.diff(ff,th),th)/sp.sin(th)/a**2))==0)
H=sp.Symbol('H',positive=True); Ls=2*H*m*(m+1)/(4-H); out('D2 1/a^2=2-H/2: L=2Hm(m+1)/(4-H), and L-m(m+1) = m(m+1)(3H-4)/(4-H)',sp.simplify(Ls-m*(m+1)-m*(m+1)*(3*H-4)/(4-H))==0 and sp.simplify(H*m*(m+1)-(2-H/2)*Ls)==0)
b1=sp.sqrt(2*H/(4-H)); s_=sp.Symbol('s',real=True); uu=sp.Function('u')(s_,th); r_of=sp.exp(b1*s_); ds=lambda e: sp.diff(e,s_); boxs=H*(ds(ds(uu))/b1**2+ds(uu)/b1)+(2-H/2)*(sp.diff(sp.sin(th)*sp.diff(uu,th),th)/sp.sin(th))      # g^{rr} part: H[(r d_r)^2+r d_r], r d_r=d_s/b1
nul=sp.Symbol('nu',nonnegative=True); out('D3 s=ln(r)/b1, b1^2=2H/(4-H): a^2 box = d_s^2+b1 d_s+Delta ; nu=b1 m: nu^2+b1 nu = b1^2 m(m+1) = l(l+1) iff m(m+1)=l(l+1)(4-H)/(2H) ; l=1: m(m+1)-2=-(3H-4)/H',sp.simplify(boxs/(2-H/2)-(ds(ds(uu))+b1*ds(uu)+sp.diff(sp.sin(th)*sp.diff(uu,th),th)/sp.sin(th)))==0 and sp.simplify((b1*m)**2+b1*(b1*m)-b1**2*m*(m+1))==0 and sp.simplify(b1**2*(4-H)/(2*H)-1)==0 and sp.simplify((4-H)/H-2+(3*H-4)/H)==0)
# ---------------------------------------------------------------- E
K,mu,nn,nup,rho,L2,h=sp.symbols('K mu nu nu_0 rho L_2 h'); yy=sp.Symbol('y'); q=K**2-2*K*(yy**2+mu*yy+2-H/2)+(yy**2-H)*(yy**2+2*mu*yy); q=sp.expand(q); q1=q.coeff(mu,1); q0=q.coeff(mu,0)
out('E1 q(y)=q0+mu q1, q1=2y(y^2-H-K); at K=y^2-H: q0=-4K',sp.simplify(q1-2*yy*(yy**2-H-K))==0 and sp.simplify((q0+4*K).subs(K,yy**2-H))==0)
mm=sp.together((-q0/q1).subs({K:(2-H/2)*L}).subs({yy:nn*h,H:h**2})); se=sp.series(sp.together(h*mm),h,0,3).removeO()
out('E2 h mu = (1/nu)[(L-2) - h^2 (L+2nu^2-2)(L+2)/(4L) + O(h^4)]',sp.simplify(se.coeff(h,0)-(L-2)/nn)==0 and sp.simplify(se.coeff(h,2)+(L+2*nn**2-2)*(L+2)/(4*L*nn))==0 and sp.simplify(se.coeff(h,1))==0)
gg=lambda L_: (L_+2*((L_-2)/rho)**2-2)*(L_+2)/(4*L_*(L_-2)/rho); out('E3 nu=(L-2)/rho: difference of the second coefficients = (L-L_2)(L L_2+4-rho^2)/(2 rho L L_2)',sp.simplify(gg(L)-gg(L2)-(L-L2)*(L*L2+4-rho**2)/(2*rho*L*L2))==0)
out('E4 l=1: mu = -nu h ((nu^2+1)h^2-8)/(2(nu^2 h^2-4)) ; equal to -nu_0 h/2 iff nu_0=2nu, nu^2=1',sp.simplify(mm.subs(L,2)+nn*h*((nn**2+1)*h**2-8)/(2*(nn**2*h**2-4)))==0 and sp.expand(nn*((nn**2+1)*h**2-8)-nup*(nn**2*h**2-4)-(h**2*nn*(nn**2+1-nup*nn)-4*(2*nn-nup)))==0)
out('E5 l=1, y=h: q = 2h(h^2-4)(h+mu)',sp.simplify(q.subs({K:4-H}).subs({yy:h,H:h**2})-2*h*(h**2-4)*(h+mu))==0)
from fractions import Fraction as Fr
n_,H_,L_,y_=sp.symbols('n H L y'); T_=2-H_/2; q0=lambda L,y2: (T_*L)**2-2*T_*L*(y2+T_)+(y2-H_)*y2      # q(y) for mu=0, y2=y^2
ro=H_/T_; quad=n_*(n_-1)*ro**2-2*n_*(n_+2)*ro+(n_+2)*(n_+3)
qv=lambda n,l,H: ((2-H/2)*l*(l+1))**2-2*(2-H/2)*l*(l+1)*(H*n*n+2-H/2)+(H*n*n-H)*H*n*n
N_,m_=2,1; seq=[]; good=True
for _ in range(12):
    N2,m2=2*N_+3*m_,N_+2*m_; r_=Fr(3*m2*(m2+1),(N2-1)*(N2-2)); Hv=4*r_/(2+r_); good&=N_**2-3*m_**2==1 and (N_-N2)%2==1 and qv(N_-1,N_,Hv)==0 and qv(N2-1,N2,Hv)==0 and Fr(4,3)<Hv<4; seq.append(Hv); N_,m_=N2,m2
NN,mm=sp.symbols('N m'); red=lambda e: sp.rem(sp.expand(e),NN**2-3*mm**2-1,NN); Np,mp=2*NN+3*mm,NN+2*mm          # common root of neighbours: 3m(m-1)/((N-1)(N-2)) = 3m'(m'+1)/((N'-1)(N'-2))
out("E6 lambda=0, l=n+1: q(hn)=n(n+1)T^2[n(n-1)rho^2-2n(n+2)rho+(n+2)(n+3)], T=2-H/2, rho=H/T; neighbouring solutions of N^2-3m^2=1 have a common root (identity, and exactly for the first 12 pairs); H = "+', '.join(map(str,seq[:5])),
    sp.simplify(q0((n_+1)*(n_+2),H_*n_**2)-n_*(n_+1)*T_**2*quad)==0 and good and sp.simplify(red(mm*(mm-1)*(Np-1)*(Np-2)-mp*(mp+1)*(NN-1)*(NN-2)))==0)

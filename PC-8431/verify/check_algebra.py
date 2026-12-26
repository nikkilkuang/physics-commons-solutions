#!/usr/bin/env python3
"""Exact computer-algebra checks (sympy / rational arithmetic) of the algebraic steps of supplement.md.  Section numbers refer to supplement.md."""
import sympy as sp, random, sys
from fractions import Fraction
ok=True
def check(name,cond):
    global ok; ok&=bool(cond); print(('pass  ' if cond else 'FAIL  ')+name,flush=True)
z0=lambda M: all(sp.simplify(e)==0 for e in (M if isinstance(M,(list,tuple)) else sp.Matrix(M)))
I3=sp.eye(3); k,z,x,y=sp.symbols('k z x y'); mu2,ell=sp.symbols('mu2 ell',positive=True)
# --- Sec. 2: X_j, R_j
b=sp.Matrix(sp.symbols('b0:3')); v=sp.Matrix(sp.symbols('v0:3')); e=sp.Matrix(sp.symbols('e0:3')); X=-I3+b*v.T; s=(v.T*b)[0]
check('X^{-1}=-1+beta v^T/(beta(v)-1), det X=beta(v)-1',z0(X*(-I3+b*v.T/(s-1))-I3) and sp.expand(X.det()-(s-1))==0)
check('R=X(beta)X(beta-eta)^{-1}=1+eta v^T/(beta(v)-eta(v)-1)',z0((X*(-I3+(b-e)*v.T/((v.T*(b-e))[0]-1))-I3-e*v.T/((v.T*(b-e))[0]-1)).applyfunc(sp.together)))
u=sp.Matrix(sp.symbols('u0:3')); f=sp.symbols('f')
# --- Sec. 2: dg g^{-1} in the basis (xi,m_i), used for the gluing at a degenerate horizon
t=sp.symbols('t'); L=sp.Matrix(2,2,lambda i,j:sp.Function('L%d%d'%(min(i,j),max(i,j)))(t)); w=sp.Matrix([sp.Function('w0')(t),sp.Function('w1')(t)]); r=sp.Function('r')(t); dL=L.det()
g=sp.zeros(3,3); g[0,0]=-r**2/dL+(w.T*L*w)[0]; lw=L*w
for i in range(2):
    g[0,i+1]=g[i+1,0]=-lw[i]
    for j in range(2): g[i+1,j+1]=L[i,j]
gi=sp.zeros(3,3); gi[0,0]=-dL/r**2; Li=L.adjugate()/dL
for i in range(2):
    gi[0,i+1]=gi[i+1,0]=-dL/r**2*w[i]
    for j in range(2): gi[i+1,j+1]=Li[i,j]-dL/r**2*w[i]*w[j]
check('g^{-1} in the corotating basis',z0((g*gi-I3).applyfunc(sp.simplify)))
D=(g.diff(t)*gi); q=(dL/r**2*L*w.diff(t))
check("(dg g^-1)_i^xi = (det lam/rho^2) lam_ij dw^j",z0([D[i+1,0]-q[i] for i in range(2)]))
LL=L.diff(t)*Li; check("(dg g^-1)_i^j=(dlam lam^-1)_i^j+(dg g^-1)_i^xi w^j",z0([D[i+1,j+1]-LL[i,j]-q[i]*w[j] for i in range(2) for j in range(2)]))
check("(dg g^-1)_xi^xi=2 dlog rho-tr(dlam lam^-1)-(dg g^-1)_i^xi w^i",z0([D[0,0]-2*r.diff(t)/r+LL.trace()+(q.T*w)[0]]))
check("(dg g^-1)_xi^j=w^j (dg g^-1)_xi^xi-(w^T dlam lam^-1)^j-dw^j",z0([D[0,j+1]-w[j]*D[0,0]+(w.T*LL)[j]+w.diff(t)[j] for j in range(2)]))
# --- Sec. 2: corner lemma: U,V for the model and size of the corrections
p1,p2=sp.symbols('p1 p2',positive=True); T11,T22,T12=sp.symbols('T11 T22 T12'); a1,a2,n12=sp.symbols('a1 a2 n12')       # T_ab=Tr N_aN_b
TU2=4*(p2**2*T11+p1**2*T22+2*p1*p2*T12)/(p1+p2)**2; TV2=4*p1*p2*(T22+T11-2*T12)/(p1+p2)**2; TUV_over_rho=4*(p2*T12-p2*T11+p1*T22-p1*T12)/(p1+p2)**2
m=dict(zip((T11,T22,T12),(1,1,0))); dz=(p2-p1)/2; rho2=p1*p2
check('corner model: r cos(th) d_rho nu - rho d_z nu = 0',sp.simplify((dz*(-sp.Rational(1,2)/rho2+(TU2-TV2)/(8*rho2))-TUV_over_rho/4).subs(m))==0)
n1,n2=sp.symbols('n1 n2'); full=(dz*(-sp.Rational(1,2)/rho2+(TU2-TV2)/(8*rho2))-TUV_over_rho/4).subs({T11:1+n1,T22:1+n2,T12:n12})   # (d_theta nu)/rho
check('d_theta nu = (w_2 n_1-w_1 n_2)/(4 rho) exactly, for arbitrary Tr N_1N_2',sp.simplify(full-(p2*n1-p1*n2)/(4*rho2))==0)
# --- Sec. 3: asymptotics of F_0 from the product formula + symmetry
S=sp.Matrix(3,3,lambda i,j:sp.Symbol('S%d%d'%(i,j))); S2=sp.Matrix(3,3,lambda i,j:sp.Symbol('Q%d%d'%(i,j))); S3=sp.Matrix(3,3,lambda i,j:sp.Symbol('P%d%d'%(i,j))); L0,L1,R0,RN,z1,zn,ep=sp.symbols('L0 L1 R0 RN z1 zn ep')
C=sp.diag(-1,1,-1); K=1/ep; XLi=sp.Matrix([[-1,0,L0/(2*(K-z1))],[0,-1,L1/(2*(K-z1))],[0,0,1/(2*(K-z1))]]); XR=sp.Matrix([[-1,R0,0],[0,2*(K-zn),0],[0,RN,-1]])
F=(-XLi*(I3+S*ep+S2*ep**2+S3*ep**3)*XR*C).applyfunc(lambda q:sp.series(sp.together(q),ep,0,2).removeO().expand())
co=lambda q,n:sp.expand(q).coeff(ep,n)
check('F_0=2k e1e1^T+..., F_00->1, F_01->R0+2S01, F_10,F_0N,F_N0,F_1N,F_N1,F_NN->0',[co(F[i,j],-1) for i in range(3) for j in range(3)]==[0,0,0,0,2,0,0,0,0] and [sp.expand(co(F[i,j],0)-w) for (i,j,w) in ((0,0,1),(0,1,R0+2*S[0,1]),(0,2,0),(1,0,0),(1,2,0),(2,0,0),(2,1,0),(2,2,0))]==[0]*8)
check('coefficient of 1/k in F_00 is S_00',sp.expand(co(F[0,0],1)-S[0,0])==0)
Xli=sp.Matrix([[-1,0,L0],[0,-1,L1],[0,0,2*(K-z1)]]); Xri=XR.inv(); Ri=(I3-S*ep+(S*S-S2)*ep**2+sp.Matrix(3,3,lambda i,j:sp.Symbol('W%d%d'%(i,j)))*ep**3)
G=(-C*Xri*Ri*Xli).applyfunc(lambda q:sp.series(sp.together(q),ep,0,2).removeO().expand())
check('F_0^-1=-2k eN eN^T+..., F^00->1, F^0N->2S0N-L0 (=0 by symmetry), others ->0',[co(G[i,j],-1) for i in range(3) for j in range(3)]==[0]*8+[-2] and [sp.expand(co(G[i,j],0)-w) for (i,j,w) in ((0,0,1),(0,1,0),(0,2,2*S[0,2]-L0),(1,0,0),(1,1,0),(1,2,0),(2,0,0),(2,1,0))]==[0]*8)
check('coefficient of 1/k in F^00 is -S_00',sp.expand(co(G[0,0],1)+S[0,0])==0)
# --- Sec. 3: local expansion at a node, exact rational arithmetic: F=A^T D A, D=diag(sig/x, -sig' x, sig sig'), det A=1
random.seed(1)
def rnd(): return sp.Rational(random.randint(-9,9),random.randint(1,7))
good=True
for trial in range(12):
    sg,sp_=random.choice([1,-1]),random.choice([1,-1]); A=sp.eye(3)
    for _ in range(4):
        i,j=random.sample(range(3),2); E=sp.eye(3); E[i,j]=rnd()+rnd()*x+rnd()*x**2; A=A*E
    Dm=sp.diag(sg/x,-sp_*x,sg*sp_); F_=(A.T*Dm*A).applyfunc(sp.expand); G_=(A.inv()*Dm.inv()*A.inv().T).applyfunc(sp.expand)
    c=lambda M,n:M.applyfunc(lambda q:sp.expand(q).coeff(x,n)); s_=A.subs(x,0).T[:,0]; t_=A.inv().subs(x,0)[:,1]
    good&=(F_.det().expand()==-1) and z0(c(F_,-1)-sg*s_*s_.T) and z0(c(G_,-1)+sp_*t_*t_.T) and (s_.T*t_)[0]==0
    w_=c(F_,0)*t_; i=[abs(q)>0 for q in s_].index(True); al=w_[i]/s_[i]; good&=z0(w_-al*s_) and z0(c(G_,0)*s_-sg*sp_*al*t_)
    good&=sp.expand((s_.T*c(G_,1)*s_)[0]-(sg-sp_*al**2))==0 and sp.expand((t_.T*c(F_,1)*t_)[0]-(sg*al**2-sp_))==0
check("node expansion: s.t=0, F(z)t=alpha s, F^-1(z)s=sig sig' alpha t, s(F^-1)'s=sig-sig'alpha^2, tF't=sig alpha^2-sig' (12 random exact cases)",good)
# --- Sec. 5: horizon factors
Om1,Om2,c1,c2=sp.symbols('Om1 Om2 c1 c2'); xi=sp.Matrix([1,Om1,Om2]); dt=sp.Matrix([1,0,0]); ch=sp.Matrix([-(Om1*c1+Om2*c2),c1,c2]); dtp=dt+ch; yy=x-ell
Xh=-I3+(2*x+1)*dt*xi.T; Xhp=-I3+((2*yy+1)*dt+ch)*xi.T; eta=2*ell*dt-ch
check("Xh dt=2x dt, Xh' dt'=2y dt",z0(Xh*dt-2*x*dt) and z0(Xhp*dtp-2*yy*dt)); check("Xh (Xh')^{-1}=R_h=1+eta xi^T/(2y)",z0((Xh*Xhp.inv()-I3-eta*xi.T/(2*yy)).applyfunc(sp.simplify)))
check('ell=0: Xh (Xh\')^{-1}=K=1-chihat xi^T/(2x)',z0((Xh*Xhp.subs(ell,0).inv()-I3+ch*xi.T/(2*x)).applyfunc(sp.simplify)))
check('eta_h(d_t)/2=ell+Om.chi/2',sp.expand((eta[0])/2-ell-(Om1*c1+Om2*c2)/2)==0)
G3=sp.Matrix(3,3,lambda i,j:sp.Symbol('g%d%d'%(min(i,j),max(i,j)))); a_=sp.Matrix(sp.symbols('a0:3')); b_=sp.Matrix(sp.symbols('B0:3')); cr=a_.cross(b_)
check('minor identity G(a,a)G(b,b)-G(a,b)^2=(axb)^T adj(G) (axb)',sp.expand((a_.T*G3*a_)[0]*(b_.T*G3*b_)[0]-(a_.T*G3*b_)[0]**2-(cr.T*G3.adjugate()*cr)[0])==0)
al1=sp.Matrix([-Om1,1,0]); al2=sp.Matrix([-Om2,0,1]); t1,t2=sp.symbols('t1 t2'); als=t2*al1-t1*al2
check("al1 x al2=xi, dt x al*=(0,t1,t2), dt' x al*=(0,t1,t2)-chihat(0,t1,t2) xi",z0(al1.cross(al2)-xi) and z0(dt.cross(als)-sp.Matrix([0,t1,t2])) and z0(dtp.cross(als)-(sp.Matrix([0,t1,t2])-(c1*t1+c2*t2)*xi)))
# (V) applied to chihat gives (M),(M'),(M_d):   nodes z_1..z_h, z_{h+1}=z_h+ell, ... (h=3,n=6)
zz=sp.symbols('z1:4'); up=sp.symbols('w5:7'); zs=list(zz)+[zz[2]+ell]+list(up); s0=sp.symbols('s1:4'); t0=sp.symbols('t4:7'); h=3
OmChi=2*(mu2-ell); Aa=mu2+sum(q**2 for q in s0); Bb=mu2+sum(q**2 for q in t0)
V=mu2*(-OmChi)-sum(s0[j]*2*(zs[j]-zs[h])*s0[j] for j in range(3))-sum(t0[i]*(-2)*(zs[3+i]-zs[h-1])*t0[i] for i in range(3))
M=mu2**2-ell*Aa-sum(s0[j]**2*(zs[h-1]-zs[j]) for j in range(2))-sum(t0[i]**2*(zs[3+i]-zs[h-1]) for i in range(3)); Mp=mu2**2-ell*Bb-sum(s0[j]**2*(zs[h]-zs[j]) for j in range(3))-sum(t0[i]**2*(zs[3+i]-zs[h]) for i in (1,2))
check("(V) at chihat <=> (M) <=> (M')",sp.expand(V+2*M)==0 and sp.expand(V+2*Mp)==0)
Y,al0,Bs,As=sp.symbols('Y al0 B A'); check('Step 2: (mu^4-ell A)Y-mu^4(Y-1/(4B))=mu^4/(4B)-ell A Y',sp.expand((mu2**2-ell*As)*Y-mu2**2*(Y-1/(4*Bs))-(mu2**2/(4*Bs)-ell*As*Y))==0)
# --- Sec. 7: degenerate horizon
G0=sp.Matrix(3,3,lambda i,j:sp.Symbol('G%d%d'%(min(i,j),max(i,j)))); G1=sp.Matrix(3,3,lambda i,j:sp.Symbol('H%d%d'%(min(i,j),max(i,j)))); hm=sp.Symbol('hm'); h0=sp.Matrix(sp.symbols('h0:3')); h1=sp.Matrix(sp.symbols('k0:3'))
GG=G0+x*G1+x**2*sp.Matrix(3,3,lambda i,j:sp.Symbol('J%d%d'%(min(i,j),max(i,j)))); vec=hm*dt/x+h0+x*h1; res=lambda q:sp.expand(q).coeff(x,-1)
Phi=(vec.T*GG*vec)[0]; Phi1=((-dt/(2*x)).T*GG*vec)[0]; F00=(dt.T*GG*dt)[0]/(4*x**2); P0,o0,B1=-res(Phi),res(Phi1),-res(F00)
check('local lemma: omega_0^2-P_0 B_1=G(zeta)(dt,h_0)^2/4',sp.expand(o0**2-P0*B1-(dt.T*G0*h0)[0]**2/4)==0)
us=sp.Matrix(sp.symbols('u1:5')); check('det(1+uu^T/mu^2)=1+|u|^2/mu^2, det(diag(1,1,1,0)+uu^T/mu^2)=u_4^2/mu^2',sp.simplify((sp.eye(4)+us*us.T/mu2).det()-1-(us.T*us)[0]/mu2)==0 and sp.simplify((sp.diag(1,1,1,0)+us*us.T/mu2).det()-us[3]**2/mu2)==0)
gp,gm,app,amm,bb,aa,pp=sp.symbols('gp gm alp alm b a p',positive=True); check('(I_d): [g_+^2p^2-4/alpha_-]/(4b)=alpha_+p^2/4-1/(b alpha_-) for g_+^2=b alpha_+',sp.simplify((bb*app*pp**2-4/amm)/(4*bb)-app*pp**2/4+1/(bb*amm))==0)
# --- Sec. 6: Myers-Perry saturates both inequalities
a,b2,rp=sp.symbols('a b r',positive=True); m0=(rp**2+a**2)*(rp**2+b2**2)/rp**2; R1=sp.sqrt((rp**2+a**2)+m0*a**2/(rp**2+b2**2)); R2=sp.sqrt((rp**2+b2**2)+m0*b2**2/(rp**2+a**2)); check('Myers-Perry: R_-R_+=rho_0^2=8M/(3pi)',sp.simplify(R1**2*R2**2-m0**2)==0)
print('ALL PASS' if ok else 'SOME CHECK FAILED'); sys.exit(0 if ok else 1)

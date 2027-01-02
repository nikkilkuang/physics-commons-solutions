"""Exact (computer algebra) verification of every identity used in solution.md, starting from the Hamiltonian
   Khat = |w|^2/2 + 2 Gamma |Z|^2 - 4 - 2|Z|^2 Im(conj(Z) w) + 4 c |Z|^2 h(R,phi),   Z^2=R e^{i phi},  h=-T_kappa,
and the form lam = (w.dZ - Z.dw)/2.  X = Hamiltonian field of Khat/4.  Each line prints OK or FAIL.
By the rotation (Z,w)->(e^{ia}Z,e^{ia}w), which only shifts phi in h, we may put Z=s=sqrt(R)>0.
H,HR,Hf stand for c h, c h_R, c h_phi at the point (free symbols); the level Khat=0 is used by eliminating H."""
import sympy as sp
from sympy import I, Rational as Q, im, re, expand, simplify, together, numer, factor
s,k,p,x,Y,rho,P,g,c=sp.symbols('s k p x Y rho P gamma c',positive=True)
u1,u2,H,HR,Hf,psi,om,be,de,D=sp.symbols('u1 u2 H H_R H_phi psi omega beta delta D',real=True)
R=s**2; Gam=k**2/4-4/k; kb=k+2*R; l=k/kb; ok=True
def chk(name,e):
    global ok; z=sp.simplify(sp.together(sp.expand(e)))==0; ok&=z; print(('OK   ' if z else 'FAIL ')+name,flush=True)
def reim(e): e=sp.expand(e,complex=True); return sp.expand(sp.re(e)),sp.expand(sp.im(e))
u=u1+I*u2; Z=s; w=s*(u-I*k)
# ------------------------------------------------------------------ vector field.  grad_w Khat=w-2iRZ ; grad_Z J=-i w ; grad_Z f(R,phi)=2Z(f_R+(i/R)f_phi)
J=sp.im(sp.expand(sp.conjugate(Z)*w,complex=True))
Zp=(w-2*I*R*Z)/4
wp=-(4*Gam*Z-2*(2*Z*J+R*(-I*w))+4*(2*Z*H+R*2*Z*(HR+I/R*Hf)))/4          # -(1/4) grad_Z Khat ; grad_Z(R h)=2Z h+R grad h
Kh=sp.expand(sp.re(sp.expand(w*sp.conjugate(w),complex=True)))/2+2*Gam*R-4-2*R*J+4*R*H
Hs=sp.solve(Kh,H)[0]; lev=lambda e: e.subs(H,Hs)                                   # c h on the level Khat=0
# level equation in the two forms
chk('level  R(k-u2+|u|^2/(2kb)+4ch/kb)=4/k',lev(R*(k-u2+(u1**2+u2**2)/(2*kb)+4*H/kb)-4/k))
y2=u1**2+(u2-kb)**2
chk('level  |u-i kb|^2=8(1/R+R^2/2-ch-Gamma/2)',lev(y2-8*(1/R+R**2/2-H-Gam/2)))
# X u, X theta, X arg W
Xu=sp.expand((wp*Z-w*Zp)/Z**2); calH=2*(R*HR+l*H+I*Hf); N=I*k*u/2-u**2/4+R*(u1**2+u2**2)/(2*kb)-calH
a,b=reim(Xu-N); chk('X u=N (real part)',lev(a)); chk('X u=N (imaginary part)',lev(b))
a,b=reim(Zp/Z); chk('X theta=-(k+2R-u2)/4',b+(k+2*R-u2)/4); chk('X R=2R Re(XZ/Z)=R u1/2',2*R*a-R*u1/2)
W=w+I*k*Z; Wp=wp+I*k*Zp; n2=u1**2+u2**2; XargW=reim(sp.expand(Wp*sp.conjugate(W)))[1]/(R*n2)
XargWf=(k-2*R)/4-R*u2/(2*kb)-reim(calH*sp.conjugate(u))[1]/n2
chk('X arg W',lev(XargW-XargWf))
# Lambda=lam(X), S=Re(conj Z w), X S
dot=lambda a,b: reim(sp.conjugate(a)*b)[0]
Lam=(dot(w,Zp)-dot(Z,wp))/2; LamF=1+R**2*(k-u2)/2+R**2*HR
chk('Lambda=1+R^2(k-u2)/2+c R^2 h_R',lev(Lam-LamF))
XS=dot(Zp,w)+dot(Z,wp); XSF=2*(1-R*(Gam+R*(k-u2)+2*H))-2*R**2*HR
chk('X S=2(1-R(Gamma+R(k-u2)+2ch))-2cR^2 h_R',lev(XS-XSF))
# ------------------------------------------------------------------ (q,p_phi,v) forms.  q=1/R-R^2+cR h_R, v=u-i kb=v1+i v2, y^2=|v|^2
q=sp.symbols('q',real=True); HRq=(q-1/R+R**2)/R; v1,v2=u1,u2-kb; yy=v1**2+v2**2
f=lambda e: lev(e.subs(HR,HRq))
chk('Lambda=R(q-R v2/2)',f(LamF)-R*(q-R*v2/2)); chk('X S=2R(-q+R v2+y^2/4)',f(XSF)-2*R*(-q+R*v2+yy/4))
chk('|u|^2 X arg W',f(XargWf*n2)-(2*q*(kb+v2)-2*Hf*v1+Q(1,4)*(k-6*R)*kb*v2-R*(yy+v2**2)-v2*yy/4))
Fq=om*LamF-XargWf+be*XSF
chk('|u|^2 F  (F=omega Lambda-X arg W+beta X S)',f(Fq*n2)-(q*((om-2*be)*R*n2-2*(kb+v2))+2*Hf*v1-v2*((om/2-2*be)*R**2*n2+Q(1,4)*(k-6*R)*kb-yy/4)+R*(yy+v2**2)+be*R*yy*n2/2))
chk('|u|^2 G  (G=X arg W-beta X S)',f((XargWf-be*XSF)*n2)-(q*(2*(kb+v2)+2*be*R*n2)-2*Hf*v1+v2*(Q(1,4)*(k-6*R)*kb-yy/4-2*be*R**2*n2)-R*(yy+v2**2)-be*R*yy*n2/2))
# ------------------------------------------------------------------ scaled outer form: p=1/k, P=p^3, x=k s, Y=s y, ch=R^2 a, c h_R=R b, c h_phi=R^2 e ; omega=(k/4)(1-delta), delta=24P^2, beta=2/k^2
A,B_,E=sp.symbols('a b e',real=True); sn,cs=sp.symbols('sn cs',real=True)
sc={k:1/p,s:x*p}; P3=p**3; kbh=1+2*x**2*P3; lh=1/kbh; Rh=x**2*p**2
U1,U2=Y*cs,Y*sn+x*kbh; Ysol2=8-x**2+16*P3*x**2+4*x**6*P3**2*(1-2*A)
sub=lambda e: e.subs({H:Rh**2*A,HR:Rh*B_,Hf:Rh**2*E}).subs(sc).subs({u1:U1/(x*p),u2:U2/(x*p)})
def red(e):                                            # reduce modulo cs^2=1-sn^2 and Y^2=Ysol2 (A eliminated)
    As=sp.solve(Y**2-Ysol2,A)[0]; e=sp.numer(sp.together(e.subs(A,As))); e=sp.expand(e); return sp.expand(sp.rem(e,cs**2+sn**2-1,cs))
def chk2(name,e):
    global ok; z=sp.simplify(red(e))==0; ok&=z; print(('OK   ' if z else 'FAIL ')+name,flush=True)
chk2('level in scaled form: Y^2=8-x^2+16Px^2+4x^6P^2(1-2a)',sub((y2-8*(1/R+R**2/2-H-Gam/2)))*x**2*p**2)
UU=U1**2+U2**2; Hr=B_+lh*A; ImHU=E*U1-Hr*U2; d24=24*P3**2; oms=(1/p)/4*(1-d24); bes=2*p**2
Fout=Q(1,2)+Y*sn*x*(lh/16-(1-d24)*x**2/64+x**2*P3/2)+2*P3*x**2-(1-d24)*x**6*P3*(1-B_)/32+x**6*P3**2-x**6*P3**2*(B_+2*A)/2+x**5*P3*ImHU/(4*UU)-Q(3,4)*P3
chk2('F/(8p^2), outer scaled form',(sub(Fq).subs({om:oms,be:bes})/(8*p**2)-Fout)*UU)
Gout=1-16*P3-64*P3**2*x**2-32*x**6*P3**3*(1-(B_+2*A)/2)-2*x*P3*Y*sn*(lh+8*x**2*P3)-8*x**5*P3**2*ImHU/UU
chk2('(4/k)G, outer scaled form',(sub(XargWf-be*XSF).subs({be:bes})*4*p-Gout)*UU)
# ------------------------------------------------------------------ scaled inner form: rho=k^2R, uh=u/k ; common part and the parts of X arg W, X arg W_g
h1,h2=sp.symbols('uh1 uh2',real=True); n=h1**2+h2**2; lr=1/(1+2*rho*P3); al=sp.symbols('alpha',real=True)
si={s:sp.sqrt(rho)*p,k:1/p}; subi=lambda e: e.subs({H:R**2*A,HR:R*B_,Hf:R**2*E}).subs(si).subs({u1:h1/p,u2:h2/p})
As2=sp.solve(rho*(1-h2+lr*n/2+4*P3**2*rho**2*lr*A)-4,A)[0]; li=lambda e: e.subs(A,As2)
chk('scaled level equation rho(1-uh2+l|uh|^2/2+4P^2rho^2 l a)=4',subi(Hs-H).subs({A:0})-0*A-(As2*(rho*p**2)**2))
com=Q(1,2)-(1-d24)*rho**2*lr*n/128+P3*rho**2*lr*n/4-Q(3,4)*P3-d24*rho/16+(1-d24)*P3*rho**3*B_/32-P3**2*rho**3*(2*A+B_)/2-(1-d24)*P3**2*rho**4*lr*A/16+2*P3**3*rho**4*lr*A
chk('omega Lambda+beta XS=k/4-R/2+8p^2*common',li(subi(om*LamF+be*XSF).subs({om:oms,be:bes})-(1/p/4-rho*p**2/2)-8*p**2*com))
gcom=1+2*rho*P3-16*P3-8*rho**2*P3**2*lr*n-64*P3**4*rho**4*lr*A+16*P3**3*rho**3*(2*A+B_)
chk('(4/k)(k/4-R/2-beta XS)=gcom',li(4*p*(1/p/4-rho*p**2/2-subi(be*XSF).subs(be,bes))-gcom))
chk('X arg W=k/4-R/2-8p^2[rho l uh2/16+P rho^2 Im(hh conj uh)/(4|uh|^2)]',li(subi(XargWf)-(1/p/4-rho*p**2/2-8*p**2*(rho*lr*h2/16+P3*rho**2*(E*h1-(B_+lr*A)*h2)/(4*n)))))
# X arg W_g with W_g=Z(u-uB(theta)); uB=k P b, duB/ds=k P b' ; second point uB on the same ray theta with its own rho,A,B,E; e=e^{i chi}
b1,b2,d1,d2,cx,sx,tt,rB,AB,BB,EB=sp.symbols('b1 b2 d1 d2 cx sx t rho_B a_B b_B e_B',real=True)
lB=1/(1+2*rB*P3); Nf=lambda h1,h2,r,A,B,E: (I*(h1+I*h2)/2-(h1+I*h2)**2/4+r*P3/(1+2*r*P3)*(h1**2+h2**2)/2-2*P3**2*r**2*(B+A/(1+2*r*P3)+I*E))   # N/k^2
Omf=lambda h2,r: (1+2*r*P3-h2)/4                                                          # Omega/k
chk('N/k^2 in scaled variables (re)',reim(subi(N)*p**2-Nf(h1,h2,rho,A,B_,E))[0]); chk('N/k^2 in scaled variables (im)',reim(subi(N)*p**2-Nf(h1,h2,rho,A,B_,E))[1])
g1,g2=P3*b1+tt*cx,P3*b2+tt*sx; NN=Nf(g1,g2,rho,A,B_,E); NB=Nf(P3*b1,P3*b2,rB,AB,BB,EB)
# b' is defined by uB'=N(uB)/Omega(uB), i.e. NB=P(d1+i d2)*Omega_B : eliminate EB, BB
rr,ri=reim(NB-P3*(d1+I*d2)*Omf(P3*b2,rB)); sol=sp.solve([rr,ri],[BB,EB],dict=True)[0]
XWg=-Omf(g2,rho)+reim(sp.expand((NN-P3*(d1+I*d2)*Omf(g2,rho))*(cx-I*sx)))[1]/tt               # (X arg W_g)/k
DQ=lambda a,b:(a-b)/tt; dd=DQ(rho*lr*(g1**2+g2**2),rB*lB*P3**2*(b1**2+b2**2)); dr=DQ(rho,rB)
q_r=DQ(rho**2*(B_+lr*A),rB**2*(BB+lB*AB)); q_i=DQ(rho**2*E,rB**2*EB)
XWgF=Q(1,4)-rho*P3/2-8*P3*(b2/32+sx*dd/16+P3*(cx*q_i-sx*q_r)/4+(cx*d2-sx*d1)*(2*P3*dr-sx)/32)
e=sp.numer(sp.together((XWg-XWgF).subs(sol))); e=sp.expand(sp.rem(sp.expand(e),cx**2+sx**2-1,cx)); z=sp.simplify(e)==0; ok&=z; print(('OK   ' if z else 'FAIL ')+'X arg W_g with difference quotients',flush=True)
# ------------------------------------------------------------------ action form on L in the coordinates (s=-theta,u): lam=R(k-u2)ds-(1/2)R du1
r_,th,U1_,U2_=sp.symbols('r theta U1 U2',real=True); r_=sp.symbols('r',positive=True)
Zc=sp.sqrt(r_)*sp.exp(I*th); wc=Zc*(U1_+I*(U2_-k)); comp=[]
for v in (r_,th,U1_,U2_):
    dZ=sp.diff(Zc,v); dw=sp.diff(wc,v); comp.append(sp.simplify(sp.re(sp.expand(sp.expand((sp.conjugate(wc)*dZ-sp.conjugate(Zc)*dw)/2),complex=True))))
for nm,v,t in zip(('dR','dtheta','du1','du2'),comp,(0,-r_*(k-U2_),-r_/2,0)): chk('lam component '+nm,sp.simplify(v-t))
# action of B: R(k-u2)=4/k-R|u|^2/(2kb)-4cRh/kb on the level
chk('R(k-u2) on the level',lev(R*(k-u2)-(4/k-R*n2/(2*kb)-4*R*H/kb)))
# ------------------------------------------------------------------ derivative along a segment, u=uB+t e, theta fixed
rr=sp.Function('r')(tt); hh=sp.Function('h')  # a(rho)=c h/R^2, with rho d/drho(rho^2 a)=rho^2 b, rho d/drho(rho^2 b)=-rho^2 Q2, rho d/drho(rho^2 e)=rho^2 E2
Q2,E2,ue=sp.symbols('Q2 E2 ue',real=True); m=1-h2+lr*n/2+4*P3**2*rho**2*lr*A
dA=(rho**2*B_-2*rho**2*A)/rho**3; dB=(-rho**2*Q2-2*rho**2*B_)/rho**3; dE=(rho**2*E2-2*rho**2*E)/rho**3
drho=lambda e: sp.diff(e,rho)+sp.diff(e,A)*dA+sp.diff(e,B_)*dB+sp.diff(e,E)*dE
Ls=1-h2+lr**2*n/2+4*P3**2*rho**2*lr*(A+B_-2*rho*P3*lr*A); chk('m+rho m_rho=L',m+rho*drho(m)-Ls)
chk('d(rho l)/drho=l^2',sp.diff(rho*lr,rho)-lr**2)
chk('rho d/drho of rho^2(b+l a)',rho*drho(rho**2*(B_+lr*A))-rho**2*(-Q2+lr*B_-2*rho*P3*lr**2*A))
# ------------------------------------------------------------------ parameters: d1=1-D, c=D^3 g, kappa^3=1-c
den=1-2*D+D**2+2*D**3-D**4; gm=(3-3*D+D**2)/den; L=(1+D+D**2)/den                              # L=1/R_L^3
chk('R_L equation 1/R_L^3=1+c(2-d1)/(1-d1)^2',L-(1+D**3*gm*(1+D)/D**2)); chk('kappa^3=(d1/R_L)^3=1-c',(1-D)**3*L-(1-D**3*gm))
chk('den=(1-d)^2(1-d^2)+d^2',den-(D**2*(1-(1-D)**2)+(1-D)**2))
# ------------------------------------------------------------------ (1.1) from the barycentric Hamiltonian, tide formulas (5.9), (5.10), Lemma 5, (7.1)-(7.3), section 9
def rep(name,z):
    global ok; ok&=bool(z); print(('OK   ' if z else 'FAIL ')+name,flush=True)
import algebra_extra; algebra_extra.run(rep)
print('ALL OK' if ok else 'SOME CHECK FAILED')

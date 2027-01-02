# exact verification (sympy) of the identities used by outer.hpp/inner.hpp, starting from K^ of (1.1) with an arbitrary function h(R,phi)
from sympy import *
Z1,Z2,w1,w2=symbols('Z1 Z2 w1 w2',real=True); A,u1,u2,k,c=symbols('A u1 u2 k c',positive=True); hs,hR,hf=symbols('h h_R h_phi',real=True)
G=k**2/4-4/k
Rz=Z1**2+Z2**2; phi=2*atan2(Z2,Z1)
# the point: arg Z=0 without loss of generality (h is arbitrary, a rotation only shifts phi); Z=A>0, w=Z(u-ik)
def grad(v):   # chain rule by hand for h, checked against raw.py numerically
    base=(w1**2+w2**2)/2+2*G*Rz-4-2*Rz*(Z1*w2-Z2*w1)
    return diff(base,v)+4*c*(diff(Rz,v)*hs+Rz*(hR*diff(Rz,v)+hf*diff(phi,v)))
pt={Z1:A,Z2:0,w1:A*u1,w2:A*(u2-k)}
g={v:simplify(grad(v).subs(pt)) for v in (Z1,Z2,w1,w2)}
XZ=(g[w1]+I*g[w2])/4; Xw=-(g[Z1]+I*g[Z2])/4
R=A**2; Zv=A; wv=A*(u1+I*(u2-k)); u=u1+I*u2; kb=k+2*R; ell=k/kb
level=expand(((w1**2+w2**2)/2+2*G*Rz-4-2*Rz*(Z1*w2-Z2*w1)).subs(pt)+4*c*R*hs)
hsol=solve(level,hs)[0]                       # h from the level equation
def zero(e,name):
    e=together(expand_complex(e).subs(hs,hsol)); r=simplify(numer(e)); r=expand(r); print('%-28s %s'%(name,'ok' if r==0 else 'FAILS: '+str(r)[:200])); return r==0
cr=lambda a,b: re(expand(conjugate(a)*b)); 
def dot(a,b): return expand(re(a)*re(b)+im(a)*im(b))
Lam=(dot(wv,XZ)-dot(Zv,Xw))/2; XS=dot(XZ,wv)+dot(Zv,Xw); Xu=(Xw*Zv-wv*XZ)/Zv**2; Xth=im(expand(XZ/Zv)); XaZu=Xth+im(expand(Xu*conjugate(u)))/(u1**2+u2**2)
al=[]
Hh=2*c*(R*hR+ell*hs+I*hf)
al.append(zero(R*(k-u2+(u1**2+u2**2)/(2*kb)+4*c*hs/kb)-4/k,'(3.1)'))
N=I*k/2*u-u**2/4+R*(u1**2+u2**2)/(2*kb)-Hh
al.append(zero(re(expand(Xu-N)),'(3.2) Re')); al.append(zero(im(expand(Xu-N)),'(3.2) Im')); al.append(zero(-Xth-(k+2*R-u2)/4,'(3.2) Xs'))
al.append(zero(Lam-(1+R**2*(k-u2)/2+c*R**2*hR),'(3.3) Lambda')); al.append(zero(XS-(2-2*R*(G+R*(k-u2)+2*c*hs)-2*c*R**2*hR),'(3.3) XS'))
al.append(zero(XaZu-((k-2*R)/4-R*u2/(2*kb)-im(expand(Hh*conjugate(u)))/(u1**2+u2**2)),'(3.4)'))
P=1/k**3; de=24*P**2; om=k/4*(1-de); be=2/k**2; Gw=XaZu-be*XS; Fw=om*Lam-Gw
# scaled quantities of the programs
at_,bt,et=c*hs/R**2,c*hR/R,c*hf/R**2; rho=k**2*R; U1,U2=u1/k,u2/k; W=U1**2+U2**2; l=1/(1+2*rho*P); E=rho*l*W
com=Rational(1,2)-3*P/4-3*P**2*rho/2-rho*E*((1-de)/128-P/4)+P*rho**3*((1-de)*bt/32-P*(2*at_+bt)/2-((1-de)/16-2*P)*(P*rho*l*at_))
gcom=1+2*P*rho-16*P-8*P**2*rho*E-16*P**3*rho**3*(4*P*rho*l*at_-(2*at_+bt)); hr=bt+l*at_
JW=-2*rho*l*U2-8*P*rho**2*(et*U1-hr*U2)/W
al.append(zero(Fw*k**2/8-(com-JW/32),'F_W inner form')); al.append(zero(4*Gw/k-(gcom+P*JW),'G_W inner form'))
al.append(zero(re(expand(Xu*conjugate(u)))/(u1**2+u2**2)/k-(-U1/4+rho*P*l*U1/2-2*P**2*rho**2*(hr*U1+et*U2)/W),'Re Xu/(ku)'))
# phi=arg W_g-beta S: X arg W_g=-Omega(u)+Im(e^{-i chi}[N(u)-N(uB)-(Omega(u)-Omega(uB))uB'])/|u-uB| ; generic values at uB
b1,b2,d1,d2,t,RB,f1,f2,F1,F2=symbols('b1 b2 d1 d2 t R_B f1 f2 F1 F2',real=True); ch=symbols('chi',real=True); e_=cos(ch)+I*sin(ch)
uB=b1+I*b2; uu=uB+t*e_; duB=d1+I*d2; NN=lambda v,f: I*k/2*v-v**2/4+f; Om=lambda v,r: (k+2*r-im(expand(v)))/4
lhs=-Om(uu,R)+im(expand((cos(ch)-I*sin(ch))*(NN(uu,f1+I*f2)-NN(uB,F1+I*F2)-(Om(uu,R)-Om(uB,RB))*duB)))/t
rhs=(k-2*R)/4-b2/4+im(expand((cos(ch)-I*sin(ch))*(f1-F1+I*(f2-F2))))/t-im(expand((cos(ch)-I*sin(ch))*duB))*(2*(R-RB)/t-sin(ch))/4
r=simplify(expand(expand_trig(expand_complex(lhs-rhs)))); print('%-28s %s'%('(3.5)','ok' if r==0 else r)); al.append(r==0)
# outer form, Y e^{i psi}=sqrt(R)(u-i kb); x=k sqrt R
x=k*A; V=A*(u2-kb); Vx=A*u1; il=1+2*x**2*P; Y2=Vx**2+V**2; ab=1-(bt+2*at_)/2; xU=x*il; R3=x**6*P**2; IU=(et*Vx-hr*(V+xU))/(Vx**2+(V+xU)**2)
al.append(zero(Y2-(8-x**2+16*P*x**2+4*x**6*P**2*(1-2*at_)),'(5.1)'))
al.append(zero(Fw*k**2/8-(Rational(1,2)-3*P/4+2*x**2*P-(1-de)*x**6*P*(1-bt)/32+R3*ab+V*x*(l/16-(1-de)*x**2/64+x**2*P/2)+x**5*P*IU/4),'(5.2)'))
al.append(zero(4*Gw/k-(1-16*P-64*P**2*x**2-32*P*R3*ab-V*2*x*P*(l+8*x**2*P)-8*x**5*P**2*IU),'(5.3)'))
v1,v2=u1,u2-kb; y2=v1**2+v2**2; q=1/R-R**2+c*R*hR; uq=u1**2+u2**2; km=(k-6*R)*kb/4-y2/4
al.append(zero(uq*Fw-(q*((om-2*be)*R*uq-2*(kb+v2))+2*c*hf*v1-v2*((om/2-2*be)*R**2*uq+km)+R*(y2+v2**2)+be*R*y2*uq/2),'(6.1)'))
al.append(zero(uq*Gw-(q*(2*(kb+v2)+2*be*R*uq)-2*c*hf*v1+v2*(km-2*be*R**2*uq)-R*(y2+v2**2)-be*R*y2*uq/2),'(6.2)'))
al.append(zero(y2-8*(1/R+R**2/2-c*hs-G/2),'(1.3)'))
print('ALL OK' if all(al) else 'SOMETHING FAILS')

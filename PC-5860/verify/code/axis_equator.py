"""Explicit linear algebra used in Lemma 3.2 of solution.md:
(A) leading coefficient y2 (y=e^{-2i th_1} y2 d^2+...) of the master variable at the axis in terms of the axis data a0,b0,h2 (c0=2a0);
(E) Im y(0), Re y'(0) at the equator in terms of the odd data; kernel = conformal-Killing (gauge) direction;
(E-) Re y(0), Im y'(0) in terms of the even data (kappa1,psi1,h'), and the gauge direction."""
import sympy as sp
n,M1,t1,a0,b0,h2=sp.symbols('n M1 tau1 a0 b0 h2',real=True)      # M1=mu(1+z), Theta=tau1 d+..., tau1=2w(1+delta)/(E(1+z))
p1=-(1+M1)/3; be1=-1-M1/2; N=n*(n-1); c0=2*a0; ps10=b0+2*a0
a2=sp.expand((-(n**2+2*n)*a0-M1*(b0+c0))/6); b2=sp.expand((-(n**2+n)*b0+2*n*a0+M1*(b0+c0))/4); c2=sp.expand((-n**2*c0+2*n*b0-M1*(b0+c0))/2); g2=b2+c2/2
V2=-4*t1*h2-t1**2*ps10
b4=(-(n**2+n)*b2+2*n*a2+2*be1*a2-2*V2+M1*(b2+c2)+be1*M1/2*ps10-2*p1*b2)/16
g4=(-n**2*g2+2*n*a2-4*b4-2*p1*b2+2*be1*a2+be1*b2-V2/2+M1*(b2+c2)/2+be1*M1/4*ps10)/12
re=sp.expand(a2-c2/2-(8*g4+2*(be1-p1)*g2)/N); im=sp.expand(h2-2*t1*g2/N)
print('(A) Re y2 = a0*(',sp.factor(re.coeff(a0)),') + b0*(',sp.factor(re.coeff(b0)),') + h2*(',sp.factor(re.coeff(h2)),')')
print('    Im y2 = a0*(',sp.factor(im.coeff(a0)),') + b0*(',sp.factor(im.coeff(b0)),') + h2*(',sp.factor(im.coeff(h2)),')')
A=sp.Matrix([[re.coeff(b0),re.coeff(h2)],[im.coeff(b0),im.coeff(h2)]]); print('    det d(Re y2,Im y2)/d(b0,h2) =',sp.factor(A.det()))
# gauge check: f=e^{n(zeta-i theta0)}: a0=1+n, b0=-2, h2=-n tau1  must give y2=0
g={a0:1+n,b0:-2,h2:-n*t1}; print('    gauge data -> y2 =',sp.simplify(re.subs(g)),sp.simplify(im.subs(g)))
# (E) equator: P'=beta'=psi0'=0, B=1, Theta=Th; symbols for second derivatives of the background
Th,P2,B2,mu,bp,cp,h=sp.symbols('Theta0 Ppp betapp mu bp cp h',real=True)
ap=(bp+cp/2)/n-Th*h/2                                   # (CI) at the equator
Gp=bp+cp/2; Imy=h+Th*Gp/N
psi2=2*P2-B2                                            # psi0''
Vhp=Th*(-(n**2+n+psi2)*h+Th*(2*bp+3*ap)+psi2*h)-Th**2*(bp+2*ap)     # derivative of V_h at 0 (Theta'=0, W=psi0'')
G3=-n**2*Gp+2*n*ap-P2*bp+B2*bp/2+B2*ap-Vhp/2+mu*(bp+cp)/2
ReS=ap-cp/2-(G3+(B2-P2)*Gp)/N; Reyp=sp.expand(Th*Imy*(-1)*(-1)*1+ReS)   # y'=-2i th' y + S'  -> Re(-i Th y(0)) = +Th Im y(0)
sub={P2:-1-mu, B2:0}                                    # background at equator, see below
print('(E) Im y(0) =',sp.collect(sp.expand(Imy),[bp,cp,h])); Reyp=sp.expand(Reyp)
print('    Re y\'(0) coefficients: bp:',sp.factor(Reyp.coeff(bp)),' cp:',sp.factor(Reyp.coeff(cp)),' h:',sp.factor(Reyp.coeff(h)))
# background relations at the equator: P''=-1-mu ; 1-P''-Theta0^2/2=0 -> Theta0^2=2(2+mu); beta''=P'psi0'-..+Theta0^2/2 = Theta0^2/2
rel={P2:-1-mu,B2:2+mu}
r1=sp.Matrix([[sp.Rational(1)*Th/N,Th/(2*N),1]]); q=[sp.expand(sp.expand(Reyp.coeff(v).subs(rel)).subs(Th**3,Th*2*(2+mu)).subs(Th**2,2*(2+mu))) for v in (bp,cp,h)]
r2=sp.Matrix([q]); cr=r1.cross(r2)                       # kernel direction of the 2x3 matrix
gd=sp.Matrix([[ (2*P2-B2)-2*(-n+P2), B2-2*n**2-((2*P2-B2)-2*(-n+P2)), Th]]).subs(rel)     # gauge odd data (b',c',h)/xi^theta
cx=[sp.factor(sp.expand(sp.expand(c_).subs(Th**2,2*(2+mu)))) for c_ in cr]; print('    kernel (cross product):',cx)
print('    gauge odd data       :',[sp.factor(v) for v in gd]); 
pr=[sp.simplify(sp.expand(sp.expand((r*gd.T)[0]).subs(Th**2,2*(2+mu)))) for r in (r1,r2)]; print('    (Im y(0),Re y\'(0)) on gauge data =',pr)
print('    minor (b\',h) of the 2x3 matrix =',sp.factor(cx[1]))
# (E-) even data at the equator: values of a,b,c and h' ; P'=beta'=psi0'=Theta'=0, B=1, theta=0, theta'=Theta0/2, Theta0^2=2(2+eta)
eta,k1,s1,hp,av=sp.symbols('eta kappa1 psi1 hprime a_value')
red=lambda e: sp.factor(sp.rem(sp.expand(sp.together(e).as_numer_denom()[0]),Th**2-2*(2+eta),Th)/sp.together(e).as_numer_denom()[1])
bv=s1-2*av; cv=k1-bv; Vv=Th*hp-Th**2*s1; R=2*n*(n+1)*av-n*(2*bv+cv)+eta*k1-Vv                # (CR) at the equator
asol=sp.solve(R,av)[0]; Gpp=-(n**2+n)*bv+2*n*av-2*Vv+eta*k1+(-n**2*cv+2*n*bv+3*Vv-eta*k1)/2   # G''=b''+c''/2 from (3.1)
S1=N*(av-cv/2)-Gpp; ReY=(S1/N).subs(av,asol); ImYp=((N*hp+Th*Gpp-Th*S1)/N).subs(av,asol)
print('(E-) a-[(n-Theta0^2)psi1+(n-eta)kappa1+Theta0 h\']/(2n(n+2)) =',sp.simplify(asol-((n-Th**2)*s1+(n-eta)*k1+Th*hp)/(2*n*(n+2))))
print('     Re y(0)-psi1 =',red(ReY-s1),';  Im y\'(0)-(h\'-Theta0(kappa1+3psi1)/2) =',red(ImYp-hp+Th*(k1+3*s1)/2))
g={k1:2*n,s1:0,hp:n*Th}; print('     gauge even data (2n,0,n Theta0): a =',red(asol.subs(g)),' Re y(0) =',red(ReY.subs(g)),' Im y\'(0) =',red(ImYp.subs(g)))

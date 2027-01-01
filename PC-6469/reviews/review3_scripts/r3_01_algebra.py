"""Independent symbolic checks of Secs. 1-5 algebra (own derivation, does not import the project's code)."""
import sympy as sp
r,a,b,x,u,R,mu,ch=sp.symbols('r a b x u R mu chi',positive=True); pi=sp.pi
Xa,Xb=1-a**2,1-b**2; m=(r**2+a**2)*(r**2+b**2)*(1+r**2)/(2*r**2)
E=pi*m*(2*Xa+2*Xb-Xa*Xb)/(4*Xa**2*Xb**2); J1=pi*a*m/(2*Xa**2*Xb); J2=pi*b*m/(2*Xa*Xb**2); S=pi**2*(r**2+a**2)*(r**2+b**2)/(2*r*Xa*Xb)
T=r*(1+r**2)/(2*pi)*(1/(r**2+a**2)+1/(r**2+b**2))-1/(2*pi*r); O1=a*(1+r**2)/(r**2+a**2); O2=b*(1+r**2)/(r**2+b**2)
print('first law Kerr-AdS5:',[sp.simplify(sp.diff(E,v)-T*sp.diff(S,v)-O1*sp.diff(J1,v)-O2*sp.diff(J2,v)) for v in (r,a,b)])
s=sp.sqrt(a)
sub=lambda f:sp.simplify(f.subs(b,0).subs(r,s))
print('(1.1):',sp.simplify(sub(J1)-pi*a**2/(4*(1-a)**2)),sp.simplify(sub(E-J1)-pi*a*(3+a)/(8*(1-a))),sp.simplify(sub(S)-pi**2*a**sp.Rational(3,2)/(2*(1-a))),sp.simplify(sub(T)-(1+a)/(2*pi*s)))
sub2=lambda f:sp.simplify(f.subs(b,a).subs(r,s))
print('(1.2):',sp.simplify(sub2(J1)-pi*a**2/(4*(1-a)**3)),sp.simplify(sub2(E-J1-J2)-pi*a*(3-a)/(8*(1-a)**2)),sp.simplify(sub2(S)-pi**2*a**sp.Rational(3,2)/(2*(1-a)**2)),sp.simplify(sub2(T)-1/(2*pi*s)))
print('Phi_T-pi a/8:',sp.simplify(sub(E-J1-T*S)-pi*a/8))
# rank 4 analogue of the tangent: Phi_T4 = E-2J-TS
print('rank-4 tangent const E-2J-TS =',sp.factor(sp.simplify(sub2(E-J1-J2-T*S))))
# extremality condition
N=sp.numer(sp.together(T)); c=sp.simplify(sp.expand(r**2*(1+r**2)*(2*r**2+a**2+b**2)-(r**2+a**2)*(r**2+b**2))-(r**4*(1+2*r**2+a**2+b**2)-a**2*b**2)); print('T=0 condition:',c)
# delta closed form
print('E-J1-J2 closed:',sp.simplify(E-J1-J2-pi*m*(3+a+b-a*b)/(4*Xa*Xb*(1+a)*(1+b))))
# thin ring family
M=3*pi*mu*R*(1+R**2)**sp.Rational(3,2); Jr=pi*mu*R**2*sp.sqrt((1+3*R**2)*(2+3*R**2)); J2r=2*pi*R*mu**2*ch*sp.sqrt(2+3*R**2); q=sp.sqrt(1-ch**2); Sr=4*pi**2*mu**2*R*sp.sqrt(2+3*R**2)*(1+q)
# derive from the effective stress tensor
Om=sp.sqrt((1+R**2)*(1+3*R**2)/(R**2*(2+3*R**2))); K2=1+R**2-Om**2*R**2; D=R*sp.sqrt(1+R**2)
print('|K|^2:',sp.simplify(K2-(1+R**2)/(2+3*R**2)))
Kphi=Om*R**2; K=sp.sqrt(K2)
Mder=2*pi*D*(mu/2)*(1+ (1+R**2)/K2); Jder=2*pi*D*(mu/2)*Kphi/K2   # T^ab=(mu/2)u u - (mu/2) g on worldsheet
print('M,J from stress tensor:',sp.simplify(sp.expand_mul(sp.simplify(Mder-M))),sp.simplify(Jder**2-Jr**2))
s_loc=2*pi*mu**2*(1+q); print('S,J2:',sp.simplify((2*pi*D*s_loc/K)**2-Sr**2),sp.simplify((2*pi*D*mu**2*ch/K)**2-J2r**2))
Tr=K*q/(4*pi*mu*(1+q)); O2r=K*ch/(2*mu*(1+q))
print('first law ring:',[sp.simplify(sp.diff(M,v)-Tr*sp.diff(Sr,v)-Om*sp.diff(Jr,v)-O2r*sp.diff(J2r,v)) for v in (R,mu,ch)])
X=sp.symbols('X',positive=True); l=sp.log(3)+sp.Rational(3,2)*sp.log(1+X)-sp.log(X)/2-sp.log((1+3*X)*(2+3*X))/2
print('dln(M/J1)/dx:',sp.simplify(sp.diff(l,X)+(1+7*X+9*X**2)/(X*(1+X)*(1+3*X)*(2+3*X))))
Jac=sp.simplify(sp.Matrix([Sr,Jr,J2r]).jacobian([R,mu,ch]).det()); print('d(S,J1,J2)/d(R,mu,chi)=',sp.factor(Jac),'   (E,J1,J2):',sp.factor(sp.simplify(sp.Matrix([M,Jr,J2r]).jacobian([R,mu,ch]).det())))

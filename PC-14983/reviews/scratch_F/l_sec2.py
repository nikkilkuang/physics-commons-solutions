# quick independent check of (2.3)-(2.7),(2.10),(2.11) with truncated expansions
import sympy as sp
x,y,d,c,X,r=sp.symbols('x y d c X r'); L,p1,p2,q0,q1,q2,s0,s1,s2=sp.symbols('L p1 p2 q0 q1 q2 s0 s1 s2')
z=x*(x-d)
G=lambda t:L*t**2+p1*t+p2; H=lambda t:q0*t**2+q1*t+q2; S=lambda t:s2+s1*t+s0*t**2; F=lambda t:sp.expand(H(t)-2*t*G(t))
P=z**2*p2+z*y*p1+y**2*L; Q=z**2*(s2+q2*x)+z*y*(s1+q1*x)+y**2*(s0+q0*x)
# derivative of h=y-c z on h=0
h=sp.expand((Q-c*(2*x-d)*P).subs(y,c*z)/z**2); E=S(c)+d*c*G(c)
print('(2.5):',sp.simplify(h-E-x*F(c)))        # x F(c_i)=0
# directions at p: y=-c d x , quadratic part
ql=lambda f:sum(sp.expand(f).coeff(x,i).coeff(y,2-i)*x**i*y**(2-i) for i in range(3))
print('(2.6):',sp.simplify(ql(P).subs(y,-c*d*x)-d**2*x**2*G(c)),sp.simplify(ql(Q).subs(y,-c*d*x)-d**2*x**2*S(c)))
xp=sp.symbols('xp'); Pq=sp.expand(P.subs(x,d+xp)); Qq=sp.expand(Q.subs(x,d+xp)); qq=lambda f:sum(f.coeff(xp,i).coeff(y,2-i)*xp**i*y**(2-i) for i in range(3))
print('(2.7):',sp.simplify(qq(Pq).subs(y,c*d*xp)-d**2*xp**2*G(c)),sp.simplify(qq(Qq).subs(y,c*d*xp)-d**2*xp**2*(S(c)+d*H(c))), sp.simplify((S(c)+d*H(c)-d*c*G(c))-(E+d*F(c))))
# strip system
Z=X*(X-1); Se=lambda t:sp.Function('e')(t)-t*G(t)-F(t)/2
Ph=Z**2*G(c);Qh=Z**2*(X*H(c)+Se(c)); cdot=sp.simplify((Qh-c*sp.diff(Z,X)*Ph)/Z/Z)
print('(2.11):',sp.simplify(cdot-((X-sp.Rational(1,2))*F(c)+sp.Function('e')(c))), sp.simplify(Ph/Z-Z*G(c)))
print('S_e has no cubic term if q0-2... :',sp.Poly(sp.expand(-c*G(c)-F(c)/2),c).coeff_monomial(c**3))

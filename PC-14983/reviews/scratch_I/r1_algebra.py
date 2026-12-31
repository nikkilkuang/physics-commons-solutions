# Independent check of the identities of sections 0-2 (sympy, exact)
import sympy as sp
x,y,c,X,Y,Z,d,L=sp.symbols('x y c X Y Z d L')
c1,c2,c3,l1,l2,l3=sp.symbols('c1 c2 c3 l1 l2 l3',positive=True)
cs=[c1,c2,c3]; ls=[l1,l2,l3]
f=[y-ci*x**2 for ci in cs]
def prod(it):
    r=sp.Integer(1)
    for t in it: r*=t
    return r
P=sp.expand(sum(ls[i]*prod(f[j] for j in range(3) if j!=i) for i in range(3)))
Q=sp.expand(2*x*sum(cs[i]*ls[i]*prod(f[j] for j in range(3) if j!=i) for i in range(3)))
# first integral
I=sum(ls[i]*(sp.diff(f[i],x)*P+sp.diff(f[i],y)*Q)/f[i] for i in range(3))
print('first integral:', sp.simplify(I))
G=sp.expand(sp.simplify(P.subs(y,c*x**2)/x**4)); H=sp.expand(sp.simplify(Q.subs(y,c*x**2)/x**5))
F=sp.expand(H-2*c*G)
print('F ok:', sp.simplify(F+2*sum(ls)*prod(c-ci for ci in cs))==0)
for i in range(3):
    print("F'(ci)=-2L G(ci)/li:", sp.simplify(sp.diff(F,c).subs(c,cs[i])+2*sum(ls)*G.subs(c,cs[i])/ls[i])==0)
# v^[e]
e=sp.symbols('e1:4')
ei=sp.interpolate([(cs[i],e[i]) for i in range(3)],c)
Se=sp.expand(sp.simplify(ei-c*G-F/2))
print('S_e quadratic:', sp.simplify(sp.Poly(Se,c).coeff_monomial(c**3))==0)
ZZ=X*(X-1)
Ph=sp.expand(sp.simplify(ZZ**2*G.subs(c,Y/ZZ)))
Qh=sp.expand(sp.simplify(ZZ**2*(X*H.subs(c,Y/ZZ)+Se.subs(c,Y/ZZ))))
Ph=sp.expand(sp.cancel(sp.together(ZZ**2*G.subs(c,Y/ZZ)))); Qh=sp.expand(sp.cancel(sp.together(ZZ**2*(X*H.subs(c,Y/ZZ)+Se.subs(c,Y/ZZ)))))
# polynomial and 1-jets zero at (0,0),(1,0)
for (a,b) in [(0,0),(1,0)]:
    print('1-jet zero at',(a,b),[sp.simplify(sp.diff(g,*v).subs({X:a,Y:b})) if v else sp.simplify(g.subs({X:a,Y:b})) for g in (Ph,Qh) for v in ((),(X,),(Y,))])
# weighted principal part equal to v*
t=sp.symbols('t')
def princ(poly,w):
    p=sp.Poly(poly,X,Y); return sp.expand(sum(co*X**m[0]*Y**m[1] for m,co in p.terms() if m[0]+2*m[1]==w)), max(m[0]+2*m[1] for m,_ in p.terms())
pp,wp=princ(Ph,4); qp,wq=princ(Qh,5)
print('principal parts:', sp.simplify(pp-P.subs({x:X,y:Y},simultaneous=True))==0, sp.simplify(qp-Q.subs({x:X,y:Y},simultaneous=True))==0, wp,wq)
# strip system (2.11) for d=0
N=sp.simplify((X*H+Se)-c*(2*X-1)*G-((X-sp.Rational(1,2))*F+ei))
print('N^ ok:', sp.simplify(N)==0)
# field for e=0 = sum l_i prod(Y-c_j Z) J grad (Y-c_i Z)
u=[Y-ci*ZZ for ci in cs]
Pf=sum(ls[i]*prod(u[j] for j in range(3) if j!=i)*1 for i in range(3))
Qf=sum(ls[i]*prod(u[j] for j in range(3) if j!=i)*(-sp.diff(u[i],X)) for i in range(3))
z0={e[0]:0,e[1]:0,e[2]:0}
print('v^[0] formula:', sp.simplify(sp.expand(Pf)-Ph.subs(z0))==0, sp.simplify(sp.expand(Qf)-Qh.subs(z0))==0)
# contact function (2.5)
S=sp.Function('S')
s0,s1,s2=sp.symbols('s0 s1 s2')
SS=s2+s1*c+s0*c**2
for i in range(3):
    ex=(SS+x*H).subs(c,cs[i])-cs[i]*(2*x-d)*G.subs(c,cs[i])
    print('h_i dot /z^2 = S(ci)+d ci G(ci):', sp.simplify(ex-(SS.subs(c,cs[i])+d*cs[i]*G.subs(c,cs[i])))==0)

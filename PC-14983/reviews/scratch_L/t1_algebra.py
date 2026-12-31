# R13: independent symbolic checks of identities of sections 0-3
import sympy as sp
x,y,c,d,X,Y,Z,r,t=sp.symbols('x y c d X Y Z r t')
c1,c2,c3,l1,l2,l3=sp.symbols('c1 c2 c3 l1 l2 l3')
C=[c1,c2,c3]; Lam=[l1,l2,l3]
f=[y-ci*x**2 for ci in C]
def prod(it):
    p=sp.Integer(1)
    for q in it: p*=q
    return p
P=sum(Lam[i]*prod(f[j] for j in range(3) if j!=i) for i in range(3))
Q=2*x*sum(C[i]*Lam[i]*prod(f[j] for j in range(3) if j!=i) for i in range(3))
G=sum(Lam[i]*prod(c-C[j] for j in range(3) if j!=i) for i in range(3))
H=2*sum(C[i]*Lam[i]*prod(c-C[j] for j in range(3) if j!=i) for i in range(3))
L=l1+l2+l3
F=sp.expand(H-2*c*G)
ok=lambda e: sp.simplify(sp.expand(e))==0
print('P*=x^4G',ok(P.subs(y,c*x**2)-x**4*G),'Q*=x^5H',ok(Q.subs(y,c*x**2)-x**5*H))
print('F=-2L prod',ok(F+2*L*prod(c-ci for ci in C)))
print("F'(ci)=-2L G(ci)/li",[ok(sp.diff(F,c).subs(c,C[i])+2*L*G.subs(c,C[i])/Lam[i]) for i in range(3)])
# first integral
FI=sum(Lam[i]*sp.log(f[i]) for i in range(3))
print('first integral',ok(sp.together(sp.diff(FI,x)*P+sp.diff(FI,y)*Q)))
# brackets: W, p1^2-4Lp2
p1=sp.Poly(G,c).coeff_monomial(c); p2=sp.Poly(G,c).coeff_monomial(1)
def br(A,B):  # [A,B] = DB.A - DA.B
    return [sp.expand(sum(sp.diff(B[i],v)*A[j] for j,v in enumerate((x,y)))-sum(sp.diff(A[i],v)*B[j] for j,v in enumerate((x,y)))) for i in range(2)]
b1=br((1,0),(P,Q)); b2=br((0,x),(P,Q)); b3=br((0,1),(P,Q))
print('[dx,v]_1:',sp.factor(b1[0]-(2*p1*x*y+4*p2*x**3))==0,'[xdy,v]_1:',sp.expand(b2[0]-(2*L*x*y+p1*x**3))==0,'[dy,v]_1:',sp.expand(b3[0]-(2*L*y+p1*x**2))==0)
print('disc>0 identity: p1^2-4Lp2 =',sp.factor(p1**2-4*L*p2))
# degrees 
# (2.5)-(2.7), contact functions with general a_i,b_i,B_i constants + linear part
s0,s1,s2=sp.symbols('s0 s1 s2')
S=s2+s1*c+s0*c**2
z=x*(x-d)
Pt=z**2*G.subs(c,y/z); Qt=z**2*(S+x*H).subs(c,y/z)
for i in range(3):
    hi=y-C[i]*z
    hd=sp.expand(Qt-C[i]*(2*x-d)*Pt)
    val=sp.simplify(hd.subs(y,C[i]*z)/z**2)
    print('h_i dot /z^2 = S(ci)+d ci G(ci):',ok(val-(S.subs(c,C[i])+d*C[i]*G.subs(c,C[i]))))
# n_p, n_q
np_=sp.expand(S+d*c*G); Sq=S+d*H; nq=sp.expand(Sq-d*c*G)
print('n_p(ci),n_q(ci) = xi_i',[ (ok(np_.subs(c,C[i])-(S.subs(c,C[i])+d*C[i]*G.subs(c,C[i]))), ok(nq.subs(c,C[i])-(S.subs(c,C[i])+d*C[i]*G.subs(c,C[i])))) for i in range(3)])
# quadratic part at p: c=-y/(d x)
Pp=sp.series(Pt.subs({x:t*x,y:t*y}),t,0,3).removeO(); Qp=sp.series(Qt.subs({x:t*x,y:t*y}),t,0,3).removeO()
print('quad at p',ok(sp.expand(Pp/t**2).subs(y,-c*d*x)-d**2*x**2*G),ok(sp.expand(Qp/t**2).subs(y,-c*d*x)-d**2*x**2*S))
xs=sp.symbols('xs')
Pq=sp.expand(Pt).subs(x,d+xs).subs({xs:t*xs,y:t*y}); Qq=sp.expand(Qt).subs(x,d+xs).subs({xs:t*xs,y:t*y})
Pq2=sp.expand(Pq).coeff(t,2); Qq2=sp.expand(Qq).coeff(t,2)
print('quad at q',ok(Pq2.subs(y,c*d*xs)-d**2*xs**2*G),ok(Qq2.subs(y,c*d*xs)-d**2*xs**2*Sq))
# (2.10),(2.11)
e0,e1,e2=sp.symbols('e0 e1 e2'); e=e2+e1*c+e0*c**2
Se=sp.expand(e-c*G-F/2); print('S_e quadratic:',sp.Poly(Se,c).degree()<=2)
Zx=X*(X-1)
cdot=sp.expand((X*H+Se)-c*(2*X-1)*G-((X-sp.Rational(1,2))*F+e)); print('(2.11) c-equation',ok(cdot))
# v^[0] = sum l_i prod (Y-c_j Z) J grad(Y-c_i Z)
Ph=sum(Lam[i]*prod(Y-C[j]*Zx for j in range(3) if j!=i) for i in range(3))
Qh=sum(Lam[i]*C[i]*(2*X-1)*prod(Y-C[j]*Zx for j in range(3) if j!=i) for i in range(3))
S00=sp.expand(-c*G-F/2)
print('v^[0]:',ok(Ph-sp.expand(Zx**2*G.subs(c,Y/Zx))),ok(sp.simplify(Qh-Zx**2*(X*H+S00).subs(c,Y/Zx))))

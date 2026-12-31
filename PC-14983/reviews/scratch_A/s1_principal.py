# Section 0, 1.1, 1.2: principal part, class F, Lemma 1 (independent symbolic check)
import sympy as sp
x,y,c=sp.symbols('x y c')
c1,c2,c3=sp.symbols('c1:4'); l1,l2,l3=sp.symbols('l1:4',positive=True)
cs=[c1,c2,c3]; ls=[l1,l2,l3]
f=[y-ci*x**2 for ci in cs]
def prod(L):
    r=sp.Integer(1)
    for q in L: r*=q
    return r
P=sum(ls[i]*prod([f[j] for j in range(3) if j!=i]) for i in range(3))
Q=2*x*sum(cs[i]*ls[i]*prod([f[j] for j in range(3) if j!=i]) for i in range(3))
# first integral: sum l_i * v(f_i)/f_i = 0
fi=sum(ls[i]*(P*sp.diff(f[i],x)+Q*sp.diff(f[i],y))*prod([f[j] for j in range(3) if j!=i]) for i in range(3))
print('first integral identity:', sp.expand(fi)==0)
# invariance v(f_i) divisible by f_i
for i in range(3):
    e=sp.expand((P*sp.diff(f[i],x)+Q*sp.diff(f[i],y)).subs(y,cs[i]*x**2))
    print(' parabola',i+1,'invariant:',e==0)
L=l1+l2+l3
G=sum(ls[i]*prod([c-cs[j] for j in range(3) if j!=i]) for i in range(3))
H=2*sum(cs[i]*ls[i]*prod([c-cs[j] for j in range(3) if j!=i]) for i in range(3))
F=-2*L*(c-c1)*(c-c2)*(c-c3)
print('P=x^4G:',sp.expand(P.subs(y,c*x**2)-x**4*G)==0,' Q=x^5H:',sp.expand(Q.subs(y,c*x**2)-x**5*H)==0)
print('H-2cG=F:',sp.expand(H-2*c*G-F)==0)
for i in range(3):
    print(' F\'(c_i)=-2L G(c_i)/l_i:', sp.simplify(sp.diff(F,c).subs(c,cs[i])+2*L*G.subs(c,cs[i])/ls[i])==0,
          ' H(c_i)=2c_iG(c_i):', sp.expand((H-2*c*G).subs(c,cs[i]))==0)
# monomials of degree <=2
mon=[]
for comp in (0,1):
    for a in range(0,6):
        for b in range(0,4):
            deg=a+2*b-(1 if comp==0 else 2)
            if deg<=2: mon.append((comp,a,b,deg))
print('number of monomial fields of degree<=2:',len(mon),' x-comp',sum(m[0]==0 for m in mon),' y-comp',sum(m[0]==1 for m in mon))
mon3=[(comp,a,b) for comp in (0,1) for a in range(8) for b in range(5) if a+2*b-(1 if comp==0 else 2)==3]
print('degree 3 monomials:',mon3)
# is every degree 3 field with G having ... of the form v*[c,l]? (dimension count + Jacobian)
params=[c1,c2,c3,l1,l2,l3]
coefP=sp.Poly(sp.expand(P),x,y); coefQ=sp.Poly(sp.expand(Q),x,y)
vec=[coefP.coeff_monomial(m) for m in (x**4,x**2*y,y**2)]+[coefQ.coeff_monomial(m) for m in (x**5,x**3*y,x*y**2)]
J=sp.Matrix(vec).jacobian(params)
d=sp.factor(J.det())
print('Jacobian (c,l)->coefficients:',d)

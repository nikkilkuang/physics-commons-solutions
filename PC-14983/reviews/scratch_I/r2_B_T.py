# (B) determinant for the example of 6.3; closed form of T; rank of W; Lemma 5 independence
import sympy as sp
from itertools import product
x,y=sp.symbols('x y')
def bracket(u,v): # [u,v]=Dv u - Du v
    return tuple(sp.expand(sp.diff(v[i],x)*u[0]+sp.diff(v[i],y)*u[1]-sp.diff(u[i],x)*v[0]-sp.diff(u[i],y)*v[1]) for i in range(2))
mons=[(0,a,b) for a in range(4) for b in range(2) if a+2*b<=3]+[(1,a,b) for a in range(5) for b in range(3) if a+2*b<=4]
print('number of monomial fields of degree<=2:',len(mons))
def j(u):
    out=[]
    ps=[sp.Poly(u[k],x,y) for k in range(2)]
    for k,a,b in mons: out.append(ps[k].coeff_monomial(x**a*y**b))
    return out
v=(8*y**2-19*x**2*y+9*x**4, 26*x*y**2-30*x**3*y)
# check it is v*[c,l]
cs=(0,1,3); ls=(3,1,4)
f=[y-ci*x**2 for ci in cs]
P=sp.expand(3*f[1]*f[2]+1*f[0]*f[2]+4*f[0]*f[1]); Q=sp.expand(2*x*(0*3*f[1]*f[2]+1*1*f[0]*f[2]+3*4*f[0]*f[1]))
print('example is v*:', sp.expand(P-v[0])==0, sp.expand(Q-v[1])==0)
fam=[(1,0),(x,0),(y,0),(0,1),(0,x),(0,x**2),(0,x**3),(0,x**4),(0,y),(0,x*y),(0,x**2*y),(0,y**2)]
rows=[j(tuple(map(sp.sympify,u))) for u in fam]
rows+= [j(bracket((sp.Integer(1),sp.Integer(0)),v)), j(bracket((sp.Integer(0),x),v)), j(bracket((sp.Integer(0),sp.Integer(1)),v))]
M=sp.Matrix(rows)
print('det (B) =',M.det())
# closed form of the double eye
D=sp.symbols('delta',positive=True)
al={1:-sp.Rational(657,361)*D**2,3:sp.Rational(73,19)*D,5:-sp.Rational(1836,361)*D**2,7:sp.Rational(540,19)*D,10:-sp.Rational(366,19)*D}
PP=v[0]+al[1]+al[3]*y; QQ=v[1]+al[5]*x+al[7]*x**3+al[10]*x*y
s=sp.Rational(18,19)*D
g=[y-s-ci*(x**2-D) for ci in cs]
P2=sum(ls[i]*sp.prod([g[k] for k in range(3) if k!=i]) for i in range(3))
Q2=sum(ls[i]*sp.prod([g[k] for k in range(3) if k!=i])*(-sp.diff(g[i],x)) for i in range(3))
print('closed form of T:', sp.expand(PP-P2)==0, sp.expand(QQ-Q2)==0)
# remaining singular points
sol=sp.solve([PP.subs(D,1),QQ.subs(D,1)],[x,y],dict=True)
print('singular points for delta=1:',sol)
J=sp.Matrix([PP,QQ]).jacobian([x,y])
for so in sol: print(so, 'J=',sp.simplify(J.subs(D,1).subs(so).det()),'tr=',sp.simplify(J.subs(D,1).subs(so).trace()))

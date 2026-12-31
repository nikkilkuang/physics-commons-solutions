# symbolic check of the coordinate change and formulas in "Proof of (4.1)"
import sympy as sp
x,y,lam=sp.symbols('x y lambda',positive=True)
# generic g given by functions
g=sp.Function('g')(x,y)
g0x=sp.Function('gx')(x)      # g(x,0)
g0y=sp.Function('gy')(y)      # g(0,y)
Ap=g0x/x                       # A'(x)
Bp=-g0y/(y*lam*(lam+g0y))      # B'(y)
# field: xdot=x, ydot=-y(lam+g)
xd=x; yd=-y*(lam+g)
# X = x e^B, Y = y e^A
dlnX=xd/x+Bp*yd
dlnY=yd/y+Ap*xd
ratio=sp.simplify(lam+dlnY/dlnX)
claimed=(x*Ap-g-lam*y*Bp*(lam+g))/(1-y*Bp*(lam+g))
print('identity lambda + dlnY/dlnX = claimed :', sp.simplify(ratio-claimed)==0)
# vanishing on the axes: x=0 -> xA'=0 (g(0,0)=0), g -> g(0,y); y=0 -> yB'=0, g -> g(x,0)
num=sp.Symbol('xAp')-sp.Symbol('G')-lam*sp.Symbol('yBp')*(lam+sp.Symbol('G'))
xAp,G,yBp=sp.symbols('xAp G yBp')
num_x0=num.subs({xAp:0,G:g0y,yBp:-g0y/(lam*(lam+g0y))})
num_y0=num.subs({yBp:0,G:g0x,xAp:g0x})
print('numerator on x=0 :', sp.simplify(num_x0),'  numerator on y=0 :', sp.simplify(num_y0))

# explicit polynomial g: check numerator divisible by x*y  (power series), sign of k
a,b,c,d,e=sp.symbols('a b c d e',real=True)
gg=a*x+b*y+c*x*y+d*x**2+e*y**2
A=sp.integrate(sp.simplify(gg.subs(y,0)/x),(x,0,x))
xAp_=sp.expand(x*sp.diff(A,x)); yBp_=-gg.subs(x,0)/(lam*(lam+gg.subs(x,0)))
N=sp.together(xAp_-gg-lam*yBp_*(lam+gg))
nn,dd=sp.fraction(N)
nn=sp.factor(nn)
print('numerator factorised:',nn,' / ',sp.factor(dd))
q=sp.simplify(nn/(x*y))
print('N/(x y) regular at 0:', sp.simplify(q.subs({x:0,y:0})))

# final field  X'=X, Y'=-Y(lam+X Y k)
X,Y=sp.symbols('X Y',positive=True)
k=sp.Function('k')(X,Y)
F1=X; F2=-Y*(lam+X*Y*k)
div=sp.expand(sp.diff(F1,X)+sp.diff(F2,Y))
print('div =',div)
# transition formula: d/dx D = det(V(p),e_X)*exp(int div)/ (V_X(q)), V(p)=(x,-(lam+xk)), e_X=(1,0)
print('det(V(p),e_X)=', sp.expand(sp.Matrix([[x,1],[-(lam+x*sp.Symbol('k1')),0]]).det()), ' ; V_X(q)=X=1')
# variational equation for d_alpha u, Y=exp(u-lam t), X=x e^t
t,al=sp.symbols('t alpha')
u=sp.Function('u')(t,al); L=sp.Function('L')(al)
kk=sp.Function('k')
YY=sp.exp(u-L*t); XX=x*sp.exp(t)
rhs=-XX*YY*kk(XX,YY,al)
dr=sp.diff(rhs,al)
ua=sp.Symbol('ua'); La=sp.Symbol('La')
dr2=dr.subs(sp.Derivative(u,al),ua).subs(sp.Derivative(L,al),La)
print('d/dalpha (udot)/(X Y) =', sp.simplify(dr2/(XX*YY)))

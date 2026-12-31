import sympy as sp
x,y,de=sp.symbols('x y delta',positive=True); r=sp.sqrt(de)
a={1:-sp.Rational(657,361)*de**2,2:0,3:sp.Rational(73,19)*de,4:0,5:-sp.Rational(1836,361)*de**2,6:0,7:sp.Rational(540,19)*de,8:0,9:0,10:-sp.Rational(366,19)*de,11:0,12:0}
P=8*y**2-19*x**2*y+9*x**4+a[1]+a[2]*x+a[3]*y
Q=26*x*y**2-30*x**3*y+a[4]+a[5]*x+a[6]*x**2+a[7]*x**3+a[8]*x**4+a[9]*y+a[10]*x*y+a[11]*x**2*y+a[12]*y**2
# principal part from (0.1)
c=[0,1,3]; l=[3,1,4]
f=[y-ci*x**2 for ci in c]
P0=sp.expand(l[0]*f[1]*f[2]+l[1]*f[0]*f[2]+l[2]*f[0]*f[1]); Q0=sp.expand(2*x*(c[0]*l[0]*f[1]*f[2]+c[1]*l[1]*f[0]*f[2]+c[2]*l[2]*f[0]*f[1]))
print('principal part',sp.expand(P0-(8*y**2-19*x**2*y+9*x**4)),sp.expand(Q0-(26*x*y**2-30*x**3*y)))
y0=sp.Rational(18,19)*de
for s in (1,-1):
    pt={x:s*r,y:y0}
    print('1-jet at',s,[sp.simplify(e.subs(pt)) for e in (P,Q,sp.diff(P,x),sp.diff(P,y),sp.diff(Q,x),sp.diff(Q,y))])
for ci in c:
    h=y-(y0+ci*(x**2-de)); hd=sp.expand(sp.diff(h,x)*P+sp.diff(h,y)*Q)
    print('parabola',ci,'invariant:',sp.simplify(sp.rem(sp.Poly(hd,y),sp.Poly(h,y)).as_expr()))
for s in (1,-1):
    Y=(-73+s*19*sp.sqrt(73))*de/304; pt={x:0,y:Y}
    J=sp.Matrix([[sp.diff(P,x),sp.diff(P,y)],[sp.diff(Q,x),sp.diff(Q,y)]]).subs(pt)
    print('antisaddle',[sp.simplify(e.subs(pt)) for e in (P,Q)],'det>0:',sp.simplify(J.det()).subs(de,1).evalf(), 'position between', float(((y0-0*de)/de)), float((Y/de).evalf()), float((y0/de-1)), float(y0/de-3))
# (B): 15x15 determinant
monP=[(0,0),(1,0),(2,0),(3,0),(0,1),(1,1)]; monQ=[(0,0),(1,0),(2,0),(3,0),(4,0),(0,1),(1,1),(2,1),(0,2)]
def j(u):
    A=sp.Poly(u[0],x,y); B=sp.Poly(u[1],x,y)
    return [A.coeff_monomial(x**i*y**k) for i,k in monP]+[B.coeff_monomial(x**i*y**k) for i,k in monQ]
def br(A,B): return [sp.expand(sum(sp.diff(B[i],v)*A[k] for k,v in enumerate((x,y)))-sum(sp.diff(A[i],v)*B[k] for k,v in enumerate((x,y)))) for i in (0,1)]
rows=[j((1,0)),j((x,0)),j((y,0)),j((0,1)),j((0,x)),j((0,x**2)),j((0,x**3)),j((0,x**4)),j((0,y)),j((0,x*y)),j((0,x**2*y)),j((0,y**2))]
rows+= [j(br((sp.Integer(1),sp.Integer(0)),(P0,Q0))),j(br((sp.Integer(0),x),(P0,Q0))),j(br((sp.Integer(0),sp.Integer(1)),(P0,Q0)))]
print('det (B) =',sp.Matrix(rows).det())
A1=sp.log(sp.Rational(16,3)); A2=sp.log(sp.Rational(9,4)); print('m =',sp.N(sp.log(A1/A2),10), 'ratio',sp.N(A1/A2,8))
print('m(3/2,1,17/10)=',sp.N(sp.log(sp.log(sp.Rational(289,100)/sp.Rational(3,2))/sp.log(sp.Rational(9,4)/sp.Rational(17,10))),10))

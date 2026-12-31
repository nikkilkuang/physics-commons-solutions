import sympy as sp
x,y,X=sp.symbols('x y X'); al=sp.symbols('a1:13'); dl=sp.symbols('delta',positive=True)
c=(0,1,3); l=(3,1,4)
f=[y-ci*x**2 for ci in c]
P=sp.expand(sum(l[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3)))
Q=sp.expand(2*x*sum(c[i]*l[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3)))
print('P*',P,' Q*',Q)
monP=[1,x,y,x**2,x**3,x*y]      # x-component monomials of weight<=3
monQ=[1,x,x**2,x**3,x**4,y,x*y,x**2*y,y**2]
def j(p,q):
    pp=sp.Poly(sp.expand(p),x,y); qq=sp.Poly(sp.expand(q),x,y)
    return [pp.coeff_monomial(m) for m in monP]+[qq.coeff_monomial(m) for m in monQ]
fam=[(1,0),(x,0),(y,0)]+[(0,m) for m in monQ]
def br(X1,v):  # [X1,v] = Dv X1 - DX1 v
    a,b=X1; p,q=v
    return (sp.diff(p,x)*a+sp.diff(p,y)*b-(sp.diff(a,x)*p+sp.diff(a,y)*q), sp.diff(q,x)*a+sp.diff(q,y)*b-(sp.diff(b,x)*p+sp.diff(b,y)*q))
rows=[j(*map(sp.sympify,m)) for m in fam]+[j(*br(v,(P,Q))) for v in ((sp.Integer(1),sp.Integer(0)),(sp.Integer(0),x),(sp.Integer(0),sp.Integer(1)))]
M=sp.Matrix(rows); print('shape',M.shape,'det',M.det())
# explicit curve T
sub={al[0]:-sp.Rational(657,361)*dl**2,al[2]:sp.Rational(73,19)*dl,al[4]:-sp.Rational(1836,361)*dl**2,al[6]:sp.Rational(540,19)*dl,al[9]:-sp.Rational(366,19)*dl}
PP=P+al[0]+al[1]*x+al[2]*y
QQ=Q+al[3]+al[4]*x+al[5]*x**2+al[6]*x**3+al[7]*x**4+al[8]*y+al[9]*x*y+al[10]*x**2*y+al[11]*y**2
s0={a:0 for a in al}; s0.update(sub)
PT=sp.expand(PP.subs(s0)); QT=sp.expand(QQ.subs(s0))
for sgn in (1,-1):
    pt={x:sgn*sp.sqrt(dl),y:sp.Rational(18,19)*dl}
    print('1-jet at',pt,[sp.simplify(e.subs(pt)) for e in (PT,QT,PT.diff(x),PT.diff(y),QT.diff(x),QT.diff(y))])
for ci in c:
    g=sp.Rational(18,19)*dl+ci*(x**2-dl)
    print('invariance of parabola',ci,sp.simplify((QT-sp.diff(g,x)*PT).subs(y,g)))
Y0=sp.Rational(18,19)*dl
F=[y-Y0-ci*(x**2-dl) for ci in c]
P2=sum(l[i]*sp.prod([F[j_] for j_ in range(3) if j_!=i]) for i in range(3)); Q2=2*x*sum(c[i]*l[i]*sp.prod([F[j_] for j_ in range(3) if j_!=i]) for i in range(3))
print('T field equals three-parabola field:',sp.expand(P2-PT),sp.expand(Q2-QT))
# other singular points on x=0
sols=sp.solve(PT.subs(x,0),y); print('singular points on x=0:',[(s, sp.simplify(QT.subs({x:0,y:s})), sp.simplify((PT.diff(x)*QT.diff(y)-PT.diff(y)*QT.diff(x)).subs({x:0,y:s}))) for s in sols])

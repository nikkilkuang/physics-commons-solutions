# Independent recomputation: (1) example of levels in Prop. 5 from rules (a)-(c); (2) formula (4.4) and its reversed version; (3) determinant of (B); (4) antisaddles in 6.3.
from fractions import Fraction as Fr
import sympy as sp
LINE={('S1','M'):1,('S1',"I'"):1,('S2',"I'"):1,('M','I'):2,("I'",'I'):2,("I'","M'"):2,('I','S1'):3,('I','S2'):3,("M'",'S2'):3}
def a(eta_in): return eta_in                                   # rule (a), theta=0
def b(i,j,l,e_in,e0): return Fr(l[j],l[i])*(e_in-e0)+e0 if e_in>=e0 else e_in   # rule (b)
def c_(i,j,l,e_in,e0): assert e_in>=e0; return Fr(l[j],l[i])*(e_in-e0)+e0          # rule (c)
def forward(l):
    eta=Fr(1); half=eta/2; out=[]
    # w = outgoing separatrix of I along I->S1. E passes I (corner f12: in I'->I line 2, out I->S1 line 3) at distance x_2, level eta:
    # distance of w and E on I->S1 is D_I(x_2): level l_3*ln(1/D)=l_3*lambda*eta/l_2 with lambda=l_2/l_3  -> eta
    lev=l[3]*Fr(l[2],l[3])*eta/l[2]; out.append(('I->S1',lev))
    lev=a(lev); out.append(('S1->M',lev)); lev=a(lev); out.append(('M->I',lev)); assert lev>half
    lev=c_(2,3,l,lev,half); out.append(('I->S2',lev)); lev=a(lev); out.append(("S2->I'",lev))
    lev=b(1,2,l,lev,eta); out.append(("I'->I",lev)); assert lev>eta
    lev=c_(2,3,l,lev,eta); out.append(('I->S1 (2nd)',lev))
    w2=[]; lev=l[3]*Fr(l[2],l[3])*half/l[2]; w2.append(('I->S2',lev)); lev=a(lev); w2.append(("S2->I'",lev)); lev=b(1,2,l,lev,eta); w2.append(("I'->I",lev)); assert lev<eta
    return out,w2
def backward(l):
    eta=Fr(1); half=eta/2; out=[]
    # reversed time: w' = incoming separatrix of I' along S2->I'; E passes I' at distance x_1 from it on S2->I' (line 1), level eta exactly
    lev=eta; out.append(("S2->I'",lev)); lev=a(lev); out.append(("M'->S2",lev)); lev=a(lev); out.append(("I'->M'",lev)); assert lev>half
    lev=c_(2,1,l,lev,half); out.append(("S1->I'",lev)); lev=a(lev); out.append(('I->S1',lev))
    lev=b(3,2,l,lev,eta); out.append(("I'->I",lev)); assert lev>eta
    lev=c_(2,1,l,lev,eta); out.append(("S2->I' (2nd)",lev))
    w2=[]; lev=half; w2.append(("S1->I'",lev)); lev=a(lev); w2.append(('I->S1',lev)); lev=b(3,2,l,lev,eta); w2.append(("I'->I",lev)); assert lev<eta
    return out,w2
l={1:3,2:1,3:4}
f=lambda L:'  '.join('%s: %s'%(n,v) for n,v in L)
A,B=forward(l); print('w     :',f(A)); print('w_2   :',f(B)); C,D=backward(l); print("w'    :",f(C)); print("w'_2  :",f(D))
assert [v for _,v in A]==[1,1,1,Fr(5,2),Fr(5,2),Fr(3,2),3] and [v for _,v in B]==[Fr(1,2)]*3
assert [v for _,v in C]==[1,1,1,2,2,Fr(5,4),Fr(7,4)] and [v for _,v in D]==[Fr(1,2)]*3
# reference levels of E, E_3 in reversed time (used there): D_I(x_2) on I->S1 (line 3): eta; D_{I'}(x_1) on I'->I (line 2): l_2*(l_1/l_2)*eta/l_1=eta; D_{I'}(z_1) on I'->M' : eta/2
for ln_in,ln_out,x in ((2,3,Fr(1)),(1,2,Fr(1)),(1,2,Fr(1,2))): assert l[ln_out]*Fr(l[ln_in],l[ln_out])*x/l[ln_in]==x
print('example of levels in Proposition 5, forward and reversed: confirmed')
# (B): 15x15 determinant with an own ordering and own sign conventions
x,y=sp.symbols('x y'); cc=(0,1,3); ll=(3,1,4); ff=[y-ci*x**2 for ci in cc]
P=sp.expand(sum(ll[i]*sp.prod([ff[j] for j in range(3) if j!=i]) for i in range(3))); Q=sp.expand(2*x*sum(cc[i]*ll[i]*sp.prod([ff[j] for j in range(3) if j!=i]) for i in range(3)))
print('v* =',P,',',Q)
mP=[(i,j) for j in range(2) for i in range(4) if i+2*j<=3]; mQ=[(i,j) for j in range(3) for i in range(5) if i+2*j<=4]; assert len(mP)==6 and len(mQ)==9
jet=lambda p,q:[sp.Poly(p,x,y).coeff_monomial(x**i*y**j) for i,j in mP]+[sp.Poly(q,x,y).coeff_monomial(x**i*y**j) for i,j in mQ]
def lie(X,V): return [sp.expand(sum(X[k]*sp.diff(V[n],(x,y)[k])-V[k]*sp.diff(X[n],(x,y)[k]) for k in range(2))) for n in range(2)]
fam=[(1,0),(x,0),(y,0)]+[(0,m) for m in (1,x,x**2,x**3,x**4,y,x*y,x**2*y,y**2)]       # the 12 monomials of 6.3
M=sp.Matrix([jet(sp.sympify(u),sp.sympify(v)) for u,v in fam]+[jet(*lie(X,(P,Q))) for X in ((sp.Integer(1),sp.Integer(0)),(sp.Integer(0),x),(sp.Integer(0),sp.Integer(1)))]); assert M.shape==(15,15)
print('determinant of (B) for the family of 6.3:',M.det()); assert abs(M.det())==2774
p=list(range(15)); p[0],p[1]=p[1],p[0]; print('after exchanging two rows:',M[p,:].det())
# antisaddles of the double eye in 6.3
de=sp.symbols('delta',positive=True)
F1=8*y**2-19*x**2*y+9*x**4-sp.Rational(657,361)*de**2+sp.Rational(73,19)*de*y
F2=26*x*y**2-30*x**3*y-sp.Rational(1836,361)*de**2*x+sp.Rational(540,19)*de*x**3-sp.Rational(366,19)*de*x*y
sol=sp.solve(F1.subs(x,0),y); print('singular points on x=0: y/delta =',[sp.nsimplify(sp.simplify(s/de)) for s in sol]); assert F2.subs(x,0)==0
want=[(-73-19*sp.sqrt(73))/304,(-73+19*sp.sqrt(73))/304]; assert all(any(sp.simplify(s/de-w)==0 for s in sol) for w in want)
par=[sp.Rational(18,19)-ci for ci in cc]; print('parabolas at x=0: y/delta =',par,' antisaddles',[sp.N(w,8) for w in want]); assert par[2]<want[0]<par[1]<want[1]<par[0]
J=sp.diff(F1,x)*sp.diff(F2,y)-sp.diff(F1,y)*sp.diff(F2,x)
print('Jacobian/delta^3 there:',[sp.N(sp.simplify(J.subs({x:0,y:w*de})/de**3),8) for w in want])
# the three parabolas are invariant, and all common zeros: Groebner/elimination
for ci in cc:
    g=y-sp.Rational(18,19)*de-ci*(x**2-de); r=sp.rem(sp.Poly(sp.expand(sp.diff(g,x)*F1+sp.diff(g,y)*F2),y),sp.Poly(g,y)); assert r.is_zero
R=sp.factor(sp.resultant(F1,F2,y)); print('Res_y =',R)

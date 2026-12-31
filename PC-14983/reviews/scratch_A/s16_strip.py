# (2.10),(2.11),(2.1),Prop 1(c), Lemma 6 ODE, reversal symmetry of Lemma 4, smooth coordinate change y->y+r x^2 ; own sympy derivation
import sympy as sp
X,Y,c,x,y,d,r=sp.symbols('X Y c x y d r'); c1,c2,c3=sp.symbols('c1:4'); l1,l2,l3=sp.symbols('l1:4',positive=True); e1,e2,e3=sp.symbols('e1:4')
cs=[c1,c2,c3];ls=[l1,l2,l3];es=[e1,e2,e3];L=l1+l2+l3
oth=lambda i:[j for j in range(3) if j!=i]
G=sp.expand(sum(ls[i]*(c-cs[oth(i)[0]])*(c-cs[oth(i)[1]]) for i in range(3)));H=sp.expand(2*sum(cs[i]*ls[i]*(c-cs[oth(i)[0]])*(c-cs[oth(i)[1]]) for i in range(3)))
F=sp.expand(H-2*c*G)
ec=sum(es[i]*sp.prod([(c-cs[j])/(cs[i]-cs[j]) for j in oth(i)]) for i in range(3))
Se=sp.expand(sp.simplify(ec-c*G-F/2)); print('deg S_e in c:',sp.Poly(sp.together(Se),c).degree() if False else sp.simplify(sp.expand(-c*G-F/2).coeff(c,3)))
Z=X*(X-1)
hom=lambda q:sum(sp.expand(q).coeff(c,k)*Y**k*Z**(2-k) for k in range(3))
SeP=sp.expand(-c*G-F/2)
P=hom(G);Q=X*hom(H)+hom(SeP)+sum(es[i]*hom(sp.expand((c-cs[oth(i)[0]])*(c-cs[oth(i)[1]])))/sp.prod([cs[i]-cs[j] for j in oth(i)]) for i in range(3))
for f in (P,Q):
    for X0 in (0,1): assert all(sp.simplify(g.subs({X:X0,Y:0}))==0 for g in (f,sp.diff(f,X),sp.diff(f,Y)))
def deg(comp,a,b): return a+2*b-(1 if comp==0 else 2)
for comp,f in ((0,P),(1,Q)):
    for (a,b),co in sp.Poly(sp.expand(f),X,Y).terms(): assert deg(comp,a,b)<=3
lead=lambda comp,f:sum(co*X**a*Y**b for (a,b),co in sp.Poly(sp.expand(f),X,Y).terms() if deg(comp,a,b)==3)
fi=[Y-ci*X**2 for ci in cs]
assert sp.simplify(sp.expand(lead(0,P)-sum(ls[i]*fi[oth(i)[0]]*fi[oth(i)[1]] for i in range(3))))==0
assert sp.simplify(sp.expand(lead(1,Q)-2*X*sum(cs[i]*ls[i]*fi[oth(i)[0]]*fi[oth(i)[1]] for i in range(3))))==0
print('(2.10): zero 1-jets at (0,0),(1,0), degrees <=3, principal part v*: OK')
cp=sp.simplify((Q/Z**2-c*(2*X-1)*P/Z**2).subs(Y,c*Z)); assert sp.simplify(cp-((X-sp.Rational(1,2))*F+ec))==0 and sp.simplify((P/Z**2).subs(Y,c*Z)-G)==0
print("(2.11) at d=0: X'=Z G, c'=(X-1/2)F+e : OK")
P0=sum(ls[i]*sp.prod([Y-cs[j]*Z for j in oth(i)]) for i in range(3));Q0=sum(ls[i]*sp.prod([Y-cs[j]*Z for j in oth(i)])*cs[i]*(2*X-1) for i in range(3))
z0={e:0 for e in es}
assert sp.expand(P0-P.subs(z0))==0 and sp.simplify(sp.expand(Q0-Q.subs(z0)))==0; print('v^[0]=sum l_i prod (Y-c_jZ) J grad(Y-c_iZ): OK')
# residues of quadratic parts at p,q
for X0,li in ((0,[Y+ci*X for ci in cs]),(1,[Y-ci*X for ci in cs])):
    Ps=sp.expand(P0.subs(X,X+X0));Qs=sp.expand(Q0.subs(X,X+X0)); t=sp.symbols('t')
    P2=sp.expand(Ps.subs({X:t*X,Y:t*Y},simultaneous=True)).coeff(t,2);Q2=sp.expand(Qs.subs({X:t*X,Y:t*Y},simultaneous=True)).coeff(t,2)
    A=sum(ls[i]*sp.prod([li[j] for j in oth(i)])*sp.diff(li[i],Y) for i in range(3));B=sum(-ls[i]*sp.prod([li[j] for j in oth(i)])*sp.diff(li[i],X) for i in range(3))
    assert sp.expand(P2-A)==0 and sp.expand(Q2-B)==0
print('Prop 1(c): quadratic parts at p,q are (2.1) with residues exactly l_i: OK')
# (2.1): xQ-yP
li=[Y-ci*X for ci in cs]; assert sp.expand(X*B-Y*A+L*sp.prod(li))==0; print('(2.1) xQ2-yQ1=-(sum l)prod l_i : OK')
# Lemma 6
dl=sp.Function('dl')(X); nu,g,e=sp.symbols('nu g e',positive=True); aZ=X*(1-X)
rhs=(-(nu)*(1/X+1/(X-1))*dl+e/(X*(X-1)*g)); ex=sp.simplify(sp.diff(aZ**nu*dl,X).subs(sp.diff(dl,X),rhs)+e*aZ**(nu-1)/g); print('Lemma 6: (|Z|^nu delta)\'+e|Z|^(nu-1)/G =',sp.simplify(ex))
i=0; print('   coefficient check (X-1/2)F\'(c_i)/(Z G(c_i)) = -(L/l_i)(1/X+1/(X-1)):',sp.simplify((X-sp.Rational(1,2))*sp.diff(F,c).subs(c,c1)/(Z*G.subs(c,c1))+(L/l1)*(1/X+1/(X-1)))==0)
# smooth change y'=y+r x^2 : c_i -> c_i+r, l_i unchanged
Pv=sum(ls[i]*sp.prod([y-cs[j]*x**2 for j in oth(i)]) for i in range(3));Qv=2*x*sum(cs[i]*ls[i]*sp.prod([y-cs[j]*x**2 for j in oth(i)]) for i in range(3))
P1=Pv.subs(y,y-r*x**2);Q1=(Qv+2*r*x*Pv).subs(y,y-r*x**2); sh={ci:ci+r for ci in cs}
assert sp.expand(P1-Pv.subs(sh,simultaneous=True))==0 and sp.expand(Q1-Qv.subs(sh,simultaneous=True))==0; print("smooth change y'=y+r x^2: c_i->c_i+r, l_i unchanged: OK")

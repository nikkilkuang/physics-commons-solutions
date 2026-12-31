# own check of 1.1, (2.2)-(2.7), (2.10), (2.11), Lemma 1 rank statements
import sympy as sp
x,y,c,d,X,Y,Z=sp.symbols('x y c d X Y Z')
c1,c2,c3,l1,l2,l3=sp.symbols('c1 c2 c3 l1 l2 l3')
cs=[c1,c2,c3]; ls=[l1,l2,l3]
f=[y-ci*x**2 for ci in cs]
P=sum(ls[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3))
Q=2*x*sum(cs[i]*ls[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3))
# invariance of parabolas and first integral
for k in range(3):
    dfk=sp.expand(Q-2*cs[k]*x*P)
    assert sp.simplify(sp.rem(dfk,f[k],y))==0
I=sum(ls[k]*sp.expand(Q-2*cs[k]*x*P)/f[k] for k in range(3))
assert sp.simplify(sp.together(I))==0
G=sp.expand(sum(ls[i]*sp.prod([c-cs[j] for j in range(3) if j!=i]) for i in range(3)))
H=sp.expand(2*sum(cs[i]*ls[i]*sp.prod([c-cs[j] for j in range(3) if j!=i]) for i in range(3)))
L=l1+l2+l3
F=-2*L*(c-c1)*(c-c2)*(c-c3)
assert sp.expand(P.subs(y,c*x**2)-x**4*G)==0 and sp.expand(Q.subs(y,c*x**2)-x**5*H)==0
assert sp.expand(H-2*c*G-F)==0
for i in range(3):
    assert sp.simplify(sp.diff(F,c).subs(c,cs[i])+2*L*G.subs(c,cs[i])/ls[i])==0
print('1.1 ok')
# (2.5)-(2.7) with general degree>=4 terms: check orders in rho by scaling x->r x etc.
r=sp.symbols('r')
a1=sp.symbols('a10 a11 a12'); b1=sp.symbols('b10 b11'); a2=sp.symbols('a20 a21 a22'); b2=sp.symbols('b20 b21 b22'); B1=sp.symbols('B100 B110 B101'); B2=sp.symbols('B200 B210 B201 B220')
z=x*(x-d)
p1=sp.Poly(G,c).all_coeffs()[1]; p2=sp.Poly(G,c).all_coeffs()[2]
h0,h1,h2=sp.Poly(H,c).all_coeffs()
s0,s1,s2=sp.symbols('s0 s1 s2')
e1,e2,e3,e4,e5,e6,q1,q2,q3,q4,q5=sp.symbols('e1:7 q1:6')
A1=p2+r*e1+e2*x; Bb1=p1+r*e3+e4*x; BB1=L+r*e5+e6*x
A2=s2+(h2+r*q1)*x+q2*x**2; Bb2=s1+(h1+r*q3)*x+q4*x**2; BB2=s0+(h0+r*q5)*x+q2*x**2+q4*y
Pt=z**2*A1+z*y*Bb1+y**2*BB1; Qt=z**2*A2+z*y*Bb2+y**2*BB2
S=s0*c**2+s1*c+s2
for i in range(3):
    ci=cs[i]
    hd=sp.expand(sp.cancel((Qt-ci*(2*x-d)*Pt).subs(y,ci*z)/z**2))
    xi=sp.expand(S.subs(c,ci)+d*ci*G.subs(c,ci))
    rem=sp.expand((hd-xi).subs({x:r*x,d:r*d},simultaneous=True))
    # must be O(r^2)
    assert sp.simplify(sp.expand(rem).coeff(r,0))==0 and sp.simplify(sp.expand(rem).coeff(r,1))==0
print('(2.5) ok: remainder is O(rho^2)')
# quadratic part at p
xx=sp.symbols('xx')
def quad(Fn,x0):
    e=sp.expand(Fn.subs(x,x0+xx))
    t=sp.symbols('t')
    e=sp.expand(e.subs({xx:t*xx,y:t*y},simultaneous=True))
    assert sp.simplify(e.coeff(t,0))==0 and sp.simplify(e.coeff(t,1))==0
    return sp.factor(e.coeff(t,2))
Pp,Qp=quad(Pt,0),quad(Qt,0)
Gp=sp.expand(sp.cancel(Pp.subs(y,-c*d*xx)/(d**2*xx**2))); Sp=sp.expand(sp.cancel(Qp.subs(y,-c*d*xx)/(d**2*xx**2)))
print('S_p - S =',sp.simplify(Sp-S))
np_=sp.expand(Sp+d*c*Gp)
Pq,Qq=quad(Pt,d),quad(Qt,d)
Gq=sp.expand(sp.cancel(Pq.subs(y,c*d*xx)/(d**2*xx**2))); Sq=sp.expand(sp.cancel(Qq.subs(y,c*d*xx)/(d**2*xx**2)))
nq=sp.expand(Sq-d*c*Gq)
for i in range(3):
    xi=sp.expand(S.subs(c,cs[i])+d*cs[i]*G.subs(c,cs[i]))
    for n in (np_,nq):
        rem=sp.expand((n.subs(c,cs[i])-xi).subs(d,r*d))
        assert sp.simplify(rem.coeff(r,0))==0 and sp.simplify(rem.coeff(r,1))==0
print('(2.6),(2.7) ok')
# (2.10),(2.11)
Zz=X*(X-1)
E0,E1,E2=sp.symbols('E0 E1 E2'); e=E0+E1*c+E2*c**2
Se=sp.expand(e-c*G-F/2)
assert sp.degree(Se,c)==2
Phat=Zz**2*G; Qhat=Zz**2*(X*H+Se)   # with c=Y/Z
cprime=sp.expand(sp.cancel(Qhat/Zz**2)-c*(2*X-1)*G)
assert sp.simplify(cprime-((X-sp.Rational(1,2))*F+e))==0
print('(2.10),(2.11) ok')
# rank of [dx,v*],[x dy,v*] : 2x2 minor
Px=sp.diff(P,x); Py=sp.diff(P,y)
# x-comp of a*[dx,v*]+b*[x dy,v*]
a,b=sp.symbols('a b')
comp=sp.expand(a*Px+b*x*Py)
print('coeffs xy, x^3:',sp.factor(comp.coeff(x,1).coeff(y,1)),sp.factor(comp.coeff(y,0).coeff(x,3)))
print('p1^2-4Lp2 factor:',sp.factor(p1**2-4*L*p2))

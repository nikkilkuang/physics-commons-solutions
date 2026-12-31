# independent check of the algebra of sections 0-2 (sympy, exact)
import sympy as sp, itertools, random
x,y,c,d,X,Y=sp.symbols('x y c d X Y')
cs=sp.symbols('c1:4'); ls=sp.symbols('l1:4',positive=True)
f=[y-cs[i]*x**2 for i in range(3)]
def prodex(L,i):
    r=1
    for j in range(3):
        if j!=i: r*=L[j]
    return r
P=sum(ls[i]*prodex(f,i) for i in range(3)); Q=2*x*sum(cs[i]*ls[i]*prodex(f,i) for i in range(3))
# invariance + first integral
for i in range(3):
    df=sp.expand(Q-2*cs[i]*x*P)
    assert sp.rem(sp.Poly(df,y),sp.Poly(f[i],y))==0
s=sum(ls[i]*sp.expand(Q-2*cs[i]*x*P)*prodex(f,i) for i in range(3))
assert sp.expand(s)==0
G=sum(ls[i]*prodex([c-cs[j] for j in range(3)],i) for i in range(3))
H=2*sum(cs[i]*ls[i]*prodex([c-cs[j] for j in range(3)],i) for i in range(3))
L=sum(ls)
F=sp.expand(H-2*c*G)
assert sp.expand(F+2*L*(c-cs[0])*(c-cs[1])*(c-cs[2]))==0
assert sp.expand(P.subs(y,c*x**2)-x**4*G)==0 and sp.expand(Q.subs(y,c*x**2)-x**5*H)==0
for i in range(3):
    assert sp.simplify(sp.diff(F,c).subs(c,cs[i])+2*L*G.subs(c,cs[i])/ls[i])==0
# (2.10): blown up field, X'=Z*Ghat, c'=(X-1/2)F+e
e0,e1,e2=sp.symbols('e0:3'); e=e0+e1*c+e2*c**2
Se=sp.expand(e-c*G-F/2)
assert sp.degree(sp.Poly(Se,c))<=2
Z=X*(X-1)
Ph=sp.expand(sp.cancel(Z**2*G.subs(c,Y/Z))); Qh=sp.expand(sp.cancel(Z**2*(X*H.subs(c,Y/Z)+Se.subs(c,Y/Z))))
# zero 1-jets at (0,0),(1,0)
for (a,b) in ((0,0),(1,0)):
    for g in (Ph,Qh):
        for h in (g,sp.diff(g,X),sp.diff(g,Y)):
            assert sp.simplify(h.subs({X:a,Y:b}))==0
cp=sp.simplify(sp.expand((Qh-c*(2*X-1)*Ph).subs(Y,c*Z))/Z**2-((X-sp.Rational(1,2))*F+e))
assert sp.simplify(cp)==0
# e=0: product form
prod=[Y-cs[i]*Z for i in range(3)]
P0=sum(ls[i]*prodex(prod,i) for i in range(3)); Q0=sp.diff(Z,X)*sum(cs[i]*ls[i]*prodex(prod,i) for i in range(3))
assert sp.expand(P0-Ph)==0 and sp.expand(Q0-Qh.subs({e0:0,e1:0,e2:0}))==0
print("sections 0-2 identities OK")
# E_i formula (2.5): general S, on parabola y=c_i z, z=x(x-d): h'=Q-c_i(2x-d)P with principal data
s0,s1,s2=sp.symbols('s0:3'); S=s2+s1*c+s0*c**2
for i in range(3):
    hd=sp.expand((S+x*H-c*(2*x-d)*G).subs(c,cs[i]))
    assert sp.simplify(hd-(S+d*c*G).subs(c,cs[i]))==0
print("(2.5) OK")
# condition (B) for the example c=(0,1,3), l=(3,1,4)
sub=dict(zip(cs,(0,1,3))); sub.update(dict(zip(ls,(3,1,4))))
Pn=sp.expand(P.subs(sub)); Qn=sp.expand(Q.subs(sub)); print("example field:",Pn,"|",Qn)
mons=[(a,b,0) for b in range(3) for a in range(5) if a+2*b-1<=2]+[(a,b,1) for b in range(3) for a in range(5) if a+2*b-2<=2]
assert len(mons)==15
def coefs(U):
    return [sp.Poly(U[k],x,y).coeff_monomial(x**a*y**b) for (a,b,k) in mons]
def br(A,B):  # [A,B]=DB A - DA B
    return tuple(sp.expand(sp.diff(B[k],x)*A[0]+sp.diff(B[k],y)*A[1]-sp.diff(A[k],x)*B[0]-sp.diff(A[k],y)*B[1]) for k in range(2))
rows=[]
params=[(0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,0,1),(2,0,1),(3,0,1),(4,0,1),(0,1,1),(1,1,1),(2,1,1),(0,2,1)]
for m in params: rows.append([1 if m==n else 0 for n in mons])
for A in ((sp.Integer(1),sp.Integer(0)),(sp.Integer(0),x),(sp.Integer(0),sp.Integer(1))): rows.append(coefs(br(A,(Pn,Qn))))
print("det (B) example:",sp.Matrix(rows).det())
# explicit T for the example
de=sp.symbols('delta',positive=True)
al={1:-657*de**2/361,3:73*de/19,5:-1836*de**2/361,7:540*de/19,10:-366*de/19}
PT=Pn+al[1]+al[3]*y; QT=Qn+al[5]*x+al[7]*x**3+al[10]*x*y
YY=y-18*de/19; ZZ=x**2-de
PP=sp.expand(8*YY**2-19*YY*ZZ+9*ZZ**2); QQ=sp.expand(2*x*(13*YY**2-15*YY*ZZ))
assert sp.expand(PP-PT)==0 and sp.expand(QQ-QT)==0
print("explicit T in 6.3 OK")

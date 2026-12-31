# check for the wording issue on L43: a six-saddle need not split into a triangle of saddles.
# field: quadratic part of the double eye at p (residues l, lines Y+c_i X=0) plus a constant b (allowed by the coordinates beta^p=(A,b) of Prop. 3 (1))
import sympy as sp
X,Y=sp.symbols('X Y')
for l,c,b in [((3,1,4),(0,1,3),(1,0)),((3,1,4),(0,1,3),(-1,0)),((3,1,4),(0,1,3),(0,1)),((sp.Rational(3,2),1,sp.Rational(17,10)),(-1,sp.Rational(3,10),sp.Rational(7,5)),(1,2))]:
    L=[Y+ci*X for ci in c]
    P=sp.expand(sum(l[i]*sp.prod([L[j] for j in range(3) if j!=i]) for i in range(3)))+b[0]
    Q=sp.expand(sum(-c[i]*l[i]*sp.prod([L[j] for j in range(3) if j!=i]) for i in range(3)))+b[1]
    J=sp.Matrix([[sp.diff(P,X),sp.diff(P,Y)],[sp.diff(Q,X),sp.diff(Q,Y)]]).det()
    res=sp.Poly(sp.resultant(P,Q,Y),X)
    sols=[]
    for r in res.nroots(n=30):
        for y in sp.Poly(P.subs(X,r),Y).nroots(n=30):
            if abs(Q.subs({X:r,Y:y}))<1e-15: sols.append((r,y))
    real=[(sp.re(a),sp.re(d)) for a,d in sols if abs(sp.im(a))<1e-15 and abs(sp.im(d))<1e-15]
    print('l',l,'b',b,'zeros over C:',len(sols),' real:',len(real),' signs of J:',[int(sp.sign(J.subs({X:a,Y:d}))) for a,d in real])

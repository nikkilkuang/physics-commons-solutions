"""Prop 3 (1): kernel of (d beta^p, d beta^q) on the 15-dim space of fields of degree<=2 at vhat[0] is
   span{G_3-directions (3), d/de (3), Euler/scaling direction (1)}; so (d,beta^p,beta^q,e) are coordinates modulo G_3."""
import sympy as sp, random
X,Y,s=sp.symbols('X Y s')
def run(c,l,xi_p=(1,0),xi_q=(1,0)):
    Z=X*(X-1); f=[Y-ci*Z for ci in c]
    P=sp.expand(sum(l[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3)))
    Q=sp.expand(sp.diff(Z,X)*sum(c[i]*l[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3)))
    mons=[(X**a*Y**b,0) for a in range(4) for b in range(2) if a+2*b<=3]+[(0,X**a*Y**b) for a in range(5) for b in range(3) if a+2*b<=4]
    assert len(mons)==15
    H=lambda u,pt: sp.Matrix(2,2,lambda i,j: sp.diff(u,(X,Y)[i],(X,Y)[j])).subs({X:pt[0],Y:pt[1]})
    def beta(vd,pt,xi):
        vals=sp.Matrix([sp.sympify(u).subs({X:pt[0],Y:pt[1]}) for u in vd])
        Dv=sp.Matrix(2,2,lambda i,j: sp.diff(vd[i],(X,Y)[j])).subs({X:pt[0],Y:pt[1]})
        Hf=xi[0]*H(P,pt)+xi[1]*H(Q,pt); g=(sp.Matrix([list(xi)])*Dv).T; pd=-Hf.LUsolve(g)
        A=Dv+sp.Matrix([list((H(P,pt)*pd).T),list((H(Q,pt)*pd).T)])
        return list(vals)+list(A), pd
    rows=[];shift=[]
    for m in mons:
        bp,pp=beta(m,(0,0),xi_p); bq,pq=beta(m,(1,0),xi_q); rows.append(bp+bq); shift.append(pq[0]-pp[0])
    M=sp.Matrix(rows).T                      # 12 x 15 (xi A=0 automatically: rank 8)
    N=M.nullspace(); r=M.rank()
    # known kernel vectors
    def coef(vd):
        p1=sp.Poly(sp.expand(vd[0]),X,Y); p2=sp.Poly(sp.expand(vd[1]),X,Y); out=[]
        for m in mons:
            if m[1]==0: out.append(p1.coeff_monomial(m[0]))
            else: out.append(p2.coeff_monomial(m[1]))
        return sp.Matrix(out)
    def br(w): # [w,v] = Dv w - Dw v
        return tuple(sp.expand(sp.diff(u,X)*w[0]+sp.diff(u,Y)*w[1]-(sp.diff(wi,X)*P+sp.diff(wi,Y)*Q)) for u,wi in ((P,w[0]),(Q,w[1])))
    K=[coef(br((sp.Integer(1),sp.Integer(0)))),coef(br((sp.Integer(0),X))),coef(br((sp.Integer(0),sp.Integer(1))))]
    K+= [coef((0,Z**2)),coef((0,Z*Y)),coef((0,Y**2))]
    e=br((X,2*Y)); K.append(coef((sp.expand(e[0]-3*P),sp.expand(e[1]-3*Q))))   # Euler minus homogeneity (kills the degree 3 part)
    KM=sp.Matrix.hstack(*K)
    print('c',c,'l',l,': rank(d beta)=',r,' dim ker=',len(N),' rank of the 7 known vectors',KM.rank(),' beta(known)=0:',sp.simplify(M*KM)==sp.zeros(M.rows,7))
    sh=sp.Matrix([shift])*KM; print('   change of x_q-x_p on (G3 | e | scaling):',list(sh))
R=sp.Rational
run((-1,0,1),(3,1,4)); run((-1,R(1,3),R(3,2)),(R(3,2),1,R(17,10))); run((-2,R(1,7),1),(R(1,3),5,2),(1,1),(2,-1))

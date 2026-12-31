#!/usr/bin/env python3
"""Exact check of the remark in section 6.3 on points of T': three parabolas y=g_i(x), g_i''=2c_i, such that the roots of g_1-g_2 and
g_2-g_3 interlace. Field: sum_i l_i prod_{j!=i}(y-g_j) (1,g_i'). Rational data; all identities are checked exactly, signs of algebraic numbers are decided by
evaluation with 30-40 digits; the four other singular points are the roots of an exact resultant, evaluated with 40 digits. (a few seconds)"""
import sympy as sp
x,y=sp.symbols('x y'); R=sp.Rational
G={('S1','M'),('M','I'),('I','S1'),('S1',"I'"),("I'",'I'),('I','S2'),('S2',"I'"),("I'","M'"),("M'",'S2')}           # the nine arrows of the graph
def names(typ):                                      # vertex names of the intersection points (i,j,-/+) for the two types
    X={(1,2,0):'M',(1,3,0):'S1',(2,3,0):'I',(1,2,1):"I'",(1,3,1):'S2',(2,3,1):"M'"}
    return X if typ=='X' else {(4-j,4-i,s):v for (i,j,s),v in X.items()}
def test(c,l,r12,r23):
    g=[sp.Integer(0)*x+c[0]*x**2]; g.append(sp.expand(g[0]+(c[1]-c[0])*(x-r12[0])*(x-r12[1]))); g.append(sp.expand(g[1]+(c[2]-c[1])*(x-r23[0])*(x-r23[1])))
    f=[y-h for h in g]; P=sp.expand(sum(l[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3)))
    Q=sp.expand(sum(l[i]*sp.diff(g[i],x)*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3)))
    r13=sorted(sp.real_roots(sp.Poly(g[0]-g[2],x)))
    typ='X' if min(r12)<min(r23) else 'X*'
    order=(r12[0]<r13[0]<r23[0]<r12[1]<r13[1]<r23[1]) if typ=='X' else (r23[0]<r13[0]<r12[0]<r23[1]<r13[1]<r12[1])
    assert len(r13)==2 and order
    J=sp.expand(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)); nm=names(typ); pts={}
    for (i,j),rr in (((1,2),r12),((1,3),r13),((2,3),r23)):
        for s in (0,1):
            X0=sp.nsimplify(rr[s]) if not hasattr(rr[s],'is_Rational') else rr[s]; Y0=g[i-1].subs(x,X0)
            assert sp.simplify(P.subs({x:X0,y:Y0}))==0==sp.simplify(Q.subs({x:X0,y:Y0})) and sp.N(J.subs({x:X0,y:Y0}),30)<0
            ev={m:sp.simplify(sp.diff(P.subs(y,g[m-1]),x).subs(x,X0)) for m in (i,j)}                                      # eigenvalue along parabola m
            inc,out=(i,j) if sp.N(ev[i],30)<0 else (j,i); assert sp.N(ev[inc],30)<0<sp.N(ev[out],30)
            assert sp.simplify(-ev[inc]*l[out-1]-ev[out]*l[inc-1])==0                                                     # exponent exactly l_in/l_out
            pts[(i,j,s)]=X0
    arrows=set()
    for i in (1,2,3):
        v=sorted((p for p in pts if i in p[:2]),key=lambda p:sp.N(pts[p],30)); assert len(v)==4
        xd=sp.expand(P.subs(y,g[i-1])); assert sp.expand(Q.subs(y,g[i-1])-sp.diff(g[i-1],x)*xd)==0                     # parabola invariant
        for a,b in zip(v,v[1:]):
            mid=sp.nsimplify((sp.N(pts[a],30)+sp.N(pts[b],30))/2,rational=True); s=xd.subs(x,mid); assert s!=0
            arrows.add((nm[a],nm[b]) if s>0 else (nm[b],nm[a]))
    assert arrows==G,(typ,arrows)
    # the remaining four singular points: real, simple, J>0, and exactly one in each of the discs bounded by the four triangles
    res=sp.Poly(sp.resultant(P,Q,y),x); assert res.degree()==10
    q=res
    for (i,j),rr in (((1,2),r12),((2,3),r23)):
        for s in (0,1): q=sp.quo(q,sp.Poly(x-rr[s],x)); 
    q=sp.quo(q,sp.Poly(g[0]-g[2],x)); assert q.degree()==4 and sp.rem(res,q).is_zero
    roots=[r.evalf(40) for r in sp.Poly(q,x).real_roots()]; assert len(roots)==4 and len(set(roots))==4
    out=[]
    for X0 in roots:
        ys=[t for t in sp.Poly(P.subs(x,X0),y).nroots(n=40) if abs(sp.im(t))<1e-25 and abs(Q.subs({x:X0,y:t}))<1e-20]; assert len(ys)==1
        Y0=sp.re(ys[0]); assert J.subs({x:X0,y:Y0})>0
        out.append((sum(1 for p in pts.values() if sp.N(p,40)<X0),tuple(int(sp.sign(Y0-h.subs(x,X0))) for h in g)))
    out.sort()
    # disc of f: abscissae (a,b); between the parabola m on one side and the parabola n1 (x<s) or n2 (x>s) on the other side (type X; for type X* lines 1 and 3 are exchanged)
    vx={nm[k_]:sp.N(p,40) for k_,p in pts.items()}; ln=(lambda i:i) if typ=='X' else (lambda i:4-i)
    DISC={'f1':('M','I',2,1,3,'S1'),'f12':('S1',"I'",1,3,2,'I'),'f23':('I','S2',3,2,1,"I'"),'f2':("I'","M'",2,1,3,'S2')}; count={f_:0 for f_ in DISC}
    for X0 in roots:
        Y0=[sp.re(t) for t in sp.Poly(P.subs(x,X0),y).nroots(n=40) if abs(sp.im(t))<1e-25 and abs(Q.subs({x:X0,y:t}))<1e-20][0]
        for f_,(a_,b_,m_,n1,n2,s_) in DISC.items():
            if vx[a_]<X0<vx[b_]:
                u_,w_=g[ln(m_)-1].subs(x,X0),g[ln(n1 if X0<vx[s_] else n2)-1].subs(x,X0); count[f_]+=bool(min(u_,w_)<Y0<max(u_,w_))
    assert all(v==1 for v in count.values()),count
    print(typ,'c=',c,'l=',l,'roots of g1-g2:',r12,' g2-g3:',r23,' -> nine arrows as in the graph, one antisaddle in each of the four discs; other singular points (number of saddles to the left, signs of y-g_i):',out)
    return out
c=(R(0),R(1),R(3))
for l in ((3,1,4),(R(3,2),1,R(17,10)),(4,1,3)):
    for r12,r23 in (((R(-1),R(1)),(R(-9,10),R(11,10))),((R(-1),R(1)),(R(-1,2),R(2))),((R(-9,10),R(11,10)),(R(-1),R(1)))):
        test(c,l,r12,r23)
test((R(-1),R(3,10),R(7,5)),(3,1,4),(R(-1),R(1)),(R(-19,20),R(21,20)))
print('PASS')

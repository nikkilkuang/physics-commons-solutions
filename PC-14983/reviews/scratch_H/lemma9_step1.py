# Lemma 9 (1): B*eta + Qbar(eta), Qbar=(2.1).  Multiplicity 4 at eta=0 <=> resultants have only the zero 0.
# (a) for l_i>0 there must be no real B!=0;  (b) for l_i of mixed sign (index of Qbar 0) such B may exist, so the index is really needed.
import sympy as sp, random
x,y,t=sp.symbols('x y t')
b11,b12,b21,b22=sp.symbols('b11 b12 b21 b22')
def Qbar(l,L):
    P=0;Q=0
    for i in range(3):
        o=[L[j] for j in range(3) if j!=i]
        m=l[i]*o[0]*o[1]
        P+=m*sp.diff(L[i],y); Q+=-m*sp.diff(L[i],x)
    return sp.expand(P),sp.expand(Q)
L=[x+2*y, y-x/3, 2*x-y]        # three different real lines, none of them an axis
def index(P,Q):
    import math
    f=sp.lambdify((x,y),(P,Q)); n=4000; tot=0; a0=None
    for k in range(n+1):
        a=2*math.pi*k/n; u,v=f(math.cos(a),math.sin(a)); a1=math.atan2(v,u)
        if a0 is not None:
            d=a1-a0
            while d>math.pi: d-=2*math.pi
            while d<-math.pi: d+=2*math.pi
            tot+=d
        a0=a1
    return round(tot/(2*math.pi))
for l in ((3,1,4),(1,1,1),(3,-1,4),(2,-1,1),(1,-3,1)):
    P2,Q2=Qbar(l,L)
    if sum(l)==0: continue
    g=sp.gcd(P2,Q2)
    P=b11*x+b12*y+P2; Q=b21*x+b22*y+Q2
    Rx=sp.Poly(sp.resultant(P,Q,y),x); Ry=sp.Poly(sp.resultant(P,Q,x),y)
    eqs=[sp.expand(Rx.coeff_monomial(x**k)) for k in (1,2,3)]+[sp.expand(Ry.coeff_monomial(y**k)) for k in (1,2,3)]
    gb=sp.groebner([e for e in eqs if e!=0],b11,b12,b21,b22,order='grevlex')
    # nilpotency must hold: look for solutions with a normalisation b_ij=1
    sols=set()
    for v in (b11,b12,b21,b22):
        s=sp.solve([e.subs(v,1) for e in gb.exprs],[w for w in (b11,b12,b21,b22) if w!=v],dict=True)
        for q in s:
            q=dict(q); q[v]=sp.Integer(1)
            sols.add(tuple(sp.nsimplify(q.get(w,w)) for w in (b11,b12,b21,b22)))
    real=[s for s in sols if all(sp.im(sp.N(e))==0 or abs(sp.im(sp.N(e)))<1e-12 for e in s)]
    print('l',l,'gcd of quadratic parts',g,' index of Qbar',index(P2,Q2),' nonzero B with multiplicity 4 at 0: total',len(sols),' real',len(real), [tuple(sp.N(e,4) for e in s) for s in real][:2])

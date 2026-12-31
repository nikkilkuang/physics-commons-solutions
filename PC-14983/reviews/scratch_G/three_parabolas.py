# independent exact check of the remark in 6.3 and of the combinatorics (3.2), (4.2),(4.3), corners, time-reversal symmetry
import sympy as sp, random, itertools, math
x,y=sp.symbols('x y'); random.seed(5)
R=sp.Rational
def example(kind):
    c=sorted(random.sample(range(-4,6),3)); l=[R(random.randint(1,9),random.randint(1,4)) for _ in range(3)]
    r=sorted(random.sample(range(-9,10),4))
    # X: roots of g1-g2 are r0,r2 ; g2-g3: r1,r3.   X*: g2-g3: r0,r2; g1-g2: r1,r3
    A,B=((r[0],r[2]),(r[1],r[3])) if kind=='X' else ((r[1],r[3]),(r[0],r[2]))
    g2=c[1]*x**2+random.randint(-3,3)*x+random.randint(-3,3)
    g1=sp.expand(g2+(c[0]-c[1])*(x-A[0])*(x-A[1])); g3=sp.expand(g2-(c[1]-c[2])*(x-B[0])*(x-B[1]))
    return c,l,[g1,g2,g3],r
ok=True
for kind in ('X','X*'):
    for t in range(6):
        c,l,g,r=example(kind)
        f=[y-gi for gi in g]
        P=sum(l[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3)); Q=sum(l[i]*sp.prod([f[j] for j in range(3) if j!=i])*sp.diff(g[i],x) for i in range(3))
        # first integral
        dlog=sum(l[i]*(P*sp.diff(f[i],x)+Q*sp.diff(f[i],y))/f[i] for i in range(3)); ok&=sp.simplify(dlog)==0
        # intersection points: names left group / right group
        pts={}
        for (i,j) in ((0,1),(0,2),(1,2)):
            rt=sorted([sp.nsimplify(s) for s in sp.solve(g[i]-g[j],x)],key=lambda s:float(s))
            ok&=len(rt)==2
            pts[(i,j,0)]=rt[0];pts[(i,j,1)]=rt[1]
        # names for type X: M=1^2 left,S1=1^3 left,I=2^3 left,I'=1^2 right,S2=1^3 right,M'=2^3 right; for X* exchange 1<->3
        s=(lambda i:i) if kind=='X' else (lambda i:2-i)
        def pt(i,j,side):
            a,b=sorted((s(i),s(j))); return pts[(a,b,side)]
        names={'M':(0,1,0),'S1':(0,2,0),'I':(1,2,0),"I'":(0,1,1),'S2':(0,2,1),"M'":(1,2,1)}
        X={n:pt(*v) for n,v in names.items()}
        xs=sorted(X.items(),key=lambda kv:float(kv[1])); order=[n for n,_ in xs]
        # exponents from Jacobian
        J=sp.Matrix([[sp.diff(P,x),sp.diff(P,y)],[sp.diff(Q,x),sp.diff(Q,y)]])
        lam={'I':(1,2),'S1':(2,0),'M':(0,1),"I'":(0,1),'S2':(2,0),"M'":(1,2)}
        for n,(i,j,side) in names.items():
            x0=X[n]; y0=g[s(i)].subs(x,x0)
            Jn=J.subs({x:x0,y:y0}); tr=float(Jn.trace());de=float(Jn.det())
            ok&=de<0
            m1=(tr+math.sqrt(tr*tr-4*de))/2;m2=(tr-math.sqrt(tr*tr-4*de))/2
            i0,j0=lam[n]
            ok&=abs(-m2/m1-float(l[s(i0)]/l[s(j0)]))<1e-9
        # arcs: direction on each parabola between neighbouring points
        arcs=set()
        for i in range(3):
            on=sorted([(float(X[n]),n) for n,v in names.items() if i in (s(v[0]),s(v[1]))])
            ok&=len(on)==4
            for (a,na),(b,nb) in zip(on,on[1:]):
                xm=(a+b)/2; sg=float(P.subs({x:xm,y:g[i].subs(x,xm)})); arcs.add((na,nb) if sg>0 else (nb,na))
        want={('I','S1'),('S1','M'),('M','I'),("I'",'I'),('S1',"I'"),('I','S2'),('S2',"I'"),("I'","M'"),("M'",'S2')}
        ok&=(arcs==want)
        if t<1: print(kind,'c=',c,'l=',l,'order by x:',order,'arcs ok:',arcs==want)
print('all checks (first integral, 6 saddles, exponents (3.2), nine arrows) :',ok)
# Eulerian closed walks
tri={'f1':[('I','S1'),('S1','M'),('M','I')],'f12':[("I'",'I'),('I','S1'),('S1',"I'")],'f23':[('I','S2'),('S2',"I'"),("I'",'I')],'f2':[("I'","M'"),("M'",'S2'),('S2',"I'")]}
def euler(ar):
    res=set()
    for p in itertools.permutations(ar[1:]):
        w=[ar[0]]+list(p)
        if all(w[k][1]==w[(k+1)%len(w)][0] for k in range(len(w))): res.add(tuple(e[0] for e in w))
    return res
print('closed walks for {f1,f23}:',euler(tri['f1']+tri['f23'])); print('closed walks for {f12,f2}:',euler(tri['f12']+tri['f2']))
# time reversal bijection
bij={'I':"I'","I'":'I','S1':'S2','S2':'S1','M':"M'","M'":'M'}
allar=set(sum(tri.values(),[])); print('bijection reverses all arrows:',{(bij[b],bij[a]) for a,b in allar}==allar)

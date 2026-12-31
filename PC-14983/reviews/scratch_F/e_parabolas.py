# three-parabola fields: which arcs are connections, in which direction, exponents, type
import sympy as sp, random
from fractions import Fraction as Fr
random.seed(4)
x=sp.symbols('x')
def test(l,c,rt12,rt23):
    # g1-g2=(c1-c2)(x-r1)(x-r2), g2-g3=(c2-c3)(x-s1)(x-s2)
    g2=c[1]*x**2
    g1=sp.expand(g2+(c[0]-c[1])*(x-rt12[0])*(x-rt12[1])); g3=sp.expand(g2-(c[1]-c[2])*(x-rt23[0])*(x-rt23[1]))
    g=[g1,g2,g3]
    r13=sp.solve(sp.expand(g1-g3),x)
    if any(sp.im(r)!=0 for r in r13): return None
    pts=[]
    for (i,j) in ((0,1),(1,2),(0,2)):
        for r in sp.solve(sp.expand(g[i]-g[j]),x): pts.append((sp.N(r,30),(i,j)))
    pts.sort(key=lambda t:t[0])
    near_p=pts[:3];near_q=pts[3:]
    if len({t[1] for t in near_p})!=3: return None
    order=[t[1] for t in pts]
    name={}
    if order[0]==(0,1): typ='X';  lab={(0,1):'M',(0,2):'S1',(1,2):'I'}; labq={(0,1):"I'",(0,2):'S2',(1,2):"M'"}
    else: typ='X*'; lab={(1,2):'M',(0,2):'S1',(0,1):'I'}; labq={(1,2):"I'",(0,2):'S2',(0,1):"M'"}
    arrows=set()
    for k in range(3):
        on=[(t[0],(lab if n<3 else labq)[t[1]]) for n,t in enumerate(pts) if k in t[1]]
        P=l[k]*sp.prod([g[k]-g[j] for j in range(3) if j!=k])
        for a,b in zip(on,on[1:]):
            s=sp.N(P.subs(x,(a[0]+b[0])/2)); arrows.add((a[1],b[1]) if s>0 else (b[1],a[1]))
    return typ,[lab[t[1]] for t in near_p]+[labq[t[1]] for t in near_q],arrows
G={('I','S1'),('S1','M'),('M','I'),("I'",'I'),('S1',"I'"),('I','S2'),('S2',"I'"),("I'","M'"),("M'",'S2')}
n=0;bad=0;types={}
while n<40:
    c=sorted(sp.Rational(random.randint(-20,20),7) for _ in range(3))
    if len(set(c))<3: continue
    l=[sp.Rational(random.randint(1,30),7) for _ in range(3)]
    v=sorted(sp.Rational(random.randint(-100,100),50) for _ in range(4))
    if len(set(v))<4: continue
    a,b=([v[0],v[2]],[v[1],v[3]])
    if random.random()<.5: a,b=b,a
    r=test(l,c,a,b)
    n+=1
    if r is None: bad+=1; print('none',c,a,b); continue
    types[r[0]]=types.get(r[0],0)+1
    if r[2]!=G: bad+=1; print('mismatch',r)
print('cases',n,'bad',bad,'types',types)

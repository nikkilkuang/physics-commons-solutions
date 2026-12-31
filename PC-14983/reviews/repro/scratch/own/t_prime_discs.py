# check_three_parabolas.py only PRINTS where the four antisaddles lie. Definition of T' needs exactly one singular point in each of the four discs Phi_f.
# Own exact-rational test for the ten examples: point in the curvilinear triangle bounded by three parabola arcs -> decided by winding number of a fine polygon.
import sympy as sp, math
from fractions import Fraction as F
x,y=sp.symbols('x y'); R=sp.Rational
def polygon(g,vs,names,tri):
    pts=[]
    for a,b in zip(tri,tri[1:]+tri[:1]):
        i=(set(names[a][:2])&set(names[b][:2])).pop(); xa,xb=float(vs[a]),float(vs[b])
        for k in range(400): X=xa+(xb-xa)*k/400; pts.append((X,float(g[i-1].subs(x,X)) if False else sum(float(c)*X**e for (e,),c in sp.Poly(g[i-1],x).terms())))
    return pts
def wind(P,q):
    s=0
    for (a,b),(c,d) in zip(P,P[1:]+P[:1]):
        a1=math.atan2(b-q[1],a-q[0]); a2=math.atan2(d-q[1],c-q[0]); D=a2-a1
        while D>math.pi: D-=2*math.pi
        while D<-math.pi: D+=2*math.pi
        s+=D
    return round(s/(2*math.pi))
TRI={'f1':['I','S1','M'],'f12':["I'",'I','S1'],'f23':['I','S2',"I'"],'f2':["I'","M'",'S2']}
def test(c,l,r12,r23):
    g=[c[0]*x**2]; g.append(sp.expand(g[0]+(c[1]-c[0])*(x-r12[0])*(x-r12[1]))); g.append(sp.expand(g[1]+(c[2]-c[1])*(x-r23[0])*(x-r23[1])))
    f=[y-h for h in g]; P=sp.expand(sum(l[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3))); Q=sp.expand(sum(l[i]*sp.diff(g[i],x)*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3)))
    r13=sorted(sp.Poly(g[0]-g[2],x).nroots(n=30)); X=min(r12)<min(r23)
    nm={(1,2,0):'M',(1,3,0):'S1',(2,3,0):'I',(1,2,1):"I'",(1,3,1):'S2',(2,3,1):"M'"}
    if not X: nm={(4-j,4-i,s):v for (i,j,s),v in nm.items()}
    names={v:k for k,v in nm.items()}; rt={(1,2):r12,(2,3):r23,(1,3):r13}; vs={v:rt[k[:2]][k[2]] for v,k in names.items()}
    res=sp.Poly(sp.resultant(P,Q,y),x); J=sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)
    sing=[]
    for r in set(sp.N(t,30) for t in res.nroots(n=40,maxsteps=500) if abs(sp.im(t))<1e-15):
        X0=sp.re(r)
        if min(abs(X0-sp.N(v,30)) for v in vs.values())<1e-8: continue
        for t in sp.Poly(P.subs(x,X0),y).nroots(n=30):
            if abs(sp.im(t))<1e-15 and abs(Q.subs({x:X0,y:t}))<1e-12: sing.append((float(X0),float(sp.re(t)),float(J.subs({x:X0,y:sp.re(t)}))))
    sing=sorted(set((round(a,9),round(b,9),j>0) for a,b,j in sing)); polys={k:polygon(g,vs,names,t) for k,t in TRI.items()}
    inside={k:[s for s in sing if wind(p,s[:2])!=0] for k,p in polys.items()}
    ok=len(sing)==4 and all(s[2] for s in sing) and all(len(v)==1 for v in inside.values()) and len({v[0] for v in inside.values()})==4
    print('X ' if X else 'X*',l,'antisaddles',len(sing),'one per disc:',{k:len(v) for k,v in inside.items()},'OK' if ok else 'FAIL'); return ok
c=(R(0),R(1),R(3)); a=[]
for l in ((3,1,4),(R(3,2),1,R(17,10)),(4,1,3)):
    for r in (((R(-1),R(1)),(R(-9,10),R(11,10))),((R(-1),R(1)),(R(-1,2),R(2))),((R(-9,10),R(11,10)),(R(-1),R(1)))): a.append(test(c,l,*r))
a.append(test((R(-1),R(3,10),R(7,5)),(3,1,4),(R(-1),R(1)),(R(-19,20),R(21,20)))); print('examples:',len(a),'all OK:',all(a))

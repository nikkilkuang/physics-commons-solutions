# Three invariant parabolas: field sum l_i prod_{j!=i}(y-g_j) (1,g_i').  Identify the saddles, connections (arcs), graph G, exponents.
import sympy as sp, itertools, random
from fractions import Fraction
x,y=sp.symbols('x y')
def analyse(g,l,verbose=True):
    f=[y-gi for gi in g]
    P=sum(l[i]*sp.prod([f[k] for k in range(3) if k!=i]) for i in range(3))
    Q=sum(l[i]*sp.diff(g[i],x)*sp.prod([f[k] for k in range(3) if k!=i]) for i in range(3))
    J=sp.Matrix([P,Q]).jacobian([x,y])
    pts={}
    for (i,j) in [(0,1),(1,2),(0,2)]:
        rs=sorted([sp.N(r,40) for r in sp.Poly(g[i]-g[j],x).nroots(n=40)],key=lambda r: sp.re(r))
        for r in rs:
            pts[(i,j,'L' if r==rs[0] else 'R')]=(r,g[i].subs(x,r))
    order=sorted(pts.items(),key=lambda kv: kv[1][0])
    names={(0,1,'L'):'M',(0,2,'L'):'S1',(1,2,'L'):'I',(0,1,'R'):"I'",(0,2,'R'):'S2',(1,2,'R'):"M'"}
    if verbose: print('order in x:',[names[k] for k,_ in order])
    # connections: arcs of parabola i between consecutive points on it, direction = sign of P there
    arrows=[]
    for i in range(3):
        on=sorted([(pts[k][0],names[k]) for k in pts if i in k[:2]])
        for (a,na),(b,nb) in zip(on,on[1:]):
            m=(a+b)/2; s=P.subs({x:m,y:g[i].subs(x,m)})
            arrows.append(((na,nb) if s>0 else (nb,na),i+1))
        # free ends
        m=on[0][0]-1; s=P.subs({x:m,y:g[i].subs(x,m)}); lfree=(on[0][1],'L%d'%(i+1),'in' if s>0 else 'out')
        m=on[-1][0]+1; s=P.subs({x:m,y:g[i].subs(x,m)}); rfree=(on[-1][1],'R%d'%(i+1),'out' if s>0 else 'in')
        if verbose: print('  free on parabola',i+1,lfree,rfree)
    if verbose: print('  arrows (arrow,line):',arrows)
    ex={}
    for k,(a,b) in pts.items():
        Jn=J.subs({x:a,y:b}).evalf(30); ev=[sp.re(z) for z in Jn.eigenvals(multiple=True)] if False else None
        tr=Jn.trace(); de=Jn.det(); disc=sp.sqrt(tr**2-4*de); e1=(tr-disc)/2; e2=(tr+disc)/2
        ex[names[k]]=(-e1/e2)
    pred={'M':(1,2),'S1':(3,1),'I':(2,3),"I'":(1,2),'S2':(3,1),"M'":(2,3)}
    for n in ex: 
        pr=sp.Rational(l[pred[n][0]-1])/l[pred[n][1]-1]
        if verbose: print('   exponent',n,sp.N(ex[n],15),'predicted',sp.N(pr,15))
        assert abs(ex[n]-pr)<1e-15
    return arrows
G={('I','S1'),('S1','M'),('M','I'),("I'",'I'),('S1',"I'"),('I','S2'),('S2',"I'"),("I'","M'"),("M'",'S2')}
g=[sp.Integer(0)*x, x**2-3*x, 2*x**2-10*x+10]
ar=analyse(g,(3,1,4))
print('graph equals G:', {a for a,_ in ar}==G)
print('lines:',sorted((ln,a) for a,ln in ar))

# cyclic orders of the 24 separatrices, corners, faces, free separatrices from explicit three-parabola fields (type X)
import math, itertools
from fractions import Fraction as Fr
def build(c,l,A,B,g2):
    # quadratics as (c2,c1,c0)
    g2=(c[1],)+g2
    g1=(g2[0]+(c[0]-c[1]), g2[1]-(c[0]-c[1])*(A[0]+A[1]), g2[2]+(c[0]-c[1])*A[0]*A[1])
    k=-(c[1]-c[2]); g3=(g2[0]+k, g2[1]-k*(B[0]+B[1]), g2[2]+k*B[0]*B[1])
    return [g1,g2,g3]
def ev(g,x): return g[0]*x*x+g[1]*x+g[2]
def dv(g,x): return 2*g[0]*x+g[1]
def run(c,l,A,B,g2):
    g=build(c,l,A,B,g2)
    d=[g[0][k]-g[2][k] for k in range(3)]; D=math.sqrt(d[1]**2-4*d[0]*d[2]); r13=sorted(((-d[1]-D)/(2*d[0]),(-d[1]+D)/(2*d[0])))
    X={'M':A[0],"I'":A[1],'I':B[0],"M'":B[1],'S1':r13[0],'S2':r13[1]}
    on={'M':(0,1),"I'":(0,1),'I':(1,2),"M'":(1,2),'S1':(0,2),'S2':(0,2)}
    def xdot(i,x):
        p=l[i]
        for j in range(3):
            if j!=i: p*=ev(g[i],x)-ev(g[j],x)
        return p
    res={}; free=[]
    for n,(i,j) in on.items():
        seps=[]
        for k in (i,j):
            pts=sorted((X[m],m) for m in X if k in on[m])
            idx=[m for _,m in pts].index(n)
            for side in (1,-1):
                eps=1e-4; s=xdot(k,X[n]+side*eps)*side    # >0 : outgoing
                nb=idx+side
                partner=pts[nb][1] if 0<=nb<len(pts) else None
                ang=math.atan2(side*dv(g[k],X[n]),side)
                lab=('to ' if s>0 else 'from ')+partner if partner else ('free (out)' if s>0 else 'free (in)')
                seps.append((ang,lab))
                if partner is None: free.append((n,'line %d'%(k+1),'right' if side>0 else 'left','out' if s>0 else 'in'))
        # tangents of different parabolas at the same point differ, so angular order is right
        res[n]=[lab for _,lab in sorted(seps)]
    return res,free
text={'S1':['from I','to M','free (in)',"to I'"],'S2':['from I',"to I'","from M'",'free (out)'],'M':['from S1','to I','free (in)','free (out)'],"M'":["from I'",'to S2','free (in)','free (out)'],'I':["from I'",'to S1','from M','to S2'],"I'":['from S2','to I','from S1',"to M'"]}
def same(a,b):
    for r in range(4):
        for q in (b,b[::-1]):
            if a==q[r:]+q[:r]: return True
    return False
import random; random.seed(3)
good=True
for t in range(200):
    c=sorted(random.sample(range(-5,6),3)); l=[random.uniform(.3,5) for _ in range(3)]
    r=sorted(random.uniform(-3,3) for _ in range(4))
    if min(b-a for a,b in zip(r,r[1:]))<0.05: continue
    res,free=run(c,l,(r[0],r[2]),(r[1],r[3]),(random.uniform(-2,2),random.uniform(-2,2)))
    for n in text: good&=same(res[n],text[n])
    want={('M','line 1','left','in'),('M','line 2','left','out'),('S1','line 3','left','in'),('S2','line 1','right','out'),("M'",'line 2','right','in'),("M'",'line 3','right','out')}
    good&=set(free)==want
print('cyclic orders of section 4 and the six free separatrices of 3.4 correct for all random fields:',good)
# corners: consecutive pairs
cor={n:[frozenset((text[n][k],text[n][(k+1)%4])) for k in range(4)] for n in text}
tri={'f1':['I','S1','M'],'f12':["I'",'I','S1'],'f23':['I','S2',"I'"],'f2':["I'","M'",'S2']}
for f,cy in tri.items():
    for k,v in enumerate(cy):
        a=cy[k-1];b=cy[(k+1)%3]
        assert frozenset(('from '+a,'to '+b)) in cor[v],(f,v)
used=[('S1','to M','free (in)'),('M','from S1','free (out)'),('S1','free (in)',"to I'"),("M'","from I'",'free (out)'),('S2','free (out)','from I'),('M','to I','free (in)'),('S2',"from M'",'free (out)'),("M'",'to S2','free (in)')]
print('all triangle corners are corners; corners used in Prop. 6 (1) exist:',all(frozenset(u[1:]) in cor[u[0]] for u in used))
print("outer corner at I (from M,to S2):",frozenset(('from M','to S2')) in cor['I'],"  outer corner at I' (from S1,to M'):",frozenset(('from S1',"to M'")) in cor["I'"])
# time reversal: bijection maps corners to corners with from<->to, f1<->f2, f12<->f23
bij={'I':"I'","I'":'I','S1':'S2','S2':'S1','M':"M'","M'":'M'}
def rev(s):
    if s=='free (in)': return 'free (out)'
    if s=='free (out)': return 'free (in)'
    d,w=s.split(' '); return ('to ' if d=='from' else 'from ')+bij[w]
print('time reversal maps cyclic orders to cyclic orders:',all(same([rev(s) for s in text[n]],text[bij[n]]) for n in text))

"""Integer cover for the projection-area restriction at a possible global minimum."""
import argparse
import json
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt
from pathlib import Path
from time import perf_counter

ONE=1<<24
ROWS=tuple(p for p in product((-1,0,1),repeat=3) if next((x for x in p if x),0)==1)
CUBE=tuple(product((0,1),repeat=3))


def up(n,d):return -((-n)//d)
def ceilrat(x):return up(x.numerator*ONE,x.denominator)

def edge(i,j):
    t=tuple(a-b for a,b in zip(CUBE[i],CUBE[j]));s=next(a for a in t if a)
    return ROWS.index(tuple(s*a for a in t))


TRIPLES={tuple(sorted((edge(i,j),edge(j,k),edge(i,k)))) for i,j,k in combinations(range(8),3)}
QUADS=[]
for i,j,k,l in combinations(range(8),4):
    a,b,c,d,e,f=edge(i,j),edge(i,k),edge(i,l),edge(j,k),edge(j,l),edge(k,l)
    QUADS.append(((a,d,f,c),(a,e,f,b),(b,d,e,c)))


def phase(s,b,area):
    # Both s and b have been rounded up. Return a lower bound times ONE.
    prod=up(s*b*area.denominator,area.numerator*ONE)
    return isqrt(ONE*max(0,ONE-prod))


def binary_upper_grid(area):
    maxb=isqrt(4*ONE**2//3)+1
    assert F(maxb,ONE)**2>F(4,3)
    step=ONE//512
    bounds=[]
    for left in range(ONE,maxb,step):
        right=min(left+step,maxb)
        # With reduced binary shear x, G2=1/b+b x^2; G2>=b forces x^2>=1-1/b^2.
        # max_x G3 = 2b-2 sqrt(b^2-1), decreasing on b>=1.
        g2=up(ONE**2,left)+up(right,4)
        g3=2*left-2*isqrt(left*left-ONE*ONE)
        bounds.append((right,g2,g3))
    step_s=ONE//512
    table=[]
    for high in range(ONE,9*ONE//8+step_s,step_s):
        bmax=ONE
        for b1,b2,b3 in bounds:
            w=[phase(high,b,area) for b in (b1,b2,b3)]
            if 2*max(w)<=ONE and sum(w)<=ONE:bmax=b1
        table.append(bmax)
    return table,step_s


def projected_upper(lo,hi,det_hi):
    a,b,x,y,z=lo;A,B,X,Y,Z=hi
    # c=(det M)/(ab). Ceil every operation on nonnegative quantities.
    c=up(det_hi*ONE**2,a*b)
    if c*ONE**2+B*Z**2<b*ONE**2:return None
    if B*ONE**2+A*X**2<a*ONE**2:return None
    q=[]
    for i,j,k in ROWS:
        # Twice the midpoint plus its absolute radius encloses the linear factor.
        s=abs(2*ONE*i+j*(x+X)+k*(y+Y))+abs(j)*(X-x)+abs(k)*(Y-y)
        t=abs(2*ONE*j+k*(z+Z))+abs(k)*(Z-z)
        v=up(A*s*s+B*t*t,4*ONE**2)+c*k*k
        if v<a:return None
        q.append(v)
    return q


def symbolic():
    import sympy as sp
    a,b,c,h,k,t,w,m,n,s=sp.symbols('a b c h k t w m n s')
    K=sp.Matrix([[a,b],[b,c]]);u=sp.Matrix([h,k]);v=sp.Matrix([t,w])
    plane=(u.T*K*u)[0]*((v.T*K*v)[0]+s)-(u.T*K*v)[0]**2
    assert sp.expand(plane-(u.T*K*u)[0]*s-K.det()*(h*w-k*t)**2)==0
    T=sp.Matrix([[1,h,k],[0,1,t],[0,0,1]])
    assert sp.factor((T.T*sp.diag(a,b,c)*T).det())==a*b*c
    B=sp.symbols('B',positive=True);x=sp.sqrt(1-1/B**2)
    assert sp.simplify(1/B+B*(1-x)**2-2*B+2*sp.sqrt(B**2-1))==0


def proof(area,depth,cap):
    at=perf_counter();D=1/area**2
    assert F(9,8)**3>F(4,3)**3*D and F(7,8)**2>F(4,3)*D
    tbl,st=binary_upper_grid(area);hiD=ceilrat(D)
    lo=(ONE,3*ONE//4,0,-ONE//2,0);hi=(9*ONE//8,7*ONE//8,ONE//2,ONE//2,ONE//2)
    queue=[(lo,hi,0)];counts=Counter();n=0;last=0
    while queue:
        l,h,d=queue.pop();n+=1;last=max(last,d)
        q=projected_upper(l,h,hiD)
        if q is None:counts['reduction']+=1;continue
        b=tbl[up(h[0]-ONE,st)]
        delta=[phase(v,b,area) for v in q]
        if 2*max(delta)>ONE:
            counts['one']+=1;continue
        if any(delta[a]+delta[b]+delta[c]>ONE for a,b,c in TRIPLES):
            counts['triangle']+=1;continue
        if any(all(delta[a]+delta[b]+delta[c]+delta[d]>ONE for a,b,c,d in cycles) for cycles in QUADS):
            counts['four sites']+=1;continue
        if d>=depth or n>=cap:return dict(area=str(area),open=True,box=[l,h],nodes=n,depth=d)
        # Use a second split ordering, with integer endpoints throughout.
        j=max(range(5),key=lambda k:(h[k]-l[k])*(7,6,6,4,5)[k]);mid=(h[j]+l[j])//2
        assert l[j]<mid<h[j]
        small=h[:j]+(mid,)+h[j+1:];large=l[:j]+(mid,)+l[j+1:]
        queue.extend([(l,small,d+1),(large,h,d+1)])
    assert n==2*sum(counts.values())-1
    return dict(area=str(area),open=False,unit=ONE,nodes=n,depth=last,counts=counts,seconds=perf_counter()-at)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('area',type=F,default=F(4,3),nargs='?');p.add_argument('--depth',type=int,default=80)
    p.add_argument('--cap',type=int,default=1000000);p.add_argument('--out',type=Path);p.add_argument('--symbolic',action='store_true')
    a=p.parse_args()
    if a.symbolic:symbolic()
    z=proof(a.area,a.depth,a.cap)
    if a.out:a.out.write_text(json.dumps(z)+'\n')
    print(z)

"""Bound the five successive squared lengths at a rank-five global competitor."""
import argparse,json
from math import isqrt,prod
from pathlib import Path

from flint import arb,ctx

DATA=Path(__file__).resolve().parent/'data'
D=1<<28
def up(n,d):return -((-n)//d)
def mul(a,b):return up(a*b,D)
def div(a,b):return up(a*D,b)
def lo(n,d):return n*D//d
def hi(n,d):return up(n*D,d)


def pair(p,l,y):
    # p is an upper first pivot, l a lower one, y an upper second pivot.
    if y>=l:return up(p+y,4)
    rad=isqrt((l-y)*D*D//l)
    return min(up(p+y,4),up(p*D,2*(D+rad)))


def caps(L,H):
    rv=[0]*5;out=[H[0]]
    for i in range(1,5):
        rv[i]=rv[i-1]+up(H[i-1],4)
        if i>=2:
            rv[i]=min(rv[i],rv[i-2]+pair(H[i-2],L[i-2],H[i-1]))
        out.append(H[i]+rv[i])
    return out


def contract(a,b,area_squared=(151**2,128**2)):
    # Directed integer endpoint arithmetic in linear pivot coordinates.
    a=list(a);b=list(b)
    for _ in range(3):
        for i in range(4):
            a[i+1]=max(a[i+1],3*a[i]//4);b[i]=min(b[i],up(4*b[i+1],3))
        if any(l>h for l,h in zip(a,b)):return None
        for mask,lower,upper in [(31,D,D),(3,lo(*area_squared),None),(7,lo(*area_squared),None)]:
            ids=[i for i in range(5) if mask>>i&1]
            low,high=prod(a[i] for i in ids),prod(b[i] for i in ids)
            den=D**(len(ids)-1)
            if high<lower*den or (upper is not None and low>upper*den):return None
            for i in ids:
                a[i]=max(a[i],lower*den*b[i]//high)
                if upper is not None:b[i]=min(b[i],up(upper*den*a[i],low))
        # These are exact Hermite constant powers for each projected suffix.
        for i,num,den in [(1,4,1),(2,2,1),(3,4,3)]:
            n=5-i;t=prod(a[:i]);target=num*D**5//(den*t)
            if a[i]**n>target:return None
            if b[i]**n>target:
                l,h=a[i],b[i]
                while l+1<h:
                    m=(l+h)//2
                    if m**n<=target:l=m
                    else:h=m
                b[i]=h
        if any(l>h for l,h in zip(a,b)):return None
    return a,b


def check(threshold=(16,9),specific=None,root=None,area_squared=(151**2,128**2)):
    # Initial bounds follow from p1<=11313/8000, p5<=32/39 and adjacent reduction.
    a=[lo(39,32),lo(117,128),lo(351,512),lo(1053,2048),lo(3159,8192)]
    b=[hi(11313,8000),hi(32*64,39*27),hi(32*16,39*9),hi(32*4,39*3),hi(32,39)]
    if root is not None:
        a,b=root
    stack=[(a,b,0)];nn=empty=closed=md=0;maxh=[0]*5
    targets=[threshold]*5 if specific is None else specific
    while stack:
        L,H,depth=stack.pop();nn+=1;md=max(md,depth)
        t=contract(L,H,area_squared)
        if t is None:empty+=1;continue
        L,H=t;v=caps(L,H)
        if all(h*den<num*D for h,(num,den) in zip(v,targets)):
            maxh=list(map(max,zip(maxh,v)));closed+=1;continue
        if depth>=62 or max(h-l for l,h in zip(L,H))<=1:
            return dict(unresolved=True,depth=depth,lo=[z/D for z in L],hi=[z/D for z in H],upper=[z/D for z in v])
        k=max(range(5),key=lambda j:H[j]-L[j]);assert H[k]-L[k]>1
        m=(H[k]+L[k])//2
        h=H.copy();h[k]=m;a=L.copy();a[k]=m
        stack.extend([(L,h,depth+1),(a,H,depth+1)])
    assert nn==2*(empty+closed)-1
    return dict(nodes=nn,empty=empty,closed=closed,maxdepth=md,upper=[v/D for v in maxh],thresholds=targets)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--den',type=int,default=9);p.add_argument('--num',type=int,default=16);p.add_argument('--detailed',action='store_true')
    t=p.parse_args();cut=[(283,200),(53,32),(111,64),(111,64),(16,9)] if t.detailed else None
    z=check((t.num,t.den),cut);print(z,flush=True)
    (DATA/('frame_lift_bounds_detailed.json' if t.detailed else 'frame_lift_bounds.json')).write_text(json.dumps(z)+'\n')

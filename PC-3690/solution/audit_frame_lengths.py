"""Independent outward replay of the lift bound on four pivots and the reciprocal fifth."""
from itertools import product
from pathlib import Path
import json

from flint import arb, ctx
import sympy as sp

from ambient import bounds
from frame_length_bounds import DATA


def replay(local=False):
    ctx.prec=112
    p,y,x=sp.symbols('p y x',positive=True)
    # Triangle with vertices (0,0),(sqrt(p),0),(x*sqrt(p),sqrt(y)).
    cy=(p*x**2+y-p*x)/(2*sp.sqrt(y))
    assert sp.factor(p/4+cy**2-(p+(y-p*x*(1-x))**2/y)/4)==0
    u=sp.symbols('u',positive=True)
    assert sp.factor((p/4+cy**2).subs({x:u,y:p*(1-u**2)})-p/(2*(1+u)))==0
    caps=[arb(283)/200,arb(53)/32,arb(111)/64,arb(111)/64,arb(16)/9]
    lower,upper=[39/32,.90,.68,.51],[1.4151,1.95,1.46,1.095]
    a=arb(39)/32; area2=(arb(151)/128)**2; ceiling=arb(11313)/8000
    dest=DATA/'frame_lift_bounds_audit.json'
    if local:
        a=arb(73)/64;area2=(arb(17)/16)**2;ceiling=arb(14523)/10000
        caps=[arb(1453)/1000,arb(53)/32,arb(7)/4,arb(29)/16,arb(11)/6]
        lower=[73/64,.85,.64,.48];upper=[1.453,2.09,1.57,1.18]
        assert all(arb(z)<=a*(arb(3)/4)**i for i,z in enumerate(lower))
        assert arb(upper[0])>ceiling
        assert all(arb(upper[i])>(arb(4)/3)**(4-i)/a for i in range(1,4))
        dest=DATA/'local_frames/arb_lift.json'
        dest.parent.mkdir(exist_ok=True)
    stack=[(lower,upper,0)];nodes=imp=hits=maxdepth=0
    # The range up to the first four pivots comes directly from p1 and p5 and adjacent reduction.
    while stack:
        l,h,d=stack.pop();nodes+=1;maxdepth=max(d,maxdepth)
        L=list(map(arb,l));U=list(map(arb,h))
        L.append(1/(U[0]*U[1]*U[2]*U[3]));U.append(1/(L[0]*L[1]*L[2]*L[3]))
        if L[0]>ceiling or L[4]>1/a or U[0]*U[1]<area2 or U[0]*U[1]*U[2]<area2:
            imp+=1;continue
        if any(4*U[i+1]<3*L[i] for i in range(4)):
            imp+=1;continue
        if any(L[i]**(5-i)*prod(L[:i])>z for i,z in [(1,4),(2,2),(3,arb(4)/3)]):
            imp+=1;continue
        # Pull implied coordinate upper bounds in once, unlike the integer fixed-point contractor.
        U[0]=min(U[0],ceiling);U[4]=min(U[4],1/a)
        for i,z in ((1,4),(2,2),(3,arb(4)/3)):
            U[i]=min(U[i],(arb(z)/prod(L[:i])).root(5-i))
        for i in (3,2,1,0):U[i]=min(U[i],4*U[i+1]/3)
        for i in (1,2,3,4):L[i]=max(L[i],3*L[i-1]/4)
        if any(x>y for x,y in zip(L,U)):imp+=1;continue
        single=[z/4 for z in U[:-1]]
        pair=[]
        for i in range(3):
            floor=(1-U[i+1]/L[i])
            rho=floor.sqrt() if floor>0 else arb(0)
            gap=L[i]*rho*(1-rho)
            # On [0,1/2], x(1-x) increases. p_i/4 remains as its own upper term.
            # y - p*x(1-x) is nonnegative by adjacent reduction.
            rate=gap/U[i+1]
            pair.append((U[i]+U[i+1]*(1-rate)**2)/4)
        cost=[arb(0),single[0],min(sum(single[:2]),pair[0]),
              min(sum(single[:3]),pair[0]+single[2],single[0]+pair[1]),
              min(sum(single),pair[0]+single[2]+single[3],single[0]+pair[1]+single[3],
                  single[0]+single[1]+pair[2],pair[0]+pair[2])]
        if all(U[i]+cost[i]<caps[i] for i in range(5)):
            hits+=1;continue
        assert d<50,(l,h)
        k=max(range(4),key=lambda j:(h[j]-l[j])/(j+4))
        m=(l[k]+h[k])*.5
        hl=h.copy();hl[k]=m;lr=l.copy();lr[k]=m
        stack.extend([(l,hl,d+1),(lr,h,d+1)])
    assert nodes==2*(imp+hits)-1
    z=dict(nodes=nodes,empty=imp,length_bounds=hits,maxdepth=maxdepth)
    dest.write_text(json.dumps(z)+'\n');print(z,flush=True)


def prod(x):
    z=arb(1)
    for y in x:z*=y
    return z


if __name__=='__main__':
    import argparse
    options=argparse.ArgumentParser()
    options.add_argument('--local',action='store_true')
    replay(local=options.parse_args().local)

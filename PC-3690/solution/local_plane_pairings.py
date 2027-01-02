"""Finite cut on pairings between Gauss bases of the two actual least planes."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
from pathlib import Path
import json

from flint import arb,ctx
import numpy as np

from ambient import bounds

OUT=Path(__file__).resolve().parent/'data/local_frames'
N=256
LMAX=Q(1831,1000)


def fq(x):
    return arb(x.numerator)/x.denominator


def gram_conditions():
    lo=fq(Q(73,64));hi=fq(Q(14523,10000))
    level=arb(2).sqrt()*fq(Q(199,100))**(arb(3)/8)
    assert level<fq(LMAX)
    b=max(arb(2).sqrt()/q.root(4)+q/4 for q in (lo,hi))
    height=arb(2).root(4)*lo**(-arb(5)/8)
    assert b<fq(Q(53,32)) and height<fq(Q(281,256))
    return dict(area_product_upper=bounds(level)[1],basis_squared_length_upper=bounds(b)[1],
                imaginary_height_upper=bounds(height)[1])


def trace_parts(B,x,y,z,w):
    a,b,c,d=B
    return [(a*y*w)**2,(y*(z*a-b))**2,(w*(x*a-c))**2,(x*z*a-x*b-z*c+d)**2]


def value(B,x,y,z,w):
    return sum(trace_parts(B,x,y,z,w))/(y*w)


def rational_witness(B,det):
    # Any witness here concerns just the two binary normalized shape and angle inequalities.
    shapes=[(Q(v,32),Q(k,64)) for v in range(17) for k in range(56,71)
            if Q(v,32)**2+Q(k,64)**2>=1]
    f=LMAX+Q(det*det,1)/LMAX
    # Use a coarser list for the initial selection, then check exact rational arithmetic.
    p=np.array(shapes,float);x,y=p[:,0,None],p[:,1,None];z,w=x.T,y.T
    V=value(B,x,y,z,w)
    m=int(np.argmin(V));i,j=divmod(m,len(p))
    args=(*shapes[i],*shapes[j]);v=value(B,*args)
    return None if v>=f else dict(shapes=list(map(str,args)),trace=str(v))


def distance_interval(a,b):
    if a<=0<=b:return 0
    return min(abs(a),abs(b))


def exclude(B,det):
    a,b,c,d=B
    C=LMAX+Q(det*det,1)/LMAX
    todo=[((0,128,220,281,0,128,220,281),0)]
    seen=geometric=trace=depth=0;least=None
    while todo:
        box,lev=todo.pop();seen+=1;depth=max(depth,lev)
        x,X,y,Y,z,Z,w,W=box
        if X*X+Y*Y<N*N or Z*Z+W*W<N*N:geometric+=1;continue
        def line(v,t,T,h):
            ends=[v*t-h*N,v*T-h*N];return distance_interval(min(ends),max(ends))
        v=[a*s*t-b*s*N-c*t*N+d*N*N for s,t in product((x,X),(z,Z))]
        num=(abs(a)*y*w)**2+(y*line(a,z,Z,b))**2+(w*line(a,x,X,c))**2+distance_interval(min(v),max(v))**2
        den=N**2*Y*W
        if C.denominator*num>C.numerator*den:
            trace+=1;r=Q(num,den)-C;least=r if least is None else min(least,r);continue
        ranges=[(X-x,0),(Y-y,2),(Z-z,4),(W-w,6)]
        length,i=max(ranges)
        if length<=1: return dict(open=list(box),nodes=seen)
        m=(box[i]+box[i+1])//2
        lo=list(box);hi=list(box);lo[i+1]=m;hi[i]=m
        todo.extend([(tuple(lo),lev+1),(tuple(hi),lev+1)])
    return dict(nodes=seen,geometry=geometric,trace=trace,depth=depth,margin=str(least))


def run():
    out=[];counts={}
    for B in product((-1,0,1),repeat=4):
        if next((v for v in B if v),1)<0:continue
        a,b,c,d=B;det=a*d-b*c
        cert=None
        if abs(det)>1:kind='determinant'
        else:
            cert=rational_witness(B,det)
            if cert is not None:kind='survives'
            else:
                cert=exclude(B,det)
                kind='open' if 'open' in cert else 'trace'
        counts[kind]=counts.get(kind,0)+1
        out.append(dict(B=list(B),det=det,kind=kind,record=cert))
    z=dict(constants=gram_conditions(),counts=counts,records=out)
    OUT.mkdir(exist_ok=True)
    (OUT/'plane_pairings.json').write_text(json.dumps(z,indent=2)+'\n')
    print(counts,[(v['B'],v['record']['nodes']) for v in out if v['kind'] in ('trace','open')],flush=True)


if __name__=='__main__':
    ctx.prec=160
    run()

"""Check the excluded two-plane positions using interval binary Gram matrices."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json

from flint import arb, arb_mat, ctx

DIR=Path(__file__).resolve().parent/'data/local_frames'


def number(q):
    v=Q(q)
    return arb(v.numerator)/v.denominator


def normal_inverse(x,y):
    return arb_mat([[(x*x+y*y)/y,-x/y],[-x/y,1/y]])


def check(B):
    M=arb_mat(2,2,B)
    bound=number('1831/1000')+M.det()**2/number('1831/1000')
    root=((Q(0),Q(1,2)),(Q(55,64),Q(281,256)))*2
    queue=[root]; nodes=0;geometric=0;analytic=0
    while queue:
        box=queue.pop();nodes+=1
        x,y,z,w=[number(lo).union(number(hi)) for lo,hi in box]
        if x*x+y*y<1 or z*z+w*w<1:
            geometric+=1;continue
        P=normal_inverse(x,y)*M*normal_inverse(z,w)*M.transpose()
        if P[0,0]+P[1,1]>bound:
            analytic+=1;continue
        # Split by the widest relative parameter, using exact rational endpoints.
        j=max(range(4),key=lambda i:(box[i][1]-box[i][0])*(2 if i%2 else 1))
        lo,hi=box[j];mid=(lo+hi)/2
        assert hi-lo>Q(1,16384) and nodes<1000000
        queue.append(box[:j]+((lo,mid),)+box[j+1:])
        queue.append(box[:j]+((mid,hi),)+box[j+1:])
    assert nodes==2*(geometric+analytic)-1
    return nodes


def main():
    doc=json.loads((DIR/'plane_pairings.json').read_text());records={}
    for r in doc['records']:
        k=tuple(r['B']);assert k not in records;records[k]=r
    declared=Counter();other=Counter();runs=[]
    for B in product(range(-1,2),repeat=4):
        k=tuple(-v for v in B) if next((t for t in B if t),1)<0 else B
        r=records[k];kind=r['kind'];a,b,c,d=k;det=a*d-b*c
        assert det==r['det']
        if B!=k:continue
        declared[kind]+=1;other[(kind,abs(det))]+=1
        if kind=='determinant':assert abs(det)>1;continue
        if kind=='trace':runs.append([list(k),check(list(k))]);continue
        assert kind=='survives'
        x,y,z,w=map(Q,r['record']['shapes'])
        assert 0<=x<=Q(1,2) and 0<=z<=Q(1,2) and x*x+y*y>=1 and z*z+w*w>=1
        assert Q(55,64)<=y<=Q(281,256) and Q(55,64)<=w<=Q(281,256)
        from sympy import Matrix as Mat
        X=Mat([[(x*x+y*y)/y,-x/y],[-x/y,1/y]])
        Y=Mat([[(z*z+w*w)/w,-z/w],[-z/w,1/w]])
        K=Mat([[a,b],[c,d]])
        tr=Q((X*K*Y*K.T).trace())
        assert tr==Q(r['record']['trace']) and tr<Q(1831,1000)+Q(1000*det*det,1831)
    assert len(records)==sum(declared.values())==41 and dict(declared)==doc['counts']
    z=dict(totals=dict(declared),independent_trees=runs,nodes=sum(v for _,v in runs),determinants={str(k):v for k,v in other.items()})
    (DIR/'plane_pairings_recheck.json').write_text(json.dumps(z,indent=2)+'\n')
    print(z['totals'],z['nodes'],flush=True)


if __name__=='__main__':
    ctx.prec=160
    main()

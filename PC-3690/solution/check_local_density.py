"""Independent exact traces, determinant Bernstein bounds and log-distance checks."""
import json
from fractions import Fraction
from itertools import combinations, product
from math import comb, inf, nextafter
from pathlib import Path

from flint import arb, ctx, fmpz_mat

OUT=Path(__file__).resolve().parent/'data/local_d_annuli'


def read(s):
    return json.loads((OUT/s).read_text())


def value(x):
    q=Fraction(x);return arb(q.numerator)/q.denominator


def up(x):
    return nextafter(float(x.upper()),inf)


def down(x):
    return nextafter(float(x.lower()),-inf)


def exact_classes():
    # Scale every vertex by six, including the first-row arrowhead family.
    signatures={}
    for diagonal in ([30,0,0,0,0],[-10,10,10,10,10]):
        ids=[(i,j) for i,j in combinations(range(5),2) if diagonal[i]+diagonal[j]>0]
        for signs in product((-1,1),repeat=len(ids)):
            M=fmpz_mat(5,5);co=lambda i,j: (diagonal[i]+diagonal[j])//2
            for i,d in enumerate(diagonal):M[i,i]=d
            for s,(i,j) in zip(signs,ids):M[i,j]=M[j,i]=s*co(i,j)
            traces=[];X=M
            for k in range(1,6):
                traces.append(int(sum(X[i,i] for i in range(5))));X=X*M
            signatures[tuple(traces)]=signatures.get(tuple(traces),0)+1
    r=arb(5).sqrt();t=arb(5)/3
    specs=[[-2*t,-t,2*t,2*t,2*t],
           [arb(5)*(1-r)/2,0,0,0,arb(5)*(1+r)/2],
           [t*(1-r),-t,0,2*t,t*(1+r)],
           [-t,0,0,0,4*t]]
    lookup={}
    for e in specs:
        key=tuple(int(sum((6*x)**k for x in e).unique_fmpz()) for k in range(1,6))
        assert key in signatures;lookup[key]=[arb(x) for x in e]
    assert set(lookup)==set(signatures)
    return list(lookup.values()),list(signatures.values())


def bernstein_det(a,e,L,U):
    # A product of five affine linear factors on [L,U] has Bernstein
    # ordinates equal to the average of products with k right factors.
    from itertools import combinations
    worst=None
    for k in range(6):
        terms=[]
        for S in combinations(range(5),k):
            z=arb(1)
            for j,x in enumerate(e):z*=a+x*(U if j in S else L)
            terms.append(z)
        r=(sum(terms)/comb(5,k)).lower()
        worst=r if worst is None else min(worst,r)
    return worst


def trial():
    spc,counts=exact_classes()
    rec=read('density_vertices.json');result=[]
    for row in rec['thresholds']:
        q=arb(row['tick'])/row['den'];R=value(row['radius'])
        T=value(row['t']);a=q/arb(8).root(5)
        # Bound tr(X) from tr(1/X) using the easy scalar ratio < 5/3 for x <= 3/4.
        u=arb(3)/4
        assert (-u).exp()+4*(u/4).exp()>5/a
        assert (u.exp()-1-u)<(arb(5)/3)*((-u).exp()-1+u)
        U=(1-a+(1/a-1)*5/3).upper()
        assert 0<T<U
        det=None;radius=arb(0)
        for e in spc:
            # Domain of the spectral convexity calculation and log det.
            assert min((a+U*x).lower() for x in e)>0 and max((a+U*x).upper() for x in e)<arb(1).exp()
            for h in range(12):
                v=bernstein_det(a,e,T+(U-T)*h/12,T+(U-T)*(h+1)/12)
                det=v if det is None else min(det,v)
            for k in range(257):
                # Evaluate endpoints of each spectral term on a rational
                # segment; use convexity for the entire sum on that segment.
                t=T*k/256
                radius=max(radius,sum((a+t*x).log()**2 for x in e).sqrt().upper())
        assert det>1 and radius<R
        result.append(dict(radius=row['radius'],q=row['tick'],den=row['den'],min_Bernstein=down(det),
                           maximum_distance=up(radius),max_t=up(U)))
    f=OUT/'density_replay.json';f.write_text(json.dumps(dict(vertex_counts=counts,records=result),indent=1)+'\n')
    print(result,flush=True)


if __name__=='__main__':
    ctx.prec=192;trial()

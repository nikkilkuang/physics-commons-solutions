"""Bound the shear derivative on the D4-section chamber in both orientations."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations
from pathlib import Path
import json

from flint import arb, ctx

from d4_local_fourier import OUT


def real(q):
    q = Q(q)
    return arb(q.numerator) / q.denominator


def upper(x):
    return x.upper()


def pack(rows):
    terms = []
    for i,row in enumerate(rows):
        for f in sorted(set(permutations(row['v']))):
            if f[3]:
                terms.append((i,f,2**(sum(t != 0 for t in f)-1)*f[3]))
    return terms


def coefficient_bounds(rows, p):
    r0 = arb(2).sqrt()
    bmin = 4*arb.pi()/real('1.63')**(arb(5)/2)
    bmax = 4*arb.pi()/real('1.46')**(arb(5)/2)
    j = next(i for i,row in enumerate(rows) if row['squared']==2)
    C0 = arb(rows[j]['coefficient'][p-2][0])
    C1 = arb(rows[j]['coefficient'][p-2][1])
    bounds = []
    for row in rows:
        R = arb(row['squared']).sqrt()
        if row['squared']==2:
            bounds.append(arb(1))
            continue
        c,d = map(arb,row['coefficient'][p-2])
        # K_{1/2} <= K_{p/2} <= K_{3/2}; apply to numerator and denominator.
        power = (R/r0)**(arb(p-1)/2)
        hi = d/C0 * power * (-bmin*(R-r0)).exp() * (1+1/(bmin*R))
        lo = c/C1 * power * (-bmax*(R-r0)).exp() / (1+1/(bmin*r0))
        bounds.append(lo.union(hi))
    return bounds


def outer_tail(p, root_lower, cutoff):
    assert p in (2,3) and cutoff>=7
    r0 = arb(2).sqrt()
    b = 4*arb.pi()/real('1.63')**(arb(5)/2)
    # Packing in the ternary intersection, or its lattice of area normals.
    packing = arb(32) if p==2 else arb(32)*16/9
    n = cutoff
    initial = ((2*n+3)**4 * arb(n+1)**2 / 2 * (2*packing/root_lower)
               * (arb(n+1)/r0)**(arb(p-1)/2) * (1+1/(b*n))
               * (-b*(n-r0)).exp())
    ratio = (-b).exp() * (arb(n+2)/(n+1))**7
    assert ratio<1
    return upper(initial/(1-ratio))


@lru_cache(maxsize=30000)
def cosine(k,a,b):
    return (arb.pi()*k*real(a).union(real(b))).cos()


@lru_cache(maxsize=30000)
def sin_ratio(k,a,b):
    # sin(k t)/sin(t) as a finite character sum, valid also at endpoints.
    assert k>0
    return sum((cosine(abs(h),a,b) for h in range(1-k,k,2)),arb(0))


def lower_test(box, rows, grouped, coeff, tail):
    intervals = dict()
    for i,f,m in grouped:
        prod = m*sin_ratio(f[3],*box[3])
        for j in range(3):
            prod *= cosine(f[j],*box[j])
        intervals[i] = intervals.get(i,arb(0))+prod
    terms = [c*intervals[i] for i,c in enumerate(coeff) if i in intervals and rows[i]['squared']!=2]
    root = next(v for i,v in intervals.items() if rows[i]['squared']==2)
    # On the chamber sum(theta_0,...,theta_2)<=theta_3<=pi.
    root_lo = root.lower().max(arb(2))
    return (root_lo+sum(terms,arb(0))-tail).lower()


def certify(p, inner=6):
    doc=json.loads((OUT/'shells_7.json').read_text())
    rows=doc['rows']
    terms=pack(rows)
    coeff=coefficient_bounds(rows,p)
    root = next(z for z in rows if z['squared']==2)
    outer = outer_tail(p,arb(root['coefficient'][p-2][0]),doc['radius'])
    loss = sum((coeff[i].upper()*m*f[3] for i,f,m in terms if rows[i]['squared']>inner),arb(0))
    active = [(i,f,m) for i,f,m in terms if rows[i]['squared']<=inner]
    # Normalize theta/pi to [0,1], so the physical shift is half this value.
    todo=[([(Q(0),Q(1))]*4,0)]
    done=vis=geometry=depth=0
    margin=arb(10)
    while todo:
        box,d=todo.pop()
        vis+=1
        depth=max(depth,d)
        if (any(box[j][0]>box[j+1][1] for j in range(3))
                or sum(A[0] for A in box[:3])>box[3][1]):
            geometry+=1
            continue
        lb = lower_test(box,rows,active,coeff,outer+loss)
        if lb>0:
            done+=1
            margin=margin.min(lb)
            continue
        if d>=44:raise ValueError((p,box,lb))
        j=max(range(4),key=lambda j:box[j][1]-box[j][0])
        a,b = box[j]
        c=(a+b)/2
        for v in [(a,c),(c,b)]:
            child=box[:]
            child[j]=v
            todo.append((child,d+1))
    assert vis==2*(done+geometry)-1
    return dict(rank=p,visits=vis,geometry=geometry,positive=done,depth=depth,
                lower=str(margin),outer_tail=str(outer),finite_omitted=str(loss),
                squared_inner=inner)


if __name__=='__main__':
    from argparse import ArgumentParser
    parser=ArgumentParser()
    parser.add_argument('--inner',type=int,default=6)
    opts=parser.parse_args()
    ctx.prec=160
    results=[]
    for p in (2,3):
        results.append(certify(p,opts.inner))
        print(results[-1],flush=True)
    (OUT/f'derivative_{opts.inner}.json').write_text(json.dumps(results,indent=2)+'\n')

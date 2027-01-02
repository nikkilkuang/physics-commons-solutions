"""Check exported affine norm bounds, trace contractions and corner decisions in Arb."""
from itertools import combinations, product
from fractions import Fraction
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from flint import arb, arb_mat, ctx, fmpq
import numpy as np

from pivot_chart import OUT


DOMAIN = OUT / '14_0_0_least'
BUILD = OUT.parents[2] / '.build'
AXES = list(combinations(range(5), 2))


def real(x):
    if isinstance(x, Fraction):
        return arb(fmpq(x.numerator, x.denominator))
    return arb(float(x))


def corners(lo, hi):
    """Exact vertices in pivot coordinates, allowing repeated active faces."""
    ends = list(zip(map(Fraction, lo[:5]), map(Fraction, hi[:5])))
    seen = set()
    for dep in range(5):
        for others in product(*[a for i,a in enumerate(ends) if i != dep]):
            point = list(others)
            p = Fraction(1)
            for a in others:
                p /= a
            if ends[dep][0] <= p <= ends[dep][1]:
                point.insert(dep, p)
                seen.add(tuple(point))
    assert seen
    return sorted(seen)


def unit_shears(coord):
    n = arb_mat(5, 5)
    for i in range(5):
        n[i,i] = 1
    for (i,j),v in zip(AXES,coord):
        n[i,j] = real(v)
    return n, n.inv().transpose()


def trace_extremum(lo, hi, generators, affine):
    pivots = corners(lo,hi)
    weight = [[real(x) for x in point] + [1/real(x) for x in point] for point in pivots]
    shifts = [sum(affine[i]*real(point[i]).log() for i in range(5)) for point in pivots]
    best, greatest, witness = -1.e100, arb(-1.e100), None
    columns = [arb_mat(x.tolist()) for x in generators]
    extents = list(zip(lo[5:],hi[5:]))
    for shear in product(*extents):
        rows = [n*m for n,m in zip(unit_shears(shear),columns)]
        coefficients = [sum(x[i,j]**2 for j in range(x.ncols())) for x in rows for i in range(5)]
        shear_shift = sum(real(v)*a for v,a in zip(shear,affine[5:]))
        for point,w,c in zip(pivots,weight,shifts):
            value = shear_shift+c+sum(a*b for a,b in zip(coefficients,w))
            greatest = greatest.max(value)
            mid = float(value.mid())
            if mid > best:
                best, witness = mid, (point, shear, value)
    assert witness is not None
    return greatest, witness, 1024*len(pivots)


def sample_points(lo, hi):
    # The vector inequalities also hold before imposing the determinant.
    for frac in (0, .25, .5, .75, 1):
        v = [real(a)+(real(b)-real(a))*(frac if j%3 else 1-frac)
             for j,(a,b) in enumerate(zip(lo,hi))]
        weights = v[:5]
        pair = unit_shears([float(x.mid()) for x in v[5:]])
        # Keep exactly the chosen binary64 shear in both computations.
        coords = [x.log() for x in weights]+[arb(float(x.mid())) for x in v[5:]]
        yield coords, weights, pair


def vector_tests(variables, probes):
    count = 0
    for side,z,lo,hi,negative,coeff in probes:
        column = arb_mat([[x] for x in z])
        for coords,weights,matrices,delta in variables:
            y = matrices[side]*column
            q = sum(y[i,0]**2*(1/weights[i] if side else weights[i]) for i in range(5))
            assert q >= lo and q <= hi
            model = negative+sum(c*t for c,t in zip(coeff,delta))
            assert model+q > 0
            count += 1
    return count


def collect():
    ctx.prec = 160
    source = np.loadtxt(DOMAIN/'global_pair_3_331.boxes',ndmin=2)
    with (DOMAIN/'input.txt').open() as fp:
        next(fp)
        boxes = [(0,np.fromstring(next(fp),sep=' '),np.fromstring(next(fp),sep=' '))]
    for level in sorted(set(source[:,0])):
        group=source[source[:,0]==level]
        row=group[len(group)//2]
        boxes.append((int(level),row[1:16],row[16:31]))
    rng=np.random.default_rng(369057)
    prepared=[]
    tests=[str(len(boxes))]
    vertices=0
    for i,(level,lo,hi) in enumerate(boxes):
        tests.append(' '.join(format(x,'.17g') for x in [*lo,*hi]))
        # Two neighboring cutoffs surround the Arb maximum on the entire box.
        gen=rng.integers(-4,5,(2,5,2))
        aff=rng.integers(-5,6,15).tolist()
        maximum, (p,shear,w), n=trace_extremum(lo,hi,gen,aff)
        vertices+=n
        point=[real(x) for x in p]+[real(x) for x in shear]
        threshold=float(w.lower())-2.e-8
        assert w>threshold
        certs=[float(maximum.lower())-1.e-7,float(maximum.upper())+1.e-7]
        assert maximum>certs[0] and maximum<certs[1]
        tests.append('2')
        gram=[(g@g.T).flatten().tolist() for g in gen]
        for z in certs:
            tests.append(' '.join(str(a) for a in [*gram[0],*gram[1],*aff,threshold,z]))
        prepared.append((point,level))
    with TemporaryDirectory(dir=BUILD/'scratch') as tmp:
        f=Path(tmp)/'probes'
        f.write_text('\n'.join(tests)+'\n')
        reply=subprocess.check_output([BUILD/'pivot/marked_arithmetic_witness',DOMAIN,f],text=True)
    checkrows=total=charged=0
    records=[]
    for lines in reply.strip().split('B ')[1:]:
        header,*rows=lines.splitlines()
        ident,*mid=header.split()
        i=int(ident)
        assert i==len(records)
        lo,hi=boxes[i][1:]
        mid=list(map(lambda x:arb(float(x)),mid))
        point,level=prepared[i]
        variables=[(coords,w,n,[a-b for a,b in zip(coords,mid)]) for coords,w,n in sample_points(lo,hi)]
        probes=[]
        for line in rows:
            label,*v=line.split()
            if label=='V':
                assert len(v)==24
                qlo,qhi,neg,*slopes=[arb(float(a)) for a in v[6:]]
                probes.append((int(v[0]),list(map(int,v[1:6])),qlo,qhi,neg,slopes))
            elif label=='T':
                j,ok,has=map(int,v[:3]); rest=[arb(float(x)) for x in v[3:]]
                assert ok and all(l<=x<=h for l,x,h in zip(rest[:15],point,rest[15:30]))
                if has:
                    assert has==1 and len(rest)==76
                    bound,*tail=rest[30:]
                    coord=[x.log() for x in point[:5]]+point[5:]
                    unit=[(x-l)/(h-l) if h!=l else arb(0) for x,l,h in zip(coord,tail[15:30],tail[30:])]
                    assert sum(a*x for a,x in zip(tail[:15],unit))>=bound
                    checkrows+=1
            else:
                assert label=='C'
                j,ordinary,blocked=map(int,v)
                assert ordinary==blocked==j
        c=vector_tests(variables,probes)
        charged+=len(probes);total+=c
        records.append(dict(level=level,vectors=len(probes),direct_norm_checks=c))
    result=dict(boxes=records,vector_rows=charged,direct_norm_checks=total,
                normalization_rows=checkrows,trace_contractions=2*len(records),
                corner_inequalities=vertices,paired_vertex_decisions=2*len(records))
    (DOMAIN/'arithmetic_audit.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result,flush=True)


if __name__=='__main__':
    collect()

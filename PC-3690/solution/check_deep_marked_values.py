"""Direct physical split sums on closed coordinate hulls of the deepest saved boxes."""
import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

from flint import arb, arb_mat, ctx
import numpy as np

from ambient import bounds, charges, chol, symm, wedge
from certify import CFP, PI, X2, X4, X5, XI2DER
from check_marked_forest import BOX
from check_three_directions import enclose
from kernel_table import FILE
from tail_bounds import split_upper
from validated_value import value_sum

DATA = Path(__file__).resolve().parent / 'data'
MARKED = DATA / 'marked_tree'
VERSIONS = {'Wilson': (78, '26.231529092'), 'E3': (62, '68.831070127')}


def matrices(lo, hi):
    """Build both physical Gram intervals directly from the triangular coordinates."""
    x = [arb(float(l)).union(arb(float(h))) for l, h in zip(lo, hi, strict=True)]
    ident = arb_mat(np.eye(5, dtype=int).tolist())
    shear = arb_mat(5, 5)
    pivots, reciprocal = arb_mat(5, 5), arb_mat(5, 5)
    k = 5
    for i in range(5):
        pivots[i, i] = x[i]
        reciprocal[i, i] = 1 / x[i]
        for j in range(i + 1, 5):
            shear[i, j] = x[k]
            k += 1
    n = ident + shear
    inv = ident
    for _ in range(4):
        inv = ident - shear * inv
    return symm(n.transpose() * pivots * n), symm(inv * reciprocal * inv.transpose())


def relative_enclosures(lo,hi):
    """Relative bounds from the shear perturbation in the central pivot frame."""
    c=(lo+hi)/2
    central=matrices(c,c)
    ident=arb_mat(np.eye(5,dtype=int).tolist());u=arb_mat(5,5);du=arb_mat(5,5)
    k=5
    for i in range(5):
        for j in range(i+1,5):
            u[i,j]=arb(float(c[k]))
            du[i,j]=arb(float(lo[k])).union(arb(float(hi[k])))-u[i,j];k+=1
    inv=ident
    for _ in range(4):inv=ident-u*inv
    piv=[arb(float(y)) for y in c[:5]]
    err=du*inv
    norm=sum((abs(err[i,j]).upper()**2*piv[i]/piv[j] for i in range(5) for j in range(5)),arb(0)).sqrt().upper()
    assert norm<1
    lower=min((arb(float(a))/b).lower() for a,b in zip(lo[:5],piv,strict=True))*(1-norm)**2
    upper=max((arb(float(a))/b).upper() for a,b in zip(hi[:5],piv,strict=True))*(1+norm)**2
    assert lower>0
    return [(central[0],lower,upper),(central[1],1/upper,1/lower)]


def calculate(lo, hi, vc=11, rc=5., relative=False):
    table = np.load(FILE, mmap_mode='r')
    grams = matrices(lo, hi)
    # A wide entrywise hull can fail interval Cholesky at the zero lower matrix.
    # Refine it before seeking a positive rational lower form for enumeration.
    comparison=relative_enclosures(lo,hi) if relative else None
    if comparison is None:
        try:
            for gram in grams:
                chol(gram)
        except ValueError:
            return None
    one = [-arb(1)/5 - CFP for _ in range(2)]
    three = [-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER for _ in range(2)]
    moments = [arb(0), arb(0)]
    counts = []
    for side, g in enumerate(grams):
        lower_gram=g if comparison is None else comparison[side][1].lower()*comparison[side][0]
        for rank, (z, w) in enumerate(charges(lower_gram, vc, rc), 1):
            assert int(w.max())*len(w) < 2**50 and int(abs(z).max()) < 2**24
            l, h = enclose(g if rank == 1 else wedge(g), z)
            if comparison is not None:
                center,bottom,top=comparison[side]
                low,high=enclose(center if rank==1 else wedge(center),z)
                assert np.all(low>0)
                l=np.maximum(l,np.nextafter(low*bounds(bottom**rank)[0],-np.inf))
                h=np.minimum(h,np.nextafter(high*bounds(top**rank)[1],np.inf))
                assert np.all(l<=h)
            if l.min() <= .125:
                return None
            levels = np.frexp(l)[1] - 1
            moments[rank-1] += sum(arb(int(w[levels == j].sum()))*arb(2)**(-3*int(j))/6
                                   for j in np.unique(levels))
            counts.append(int(w.sum()) // 6)
            assert int(w.sum()) % 6 == 0
            kinds = (0, 1, 2, 3) if rank == 1 else (4, 5)
            vals = value_sum(table, l, h, w, np.array(kinds, dtype=int))
            f = {k: arb(float(a)).union(arb(float(b)))/6 for k, (a,b) in zip(kinds, vals)}
            for o in range(2):
                reciprocal = side ^ o
                if rank == 1:
                    one[o] += f[0 if reciprocal else 3]
                    three[o] += f[2]-f[1]/4 if reciprocal else f[1]-f[2]/4
                else:
                    three[o] += f[4+reciprocal]
    v, p = split_upper(*moments, vc, rc)
    out = []
    for a, b in zip(one, three):
        e1 = (a + arb(0, v.upper()))/X5
        e3 = (b + arb(0, (5*v/4+p).upper()))/(X4*X5)
        out.append({'E3':bounds(e3),'Wilson':bounds(arb(5).zeta()*(e1+PI*e3/15))})
    return out, counts


def inputs(obj):
    depth, _ = VERSIONS[obj]
    d = MARKED if obj == 'Wilson' else MARKED/'third'
    index = d/'continuation/joined_records.json'
    ids, squares = [], []
    for rel, fingerprint in json.loads(index.read_text()):
        record = MARKED/rel
        assert sha256(record.read_bytes()).hexdigest() == fingerprint
        if not json.loads(record.read_text())['open']:
            continue
        front = record.with_suffix('.bin')
        raw = front.read_bytes()
        assert sha256(raw).hexdigest() == json.loads(record.read_text())['frontier_sha256']
        for i, row in enumerate(np.frombuffer(raw, dtype=BOX)):
            if row['depth'] >= depth:
                ids.append([rel, i, int(row['depth'])])
                squares.append([row['lo'], row['hi']])
    return ids, np.array(squares), sha256(index.read_bytes()).hexdigest()


def run(obj):
    ctx.prec = 152
    ids, boxes, fingerprint = inputs(obj)
    terminal = []
    threshold = arb(VERSIONS[obj][1])
    def test(group, lo, hi, suffix=''):
        span = hi-lo
        ready = max(span) <= .045 or len(group) == 1
        z = calculate(lo,hi,relative=(obj=='E3')) if ready else None
        if z and all(arb(row[obj][0]) > threshold for row in z[0]):
            if obj=='E3': print('accepted',len(group),suffix,z[0][0][obj][0],z[0][1][obj][0],flush=True)
            terminal.append(dict(ids=group.tolist(),suffix=suffix,lo=lo.tolist(),hi=hi.tolist(),
                                 values=z[0],counts=z[1]))
            return
        if len(group) > 1:
            med = boxes[group].mean(axis=1)
            axis = int(np.argmax(np.ptp(med,axis=0)))
            order = group[np.argsort(med[:,axis],kind='stable')]
            for part in np.array_split(order,2):
                test(part,boxes[part,0].min(0),boxes[part,1].max(0))
        else:
            assert len(suffix)<20,(ids[group[0]],suffix,z,span)
            j = int(np.argmax(span))
            m = (lo[j]+hi[j])*.5
            assert lo[j]<m<hi[j]
            upper=hi.copy();upper[j]=m
            lower=lo.copy();lower[j]=m
            test(group,lo,upper,suffix+'0')
            test(group,lower,hi,suffix+'1')
    test(np.arange(len(ids)),boxes[:,0].min(0),boxes[:,1].max(0))
    out = dict(objective=obj,depth=VERSIONS[obj][0],forest_sha256=fingerprint,boxes=ids,
               tests=terminal,cutoffs=[11,5.],lower=min(v[obj][0] for r in terminal for v in r['values']))
    (MARKED/f'deep_{obj}.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    print(obj,len(ids),len(terminal),out['lower'],flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('objectives',choices=tuple(VERSIONS),nargs='+')
    for objective in parser.parse_args().objectives:
        run(objective)

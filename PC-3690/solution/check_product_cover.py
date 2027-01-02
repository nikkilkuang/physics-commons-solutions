"""Independent rational vertex clipping and outward nonlinear witness replay."""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
import json
from pathlib import Path

from flint import arb, ctx, fmpq as Q, fmpq_mat, fmpz_mat

from dual_peak import a_vertices, d_vertices
from product_geometry import PAIRS, FACETS, bases, centers, sign_classes
from flat_support import DATA

CAP = Q(11313,8000)
I = fmpq_mat([[int(i==j) for j in range(5)] for i in range(5)])
K = fmpq_mat([[int(i==j) if i<5 else -1 for j in range(5)] for i in range(6)])


def diag(u):
    return fmpq_mat([[v if i==j else Q(0) for j in range(len(u))] for i,v in enumerate(u)])


def trace(m):
    return sum((m[i,i] for i in range(m.nrows())),Q(0))


class Poly:
    def __init__(self, vertices, forms, rhs):
        self.v, self.forms, self.rhs = tuple(vertices), tuple(forms), tuple(rhs)

    def cut(self, j, x, side):
        delta = [side*(v[j]-x) for v in self.v]
        if max(delta) <= 0:
            return self
        assert min(delta) <= 0
        V = {v for v,z in zip(self.v,delta) if z<=0}
        active = [tuple(k for k,(a,b) in enumerate(zip(self.forms,self.rhs))
                        if sum(a[i]*v[i] for i in range(10) if a[i])==b) for v in self.v]
        for i,z in enumerate(delta):
            if z>=0:
                continue
            for k,t in enumerate(delta):
                if t<=0:
                    continue
                indices = tuple(sorted(set(active[i]).intersection(active[k])))
                if len(indices)<9:
                    continue
                rows = tuple(self.forms[l] for l in indices)
                if rank(rows)<9:
                    continue
                V.add(tuple((t*a-z*b)/(t-z) for a,b in zip(self.v[i],self.v[k])))
        form = tuple(side*int(i==j) for i in range(10))
        return Poly(sorted(V),self.forms+(form,),self.rhs+(side*x,))


@lru_cache(maxsize=20000)
def rank(rows):
    return fmpz_mat(rows).rank()


def simplex_halves(vertices,i,j):
    assert i!=j and 0<=i<len(vertices) and 0<=j<len(vertices)
    middle = tuple((a+b)/2 for a,b in zip(vertices[i],vertices[j]))
    return [tuple(middle if k==i else v for k,v in enumerate(vertices)),
            tuple(middle if k==j else v for k,v in enumerate(vertices))]


def vertex_lists(chart,index,p):
    n = 5 if chart=='D' else 10
    d = tuple(tuple(n*(2-p)/p if j==i else Q(0) for j in range(n)) for i in range(-1,n))
    if chart=='Aext':
        assert index==-1
        rows,_ = a_vertices()
        return tuple(tuple(Q(str(v)) for v in row) for row in rows),d
    starts = set()
    for s in product((-1,1),repeat=5):
        starts.add(tuple(Q(s[i]*s[j],4) for i,j in PAIRS))
        for t in combinations(range(5),3):
            starts.add(tuple(Q(s[i]*s[j],2) if i in t and j in t else Q(0) for i,j in PAIRS))
    assert len(starts)==56
    poly = Poly(sorted(starts),FACETS,[Q(1,2)]*16)
    for j,s in enumerate(sign_classes()[index][0]):
        poly = poly.cut(j,Q(0),-s)
    return poly,d


@lru_cache(maxsize=12000)
def exact_vertex(chart,m,d):
    if chart=='D':
        V = diag(tuple(1+t for t in d))
        for (i,j),y in zip(PAIRS,m):
            V[i,j] = V[j,i] = (1+sum(d))*y
    else:
        # Unrestricted six-coordinate matrix is compressed by K at the end.
        T = diag(m)*(1+sum(d)) - diag([Q(3,4)*sum(d)]*6)
        triple_sets = [t for t in combinations(range(6),3) if 0 in t]
        for t,val in zip(triple_sets,d):
            v = fmpq_mat([[Q(1 if i in t else -1,2)] for i in range(6)])
            T += v*v.transpose()*(val/2)
        V = K.transpose()*T*K
    for i in range(1,6):
        assert fmpq_mat([[V[a,b] for b in range(i)] for a in range(i)]).det()>0
    return V,V.inv(),V.det()


@lru_cache(maxsize=4096)
def decode(chart,p,args):
    kind = args[0]
    if kind in ('vector','dual'):
        coeff = args[1]
        assert len(coeff)==5 and any(coeff) and all(type(x) is int for x in coeff)
        B = bases(chart)[kind=='dual']
        w = B*fmpq_mat([[v] for v in coeff])
        C = w*w.transpose()
        return kind,C
    if kind=='away':
        C,R = centers(chart)[args[1]]
        return kind,C,C.inv(),(5+R*R/2)**2
    if kind=='det_lower':
        side = args[1]
        assert side in (0,1)
        Z = fmpq_mat(args[2])/2**20
        assert Z==Z.transpose()
        for i in range(1,6):
            assert fmpq_mat([[Z[k,j] for k in range(i)] for j in range(i)]).det()>0
        lower = (p/CAP)**5/4 if side else 4/CAP**5
        return kind,side,Z,5*arb(lower*Z.det()).root(5)
    if kind=='shape':
        assert chart=='D'
        mu = arb(4).root(5)
        return kind,arb(CAP)/mu,mu/arb(p/CAP)
    assert kind=='volume'
    return kind,arb(4).root(5)/arb(p/CAP)


def nested_tuple(v):
    return tuple(map(nested_tuple,v)) if isinstance(v,list) else v


def ordinate(V,S,determinant,entry,p):
    kind = entry[0]
    if kind=='vector':
        return trace(entry[1]*V)-1
    if kind=='dual':
        return 1/p-1/trace(entry[1]*S)
    if kind=='away':
        _,C,Ci,r = entry
        return trace(Ci*V)-r/trace(C*S)
    if kind=='shape':
        return entry[1]*arb(trace(V))+entry[2]*arb(trace(S))-arb(Q(267,25))
    if kind=='det_lower':
        return arb(trace(entry[2]*(S if entry[1] else V)))-entry[3]
    assert kind=='volume'
    return entry[1]-arb(determinant).root(5)


def replay(file):
    rec = json.loads(file.read_text())
    chart = rec['chart']
    index = rec['index']
    p = Q(rec['floor'])
    assert Q(rec['cap'])==CAP and chart in ('D','Aext') and 0<p<2
    stats = Counter()
    tested = Counter()
    largest = -float('inf')
    least_volume = Q(100)
    def visit(cell,m,d):
        nonlocal largest,least_volume
        if 'split' in cell:
            kind,j,v = cell['split']
            children = cell['children']
            assert len(children)==2
            if kind=='coordinate':
                assert chart=='D' and 0<=j<10
                x = Q(v)
                assert min(row[j] for row in m.v)<x<max(row[j] for row in m.v)
                left,right = [m.cut(j,x,side) for side in (1,-1)]
                visit(children[0],left,d)
                visit(children[1],right,d)
            elif kind=='d':
                for child,dd in zip(children,simplex_halves(d,j,v)):
                    visit(child,m,dd)
            else:
                assert chart=='Aext' and kind=='m'
                for child,mm in zip(children,simplex_halves(m,j,v)):
                    visit(child,mm,d)
            return
        assert 'w' in cell and cell['w']
        entries = []
        for weight,args in cell['w']:
            assert type(weight) is int and weight>0
            entries.append((weight,decode(chart,p,nested_tuple(args))))
            tested[args[0]] += 1
        total = sum(w for w,_ in entries)
        stats['leaves'] += 1
        stats['multipliers'] += len(entries)
        for a in (m.v if chart=='D' else m):
            for b in d:
                V,S,determinant = exact_vertex(chart,a,b)
                val = sum((w*arb(ordinate(V,S,determinant,row,p)) for w,row in entries),arb(0))
                assert val<0,(file,cell,val)
                largest = max(largest,float((val/total).upper()))
                least_volume = min(least_volume,determinant)
                stats['vertex_inequalities'] += 1
    visit(rec['tree'],*vertex_lists(chart,index,p))
    assert stats['leaves']==rec['counts']['closed'] and not rec['counts'].get('open',0)
    return dict(chart=chart,index=index,floor=str(p),**stats,rows=dict(tested),
                largest_normalized_upper=largest,least_vertex_determinant=str(least_volume))


if __name__=='__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('folder',type=Path)
    ap.add_argument('--jobs',type=int,default=1)
    ap.add_argument('--out',type=Path)
    args = ap.parse_args()
    ctx.prec = 168
    d_vertices()
    files = sorted(args.folder.glob('*.json'))
    from concurrent.futures import ProcessPoolExecutor
    result = []
    with ProcessPoolExecutor(args.jobs) as pool:
        for row in pool.map(replay,files):
            result.append(row)
            print(row['chart'],row['index'],row['leaves'],row['vertex_inequalities'],row['largest_normalized_upper'],flush=True)
    assert sorted((z['chart'],z['index']) for z in result)==[('Aext',-1)]+[('D',i) for i in range(7)]
    assert len({z['floor'] for z in result})==1
    if args.out:
        args.out.write_text(json.dumps(result,indent=2)+'\n')

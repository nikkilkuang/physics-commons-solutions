"""Check terminal-generation reflection inputs with exterior-norm physical supports."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from hashlib import file_digest
from itertools import combinations, product
import json
from pathlib import Path

import numpy as np
from flint import arb, ctx, fmpq, fmpq_mat, fmpz_mat

from ambient import bounds
from audit_deep_marked_values import labels
from audit_hessian_displacement import analytic
from ewald import compound
from stationary_blocks import dgram

DATA=Path(__file__).resolve().parent/'data'
P=DATA/'pivot_charts'
OUT=P/'deep_physical'
EDGES=list(combinations(range(4),2))
PAIRS=list(combinations(range(5),2))
UNIT=1<<32
GRID=1<<25
KNOT=128
NAMES=('E3','Wilson')


def saved(file):
    return json.loads(Path(file).read_text())


def sha(file):
    with Path(file).open('rb') as f:
        return file_digest(f,'sha256').hexdigest()


def rational(x):
    a,b=float(x).as_integer_ratio()
    return fmpq(a,b)


def aa(x):
    return arb(int(x.p))/int(x.q)


def upper(x):
    return int(x.upper().ceil().unique_fmpz())


def lower(x):
    return int(x.lower().floor().unique_fmpz())


def minor2(m):
    return fmpq_mat([[m[i,a]*m[j,b]-m[i,b]*m[j,a] for a,b in PAIRS] for i,j in PAIRS])


def transform(piv,shears):
    n=fmpq_mat(np.eye(5,dtype=int).tolist())
    for (i,j),v in zip(EDGES,shears,strict=True):
        n[i,j]=v
    return n if piv==0 else n.inv().transpose()


@lru_cache(2)
def physical(name):
    return analytic(name)


@lru_cache(100000)
def tangent(slot,knot,name):
    p=1+slot//2;side=slot%2
    v=arb(knot)/KNOT
    scale=arb(4).root(5)**(-1 if side==0 else 1)/(4 if side else 1)
    x=arb.pi()*v if p==1 else 2*arb.pi()*v.sqrt()
    result=arb(0);negative_slope=arb(0)
    for (_,j),a in physical(name)[1][slot].items():
        g=x.gamma_upper(arb(j))/x**arb(j)
        g1=(j*g+(-x).exp())/x
        if p==1:
            result+=a*g
            negative_slope+=a*arb.pi()*g1
        else:
            result+=a*g/v.sqrt()
            negative_slope+=a*(g+x*g1)/(2*v**arb('1.5'))
    assert negative_slope>0
    return lower(UNIT*(result+v*negative_slope)),upper(UNIT*negative_slope*scale**p)


@lru_cache(16)
def basis(j):
    raw=saved(DATA/'real_factors_10.json')[0]
    assert raw['groups']==[[0,1,2,3],[4]]
    b=fmpq_mat(raw['orbit'][j])
    assert abs(b.det())==2
    return b


def proposals(chart,lo,hi):
    b=basis(chart);m=(lo+hi)/2
    n=np.eye(5);n[tuple(np.array(EDGES).T)]=m[5:]
    B=np.asarray(b.tolist(),float)
    h=n@B
    h=(h.T@(m[:5,None]*h))*4**(-.2)
    return b,h,[(g,labels(g)) for g in (h,np.linalg.inv(h))]


def tensors(chart,lo,hi,reference=None):
    b,h,proposed=proposals(chart,lo,hi)
    matrices={name:[None]*4 for name in NAMES}
    constant={name:lower(physical(name)[0]*UNIT) for name in NAMES}
    for side,(g,packet) in enumerate(proposed):
        changed=b if not side else 2*b.inv().transpose()
        for p,(z,mass) in enumerate(packet,1):
            slot=2*(p-1)+side
            t=changed if p==1 else minor2(changed)
            assert all(v.q==1 for row in t.tolist() for v in row)
            t=np.array([[int(v.p) for v in row] for row in t.tolist()],np.int64)
            y=z@t.T
            assert int(abs(z).max())*len(t)*int(abs(t).max())<2**40
            metric = reference[slot] if reference is not None else (g if p==1 else compound(g))
            q=np.sum((z@metric)*z,axis=1)
            knots=np.maximum(KNOT,np.rint(KNOT*q).astype(np.int64))
            keys,inv=np.unique(knots,return_inverse=True)
            for name in NAMES:
                tab=np.array([tangent(slot,int(k),name) for k in keys],np.int64)[inv]
                total=int(mass.sum())
                assert total*max(int(abs(tab[:,0]).max()),int(tab[:,1].max())*int(abs(y).max())**2)<2**61
                constant[name]+=int(mass@tab[:,0])
                X=y.T@((mass*tab[:,1])[:,None]*y)
                matrices[name][slot]=fmpz_mat(X.tolist())
    return matrices,constant,h


def vertices(lo,hi):
    a=list(map(rational,lo[:5]));b=list(map(rational,hi[:5]));result=set()
    for free in range(5):
        axes=[j for j in range(5) if j!=free]
        for chosen in product(*[(a[j],b[j]) for j in axes]):
            v=[fmpq(1)]*5
            t=fmpq(1)
            for j,k in zip(axes,chosen):
                v[j]=k;t*=k
            v[free]=1/t
            if a[free]<=v[free]<=b[free]:
                result.add(tuple(v))
    return sorted(result)


def powers(v):
    d=list(v);e=[1/t for t in v]
    return d+e+[d[i]*d[j] for i,j in PAIRS]+[e[i]*e[j] for i,j in PAIRS]


@lru_cache(30000)
def corners(shears):
    a=transform(0,shears);b=a.inv().transpose()
    return a,b,minor2(a),minor2(b)


def exact_extrema(lo,hi,matrices):
    v=vertices(lo,hi)
    if not v:return None
    w=fmpz_mat([[int((t*GRID).ceil()) for t in powers(q)] for q in v]).transpose()
    rows={n:[] for n in matrices}
    for shear in product(*zip(map(rational,lo[5:]),map(rational,hi[5:]),strict=True)):
        n=corners(shear)
        for name,M in matrices.items():
            row=[]
            for t,x in zip(n,M,strict=True):
                if x is None:
                    row.extend([0]*t.nrows());continue
                y=t*x*t.transpose()
                z=[int(y[i,i].ceil()) for i in range(y.nrows())]
                assert min(z)>=0
                row+=z
            rows[name].append(row)
    return {key:int(max((fmpz_mat(ar)*w).entries())) for key,ar in rows.items()}


@lru_cache(16)
def centers(chart):
    b=basis(chart)
    root=fmpq_mat([[int(v) for v in r] for r in dgram().tolist()])
    store={}
    hroot=arb(4).root(5)
    for row in saved(P/f'10_0_{chart}_all_cert/centers.json'):
        c=fmpq_mat(row['raw']);u=fmpq_mat(row['basis']);dual=row['dual']
        assert abs(u.det())==1 and u.transpose()*c*u==root
        c0=np.asarray(c.tolist(),float)*4**(-.2)
        if dual:c0=np.linalg.inv(c0)
        mats=[]
        for s in (0,1):
            z=b if not s else b.inv().transpose()
            mult=hroot**((1 if s==dual else -1)-(1-2*s))
            # Round only the positive scalar up, retaining exact PSD.
            high=upper(UNIT*mult)/fmpq(UNIT)
            mats.append(UNIT*high*z*(c.inv() if s==dual else c)*z.transpose())
        key=(dual,tuple(int(x.p) for x in c.entries()))
        store[key]=(c0,mats+[None,None])
    return store


def lower_margins(chart,lo,hi):
    m,c,h=tensors(chart,lo,hi)
    inv=np.linalg.inv(h)
    near=sorted(centers(chart).items(),key=lambda t:np.trace(np.linalg.solve(t[1][0],h))+np.trace(inv@t[1][0]))[:2]
    for i,(_,(_,mat)) in enumerate(near):
        m[f'center{i}']=mat
    mx=exact_extrema(lo,hi,m)
    if mx is None:return 'determinant',[]
    trace=6+(arb(119)/25)/(arb(3)/(10*arb(2).sqrt())).cosh()
    for k in range(len(near)):
        if arb(mx[f'center{k}'])/(GRID*UNIT)<trace:
            return 'center',[k,near[k][0][0],list(near[k][0][1]),mx[f'center{k}']]
    levels=[arb('68.831070127')+arb(10773)/80000,arb('26.231529092')+arb(4023)/80000]
    lowest=[(arb(c[name])-arb(mx[name])/GRID)/UNIT for name in NAMES]
    if all(a>b for a,b in zip(lowest,levels)):
        return 'energy',[bounds(t)[0] for t in lowest]
    return 'open',[bounds(t)[0] for t in lowest]


def inputs():
    r=[]
    for entry in saved(P/'census_10_300.json')['closed']:
        j=entry['chart'];records={}
        for path in entry['files']:
            f=Path(path);rec=saved(f)
            if rec['open']:
                records[str(f.with_suffix('.bin'))]=(rec['command'][4],rec['open'])
        if not records:continue
        def generation(k):
            d=0;traced=set()
            while k!='ROOT':
                assert k not in traced;traced.add(k);k=records[k][0];d+=1
            return d
        depth=max(map(generation,records))
        for k,(_,n) in sorted(records.items()):
            if generation(k)!=depth:continue
            f=Path(k);boxes=np.fromfile(f,dtype='<f8').reshape(-1,2,11)
            assert len(boxes)==n and n>0
            signature=sha(f)
            for idx,(lo,hi) in enumerate(boxes):
                r.append((j,depth,str(f.relative_to(P)),signature,idx,lo,hi))
    return r


def verify(job,level):
    chart,depth,src,sig,row,lo,hi=job
    leaves=[]
    def visit(key,l,h):
        tag,v=lower_margins(chart,l,h)
        if tag!='open' or len(key)==level:
            leaves.append([key,tag,v]);return
        scale=np.r_[(h[:5]-l[:5])/l[:5],h[5:]-l[5:]]
        axis=int(np.argmax(scale));mid=(l[axis]+h[axis])/2
        assert l[axis]<mid<h[axis]
        a=h.copy();a[axis]=mid;b=l.copy();b[axis]=mid
        visit(key+'0',l,a);visit(key+'1',b,h)
    visit('',lo,hi)
    return dict(chart=chart,generation=depth,file=src,source_sha256=sig,row=row,leaves=leaves)


def main():
    p=ArgumentParser();p.add_argument('--level',type=int,default=0)
    p.add_argument('--pilot',type=int,default=0);p.add_argument('--indices',type=int,nargs='*')
    args=p.parse_args();ctx.prec=148;OUT.mkdir(exist_ok=True)
    rows=inputs();indices=list(range(len(rows))) if args.indices is None else args.indices
    if args.pilot:indices=np.linspace(0,len(rows)-1,args.pilot,dtype=int)
    for i in indices:
        dest=OUT/f'box_{i:03d}.json';z=saved(dest) if dest.exists() else {}
        if not z or (any(t[1]=='open' for t in z['leaves']) and args.level>z['level']):
            z=verify(rows[i],args.level);z['level']=args.level
            tmp=dest.with_suffix('.new');tmp.write_text(json.dumps(z,separators=(',',':'))+'\n');tmp.replace(dest)
        print(i,z['chart'],dict(Counter(t[1] for t in z['leaves'])),z['leaves'][0][2][:2],flush=True)


if __name__=='__main__':
    main()

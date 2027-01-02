"""Construct and replay integral incidences of the dimension-three critical points."""
import argparse
from collections import Counter
from functools import lru_cache
import json
from pathlib import Path

from flint import arb, arb_mat, ctx
import numpy as np
import sympy as sy

from ambient import bounds,inertia
from critical_three_certificates import chart_roots,coordinate,inside,read,reduced
from critical_three_cover import OUT,jobs,key,setup
from ewald import lattice_vectors
from flat_support import DATA
from lines import ball
from optimize import integer_reduce
from plane_hessians import surdball
from stratum_orbits import locus,overlaps,read_points


def source_spec(point):
    ref=point['ref']
    if isinstance(ref[0],int):return locus(ref[0],ref[1])
    return coordinate(*ref[:3])


def metric(point,u=None):
    ref=point['ref'];x=source_spec(point)
    if not isinstance(ref[0],int):return x.metric(point['box'],u)
    ds=sy.simplify(sum(x.components,sy.zeros(5)).det())
    assert ds.is_Rational and ds>0
    scale=1/ball(ds).root(5)
    out=arb_mat(5,5)
    for A,w in zip(x.components,x.scales(point['box'])):
        B=A if u is None else u.T*A*u
        m=arb_mat([[surdball(z,x.d) for z in row] for row in B.tolist()])
        out+=m*(scale*w)
    return out


@lru_cache(1024)
def small_metric(reference,packed):
    h=metric(dict(ref=list(reference),box=json.loads(packed)))
    m=np.array([[float(h[i,j].mid()) for j in range(5)] for i in range(5)])
    a,u=integer_reduce(m)
    assert abs(sy.Matrix(u).det())==1
    return a,sy.Matrix(u)


def bases(p,q):
    a,u=small_metric(tuple(p['ref']),json.dumps(p['box']))
    b,v=small_metric(tuple(q['ref']),json.dumps(q['box']))
    vv=lattice_vectors(np.linalg.cholesky(a).T,np.sqrt(np.diag(b).max()+.002))
    vv=np.vstack([vv,-vv]);G=vv@a@vv.T
    choices=[np.flatnonzero(abs(np.diag(G)-t)<.0004) for t in np.diag(b)]
    def visit(old):
        j=len(old)
        if j==5:
            W=sy.Matrix(vv[list(old)].T);det=W.det()
            if abs(det)==1:
                z=u*W*v.inv();yield z*z.det()
            return
        for k in choices[j]:
            if all(abs(G[k,h]-b[i,j])<.0004 for i,h in enumerate(old)):
                yield from visit(old+[int(k)])
    yield from visit([])


def exact(p,q,U):
    if U.det()!=1 or not all(z.is_Integer for z in U):return None
    s=source_spec(p);t=source_spec(q)
    assert not isinstance(q['ref'][0],int)
    basis=s.basis if isinstance(p['ref'][0],int) else s.matrices
    if not t.contains([U.T*z*U for z in basis]):return None
    par=t.pars(metric(p,U))
    if par is None or not inside(par,q['unique']):return None
    return par


def load_points(obj,require):
    o=('E3','Wilson').index(obj);archive=json.loads((DATA/'incidence_orbits.json').read_text())[obj]
    old={tuple(r['ref']):r for r in read_points(obj,False)}
    points=[old[tuple(ref)] for ref in archive['representatives']]
    size=len(points);inc=0;progress=[]
    for mode in ('flat','binary'):
        for _,i,j in jobs(mode,[]):
            roots,complete,unresolved,n,N=chart_roots(mode,i,j,OUT);group=roots[o]
            if require:assert complete and not unresolved,(mode,i,j,n,N,unresolved)
            done=0
            for root in group:
                path,k=root['members'][0]
                f=OUT/'roots'/key(mode,i,j)/f'{o}_{path or "root"}_{k}.json.gz'
                if not f.exists():
                    if require:raise FileNotFoundError(f)
                    continue
                z=read(f);index=z['hessian']['negative_interval']
                assert 0<=index[0]<=index[1]<=14 and z['o']==o
                assert z['anchor']==[path,k] and (z['mode'],z['i'],z['j'])==(mode,i,j)
                assert inside(z['refined'],[root['lo'],root['hi']])
                points.append(dict(ref=[mode,i,j,path,k],box=z['refined'],unique=z['unique'],value=z['value'],full=index[0] if index[0]==index[1] else None,ambient_range=index,name=z['name'],members=root['members'],file=str(f.relative_to(DATA))))
                inc+=len(root['members']);done+=1
            progress.append(dict(mode=mode,i=i,j=j,covered=n,total=N,open=unresolved,roots=len(group),certificates=done))
    return points,size,inc,progress


def restricted(p,o):
    sp=setup(*p['ref'][:3]);l,h=np.asarray(p['box'])
    packet=sp.packet(l,h,12,5.5);v=sp.eval(packet,l,h,2)[o,3:]
    ix=np.array([[0,1,2],[1,3,4],[2,4,5]]);iv=v[ix];center=iv.mean(axis=2)
    err=max(sum((max(abs(arb(a)-arb(c)),abs(arb(b)-arb(c))) for (a,b),c in zip(row,mrow)),arb(0)).upper() for row,mrow in zip(iv,center))
    rad=bounds(err)[1]
    a,b=inertia(center,rad),inertia(center,-rad)
    assert a==b,(p['ref'],a,b)
    return dict(index=a,operator_error=rad)


def collect(obj,required,prior,restricted_all):
    pts,N,inc,progress=load_points(obj,required)
    reps=pts[:N].copy();matches=[];conflicts=[]
    memo={tuple(t['target']):t for t in prior.get('matches',[])}
    existing={tuple(t['ref']):t for t in prior.get('points',[])}
    for p in pts[N:]:
        for r in reps:
            if r['full'] is None or not p['ambient_range'][0]<=r['full']<=p['ambient_range'][1] or not overlaps(r['value'],p['value']):continue
            old=memo.get(tuple(p['ref']));witness=None
            if old and old['source']==r['ref']:
                U=sy.Matrix(old['U']);witness=exact(r,p,U)
            if witness is None:
                for U in bases(r,p):
                    witness=exact(r,p,U)
                    if witness is not None:break
            if witness is not None:
                p['full']=r['full']
                matches.append(dict(source=r['ref'],target=p['ref'],U=U.tolist(),enclosure=witness));break
        else:
            for r in reps:
                if r['full']==p['full'] and overlaps(r['value'],p['value']):conflicts.append((r['ref'],p['ref']))
            reps.append(p)
        if restricted_all:
            old=existing.get(tuple(p['ref']))
            if old and old['box']==p['box'] and 'restricted' in old:p['restricted']=old['restricted']
            else:p['restricted']=restricted(p,('E3','Wilson').index(obj))
    if required:assert not conflicts and all(r['full'] is not None for r in reps),conflicts
    used={tuple(k['target']) for k in matches}|{tuple(k['ref']) for k in reps};assert len(used)==len(pts)
    return dict(points=pts[N:],previous=N,patch_root_incidences=inc,representatives=[r['ref'] for r in reps],matches=matches,conflicts=conflicts,
                indices=dict(Counter(r['full'] for r in reps)),charts=progress)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--require',action='store_true');parser.add_argument('--restricted',action='store_true')
    parser.add_argument('--objective',choices=['E3','Wilson'],required=True);a=parser.parse_args();ctx.prec=176
    out=OUT/('orbits_'+a.objective+('.json' if a.require else '_partial.json'))
    cache=out if out.exists() else OUT/('orbits_'+a.objective+'_partial.json')
    before=json.loads(cache.read_text()) if cache.exists() else {}
    z=collect(a.objective,a.require,before,a.restricted);out.write_text(json.dumps(z,indent=1,default=int)+'\n')
    print(a.objective,len(z['points']),len(z['representatives']),len(z['matches']),z['conflicts'],z['indices'])

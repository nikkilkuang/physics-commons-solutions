"""Identify critical incidences across the catalogue using exact integral congruences."""
import argparse
import json
from collections import Counter
from functools import lru_cache

import numpy as np
import sympy as sp
from flint import arb, fmpz_mat
from scipy.linalg import eigvalsh

from ambient import bounds
from certify import lattices
from ewald import lattice_vectors,normalize
from lines import DATA,line,ball
from optimize import integer_reduce
from plane_hessians import surdball
from plane_sums import factors,whole
from planespace import models
from plane_roots import inside


class Locus:
    def __init__(self,row=None,point=None):
        if point:
            b=lattices()[point];g=b.T*b
            self.dim,self.d,self.ranks=0,0,[5]
            self.components=[g];self.basis=[g];self.label=point
        else:
            self.dim,self.label=row['dim'],row['id']
            self.basis=[sp.Matrix(f) for f in row['forms']]
            if self.dim==1:
                k,a,b,_,_=line(row)
                self.ranks,self.components,self.d=[k,5-k],[a,b],0
            else:
                self.ranks,self.d,raw,self.lam,_=models(row)
                self.components=[a+sp.sqrt(self.d)*b for a,b in raw[0]]
        basis=sp.Matrix.hstack(*(m.reshape(25,1) for m in self.basis))
        piv=list(basis.T.rref()[1])
        self.piv=piv
        self.expand=basis*basis[piv,:].inv()
        inv=sum(self.components,sp.zeros(5)).inv()
        self.extract=[(inv*m*inv/k).applyfunc(sp.simplify) for m,k in zip(self.components,self.ranks)]

    def scales(self,box):
        if self.dim==0:return [arb(1)]
        if self.dim==2:return factors(self.lam,box)
        x=whole(*box)
        k=self.ranks[0]
        return [(-2*(5-k)*x/5).exp(),(2*k*x/5).exp()]

    def numeric(self,box):
        weights=self.scales(box)
        return normalize(sum(np.array(m,float)*float(w.mid()) for m,w in zip(self.components,weights)))

    def contains(self,metrics):
        for m in metrics:
            vec=m.reshape(25,1)
            if self.expand*vec[self.piv,:]!=vec:return False
        return True


@lru_cache(None)
def locus(dim,k):
    if dim==0:return Locus(point=k)
    rows=json.loads((DATA/'strata_catalogue.json').read_text())
    return Locus([r for r in rows if r['dim']==dim][k])


def read_points(obj,available):
    all_points=[]
    def record(d,k,j,box,unique,v,full):
        all_points.append(dict(ref=[d,k,j],box=box,unique=unique,value=v,full=full))
    isolated=json.loads((DATA/'certificates.json').read_text())['forms']
    for k,c in isolated.items():
        ev=[arb(v) for v in c[obj][1:]]
        m=[4,10] if k in ('Z5','D5','D5dual') else [5,9]
        assert all(x>0 or x<0 for x in ev)
        record(0,k,0,[],[],bounds(arb(c[obj][0])),sum(t for x,t in zip(ev,m) if x<0))
    for d,total in [(1,22),(2,39)]:
        directory=DATA/('lines' if d==1 else 'planes')
        for k in range(total):
            name=f'{k:02d}.json'
            if available and not (directory/('values_'+name)).exists():continue
            values=json.loads((directory/('values_'+name)).read_text())['records']
            hess=json.loads((directory/('hess_'+name)).read_text())
            if d==2:
                roots=json.loads((directory/('roots_'+name)).read_text())['roots'][int(obj=='Wilson')]
            else:
                roots=json.loads((directory/('line_'+name)).read_text())['objectives'][obj]['roots']
            for v in values:
                if v['objective']!=obj:continue
                j=v['root']
                if d==1:
                    cert=next(t for t in hess if t['objective']==obj and t['index']==j)
                    reg=roots[j]['interval']
                else:
                    cert=next(t for t in hess['certificates'] if t['ob']==int(obj=='Wilson') and t['root']==j)
                    reg=roots[j]['rectangle']
                assert cert['negative_interval'][0]==cert['negative_interval'][1]
                record(d,k,j,v['box'],reg,v['value'],cert['negative_interval'][0])
    return all_points


def embeddings(src,dst):
    # Floating proposals only. No rejection here proves nonisometry.
    a,u=integer_reduce(locus(*src['ref'][:2]).numeric(src['box']))
    b,v=integer_reduce(locus(*dst['ref'][:2]).numeric(dst['box']))
    vv=lattice_vectors(np.linalg.cholesky(a).T,np.sqrt(np.max(np.diag(b))+.001))
    vv=np.vstack([vv,-vv])
    zz=vv@a
    norms=(zz*vv).sum(axis=1);choices=[np.flatnonzero(abs(norms-y)<.0004) for y in np.diag(b)]
    dots=zz@vv.T
    def extend(indices):
        j=len(indices)
        if j==5:
            w=sp.Matrix(vv[list(indices)].T)
            if abs(w.det())==1:
                t=sp.Matrix(u)*w*sp.Matrix(v).inv()
                yield t*t.det()
            return
        for t in choices[j]:
            if all(abs(dots[t,p]-b[i,j])<.0004 for i,p in enumerate(indices)):
                yield from extend(indices+(int(t),))
    yield from extend(())


def verify(src,dst,u):
    source=locus(*src['ref'][:2]);target=locus(*dst['ref'][:2])
    if u.det()!=1 or not all(x.is_Integer for x in u):
        return None
    if not target.contains([u.T*m*u for m in source.basis]):
        return None
    if not target.dim:
        return []
    sc=source.scales(src['box'])
    mats=[u.T*m*u for m in source.components]
    pars=[]
    for functional in target.extract:
        z=arb(0)
        for mat,w in zip(mats,sc):
            co=sp.expand(sp.trace(functional*mat))
            # Rational or a product of the two real quadratic fields.
            roots=co.atoms(sp.Pow)
            if co.is_Rational:v=ball(co)
            else:
                def eval_alg(t):
                    if t.is_Rational:return ball(t)
                    if t.func==sp.Mul:
                        r=arb(1)
                        for j in t.args:r*=eval_alg(j)
                        return r
                    if t.func==sp.Add:return sum((eval_alg(j) for j in t.args),arb(0))
                    if t.func==sp.Pow and t.exp==sp.Rational(1,2) and t.base.is_Integer:
                        return arb(int(t.base)).sqrt()
                    raise ArithmeticError(t)
                v=eval_alg(co)
            z+=w*v
        if not z>0:return None
        pars.append(z.log())
    if target.dim==1:
        low,hi=bounds((pars[1]-pars[0])/2)
        return [low,hi] if dst['unique'][0]<=low<=hi<=dst['unique'][1] else None
    x=(pars[1]+pars[2]-2*pars[0])/4 if target.d else (pars[0]-pars[2])/2
    y=(pars[1]-pars[2])/2
    rect=[*bounds(x),*bounds(y)]
    return rect if inside(rect,dst['unique']) else None


def overlaps(x,y):
    return max(x[0],y[0])<=min(x[1],y[1])


def group(obj,available):
    points=read_points(obj,available);reps=[];matches=[]
    for p in points:
        for i,r in enumerate(reps):
            if r['full']!=p['full'] or not overlaps(p['value'],r['value']):continue
            for u in embeddings(r,p):
                box=verify(r,p,u)
                if box is not None:break
            else:continue
            matches.append(dict(source=r['ref'],target=p['ref'],parameters=box,matrix=[[int(z) for z in row] for row in u.tolist()]))
            break
        else:
            reps.append(p)
    # Pairwise disjoint certified objective intervals establish distinctness.
    conflicts=[(a['ref'],b['ref']) for i,a in enumerate(reps) for b in reps[:i]
               if overlaps(a['value'],b['value']) and a['full']==b['full']]
    return dict(incidences=len(points),representatives=[r['ref'] for r in reps],matches=matches,conflicts=conflicts)


def replay(obj,proof):
    pts=read_points(obj,False);points={tuple(p['ref']):p for p in pts}
    reps=[points[tuple(z)] for z in proof['representatives']]
    assert not proof['conflicts'] and len(pts)==proof['incidences']==len(points)
    for i,r in enumerate(reps):
        assert all(r['full']!=s['full'] or not overlaps(r['value'],s['value']) for s in reps[:i])
    seen={tuple(r['ref']) for r in reps}
    for m in proof['matches']:
        r=points[tuple(m['source'])];p=points[tuple(m['target'])]
        assert m['source'] in proof['representatives'] and tuple(p['ref']) not in seen
        box=verify(r,p,sp.Matrix(m['matrix']))
        assert box is not None and r['full']==p['full'] and overlaps(r['value'],p['value'])
        seen.add(tuple(p['ref']))
    assert seen==set(points)
    return Counter(r['full'] for r in reps)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--available',action='store_true');ap.add_argument('--replay',action='store_true')
    a=ap.parse_args();p=DATA/('incidence_orbits_sample.json' if a.available else 'incidence_orbits.json')
    if a.replay:
        pr=json.loads(p.read_text())
        for ob in ('E3','Wilson'):print(ob,dict(sorted(replay(ob,pr[ob]).items())))
    else:
        results={}
        for ob in ('E3','Wilson'):
            results[ob]=g=group(ob,a.available)
            print(ob,g['incidences'],len(g['representatives']),len(g['matches']),g['conflicts'],flush=True)
        p.write_text(json.dumps(results,separators=(',',':'))+'\n')

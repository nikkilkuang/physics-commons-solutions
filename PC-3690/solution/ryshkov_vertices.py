"""Exact finite positive-definite vertex packets for the rank-five comparison."""
import argparse
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product
import json
from time import perf_counter

import numpy as np
import sympy as sp

from certify import all_vectors, lattices
from cone_marks import chart
from flat_support import DATA
from relative_charts import actions, canonical, determinant
from simultaneous_charts import PAIRS6, candidate_sets, extension_keys, lift, lines_action

CAP=Fraction(5*32**2,39**2)
NAMES=('D5','A5','A5plus2')
IND=np.triu_indices(5)
FOLDER=DATA/'ryshkov'


@lru_cache(None)
def gram(name):
    b=lattices()[name]
    return b.T*b/(12 if name=='A5plus2' else 2)


def enumerate_inside(source,target,cap=CAP):
    q=gram(target)
    g,den=lift(q)
    matrices=lattices()
    if source=='D5':
        limit=int(2*den*cap)
        template=matrices['D5'].T
        idx,perm,sign=actions()
    else:
        cut=int(8*den*cap)
        limit=cut//3
        template=matrices[source].T*matrices['A5']/3
        perm=np.array([[PAIRS6.index(tuple(sorted((p[i],p[j])))) for i,j in PAIRS6]
                       for p in permutations(range(6))],np.int64)
        sign=np.array([p+(1,) for p in product((-1,1),repeat=4)],np.int64)
    assert abs(template.det())==2
    ti,dd=lift(template.inv())
    assert dd==2
    vs=all_vectors(q*den,limit-4*den)
    norm=((vs@g)*vs).sum(1)
    order=np.argsort(norm,kind='stable')
    vs=vs[order];norm=norm[order]
    group=lines_action(target,matrices[target],vs)
    candidates,counts=candidate_sets(vs,norm,group,limit)
    seen=set();out=[]
    for ids in candidates:
        v=vs[ids]
        h=v@g@v.T
        if source=='D5':
            cases=[(v,canonical(h[idx[:,0],idx[:,1]],perm,sign))]
        else:
            cases=[(v*sign[k,:,None],key) for k,key in extension_keys(h,cut,perm,sign)]
        for cols,raw in cases:
            key=tuple(map(int,raw))
            if key in seen:continue
            seen.add(key)
            w=cols.T@ti
            assert not (w%2).any()
            w=w//2
            assert abs(determinant(w))==1
            m=w.T@g@w*(4//den)
            tr=sp.trace(gram(source)*sp.Matrix(m))/4
            assert Fraction(tr)<=cap
            out.append(dict(vertex=target,basis=w.tolist(),trace=str(tr),matrix4=m.tolist()))
    return out,counts


@lru_cache(None)
def all_facets(name):
    """Each row is a positive scalar multiple of a Ryshkov edge direction."""
    q=gram(name);g,den=lift(q);v=all_vectors(q*den,den)
    if name=='D5':
        from check_d_cone_radius import FACES
        b=lattices()[name]
        forms=[b.T*f*b for _,f in FACES]
    else:
        a=v[:,IND[0]]*v[:,IND[1]]*(1+(IND[0]!=IND[1]))
        assert a.shape==(15,15)
        basis=sp.Matrix(a).inv()
        forms=[]
        for j in range(15):
            d=sp.zeros(5)
            for (i,k),val in zip(zip(*IND),basis[:,j],strict=True):
                d[i,k]=d[k,i]=val
            forms.append(d)
    test=all_vectors(q*den,8*den)
    qval=((test@g)*test).sum(axis=1)
    steps=[]
    for f in forms:
        h,hden=lift(f)
        val=((test@h)*test).sum(axis=1)
        dec=np.flatnonzero(val<0)
        assert len(dec)
        u=min(Fraction((int(qval[i])-den)*hden,-den*int(val[i])) for i in dec)
        assert u>0
        delta=4*sp.Rational(u)*f
        assert all(c.is_Integer for c in delta)
        steps.append(np.array(delta,np.int64))
    ds=np.stack(steps)
    assert len(np.unique(ds.reshape(len(ds),25),axis=0))==len(ds)
    return ds


def audit_neighbors(name):
    q=gram(name);g=np.array(4*q,np.int64);edges=all_facets(name)
    _,act,inv,_=chart(name)
    remaining={tuple((g+delta).flat) for delta in edges};result=[]
    while remaining:
        h=np.array(min(remaining),np.int64).reshape(5,5)
        orbit={tuple(k.flat) for k in inv.transpose(0,2,1)@h@inv}
        assert orbit<=remaining
        remaining-=orbit
        p=sp.Matrix(h)
        assert all(p[:j,:j].det()>0 for j in range(1,6))
        vs=all_vectors(p,4)
        assert np.all(((vs@h)*vs).sum(axis=1)==4)
        def rank(v):return sp.Matrix(v[:,IND[0]]*v[:,IND[1]]).rank()
        assert rank(vs)==15 and rank(vs[((vs@g)*vs).sum(1)==4])==14
        d=p.det()/4**5
        target,=[k for k in NAMES if gram(k).det()==d]
        result.append(dict(matrix4=h.tolist(),count=len(orbit),target=target,active=len(vs)))
    return result


def packet(source,cap=CAP):
    p=np.array(4*gram(source),np.int64)
    _,act,_,_=chart(source)
    rows=[];counts={};starts=perf_counter();total_in=total_cross=0
    for name in NAMES:
        inner,augment=enumerate_inside(source,name,cap);edges=all_facets(name)
        for z in inner:
            M=np.array(z['matrix4'],np.int64);W=np.array(z['basis'],np.int64)
            orbit=act@M@act.transpose(0,2,1)
            stabilizes=np.all(orbit==M,axis=(1,2));size=len(act)//int(stabilizes.sum())
            A=act[stabilizes]
            delta=W.T@edges@W
            # The endpoint belongs to Ryshkov and is adjacent to the marked vertex.
            tr=int(np.sum(M*p));dt=np.einsum('ij,kij->k',p,delta)
            js=np.flatnonzero((tr+dt)*cap.denominator>16*cap.numerator)
            inside_ids={tuple(m.flat) for m in delta[js]}
            reps=[]
            while inside_ids:
                D=np.array(min(inside_ids),np.int64).reshape(5,5)
                orb={tuple(t.flat) for t in A@D@A.transpose(0,2,1)}
                assert orb<=inside_ids
                inside_ids-=orb
                step=(16*cap-tr)/int(np.sum(p*D))
                assert 0<step<1
                reps.append(dict(edge4=D.tolist(),fraction=str(step),multiplicity=len(orb)))
            z.update(orbit=size,crossings=reps)
            total_in+=size;total_cross+=size*len(js)
        rows+=inner;counts[name]=[len(inner),augment]
        print(source,name,len(inner),sum(len(z['crossings']) for z in inner),total_in,total_cross,
              round(perf_counter()-starts,2),flush=True)
    return dict(chart=source,cap=str(cap),inner=total_in,cross=total_cross,counts=counts,rows=rows)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['neighbors','packet'])
    p.add_argument('name',choices=NAMES)
    p.add_argument('--cap',type=Fraction,default=CAP);a=p.parse_args()
    FOLDER.mkdir(exist_ok=True)
    if a.action=='neighbors':
        out=audit_neighbors(a.name)
        print([(v['target'],v['count']) for v in out])
    else:out=packet(a.name,a.cap)
    label=a.action+'_'+a.name+('' if a.cap==CAP else '_'+str(a.cap).replace('/','-'))
    (FOLDER/(label+'.json')).write_text(json.dumps(out,separators=(',',':'))+'\n')

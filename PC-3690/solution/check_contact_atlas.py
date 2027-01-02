"""Integer reconstruction of the shortest-vector atlas and its equal-basis polytope."""
import argparse
from collections import Counter
from itertools import combinations,combinations_with_replacement,permutations,product
import json
from math import gcd
from pathlib import Path

from flint import fmpz_mat
import numpy as np
from numba import njit
import sympy as sp

from certify import all_vectors
from cone_marks import chart,canonical
from equal_basis_domain import EDGES,FOLDER as BASIS
from minimal_faces import FOLDER
from ryshkov_vertices import all_facets,gram


def integer_rank(z):
    if not len(z):return 0
    return fmpz_mat(np.asarray(z,dtype=np.int64).tolist()).rank()


def vertex_table():
    raw=np.load(BASIS/'vertices.npz')
    vs=raw['points'];ids=raw['orbits']
    rs=json.loads((BASIS/'domain.json').read_text())
    assert len(vs)==len(set(map(tuple,vs)))==len(ids)
    lookup={tuple(v):int(i) for i,v in enumerate(vs)}
    seen=set();counts=Counter()
    axes=np.array(EDGES).T
    perms=np.array([[EDGES.index(tuple(sorted((p[a],p[b])))) for a,b in EDGES] for p in permutations(range(5))])
    signs=np.array([[v[a]*v[b] for a,b in EDGES] for v in [(1,*s) for s in product((-1,1),repeat=4)]])
    for name in ('D5','A5','A5plus2'):
        P=gram(name);M=np.array(4*P,np.int64);assert sp.Matrix(M)==4*P
        v=all_vectors(sp.Matrix(M),4)
        for ix in combinations(range(len(v)),5):
            b=v[list(ix)];d=fmpz_mat(b.tolist()).det()
            if abs(d)!=1:continue
            counts[name]+=1
            z=b@M@b.T
            assert np.all(z.diagonal()==4)
            p=z[tuple(axes)]
            key=lookup[tuple(p)]
            if key in seen:continue
            assert rs['orbits'][ids[key]]['type']==name
            for q in (p[perms][:,None,:]*signs[None,:,:]).reshape(-1,10):
                j=lookup[tuple(q)]
                assert ids[j]==ids[key];seen.add(j)
    assert len(seen)==len(vs)
    declared={tuple(x['vector']) for x in rs['absolute_facets']}
    full=[]
    for u in combinations_with_replacement(range(3),5):
        if gcd(*u)!=1 or sum(q>0 for q in u)<2:continue
        dot=4*sum(q*q for q in u)+2*(vs@np.array([u[i]*u[j] for i,j in EDGES]))
        assert np.min(dot)>=4
        sub=vs[dot==4]
        dim=integer_rank(sub[1:]-sub[0]) if len(sub) else -1
        if dim==9:full.append(u)
    assert set(full)==declared and integer_rank(vs[1:]-vs[0])==10
    return vs,dict(perfect_bases=dict(counts),vertices=len(vs),facet_patterns=full)


@njit(cache=True)
def closed_sets(n,minimum,facets):
    out=np.zeros(1<<n,np.bool_);counts=np.zeros(1<<n,np.int8)
    for mask in range(1,1<<n):
        counts[mask]=counts[mask//2]+(mask%2)
        if counts[mask]<minimum:continue
        active=(1<<n)-1
        for f in facets:
            if (mask&f)==mask:
                active&=f
                if active==mask:break
        out[mask]=active==mask
    return out


def check(low):
    vs,vertices=vertex_table()
    rr=json.loads((FOLDER/'sections_7.json').read_text())
    cats={};zdict={}
    for name,ms,w in rr['nonprimitive']:
        assert (name,ms) not in cats
        cats[name,ms]=('index',w)
    for r in rr['lower_rank']:
        name,ms,n,rk,fd=r
        assert (name,ms) not in cats
        cats[name,ms]=('rank',[rk,fd])
    for section in rr['sections']:
        for rep in section['presentations']:
            m=(rep['name'],rep['mask']);assert m not in cats
            cats[m]=('section',(section['index'],rep))
        zdict[section['index']]=section
    outputs={};totals=Counter();needed=set();short=[]
    for name in ('D5','A5','A5plus2'):
        P,group,inv,rv=chart(name)
        Gint=np.array(4*P,np.int64)
        assert np.all(group.transpose(0,2,1)@Gint@group==Gint)
        edge=all_facets(name)
        dots=np.einsum('ai,kij,aj->ka',rv,edge,rv)
        fm=(dots==0)@(1<<np.arange(len(rv)))
        labelled=closed_sets(len(rv),low,fm)
        covered=np.zeros(len(labelled),np.bool_)
        lookup={canonical(z):i for i,z in enumerate(rv)}
        perm=np.array([[lookup[canonical(u@v)] for v in rv] for u in group])
        fixed=np.stack([np.all(group.transpose(0,2,1)@e@group==e,axis=(1,2)) for e in edge])
        count=Counter()
        for face in json.loads((FOLDER/f'{name}_5.json').read_text())['rows']:
            if face['lines']<low:continue
            mask=face['mask'];sub=np.flatnonzero(mask>>np.arange(len(rv))&1);v=rv[sub]
            assert len(sub)==face['lines']
            orbit=np.unique((1<<perm[:,sub]).sum(1))
            assert labelled[orbit].all() and not covered[orbit].any()
            covered[orbit]=True
            group2=group[fixed[(fm&mask)==mask].all(0)]
            tr=(np.trace(group2,axis1=1,axis2=2)**2+np.einsum('nij,nji->n',group2,group2)).sum()
            assert tr==2*len(group2)*(1+face['fixed_dimension'])
            rk=integer_rank(v)
            assert face['rank']==rk
            method,arg=cats[name,mask]
            count[method]+=1
            if method=='index':
                basis=v[arg['frame']]
                assert len(basis)==rk
                minors=[abs(int(fmpz_mat(basis[:,j].tolist()).det())) for j in combinations(range(5),rk)]
                assert gcd(*minors)==arg['index']>1
            elif method=='rank':
                assert rk==arg[0]<5 and arg[1]==face['fixed_dimension']
                if arg[1]>7:short.append([name,mask,len(sub),rk])
            else:
                key,rep=arg;sec=zdict[key]
                b=sp.Matrix(rep['basis'])
                assert abs(b.det())==1 and rep['fixed_dim']==face['fixed_dimension']
                assert sorted(canonical(z) for z in sp.Matrix(v.tolist()).__mul__(b.inv().T).tolist())==list(map(tuple,sec['vectors']))
                assert min(r['fixed_dim'] for r in sec['presentations'])==sec['fixed_dim']
                if sec['fixed_dim']>7:needed.add(key)
        assert np.array_equal(covered,labelled)
        outputs[name]=dict(representatives=dict(count),labelled=int(covered.sum()))
        totals.update(count)
    return dict(minimum=low,vertices=vertices,faces=outputs,counts=dict(totals),sections=sorted(needed),deficient=short)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--low',type=int,default=11);a=p.parse_args()
    r=check(a.low)
    (FOLDER/f'atlas_check_{a.low}.json').write_text(json.dumps(r,indent=2)+'\n')
    print(r,flush=True)

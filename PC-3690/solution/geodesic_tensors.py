"""Exact homogeneous tangent polynomials for angular shell averages in six physical frames."""
import argparse
import json
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from functools import lru_cache
from itertools import combinations,combinations_with_replacement,permutations,product
from math import comb,prod,factorial
from time import perf_counter

import numpy as np
from flint import arb
from ambient import am
from box_charges import enumerate_box
from certify import lattices
from flat_support import DATA
from geodesic_shell import indices
from moment_bound import DUAL
from shell_curvature import exterior
from stationary_shell import shell_data


@lru_cache(None)
def action(dim):
    coord=list(combinations_with_replacement(range(5),2)) if dim==5 else list(combinations(range(6),2))
    maps=np.array([[coord.index(tuple(sorted((p[a],p[b])))) for a,b in coord] for p in permutations(range(dim))])
    mask=np.array([((1<<a)^(1<<b)) if dim==5 else 0 for a,b in coord])
    return coord,maps,mask


@lru_cache(8192)
def canonical(dim,key):
    if not key:return ()
    _,maps,_=action(dim)
    return min(map(tuple,np.sort(maps[:,key],axis=1).tolist()))


def orbits(dim,n):
    _,maps,mask=action(dim)
    pool={key for key in combinations_with_replacement(range(15),n) if np.bitwise_xor.reduce(mask[list(key)])==0}
    while pool:
        key=min(pool)
        group=set(map(tuple,np.sort(maps[:,key],axis=1).tolist()))
        pool-=group
        yield key,len(group)


def difference(dim,key):
    vals,counts=zip(*sorted(Counter(key).items()))
    out=Counter()
    for ms in product(*(range(k+1) for k in counts)):
        if not sum(ms):continue
        node=canonical(dim,tuple(i for i,m in zip(vals,ms) for _ in range(m)))
        out[node]+=(-1)**(len(key)-sum(ms))*prod(comb(k,j) for k,j in zip(counts,ms))
    return out,prod(factorial(k) for k in counts)


def exact_cloud(chart,side,marks):
    name=chart if side else DUAL[chart]
    B=lattices()[name];g=B.T*B
    sc=1/arb(int(g.det())).root(5)
    specs=[shell_data(chart,side,p) for p in (1,2)]
    lim=[t[min(marks,len(t)-1)-1][0]**(1/p)+.05 for p,t in enumerate(specs,1)]
    u,qs=enumerate_box(am(g)*sc,*lim)
    bl=np.asarray(B,np.int64)
    assert 5*int(abs(bl).max())*int(abs(u).max())<2**25
    bm=bl@u
    data=[]
    for p,((z,w),sp) in enumerate(zip(qs,specs),1):
        tr=bm if p==1 else exterior(bm)
        assert int(abs(bm).max())**2*2<2**60
        assert z.shape[1]*int(abs(z).max())*int(abs(tr).max())<2**25
        v=z@tr.T;q=(v*v).sum(axis=1)
        norms=np.unique(q)[:min(marks,len(sp)-1)]
        take=q<=norms[-1];order=np.argsort(q[take]);v=v[take][order];w=w[take][order]
        norms,start=np.unique(q[take][order],return_index=True)
        N=np.add.reduceat(w,start)
        assert int(w.max())*len(w)<2**50
        for i,(a,k) in enumerate(zip(norms,N)):
            assert abs(float(sc**p*int(a))-sp[i][0])<1.e-8 and k==sp[i][1]
        data.append((v,w,start,list(map(int,norms)),list(map(int,N))))
    return data


def get_matrix(dim,key):
    co,_,_=action(dim)
    Y=np.zeros((dim,dim),np.int64)
    for i,n in Counter(key).items():
        a,b=co[i];Y[a,b]=Y[b,a]=n
    if dim==5:return 5*Y-Y.trace()*np.eye(dim,dtype=np.int64),5
    Y-=np.diag(Y.sum(axis=1))
    return 30*Y-Y.trace()*(6*np.eye(6,dtype=np.int64)-np.ones((6,6),np.int64)),30


def compute(chart,marks,degree):
    at=perf_counter();dim=5 if chart=='D5' else 6
    c=[exact_cloud(chart,side,marks) for side in (0,1)]
    terms=indices(degree)
    keys_by_degree={}
    # For defined unit S the two projection norms are tau and 1-tau.
    # Higher-order monomials also include the unit spherical polynomial and its
    # product with the first representation weight for the exact LP constraints.
    entries=[]
    for s in range(4):
        p=1+(s>=2);side=s%2
        for i,(b,N) in enumerate(shell_data(chart,side,p)[:len(c[side][p-1][3])]):
            for key in terms:
                k=key[0]+2*key[1]+3*key[2]
                if k>=2:entries.append([s,i,key,k])
    for k in range(2,degree+1):
        er=[(s,i,key) for s,i,key,kk in entries if kk==k]
        powers=[key for key in terms if key[0]+2*key[1]+3*key[2]==k]
        @lru_cache(None)
        def at_node(node):
            M,den=get_matrix(dim,node)
            tr2=int((M*M).sum())
            if dim==5:tau=Fraction(int(M.diagonal()@M.diagonal()),1)
            else:
                # On sum-zero space S6's standard traceless summand consists of
                # P diag(v) P. Its diagonal equals (2/3)v and its squared norm
                # is (2/3) times |v|^2, hence ||projection||^2=(3/2)|diag S|^2.
                tau=Fraction(3*int(M.diagonal()@M.diagonal()),2)
            numer={}
            for s in range(4):
                side=s%2;p=1+(s>=2)
                v,w,start,norm,N=c[side][p-1]
                op=M
                if p==2:
                    I=np.eye(dim,dtype=np.int64)
                    mm=exterior(I+M)-exterior(I-M)
                    assert np.all(mm%2==0)
                    op=mm//2
                op=(1-2*side)*op
                power=max((j for j,poss in enumerate(zip(*powers),1) if max(poss)),default=0)
                nrm=max(1,int(abs(op).sum(axis=1).max()))
                assert op.shape[1]*int(abs(v).max())**2*nrm**power < 2**61
                current=v;jets=[]
                for j in range(power):
                    current=current@op
                    jets.append((current*v).sum(axis=1))
                for key in powers:
                    lim=int(w.max())*len(w)*prod(int(abs(t).max())**n for t,n in zip(jets,key))
                    val=w.astype(object) if lim>=2**61 else w.copy()
                    for j,n in enumerate(key):
                        for _ in range(n):val*=jets[j]
                    sums=np.add.reduceat(val,start)
                    count=sum(key)
                    for i,(q,num,sz) in enumerate(zip(norm,sums,N)):
                        numer[s,i,key]=Fraction(int(num),sz*(q**count)*den**k)
            extra=[Fraction(tr2**(k//2),den**k),tau*tr2**((k-2)//2)/den**k] if k%2==0 else []
            return [numer[z] for z in er]+extra
        groupdata=[]
        for key,size in orbits(dim,k):
            pol,fact=difference(dim,key)
            arr=[Fraction(0)]*(len(er)+(2 if k%2==0 else 0))
            for node,fac in pol.items():
                if fac:arr=[v+fac*r for v,r in zip(arr,at_node(node))]
            groupdata.append([key,size,[str(r/fact) for r in arr]])
        keys_by_degree[k]=dict(entries=er,orbits=groupdata)
    rec=dict(chart=chart,physical_dimension=dim,marks=marks,degree=degree,tensors=keys_by_degree)
    target=DATA/'geodesic_tensors';target.mkdir(exist_ok=True)
    (target/f'{chart}_{marks}_{degree}.json').write_text(json.dumps(rec,separators=(',',':'))+'\n')
    return chart,[(k,len(t['orbits'])) for k,t in keys_by_degree.items()],round(perf_counter()-at,2)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('charts',nargs='*');p.add_argument('--marks',default=16,type=int)
    p.add_argument('--power',default=4,type=int);p.add_argument('--jobs',default=2,type=int)
    a=p.parse_args()
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in [pool.submit(compute,c,a.marks,a.power) for c in (a.charts or ('D5','A5','A5plus2'))]:
            print(f.result(),flush=True)

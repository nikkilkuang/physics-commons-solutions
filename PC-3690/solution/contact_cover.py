"""Projective comparison on shortest-vector faces having a unimodular basis."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor,as_completed
from functools import lru_cache
from itertools import combinations,product
import json
from time import perf_counter

import numpy as np

from area_affine import coefficients,packet
from contact_sections import BASIS,EDGES,FOLDER,face_of
from equal_basis_geometry import face_data,bits
from flat_support import REF
from frame_projective_cover import game

OUT=FOLDER/'covers'
A=39/32;B=11313/8000;P=151/128;K_D=463/16;K_T=6725/256
UNIT=1<<25


@lru_cache(1)
def universe():
    V=np.load(BASIS/'vertices.npz')
    raw=V['points']
    mats=np.tile(np.eye(5),(len(raw),1,1))
    for j,(i,k) in enumerate(EDGES):
        mats[:,i,k]=mats[:,k,i]=raw[:,j]/4
    labels=[r['type'] for r in json.loads((BASIS/'domain.json').read_text())['orbits']]
    typ=np.array([0 if labels[i]=='D5' else 1 if labels[i]=='A5plus2' else -1 for i in V['orbits']])
    return raw,mats,typ


@lru_cache(1)
def global_facets():
    return np.array([r for _,r in face_data()[1]],dtype=object)


def pulling(local_ids):
    # Restrict the verified list of contact normals to the current face.
    ids=list(map(int,local_ids))
    walls=set()
    for f in global_facets():
        m=sum(((f>>k)&1)<<j for j,k in enumerate(ids))
        if 0<m<(1<<len(ids))-1:walls.add(m)
    @lru_cache(None)
    def sub(face):
        ids0=list(bits(face))
        if len(ids0)==1:return [(ids0[0],)]
        rr=sorted({face&f for f in walls}-{0,face},key=int.bit_count,reverse=True)
        bounds=[]
        for a in rr:
            if not any(a&b==a for b in bounds):bounds.append(a)
        pivot=max(ids0,key=lambda v:sum(f.bit_count() for f in bounds if f>>v&1))
        out=[]
        for f in sorted(bounds):
            if f>>pivot&1:continue
            out.extend((pivot,*q) for q in sub(f))
        return out
    return sub((1<<len(ids))-1)


class Metric:
    factors_int=[(np.eye(5,dtype=np.int64),1)]*2
    scales=[1.,1.]
    def floating_metric(self,H,d):
        return np.linalg.inv(H) if d else H


@lru_cache(1)
def vectors():
    rows=[]
    for v in product(range(-2,3),repeat=5):
        if not any(v) or next(x for x in v if x)<0 or np.gcd.reduce(np.abs(v))!=1:continue
        if sum(x*x for x in v)<=7:rows.append(v)
    z=np.array(rows,np.int64)
    return z[np.argsort((z*z).sum(1),kind='stable')]


def witness(rows):
    # Every retained nonnegative rational combination is rechecked on all endpoints.
    X=np.array(rows)
    minv=X.min(axis=1);best=int(minv.argmax())
    if minv[best]>1.e-7:return [[best,1]]
    ix=np.flatnonzero(X.max(axis=1)>1.e-6)
    if not len(ix):return None
    if len(ix)>180:
        ix=ix[np.argsort((-minv[ix])/(np.maximum(1.e-10,X[ix].max(1)-minv[ix])))[:180]]
    Y=X[ix];scale=np.maximum(np.abs(Y).max(axis=1),1.e-14)
    weight,_,_=game(np.ascontiguousarray(Y/scale[:,None]),X.shape[1])
    w=weight/scale
    if w.max()<=0:return None
    w=np.rint(UNIT*w/w.max()).astype(np.int64)
    if (w@Y).min()<=1.e-8*w.sum():return None
    return [[int(ix[k]),int(w[k])] for k in np.flatnonzero(w)]


def one(task):
    sec,min_lines,cap,expanded=task
    base=json.loads((FOLDER/'sections_7.json').read_text())['sections'][sec]
    file=OUT/f'{sec:03d}.json'
    if file.exists():return sec,'saved'
    at=perf_counter();raw,mats,types=universe()
    vc=face_of(base['vectors'],raw);assert len(vc)==base['vertices']
    pts=mats[vc]
    cen=[];inverses=[];levels=[];ids=[]
    def add(C,level,key):
        C=C.reshape(5,5)
        U=np.linalg.inv(C)
        cen.append(C.ravel());inverses.append(U.ravel());levels.append(level);ids.append(key)
    for i in vc:
        kind=int(types[i])
        if kind>=0:
            for d,C in enumerate([mats[i],np.linalg.inv(mats[i])]):
                add(C,K_D if kind==0 else K_T,[int(i),d])
    if expanded:
        from distance_search import nearby
        from extension_neighbors import around
        from avoid_centers import class_ext
        rng=np.random.default_rng([3690,47,sec]);queries=[pts.mean(axis=0)]
        # Center searches are proposals. Each added integral form is checked on replay.
        picks=min(expanded,len(pts))
        for i in np.linspace(0,len(pts)-1,picks).astype(int):
            queries.append(.65*pts[i]+.35*queries[0])
        for _ in range(expanded):
            z=rng.choice(len(pts),min(4,len(pts)),replace=False)
            queries.append(np.einsum('a,aij->ij',rng.dirichlet(np.ones(len(z))),pts[z]))
        added=set()
        for M in queries:
            H=M/np.linalg.det(M)**.2
            ds=nearby(H,.96)[0]
            ex=around(H,.58)
            for kind,rows in [(0,ds),(1,ex)]:
                for c in rows:
                    mat=np.array(c['gram'],np.int64);du=int(c['dual'])
                    key=(kind,du,tuple(map(int,mat.flat)))
                    if key in added:continue
                    if kind and not class_ext(key[-1]):continue
                    added.add(key)
                    add(np.linalg.inv(mat) if du else mat,K_T if kind else K_D,['extra',kind,du,mat.tolist()])
    cen=np.array(cen).reshape(-1,25);inverses=np.array(inverses).reshape(-1,25);levels=np.array(levels)
    bank=vectors();ivec=np.einsum('ki,kj->kij',bank,bank).reshape(-1,25)
    # Binary subspaces of adjacent marked unit coordinates give more upper tangents.
    sq=np.array([(i,j) for i,j in EDGES])
    rows0=[];support_records=[]
    m=Metric()
    if not OUT.exists():OUT.mkdir(exist_ok=True)
    def append_support(M):
        h=M/np.linalg.det(M)**.2
        ix=len(support_records)
        for d in (0,1):
            c,T=coefficients(m,packet(m,h,8.0,3.65),h)
            rows0.append((c,T.copy() if d==0 else T[:,::-1].copy()))
            h=np.linalg.inv(h)
        support_records.append(M.tolist())
        return ix
    def unit_test(V,allow):
        n=len(V);F=V.reshape(n,25);J=np.linalg.inv(V).reshape(n,25)
        det=np.linalg.det(V)**.2
        # All coordinate entries are dyadic; the replay derives the bounds afresh.
        G=V.mean(axis=0);gm=np.linalg.det(G)**.2;iv=np.linalg.inv(G)
        C0=det[:,None]/5*(J@F.T)
        t=gm*(iv.ravel()@F.T)/5
        lower=max(1/B,float(np.floor((det.min()-2.e-10)*2**30)/2**30))
        upper=min(1/A,float(np.ceil((min(C0.max(1).min(),t.max())+2.e-10)*2**30)/2**30))
        if lower>upper:return ['scale'],None
        g=np.tile([lower,upper],n)
        two=lambda X:np.repeat(np.atleast_2d(X),2,axis=1)
        parts=[two(det)-g,g-two(np.vstack((C0,t)))]
        zz=levels[:,None]/(cen@J.T)-inverses@F.T if len(cen) else np.zeros((0,n))
        parts.append(two(zz))
        dual=A/(ivec@J.T);parts.append(two(dual)-g)
        for i,j in sq:
            q=G[i,j]
            side=(1-q*V[:,i,j])/np.sqrt(1-q*q)
            parts.append(P*g-two(side))
        base_rows=np.vstack(parts)
        pure=witness(base_rows)
        if pure is not None:return ['geometry',pure],None
        selected=list(allow)
        def compare(test):
            out=[]
            for d in range(2):
                for o in range(2):
                    extra=[]
                    for idx in test:
                        c,T=rows0[2*idx+d]
                        h=T[o,0].ravel()@F.T
                        k=T[o,1].ravel()@J.T
                        extra.append(c[o]-REF[o]-np.repeat(h,2)/g-g*np.repeat(k,2))
                    acc=np.vstack([base_rows,*extra])
                    w=witness(acc)
                    if w is None:return None
                    out.append(w)
            return out
        w=compare(selected) if selected else None
        if w is not None:return ['value',selected,w],selected
        return None,(base_rows,lower,upper,G,compare)

    simplices=[]
    trees=[];counts=Counter();nodes=0;open_count=0;maxdep=0
    def solve(V,indices,dep,root=False):
        nonlocal nodes,open_count,maxdep
        nodes+=1;maxdep=max(maxdep,dep)
        if nodes>cap or dep>65:
            open_count+=1;return ['open']
        verdict,ctx=unit_test(V,indices)
        if verdict is not None:
            counts[verdict[0]]+=1
            return verdict
        _,_,_,center,check=ctx
        # The sampled matrix supplies a tangent valid at every true metric.
        if dep%4==0:
            ix=append_support(center);indices=(indices+[ix])[-3:]
            certificate=check(indices)
            if certificate is not None:
                counts['value']+=1
                return ['value',indices,certificate]
        delta=V.reshape(len(V),25)
        t=np.sum((delta[:,None,:]-delta[None,:,:])**2,axis=2)
        k,j=np.unravel_index(t.argmax(),t.shape)
        assert k!=j
        mid=(V[k]+V[j])*.5
        X=V.copy();X[k]=mid;Y=V.copy();Y[j]=mid
        return [int(k),int(j),solve(X,indices,dep+1),solve(Y,indices,dep+1)]
    # Direct convex controls may already exclude the entire unsimplicial face.
    initial,aux=unit_test(pts,[])
    if initial is not None:
        counts[initial[0]]=1;nodes=1
        full=initial
    elif len(vc)<=90:
        ix=append_support(pts.mean(axis=0));cc=aux[-1]([ix])
        full=['value',[ix],cc] if cc is not None else None
        if full is not None:counts['value']=1;nodes=1
    else:full=None
    if full is None:
        simplices=pulling(vc)
        for s in simplices:
            if nodes>cap:open_count+=1;break
            trees.append(solve(pts[list(s)],[],0))
    out=dict(section=sec,lines=base['lines'],vertices=vc.tolist(),centers=ids,whole=full,simplices=simplices if not full else [],
             trees=trees,supports=support_records,nodes=nodes,depth=maxdep,open=open_count,counts=dict(counts),seconds=perf_counter()-at)
    if not open_count:
        tmp=file.with_suffix('.part');tmp.write_text(json.dumps(out,separators=(',',':'))+'\n');tmp.replace(file)
    return sec,{k:out[k] for k in ['lines','nodes','depth','open','counts','seconds']}


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--low',type=int,default=11);p.add_argument('--high',type=int,default=20)
    p.add_argument('--expanded',type=int,default=0);p.add_argument('--ids',type=int,nargs='*');p.add_argument('--cap',type=int,default=6000);p.add_argument('--jobs',type=int,default=1);a=p.parse_args()
    z=json.loads((FOLDER/'sections_7.json').read_text())['sections']
    tasks=[(c['index'],a.low,a.cap,a.expanded) for c in z if a.low<=c['lines']<=a.high and c['fixed_dim']>7 and (a.ids is None or c['index'] in a.ids)]
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(one,t) for t in tasks]):print(f.result(),flush=True)

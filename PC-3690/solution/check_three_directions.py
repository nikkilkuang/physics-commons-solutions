"""Replay the limiting negative directions by Gauss bases and direct incomplete gammas."""
import argparse
import gzip
import json
from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor,as_completed

import numpy as np
import sympy as sp
from flint import arb, ctx

from ambient import bounds,charges,wedge
from audit_three_kernels import positive
from binary_local_cover import DATA,MODELS,setup
from binary_support import am
from box_charges import proposal
from certify import PI,X4,X5
from optimize import integer_reduce
from tail_bounds import split_upper
from three_directional import physical
from validated_value import norm_values


def enclose(m,z):
    base=np.array([[float(x.mid()) for x in row] for row in m.tolist()])
    rad=np.array([[bounds(abs(m[i,j]-arb(base[i,j]))+arb(2)**-43*abs(arb(base[i,j])))[1] for j in range(len(base))] for i in range(len(base))])
    v=norm_values(z,base);e=norm_values(abs(z),rad)*(1.+2.**-43)+2.**-700
    return np.nextafter(v-e,-np.inf),np.nextafter(v+e,np.inf)


def sum_positive(l,h,weights):
    eta=(len(weights)+6)*2.**-48;assert eta<1.e-5
    a=np.dot(np.maximum(0.,l),weights);b=np.dot(h,weights)
    assert b>=0 and a>=0
    return arb(float(a)).union(arb(float(b)))+arb(0,float(b*eta+2.**-700))


@lru_cache(100000)
def derivative_bin(kind,j):return positive(kind,arb(j)/4096)


@lru_cache(60000)
def at_node(kind,i):
    return np.array([bounds(v) for v in positive(kind,arb(i)/128)])


def kernels_at(kind,q):
    # Convexity places a completely monotone function above the extension
    # of its preceding secant and below the chord of its current cell.
    idx=np.floor(q*128).astype(int);assert idx.min()>1
    keys,reverse=np.unique(idx,return_inverse=True)
    n=np.stack([at_node(kind,int(j)) for j in keys])[reverse]
    left=np.stack([at_node(kind,int(j)-1) for j in keys])[reverse]
    right=np.stack([at_node(kind,int(j)+1) for j in keys])[reverse]
    t=(q*128-idx)[:,None]
    l=(1.+t)*n[:,:,0]-t*left[:,:,1]
    u=(1.-t)*n[:,:,1]+t*right[:,:,1]
    eps=(3*n[:,:,1]+left[:,:,1]+right[:,:,1])*2.**-44+2.**-750
    return np.maximum(0.,l-eps),u+eps


def alternate(c,lo,hi,rec,v0=10,r0=4.8):
    S=am(sp.Matrix(rec['direction']))/rec['den'];norm2=sum((q*q for q in S.entries()),arb(0));assert sum(S[j,j] for j in range(5))==0
    total=arb(0);sums=[arb(0),arb(0)];cnt=[]
    for du in (0,1):
        V=physical(c,lo,hi,du)
        H=V.transpose()*V;mid=np.array([[float(v.mid()) for v in row] for row in H.tolist()]);T=sp.Matrix(integer_reduce(mid)[1]);assert abs(T.det())==1
        W=V*am(T);g=W.transpose()*W
        packet=charges(g,v0,r0)
        A=-S if du else S;I=am(sp.eye(5));A2=A*A
        for p,(rows,w) in enumerate(packet,1):
            # Independently interpolate the order-four exterior polynomial of I+tA+t^2 A^2/2.
            def metric(t):
                h=I+t*A+t*t*A2/2
                return h if p==1 else wedge(h)
            mm,m,o,v,vv=[metric(k) for k in (-2,-1,0,1,2)]
            C=W if p==1 else wedge(W)
            h0,h1=enclose(C.transpose()*((mm-8*m+8*v-vv)/12)*C,rows)
            d0,d1=enclose(C.transpose()*((-mm+16*m-30*o+16*v-vv)/12)*C,rows)
            q0,q1=enclose(C.transpose()*o*C,rows);assert np.all(q0>0) and np.all(d1>=0)
            sl=np.maximum(0.,np.nextafter(np.maximum(np.maximum(0.,h0),-h1)**2,-np.inf))
            sr=np.nextafter(np.maximum(abs(h0),abs(h1))**2,np.inf)
            terms=([(0,-.25 if du else 1),(1,1 if du else -.25)] if p==1 else [(3 if du else 2,1)])
            for kind,co in terms:
                low,_=kernels_at(kind,q1);_,high=kernels_at(kind,q0)
                for d,aa,bb,sign in ((1,sl,sr,1),(0,np.maximum(0.,d0),d1,-1)):
                    l=np.nextafter(aa*low[:,d],-np.inf)
                    r=np.nextafter(bb*high[:,d],np.inf)
                    total+=arb(co*sign)*sum_positive(l,r,w)/(6*X4*X5)
            powers=np.frexp(q0)[1]-1
            sums[p-1]+=sum(arb(int(w[powers==k].sum()))/6*arb(2)**(-3*int(k)) for k in np.unique(powers));cnt.append(int(w.sum()))
    v,p=split_upper(*sums,v0,r0);tail=norm2*(5*(PI*(v0+1)+1)*v/2+50*p)/(X4*X5)
    return dict(gauss_weights_times_six=cnt,interval=list(map(float,bounds(total+arb(0,tail)))),tail=bounds(tail)[1])


def replay(item):
    name,idx,region,d=item;_,i,j,_=name.split('_');c=setup(int(i),int(j))[0]
    lo,hi=np.array(region);parts=[];stack=[('',lo,hi)];ctx.prec=140
    while stack:
        key,l,h=stack.pop()
        v=alternate(c,l,h,d)
        if v['interval'][1]<0:
            parts.append(dict(key=key,**v));continue
        if len(key)>=5:
            v=alternate(c,l,h,d,12,5.5)
            if v['interval'][1]<0:
                parts.append(dict(key=key,**v));continue
        assert len(key)<16,(name,idx,key,v)
        k=np.argmax(h-l);m=(l[k]+h[k])/2.
        a=h.copy();b=l.copy();a[k]=b[k]=m
        stack.extend([(key+'1',b,h),(key+'0',l,a)])
    return dict(patch=name,index=idx,region=region,subboxes=parts,interval=[min(z['interval'][0] for z in parts),max(z['interval'][1] for z in parts)])


if __name__=='__main__':
    pa=argparse.ArgumentParser();pa.add_argument('--only-repairs',action='store_true');pa.add_argument('--jobs',type=int,default=1)
    a=pa.parse_args();rows=json.loads((DATA/'three_fine_leaves.json').read_text())
    todo=[(r['patch'],-1,r['region'],r['certificate']) for r in rows]
    if not a.only_repairs:
        for f in sorted(MODELS.glob('*.gz')):
            z=json.load(gzip.open(f,'rt'))
            todo.extend((f.name,i,[l,h],d['directional']) for i,(l,h,d) in enumerate(z['negative']) if 'directional' in d)
    saved=DATA/'three_direction_cells';saved.mkdir(exist_ok=True)
    def record(k):return saved/(k[0].split('.')[0]+'_'+str(k[1])+'.json')
    with ProcessPoolExecutor(a.jobs) as workers:
        futures={workers.submit(replay,k):k for k in todo if not record(k).exists()}
        for f in as_completed(futures):
            r=f.result();record(futures[f]).write_text(json.dumps(r,separators=(',',':'))+'\n')
            print(r['patch'],r['index'],r['interval'],len(r['subboxes']),flush=True)
    report=[json.loads(record(k).read_text()) for k in todo]
    for k,r in zip(todo,report,strict=True):
        assert (r['patch'],r['index'],r['region'])==k[:3] and r['interval'][1]<0
        paths={z['key'] for z in r['subboxes']};assert len(paths)==len(r['subboxes'])
        def visit(path):
            if path in paths:paths.remove(path);return
            assert any(k.startswith(path) for k in paths)
            visit(path+'0');visit(path+'1')
        visit('');assert not paths
    target='three_direction_repair_replay.json' if a.only_repairs else 'three_direction_replay.json'
    (DATA/target).write_text(json.dumps(report,separators=(',',':'))+'\n')

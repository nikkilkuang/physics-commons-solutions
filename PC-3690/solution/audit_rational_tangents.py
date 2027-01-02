"""Reconstruct selected rank-five supports from integral Plücker tensors and Arb square roots."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np
import sympy as sy
from flint import arb,arb_mat,ctx

from ambient import bounds,chol
from ewald import PAIRS
from pivot_chart import OUT,base


@lru_cache(3)
def table(path=None):
    with (Path(path) if path is not None else OUT/'tangent_table.txt').open() as f:
        grid,cap,unit,_=map(int,f.readline().split())
        return grid,cap,unit,np.loadtxt(f,dtype=np.int64).reshape(4,grid*cap+1,2,2)


def compare(rows,indices,references,result,geom,offset,reciprocal=False,table_path=None):
    grid,cap,unit,T=table(table_path)
    ix,iy=PAIRS.T
    expected=[[arb_mat(5,5),arb_mat(5,5)] for _ in range(2)]
    intercept=[arb(x) for x in offset]
    counted=[0]*4
    for slot in range(4):
        s=slot%2;k0=grid if slot<2 else grid//2
        use=(rows[:,0]==slot)&(indices>=0)
        z=rows[use,1:];ks=indices[use]
        assert np.all((ks>=k0)&(ks<=grid*cap))
        P=geom.b if not s else geom.b.inv().T
        den=int(sy.ilcm(1,*[a.q for a in P]))
        P=np.asarray(den*P,np.int64)
        factor=geom.scale**(1-2*s)/(den**2*unit)
        kr=references[s];K=np.zeros((5,5),np.int64)
        for q,(a,b) in zip(kr,zip(*np.tril_indices(5))):
            assert a==b or q%2==0
            K[a,b]=K[b,a]=q if a==b else q//2
        assert sy.Matrix(K).is_positive_definite
        if slot<2:
            assert 5*int(abs(P).max())*int(abs(z).max())<2**28
            u=z[:,:5]@P.T;numer=u[:,:,None]*u[:,None,:]
            sq=np.ones(len(z),np.int64);wt=sq
        else:
            blade=np.zeros((len(z),5,5),np.int64)
            blade[:,ix,iy]=z;blade-=blade.transpose(0,2,1).copy()
            assert 25*int(abs(P).max())**2*int(abs(z).max())<2**29
            B=P@blade@P.T
            bmax=int(abs(B).max());kmax=int(abs(K).max())
            assert 250*bmax**2*kmax**2<2**62
            numer=-B@K@B
            sq=np.sum((K@B@K)[:,ix,iy]*B[:,ix,iy],axis=1)
            wt=np.array([sum(d for d in range(1,w+1) if w%d==0) for w in np.gcd.reduce(abs(z),axis=1)])
        assert np.all(sq>0)
        mult=numer.astype(object)*wt[:,None,None]
        indices_sorted=np.argsort(sq);order=np.split(indices_sorted,np.flatnonzero(np.diff(sq[indices_sorted]))+1)
        counts=[T[slot^int(reciprocal),ks,o,1] for o in range(2)]
        for o in range(2):
            intercept[o]+=arb(sum(int(t)*int(m) for t,m in zip(T[slot^int(reciprocal),ks,o,0],wt)))/unit
            tensors=mult*counts[o][:,None,None]
            for g in order:
                value=arb(int(sq[g[0]])).sqrt()
                M=arb_mat(tensors[g].sum(axis=0).tolist())
                expected[o][s]+=M*(factor/value)
        counted[slot]=len(z)
    gap=[];small=[]
    for o in range(2):
        iz,arr=result[o];diff=intercept[o]-arb(iz)
        assert diff>0;gap.append(bounds(diff)[0])
        for s in range(2):
            M=arb_mat(arr[s].tolist())-expected[o][s]
            L=chol(M)
            small.append(min(bounds(L[k,k]**2)[0] for k in range(5)))
    return dict(rows=counted,intercept_slack=gap,least_cholesky_pivot=min(small))


def work(args):
    folder,radius,number,*alternative=args;ctx.prec=176
    scalar=Path(alternative[0]) if alternative else OUT/'tangent_table.txt'
    path=OUT/folder;meta=json.loads((path/'domain.json').read_text())
    geom=base(meta['dimension'],meta['family'],meta['chart'])
    dd=np.load(path/'charges.npz');rows=dd['rows'];cut=dd['offsets']
    inp=path/f'tube_{radius}';pk=inp/'packets.txt'
    with pk.open() as f:offset=list(map(float,f.readline().split()[1:]))
    points=np.load(path/'support_points.npy')
    pts=points[np.linspace(0,len(points)-1,number,dtype=int)]
    centers=np.column_stack([np.exp(pts[:,:4]),np.exp(-np.sum(pts[:,:4],axis=1)),pts[:,4:]])
    root=OUT.parents[2];exe=root/'.build/pivot/rational_witness'
    with TemporaryDirectory(dir=root/'.build/scratch') as tmp:
        sample=Path(tmp)/'points.txt';np.savetxt(sample,centers,fmt='%.17g')
        res=subprocess.check_output([exe,inp/'input.txt',pk,scalar,path/'physical_charges.txt',sample],text=True)
    lines=iter(res.splitlines());records=[]
    for y in centers:
        packet,count=map(int,next(lines).split())
        ref=[list(map(int,next(lines).split())) for _ in range(2)]
        knots=np.fromstring(next(lines),dtype=np.int64,sep=' ')
        data=[(float(next(lines)),[np.fromstring(next(lines),sep=' ').reshape(5,5) for s in range(2)]) for o in range(2)]
        ch=rows[cut[packet]:cut[packet+1]]
        assert count==len(ch)==len(knots)
        r=compare(ch,knots,ref,data,geom,offset,table_path=scalar)
        records.append(dict(point=y.tolist(),packet=packet,**r))
    assert next(lines,None) is None
    z=dict(folder=folder,radius=radius,samples=records)
    if alternative:z['replacement_table']=str(scalar.resolve())
    (path/f'rational_support_audit_{radius}.json').write_text(json.dumps(z)+'\n')
    print(folder,number,min(t['least_cholesky_pivot'] for t in records),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('folders',nargs='+');p.add_argument('--radius',type=int,default=300)
    p.add_argument('--samples',type=int,default=4);p.add_argument('--jobs',type=int,default=1)
    args=p.parse_args()
    with ProcessPoolExecutor(args.jobs) as ex:list(ex.map(work,[(f,args.radius,args.samples) for f in args.folders]))

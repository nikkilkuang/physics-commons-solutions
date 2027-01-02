"""Prepare rank-five unit-diagonal Gram chambers for a common determinant and inverse comparison."""
import argparse
from itertools import combinations,product
import json
from pathlib import Path
import numpy as np
from scipy.stats import qmc

from basis_chamber_packet import CENTER,TRI,unpack
from basis_chamber_coning import chamber
from pivot_chart import OUT
from pivot_packets import export as make_packets

ED=list(combinations(range(5),2))


def prepare(i,templates=24):
    root=OUT.parent/'well_gram'/f'{i:02d}';root.mkdir(parents=True,exist_ok=True)
    row,pts,fac=chamber(i);s=np.array(row['sign'])
    with (root/'shape.txt').open('w') as f:
        np.savetxt(f,s[None,:],fmt='%d')
        mats=np.array(row['facets'],np.int64)
        f.write(f'{len(mats)}\n');np.savetxt(f,mats,fmt='%d')
        d=np.load(CENTER.parent/f'packet_{i:02d}.npz')
        src=np.load(CENTER)
        assert np.array_equal(src['packed'][d['idx']],d['grams']) and np.array_equal(src['types'][d['idx']],d['types'])
        C=unpack(d['grams'].astype(float));C/=np.linalg.det(C)[:,None,None]**.2
        J=np.linalg.inv(C)
        f.write(f'{len(J)}\n')
        for x,y,kind in zip(J,C,d['types']):
            # The extension threshold is the previously verified paired-trace consequence of r>1/2.
            L=10.76 if kind<2 else 10.25
            a=np.r_[L,x[np.tril_indices(5)],y[np.tril_indices(5)]]
            np.savetxt(f,a[None,:],fmt='%.17g')
    G=np.broadcast_to(np.eye(5),(len(pts),5,5)).copy()
    q=pts[:,1:]/pts[:,:1]*s/2
    for k,(j,l) in enumerate(ED):G[:,j,l]=G[:,l,j]=q[:,k]
    rng=np.random.default_rng([369014,83,i]);candidates=[]
    mult=max(15*templates,450)
    for j in range(mult*6):
        n=int(rng.integers(1,8));ids=rng.choice(len(G),n,replace=False);w=rng.dirichlet(np.full(n,.7))
        M=np.einsum('n,nij->ij',w,G[ids])
        q=np.linalg.det(M)**-.2
        if 1.19<q<1.48:candidates.append(q*M)
        if len(candidates)>=mult:break
    assert len(candidates)>=templates
    X=np.stack(candidates);Z=np.linalg.cholesky(X).transpose(0,2,1);h=np.diagonal(Z,axis1=1,axis2=2);z=Z/h[:,:,None]
    points=np.column_stack([2.*np.log(h[:,:4]),z[:,np.triu_indices(5,1)[0],np.triu_indices(5,1)[1]]])
    np.save(root/'support_points.npy',points)
    (root/'domain.json').write_text(json.dumps(dict(dimension=14,family=0,chart=0,prefix='',global_min=True,well_chamber=i))+'\n')
    make_packets(root,templates,6.5,2.9,[])
    return root


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('chambers',nargs='+',type=int);p.add_argument('--templates',type=int,default=24)
    a=p.parse_args()
    for i in a.chambers:print(prepare(i,a.templates),flush=True)

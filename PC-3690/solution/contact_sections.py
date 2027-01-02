"""A common integral presentation of the surviving well-rounded shortest-vector faces."""
import argparse
from collections import Counter
from itertools import combinations
import json
from functools import lru_cache
from time import perf_counter

from flint import fmpz_mat
import numpy as np
import sympy as sp

from cofactor_moments import COORD,minors
from cone_marks import canonical,chart
from equal_basis_domain import EDGES,FOLDER as BASIS
from minimal_faces import FOLDER


def frame_indices(V,r):
    ss=np.array(list(combinations(range(len(V)),r)),np.int64)
    ws=minors(V,ss,COORD[r])
    ind=np.gcd.reduce(abs(ws),axis=1)
    if ind.max()>1:
        j=np.where(ind>1)[0][0]
        return dict(frame=ss[j].tolist(),index=int(ind[j]))
    return None


def present(V):
    # Canonical signed bases by successive Gram entries in the intrinsic metric.
    n=len(V)
    S=sp.Matrix(V.T@V)
    J=np.array(S.adjugate(),np.int64)
    z=np.concatenate([V,-V]);G=z@J@z.T;G//=np.gcd.reduce(abs(G.ravel()))
    norms=G.diagonal()
    starts=[(j,) for j in np.flatnonzero(norms[:n]==min(norms))]
    for k in range(1,5):
        best=None;next_=[]
        for basis in starts:
            sub=G[np.ix_(basis,basis)]
            # All surviving prefixes have the same exact Gram matrix.
            det=int(fmpz_mat(sub.tolist()).det())
            inv=np.rint(np.linalg.inv(sub)*det).astype(np.int64)
            assert np.array_equal(sub@inv,det*np.eye(k,dtype=np.int64))
            v=G[:,list(basis)]
            cond=norms*det-np.sum((v@inv)*v,axis=1)>0
            for j in np.flatnonzero(cond):
                key=(int(norms[j]),*map(int,v[j]))
                if best is None or key<best:best=key;next_=[(*basis,int(j))]
                elif key==best:next_.append((*basis,int(j)))
        starts=next_
    best=None;witness=None
    for ids in starts:
        B=z[list(ids)].T
        inv=np.rint(np.linalg.inv(B)).astype(np.int64)
        assert np.array_equal(B@inv,np.eye(5,dtype=np.int64))
        label=tuple(sorted(canonical(v) for v in V@inv.T))
        if best is None or label<best:best=label;witness=B
    return best,witness


def generate(low):
    master={};bad=[];short=[];nfaces=0
    for name in ('D5','A5','A5plus2'):
        ref=chart(name)[3]
        for r in json.loads((FOLDER/f'{name}_5.json').read_text())['rows']:
            if r['lines']<low:continue
            ids=np.flatnonzero(r['mask']>>np.arange(len(ref))&1);V=ref[ids];nfaces+=1
            witness=frame_indices(V,r['rank'])
            if witness:
                bad.append([name,r['mask'],witness]);continue
            if r['rank']<5:
                short.append([name,r['mask'],r['lines'],r['rank'],r['fixed_dimension']]);continue
            key,B=present(V)
            if key not in master:master[key]=[]
            master[key].append(dict(name=name,mask=r['mask'],basis=B.tolist(),fixed_dim=r['fixed_dimension']))
    vs=np.load(BASIS/'vertices.npz')['points'];records=[]
    for k,(key,rr) in enumerate(sorted(master.items(),key=lambda pair:(-len(pair[0]),pair[0]))):
        active=face_of(key,vs)
        assert len(active)>0
        records.append(dict(index=k,lines=len(key),vectors=[list(a) for a in key],presentations=rr,
                            vertices=len(active),fixed_dim=min(v['fixed_dim'] for v in rr)))
    return dict(minimum=low,checked=nfaces,nonprimitive=bad,lower_rank=short,sections=records)


def face_of(key,vs):
    z=np.array(key,np.int64)
    c=z[:,[i for i,j in EDGES]]*z[:,[j for i,j in EDGES]]
    norms=4*np.sum(z*z,axis=1)
    sel=np.ones(len(vs),np.bool_)
    for coeff,norm in zip(c,norms):
        sel&=(2*(vs@coeff)+norm==4)
    return np.flatnonzero(sel)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--minimum',type=int,default=8);a=p.parse_args()
    at=perf_counter();rs=generate(a.minimum)
    (FOLDER/f'sections_{a.minimum}.json').write_text(json.dumps(rs,separators=(',',':'))+'\n')
    print('faces',rs['checked'],'nonprimitive',len(rs['nonprimitive']),'lower rank',len(rs['lower_rank']),flush=True)
    for n in range(20,a.minimum-1,-1):
        top=[q['vertices'] for q in rs['sections'] if q['lines']==n and q['fixed_dim']>7]
        few=[r[1:] for r in rs['lower_rank'] if r[2]==n and r[-1]>7]
        print(n,'remaining',len(top),'vertices',min(top,default=0),max(top,default=0),'lower rank',len(few),flush=True)
    print('seconds',perf_counter()-at)

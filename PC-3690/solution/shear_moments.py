"""Lower-bound proposals from matching Fourier characters on binary and ternary fibres."""
import argparse
from collections import defaultdict
from functools import lru_cache
from itertools import product
from pathlib import Path
from time import perf_counter
import json

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

from ewald import energy
from parabolic23 import Expansion,gram
from rank23_fibres import shifts
from flat_support import DATA


def rank_one_parts(w):
    m=int(np.gcd.reduce(abs(w).ravel()))
    j=np.flatnonzero(w.any(axis=1))[0]
    a=w[j]//np.gcd.reduce(abs(w[j]))
    if next(i for i in a if i)<0:
        a=-a
    j=np.flatnonzero(a)[0]
    b=w[:,j]//(a[j]*m)
    if next(i for i in b if i)<0:
        b=-b
    return tuple(a),tuple(b),m


def permitted(G,h,systole,mesh,kz=None,upper=None,arc=None):
    pts=shifts(len(G),mesh)
    margin=1.e-9
    if kz is not None:
        for j in range(1,int(np.sqrt(kz/h))+1):
            y=j*pts[:,1]
            pts=pts[j*j*h+kz*(y-np.rint(y))**2>=kz-margin]
    # Every vector in a fibre is an admissible systole probe.
    invnorm=np.sqrt(np.diag(np.linalg.inv(G)))
    for j in range(1,max(1,int(np.sqrt(systole/h)))+1):
        radius=(upper if j==1 and upper is not None else systole)-j*j*h
        if radius<=0:
            continue
        caps=np.ceil(j/2+np.sqrt(radius)*invnorm).astype(int)
        v=np.array(list(product(*[range(-n,n+1) for n in caps])))
        near=[]
        for i in range(0,len(pts),320):
            dif=j*pts[i:i+320,None]+v[None]
            near.extend((np.einsum('bvi,ij,bvj->bv',dif,G,dif,optimize=True)).min(axis=1))
        q=np.array(near)+j*j*h
        good=q>=systole-margin
        if j==1 and upper is not None:
            good &= q<=upper+margin
        pts=pts[good]
    if arc is not None:
        v,low,high=arc
        z=np.cos(2*np.pi*(pts@v))
        pts=pts[(low-margin<=z)&(z<=high+margin)]
    return pts


class Torus:
    def __init__(self,B,C,obj,cut=16.,threshold=1.e-5):
        self.B=B;self.C=C;self.obj=obj
        spec=Expansion(B,C,cut,12)
        self.ct=spec.const[obj]
        self.F0=energy(gram(B,C,np.zeros((2,3))),5.5,14.)[obj]
        rows=spec.freq[:spec.n1].reshape(-1,2,3)
        weights=spec.coeff[:spec.n1,obj]
        ids=np.flatnonzero(weights>=threshold)
        self.w=weights[ids];self.F=rows[ids]
        self.other=self.F0-self.ct-self.w.sum()
        self.groups=[];self.keys=[];self.rank2_mass=spec.coeff[spec.n1:,obj].sum()
        tags=[rank_one_parts(w) for w in self.F]
        for side in [0,1]:
            bucket=defaultdict(list)
            for i,(a,b,m) in enumerate(tags):
                bucket[a if not side else b].append((i,np.array(b if not side else a)*m))
            for key,values in bucket.items():
                G=B if not side else C
                K=np.linalg.inv(C if not side else B)
                h=key@K@np.array(key)
                idx=np.array([i for i,v in values])
                v=np.array([v for i,v in values])
                self.keys.append((side,key))
                self.groups.append((side,G,h,idx,v))

    def fit(self,lower,meshes,kz=None,upper=None,arcs=None):
        n=len(self.w);ng=len(self.groups)
        parts=[];right=[];sizes=[];stores=[]
        for j,g in enumerate(self.groups):
            side,G,h,ids,v=g
            pos=permitted(G,h,lower[side],meshes[side],kz if side==0 else None,
                          None if not upper else upper.get(self.keys[j]),None if not arcs else arcs.get(self.keys[j]))
            if not len(pos):
                return dict(empty=self.keys[j])
            C=np.cos(2*np.pi*pos@v.T)
            sizes.append(len(pos));stores.append((ids,C,side))
        # Columns exchange against the two or three-dimensional angular grids.
        active=[set(range(0,len(C),max(1,len(C)//18))) for _,C,_ in stores]
        for it in range(80):
            rr=[];cc=[];vals=[];rhs=[];start=0
            for j,(ids,C,side) in enumerate(stores):
                k=np.fromiter(sorted(active[j]),int)
                A=C[k]
                rr.extend([np.repeat(np.arange(start,start+len(k)),len(ids)),np.arange(start,start+len(k))])
                cc.extend([np.tile(ids,len(k)),np.full(len(k),n+j)])
                vals.extend([(A if side else -A).ravel(),np.ones(len(k))])
                rhs.extend(A@self.w[ids] if side else np.zeros(len(k)))
                start+=len(k)
            M=sparse.csr_matrix((np.concatenate(vals),(np.concatenate(rr),np.concatenate(cc))),shape=(start,n+ng))
            # A modest bound avoids poorly conditioned cancellations on very
            # small Fourier weights. The bound may be removed for other fits.
            cap=np.maximum(self.w*3,.003)
            lp=linprog(np.r_[np.zeros(n),-np.ones(ng)],A_ub=M,b_ub=np.array(rhs),
                       bounds=list(zip(-cap,cap))+[(None,None)]*ng,method='highs',
                       options=dict(primal_feasibility_tolerance=1.e-9,dual_feasibility_tolerance=1.e-9))
            if not lp.success:
                return dict(error=lp.message,iteration=it)
            alloc=lp.x[:n];mins=[]
            added=0
            for j,(ids,C,side) in enumerate(stores):
                w=self.w[ids]-alloc[ids] if side else alloc[ids]
                v=C@w;mins.append(v.min())
                if v.min()<lp.x[n+j]-3.e-9:
                    take=np.argsort(v)[:3]
                    before=len(active[j]);active[j].update(map(int,take));added+=len(active[j])-before
            if not added:
                break
        return dict(proposal=self.ct-self.other+sum(mins),constant=self.ct,tail_mass=self.other,
                    first_rank2_mass=self.rank2_mass,rank1=len(self.w),groups=ng,grid=sum(sizes),
                    active=sum(map(len,active)),iteration=it,weights=alloc.tolist(),mins=mins,
                    matrices=self.F.tolist(),coefficients=self.w.tolist(),keys=self.keys)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--shape',type=int);p.add_argument('--objective',choices=['Wilson','E3'],default='Wilson')
    p.add_argument('--cut',type=float,default=16);p.add_argument('--threshold',type=float,default=1.e-4)
    p.add_argument('--meshes',nargs=2,type=int,default=[22,12]);p.add_argument('--free',action='store_true')
    p.add_argument('--out',type=Path);a=p.parse_args();at=perf_counter()
    B=np.array([[1.35,.54],[.54,1.416]]);C=np.eye(3)+np.ones((3,3))
    C*=(np.linalg.det(B)/np.linalg.det(C))**(1/3)
    q,r,b=1.35,1.33,1.20
    if a.shape is not None:
        rec=json.loads((DATA/'rank23_shapes.json').read_text())[a.shape]
        # The source Gram is oriented with its shorter squared systole first.
        H=np.array(rec['H'])
        if rec['side']:
            H=np.linalg.inv(H)
        from rank23_survey import kz_basis,shortest
        U=kz_basis(H);G=U.T@H@U;B=G[:2,:2];C=np.linalg.inv(G)[2:,2:]
        V=kz_basis(C);C=V.T@C@V
        q=B[0,0];r=shortest(np.linalg.inv(H))[0];b=np.linalg.det(B)/q
    j=1+(a.objective=='Wilson')
    model=Torus(B,C,j,a.cut,a.threshold)
    z=model.fit([0.,0.] if a.free else [q,r],a.meshes,None if a.free else b)
    z.update(B=B.tolist(),C=C.tolist(),objective=a.objective,seconds=perf_counter()-at)
    if a.out:
        a.out.write_text(json.dumps(z,default=lambda s:s.item() if hasattr(s,'item') else list(s))+'\n')
    print({k:v for k,v in z.items() if k not in ('B','C','weights','keys','matrices','coefficients','mins')},flush=True)

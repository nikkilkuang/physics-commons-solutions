"""Conic proposals for the rank-five physical-matrix comparison, with point-group block reduction."""
import argparse,json
from collections import Counter
from itertools import combinations_with_replacement
from pathlib import Path
from time import perf_counter

import clarabel
import numpy as np
from scipy import sparse
from scipy.linalg import qr, null_space
from scipy.sparse.csgraph import connected_components

from matrix_relax import PureBlock, PositiveBlock, times
from matrix_variation import VariationalMatrix


def sample(m):
    rng=np.random.default_rng(3690537);N=52
    proj=np.eye(5) if m.dim==5 else null_space(np.ones((1,6)))
    a=[]
    for j in range(N):
        q=np.linalg.qr(rng.normal(size=(5,5)))[0]
        lam=rng.normal(size=5);lam-=lam.mean();lam*=rng.uniform(.45,1.7)/np.linalg.norm(lam)
        row=[]
        for sg in [1,-1]:
            T=(proj@q*np.expm1(sg*lam))@(proj@q).T
            row.extend(T[i,k] for i,k in m.coord)
        a.append(row)
    x=np.asarray(a)
    pools=[[] for k in m.keys]
    for key,j in m.tag.items():pools[j].append(key)
    return np.array([np.prod(x[:,np.array(keys,dtype=int)],axis=2).mean() if keys[0] else 1. for keys in pools])


def character_grams(m,y,describe=False):
    parity={}
    for mon in m.monomials:
        chi=0
        for i in mon:chi^=int(m.mask[i])
        parity.setdefault(chi,[]).append(mon)
    used=set()
    for chi,mons in parity.items():
        if chi.bit_count() in used:continue
        used.add(chi.bit_count())
        marked=[i for i in range(m.dim) if (chi>>i)&1]
        clean=[i for i in range(m.dim) if not ((chi>>i)&1)]
        swaps=[(v[i],v[i+1]) for v in [marked,clean] for i in range(0,len(v)-1,2)]
        H=[]
        for j in range(1<<len(swaps)):
            perm=list(range(m.dim))
            for k,(a,b) in enumerate(swaps):
                if (j>>k)&1:perm[a],perm[b]=b,a
            pm=[m.coord.index(tuple(sorted((perm[a],perm[b])))) for a,b in m.coord]
            H.append(pm+[k+15 for k in pm])
        pieces=[[] for h in H];seen=set()
        for mon in mons:
            if mon in seen:continue
            keys=[tuple(sorted(p[k] for k in mon)) for p in H]
            seen.update(keys)
            for ir in range(len(H)):
                P=Counter()
                for h,k in enumerate(keys):P[k]+=(-1)**((ir&h).bit_count())
                d=max(abs(v) for v in P.values())
                if d:pieces[ir].append({k:v//d for k,v in P.items() if v})
        for polys in pieces:
            if not polys:continue
            B=np.zeros((len(polys),len(polys),m.n))
            for i,P in enumerate(polys):
                for j,Q in enumerate(polys[:i+1]):
                    B[i,j]=B[j,i]=m.row(times(P,Q))
            G=B@y
            diag=np.sqrt(np.maximum(G.diagonal(),1.e-13))
            V=G/np.outer(diag,diag)
            _,R,idx=qr(V,pivoting=True,mode='economic')
            rank=sum(abs(R.diagonal())>1.e-8)
            ids=sorted(idx[:rank])
            if not ids:continue
            scale=np.exp2(np.rint(-np.log2(diag[ids])))
            if describe:
                yield [polys[i] for i in ids],scale
            else:
                yield B[ids][:,ids]*np.outer(scale,scale)[:,:,None]


def local_grams(B,m,y,describe=False):
    n=B.l
    A=np.zeros((n,n,m.n+1))
    i,j=np.indices((n,n))
    for v,ids in B.terms:
        np.add.at(A,(i,j,ids),v)
    A=A[:,:,:m.n]
    # Connected components split exact invariant sign characters whenever the
    # physical linear gate retains part of the signed symmetry.
    edges=np.max(abs(A),axis=2)>0
    nc,lab=connected_components(sparse.csr_matrix(edges),directed=False)
    for k in range(nc):
        ix=np.flatnonzero(lab==k);Q=A[ix][:,ix]
        if not Q.any():continue
        dd=abs((Q@y).diagonal())
        scales=np.exp2(np.rint(-np.log2(np.sqrt(np.maximum(dd,.0001)))))
        if describe:
            yield ix,scales
        else:
            yield Q*np.outer(scales,scales)[:,:,None]


def solve(P,verbose=False,witness=None):
    at=perf_counter();m=P.M;ny=m.n;nw=len(P.cost)-ny
    yp=sample(m)
    blocks=list(character_grams(m,yp))
    for B in P.blocks:
        if isinstance(B,PositiveBlock):blocks.extend(local_grams(B,m,yp))
    N=len(P.cost);yy=sparse.eye(ny,format='csc')
    zrs=lambda nr:sparse.csc_matrix((nr,nw))
    first=sparse.vstack([P.eq,sparse.hstack([yy[:1],zrs(1)])],format='csc')
    scalar=sparse.vstack([sparse.hstack([yy[1:],zrs(ny-1)]),sparse.hstack([-yy[1:],zrs(ny-1)]),
                          sparse.hstack([sparse.csr_matrix((nw,ny)),-sparse.eye(nw)])],format='csc')
    mats=[first,scalar]
    rhs=[np.r_[P.rhs,1.],np.r_[[t[1] for t in P.ybounds[1:]],[-t[0] for t in P.ybounds[1:]],np.zeros(nw)]]
    cones=[clarabel.ZeroConeT(first.shape[0]),clarabel.NonnegativeConeT(scalar.shape[0])]
    for B in blocks:
        j,i=np.tril_indices(len(B))
        z=sparse.csc_matrix(-np.where(j==i,1.,np.sqrt(2.))[:,None]*B[i,j])
        mats.append(sparse.hstack([z,zrs(len(j))]))
        rhs.append(np.zeros(len(j)));cones.append(clarabel.PSDTriangleConeT(len(B)))
    A=sparse.vstack(mats,format='csc')
    print('cones',[len(B) for B in blocks if len(B)>3],A.shape,A.nnz,'built',round(perf_counter()-at,2),flush=True)
    cfg=clarabel.DefaultSettings();cfg.verbose=verbose;cfg.max_threads=1;cfg.max_iter=100
    cfg.chordal_decomposition_enable=False
    cfg.tol_feas=cfg.tol_gap_abs=cfg.tol_gap_rel=1.e-8
    engine=clarabel.DefaultSolver(sparse.csc_matrix((N,N)),P.cost,A,np.concatenate(rhs),cones,cfg)
    result=engine.solve()
    value=result.obj_val+P.base;dual=result.obj_val_dual+P.base
    if witness:
        dualvar=np.asarray(result.z);pos=len(m.eqs)
        shell=[]
        for (s,j,b,n,arr,val,coeff),sc in zip(P.shells,P.mark_scales):
            v=-dualvar[pos:pos+len(sc)]/sc;pos+=len(sc)
            shell.append([s,j,v.tolist()])
        nh=2*(P.heat+1);ng=0 if P.dg<0 else 2*(P.dg+1)+1
        heat=dualvar[pos:pos+nh];pos+=nh
        deriv=dualvar[pos:pos+ng];pos+=ng
        spectral=[]
        if P.extra:
            tags,ss=P.extra['tags'],P.extra['scale']
            spectral=[(k,-c/sc) for k,c,sc in zip(tags,dualvar[pos:pos+len(ss)],ss)]
            pos+=len(ss)
        assert pos==len(P.rhs)
        factors=[];pos=first.shape[0]+scalar.shape[0]
        for M in blocks:
            j,i=np.tril_indices(len(M))
            v=dualvar[pos:pos+len(j)];pos+=len(j)
            B=np.empty((len(M),len(M)))
            B[i,j]=B[j,i]=v/np.where(i==j,1.,np.sqrt(2.))
            eig,V=np.linalg.eigh(B)
            L=V*np.sqrt(np.maximum(eig,0.))[None,:]
            factors.append(L.tolist())
        assert pos==len(dualvar)
        w=dict(chart=m.chart,objective=P.obj,reverse=P.reverse,shape=P.range,floors=P.floor_pair,
               degree=P.heat,derivative=P.dg,sector=P.spectral_sector,heat=heat.tolist(),gradient=deriv.tolist(),
               shells=shell,spectral=spectral,equality=dualvar[:len(m.eqs)].tolist(),factors=factors)
        if P.physical_sector:w['physical_sector']=P.physical_sector
        if P.area_floor!=513/512:w['area_floor']=P.area_floor
        if P.frame:w['frame']=P.frame
        if P.center_mode:w['center_mode']=P.center_mode
        witness.parent.mkdir(exist_ok=True)
        witness.write_text(json.dumps(w,separators=(',',':'))+'\n')
    return dict(status=str(result.status),objective=P.obj,chart=P.M.chart,reverse=P.reverse,shape=P.range,
                value=value,dual=dual,seconds=perf_counter()-at,iterations=result.iterations,primal_residual=result.r_prim,
                dual_residual=result.r_dual,moments=list(result.x[:ny]))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('chart');p.add_argument('obj');p.add_argument('lo',type=float);p.add_argument('hi',type=float)
    p.add_argument('--reverse',type=int,default=0);p.add_argument('--marks',type=int,default=12);p.add_argument('--grid',type=int,default=32)
    p.add_argument('--heat',type=int,default=5);p.add_argument('--derivative',type=int,default=1);p.add_argument('--spectral',type=int,default=4)
    p.add_argument('--floor',nargs=2,type=float);p.add_argument('--sector');p.add_argument('--verbose',action='store_true')
    p.add_argument('--out',type=Path);p.add_argument('--witness',type=Path)
    p.add_argument('--physical-sector',action='store_true')
    a=p.parse_args()
    M=VariationalMatrix(a.chart,a.obj,a.reverse,a.lo,a.hi,a.marks,a.grid,a.floor,a.spectral,a.sector,a.heat,a.derivative,a.physical_sector)
    z=solve(M,a.verbose,a.witness)
    if a.out:a.out.parent.mkdir(exist_ok=True);a.out.write_text(json.dumps(z,separators=(',',':'))+'\n')
    print(z['status'],z['value'],z['dual'],z['iterations'],z['seconds'],flush=True)

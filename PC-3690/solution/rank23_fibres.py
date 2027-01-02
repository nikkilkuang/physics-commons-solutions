"""Group rank-zero and rank-one projection charges on each primitive fibre."""
import argparse
from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import ceil, gcd
from pathlib import Path
from time import perf_counter
import json

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

from flat_support import DATA
from rank23_heat import PlaneHeat
from rank23_functional import Section, constraints
from spectral_bound import sj


def integer_vectors(G,radius,primitive=False):
    caps=np.ceil(np.sqrt(radius*np.diag(np.linalg.inv(G)))).astype(int)
    out=[]
    for z in product(*[range(-k,k+1) for k in caps]):
        if not any(z) or next(c for c in z if c)<0:
            continue
        if primitive and gcd(*z)!=1:
            continue
        v=np.array(z,dtype=int)
        h=v@G@v
        if h<=radius+1.e-8:
            out.append((v,h))
    return out


def shifts(d,mesh):
    # Points differing by integral translation or global reflection are equivalent.
    ix=[t for t in product(range(mesh),repeat=d) if t<=tuple((-v)%mesh for v in t)]
    a=np.array(ix)/mesh
    return np.where(a>.5,a-1,a)


def sample_packet(G,h,alpha,radii,tapers):
    # The squared lower projection is j^2 h. A line section may be nonprimitive.
    inv=np.linalg.inv(G)
    d=len(G)
    rv,ra=np.array(radii)+np.array(tapers)
    vectors=integer_vectors(G,ra*ra/h)
    active={p:[] for p in (1,2)}
    js=int(np.ceil(np.sqrt(rv/h)))
    for j in range(1,js+1):
        base=j*j*h
        if base>rv+1.e-10:
            continue
        caps=np.ceil(np.sqrt(np.maximum(rv-base,0)*np.diag(inv))+j/2).astype(int)
        coords=np.array(list(product(*[range(-i,i+1) for i in caps])))
        Y=coords[None]+j*alpha[:,None]
        Q=base+np.einsum('bni,ij,bnj->bn',Y,G,Y,optimize=True)
        include=np.min(Q,axis=0)<rv+1.e-9
        if include.any():
            active[1].append((Q[:,include],np.full(include.sum(),base)))
    for a,g0 in vectors:
        i=int(abs(a).argmax())
        cols=[k for k in range(d) if k!=i]
        # |a_i b_k-a_k b_i| is bounded by the area times the dual minor norm
        # plus the displacement of b by j alpha.
        minord=np.sqrt([inv[i,i]*inv[k,k]-inv[i,k]**2 for k in cols])
        K=g0*G-np.outer(G@a,G@a)
        for j in range(1,int(np.sqrt(ra*ra/(g0*h))+1.e-8)+1):
            base=j*j*h*g0
            dlim=np.sqrt(max(ra*ra-base,0.))
            cap=np.ceil((dlim*minord+abs(a[cols])*(abs(a[i])-1+j/2))/abs(a[i])+j/2).astype(int)
            ranges=[range(abs(a[i])) if k==i else range(-cap[cols.index(k)],cap[cols.index(k)]+1)
                    for k in range(d)]
            v=np.array(list(product(*ranges)))
            Y=v[None]+j*alpha[:,None]
            Q=base+np.einsum('bni,ij,bnj->bn',Y,K,Y,optimize=True)
            include=np.min(Q,axis=0)<ra*ra+1.e-9
            if include.any():
                active[2].append((np.sqrt(Q[:,include]),np.full(include.sum(),base)))
    return active


def weighted(model,slot,t,projection,binary,limit,taper):
    p=1+slot//2
    P,keys,K=model.tables[slot]
    n=len(t);N=len(model.labels)
    need=sorted(set(keys)|set(model.physical[slot].k))
    coeff=np.array([float(model.physical[slot].k.get(k,0)) for k in need])
    out=np.zeros((n,N));f=np.zeros(n)
    for i in range(0,t.shape[1],40):
        s=t[:,i:i+40]
        x=p*np.pi*s
        ratio=projection[None,i:i+40]/s**p
        w=np.clip((limit+taper-s)/taper,0,1)*np.exp(-x)/s**(p-1)
        M=(p-ratio if binary else ratio)
        D=1-ratio if p==2 and binary else np.zeros_like(ratio)
        ang=np.moveaxis(model.moments(M,D)*w[:,:,None],2,1)
        X=np.stack([x**k for k in range(len(P))],axis=2)
        Z=np.stack([sj(k,x) for k in need],axis=2)
        out+=(np.swapaxes(ang@X,1,2).reshape(n,-1)@P.reshape(len(P)*len(model.angles),N))
        if keys:
            rr=ang@Z[:,:,[need.index(k) for k in keys]]
            out+=np.swapaxes(rr,1,2).reshape(n,-1)@K.reshape(len(keys)*len(model.angles),N)
        f+=np.einsum('bn,bnk,k->b',w,Z,coeff)
    return out,f


def fibres(section,radii,mesh,tapers=(.25,.14)):
    rows=[]
    for slot,G,other in [(section.side,section.B,section.C),(1-section.side,section.C,section.B)]:
        binary=slot==section.side
        L=section.floor[slot]
        # If a fixed horizontal vector violates the putative floor this
        # geometry is infeasible. Pilot uses actual short horizontal lengths.
        g0=min(v for _,v in integer_vectors(G,np.diag(G).min()+1.e-8))
        hmax=max(radii[0],radii[1]**2/g0)
        groups=defaultdict(list)
        for z,h in integer_vectors(np.linalg.inv(other),hmax,True):
            groups[round(float(h),9)].append((z,h))
        all_a=shifts(len(G),mesh)
        for rounded,vec in sorted(groups.items()):
            h=vec[0][1];alpha=all_a
            mats=[];fs=[];valids=[]
            for k in range(0,len(alpha),96):
                a=alpha[k:k+96];packet=sample_packet(G,h,a,radii,tapers)
                mat=np.zeros((len(a),len(section.heat.labels)))
                f=np.zeros(len(a));valid=np.ones(len(a),bool)
                if binary:
                    b2=section.D/section.B[0,0]
                    for j in range(1,int(np.sqrt(b2/h))+1):
                        y=j*a[:,1]
                        valid &= j*j*h+b2*(y-np.rint(y))**2>=b2-1.e-8
                for p in (1,2):
                    if not packet[p]:
                        continue
                    t=np.column_stack([ts for ts,b in packet[p]])
                    pr=np.concatenate([b for ts,b in packet[p]])
                    floor=L if p==1 else section.area[slot]
                    valid &= np.min(t,axis=1)>=floor-1.e-8
                    m,y=weighted(section.heat,slot+2*(p-1),t,pr,binary,radii[p-1],tapers[p-1])
                    mat+=m;f+=y
                mats.append(mat[valid]);fs.append(f[valid]);valids.append(a[valid])
            z=np.vstack(mats);cost=np.concatenate(fs);pts=np.vstack(valids)
            rows.append(dict(side=slot,vectors=[v.tolist() for v,_ in vec],count=len(vec),h=h,A=z,f=cost,alpha=pts))
    return rows


def fit_fibres(section,radii,mesh,goal,step,sub,delta=.002):
    model=section.heat;n=len(model.labels)
    M,f=constraints(section,step,sub,delta,grouped=radii)
    groups=fibres(section,radii,mesh)
    sizes=[(g['side'],round(g['h'],6),g['count'],len(g['f'])) for g in groups]
    if any(not len(g['f']) for g in groups):
        return dict(empty=True,sizes=sizes)
    ng=len(groups);co,offset=section.known()
    eye=np.eye(ng)
    M=np.vstack([np.column_stack([M,np.zeros((len(M),ng))])]+[
        np.column_stack([g['A'],np.tile(eye[i],(len(g['f']),1))]) for i,g in enumerate(groups)])
    f=np.r_[f,np.concatenate([g['f'] for g in groups])]
    co=np.r_[co,[g['count'] for g in groups]]
    nvar=n+ng
    H=set(model.hessian)
    bounds=[(0 if i in H else -2500.,2500.) for i in range(n)]+[(-50.,50.)]*ng
    eig=sparse.eye(nvar,format='csr')
    ids=set(range(0,len(f),max(1,len(f)//800)))
    pos=len(f)-sum(len(g['f']) for g in groups)
    for g in groups:
        ids.update(range(pos,pos+len(g['f']),max(1,len(g['f'])//18)))
        pos+=len(g['f'])
    options=dict(primal_feasibility_tolerance=1.e-9,dual_feasibility_tolerance=1.e-9)
    for k in range(90):
        idx=list(sorted(ids));R=M[idx];b=f[idx]
        if goal is None:
            lp=linprog(-co,A_ub=R,b_ub=b,bounds=bounds,method='highs',options=options)
        else:
            R=np.vstack([R,-co]);b=np.r_[b,offset-goal]
            T=sparse.vstack([sparse.hstack([R,sparse.csr_matrix(R.shape)]),
                             sparse.hstack([eig,-eig]),sparse.hstack([-eig,-eig])],format='csr')
            lp=linprog(np.r_[np.zeros(nvar),np.ones(nvar)],A_ub=T,b_ub=np.r_[b,np.zeros(2*nvar)],
                       bounds=bounds+[(0,None)]*nvar,method='highs',options=options)
        if not lp.success:
            return dict(error=lp.message,sizes=sizes,rows=len(f),iteration=k)
        out=lp.x[:nvar];gap=M@out-f
        if gap.max()<2.e-8:
            break
        before=len(ids);count=(len(f)+149)//150
        G=np.pad(gap,(0,150*count-len(f)),constant_values=-np.inf).reshape(count,150)
        pick=150*np.arange(count)+G.argmax(axis=1)
        ids.update(map(int,pick[gap[pick]>2.e-9]))
        if len(ids)==before:
            break
    return dict(proposal=offset+co@out,coeff=out[:n].tolist(),fibre_bounds=out[n:].tolist(),sizes=sizes,
                worst=gap.max(),iteration=k,rows=len(f),active=len(ids),norm=sum(abs(out)))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('objective',choices=['E3','Wilson']);p.add_argument('--side',type=int,default=0)
    p.add_argument('--q',type=float,default=1.35);p.add_argument('--b',type=float,default=1.20)
    p.add_argument('--x',type=float,default=.40);p.add_argument('--other',type=float,default=1.33)
    p.add_argument('--gram',nargs=6,type=float);p.add_argument('--mesh',type=int,default=8)
    p.add_argument('--radii',type=float,nargs=2,default=[3.5,2.35])
    p.add_argument('--heat',type=int,default=7);p.add_argument('--order',type=int,default=3);p.add_argument('--mixed',type=int,default=3)
    p.add_argument('--cut',type=float,default=25.);p.add_argument('--step',type=float,default=.27);p.add_argument('--angles',type=int,default=7)
    p.add_argument('--block',action='store_true');p.add_argument('--goal',type=float);p.add_argument('--out',type=Path)
    a=p.parse_args();tic=perf_counter();C=np.eye(3)+np.ones((3,3))
    if a.gram:
        d,e,f,g,h,i=a.gram;C=np.array([[d,g,h],[g,e,i],[h,i,f]])
    model=PlaneHeat(a.objective,a.heat,a.order,a.mixed,a.block)
    section=Section(a.q,a.b,a.x,C,a.side,a.other,model,a.cut)
    z=fit_fibres(section,a.radii,a.mesh,a.goal,a.step,a.angles)
    z.update(seconds=perf_counter()-tic,B=section.B.tolist(),C=section.C.tolist(),radii=a.radii,mesh=a.mesh)
    if a.out:a.out.write_text(json.dumps(z)+'\n')
    print({k:v for k,v in z.items() if k not in ('coeff','B','C','fibre_bounds')},flush=True)

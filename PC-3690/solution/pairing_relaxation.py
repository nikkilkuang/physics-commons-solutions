"""Conic proposals for successive-basis pairings in the unrestricted comparison."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
from itertools import combinations,product
from fractions import Fraction
from functools import lru_cache
import json
from time import perf_counter

import clarabel
import numpy as np
from scipy.sparse import csc_matrix
from successive_pairings import OUT

LOW=Fraction(39,32)
LIMITS=[Fraction(283,200),Fraction(53,32),Fraction(111,64),Fraction(111,64),Fraction(16,9)]
IJ=[(i,j) for j in range(5) for i in range(j+1)]
TI=[(i,j) for j in range(10) for i in range(j+1)]
LIM=2**20

@lru_cache(1)
def caps():
    # Sorted lengths are assigned to these coordinates only in this auxiliary box.
    # Ignoring their order at its vertices enlarges the set.
    points=[]
    for v in product(*[(LOW,h) for h in LIMITS]):
        x=list(v)
        if np.prod(x)<=8:points.append(x)
        for i in range(5):
            p=Fraction(8)
            for j in range(5):
                if i!=j:p/=x[j]
            if LOW<=p<=LIMITS[i]:points.append([p if i==j else x[j] for j in range(5)])
    return [max(sum(sorted(p,reverse=True)[:k]) for p in points) for k in range(1,6)]

def outer(v):
    return [int(v[i]*v[j])*(1 if i==j else 2) for i,j in IJ]

def canonical(v):
    return next((t for t in v if t),0)>0

@lru_cache(1)
def records():
    rows=[];const=[];kinds=[]
    D=np.array([outer(e) for e in np.eye(5,dtype=int)])
    for s in (0,1):
        def add(v,c,tag):
            x=np.zeros(30,dtype=np.int32);x[15*s:15*(s+1)]=v
            rows.append(x);const.append(c);kinds.append([s,*tag])
        for j in range(5):add(D[j],-LOW,['lower',j])
        for k,h in enumerate(caps(),1):
            for sel in combinations(range(5),k):add(-sum(D[j] for j in sel),h,['sum',list(sel)])
        for v in product((-1,0,1),repeat=5):
            nz=[j for j,t in enumerate(v) if t]
            if len(nz)<2 or not canonical(v):continue
            a=np.array(outer(v))
            for j in nz:add(a-D[j],0,['short',list(v),j])
    return np.array(rows),const,kinds

def psd_data(W):
    Z=np.zeros((55,31));rhs=np.zeros(55)
    for k,(i,j) in enumerate(TI):
        scale=1 if i==j else np.sqrt(2)
        if i<5<=j:rhs[k]=W[i,j-5]*scale
        else:Z[k,IJ.index((i%5,j%5))+15*int(j>=5)]=-scale
    return Z,rhs

def create(W,radius):
    A,cs,identity=records()
    R=np.array(A,float)
    b=list(map(float,cs))
    # Pairing products for primitive vectors with dot product 2 in absolute value.
    extra=[]
    if radius:
        pool=[v for v in product((-1,0,1),repeat=5) if canonical(v) and sum(t!=0 for t in v)<=2]
        vs=np.array(pool);adj=np.argwhere(abs(vs@W@vs.T)==2)
        raw=[];strength=4+Fraction(radius,1000)**2 # 4 cosh(r/sqrt(2)) >= 4+r^2.
        # Each row is homogeneous in its chosen positive multiplier.
        for i,j in adj:
            u,w=pool[i],pool[j]
            typ=sum(t!=0 for t in w)/sum(t!=0 for t in u)
            for step in {round(np.sqrt(typ)*8)+k for k in (-1,0,1)}:
                x=np.array(outer(u)+outer(w),np.int32);x[:15]*=step**2;x[15:]*=64
                raw.append(x);b.append(float(-8*step*strength));extra.append([u,w,step])
        if raw:R=np.vstack([R,raw])
    # Use the same normalized slack on each linear inequality. Positive scale is arbitrary.
    scale=np.maximum(1.,np.maximum(np.abs(b),abs(R).max(axis=1)))
    linear=np.column_stack([-R/scale[:,None],-np.ones(len(R))])
    Z,pr=psd_data(W)
    mats=csc_matrix(np.vstack([linear,Z]))
    rhs=np.r_[np.array(b)/scale,pr]
    kinds=[clarabel.NonnegativeConeT(len(R)),clarabel.PSDTriangleConeT(10)]
    cfg=clarabel.DefaultSettings();cfg.verbose=False;cfg.max_threads=1;cfg.max_iter=90
    cfg.chordal_decomposition_enable=False
    cfg.tol_gap_abs=cfg.tol_feas=cfg.tol_gap_rel=1.e-8
    solver=clarabel.DefaultSolver(csc_matrix((31,31)),np.r_[np.zeros(30),1.],mats,rhs,kinds,cfg)
    return solver,scale,extra

def solve_one(W,rad,idx):
    solver,scale,extra=create(W,rad)
    z=solver.solve();value=z.obj_val
    result=dict(index=idx,slack=value,status=str(z.status))
    if not np.isfinite(value) or value<1.e-7:return result
    y=np.asarray(z.z)
    weights=np.rint(np.maximum(0,y[:len(scale)])/scale*2**36).astype(np.int64)
    tags=records()[2]
    linear=[[j if j<len(tags) else extra[j-len(tags)],int(v)] for j,v in enumerate(weights) if v]
    Z=np.zeros((10,10))
    for a,(i,j) in zip(y[len(scale):],TI):Z[i,j]=Z[j,i]=a if i==j else a/np.sqrt(2)
    lam,Q=np.linalg.eigh(Z);L=(Q*np.sqrt(np.maximum(lam,0))[None,:])
    F=np.rint(L*2**24).astype(np.int64)
    result['witness']=dict(linear=linear,root=F.tolist())
    return result

def batch(task):
    file,indices,rad=task
    m=np.load(OUT/'pairings.npz')['matrices']
    if file.exists():return 'exists',file.name
    t=perf_counter();rows=[solve_one(m[i],rad,int(i)) for i in indices]
    file.write_text(json.dumps(rows,separators=(',',':'))+'\n')
    return file.name,len(rows),sum('witness' in r for r in rows),round(perf_counter()-t,2)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--radius',type=int,default=0);p.add_argument('--sample',type=int,default=100)
    p.add_argument('--jobs',type=int,default=2);p.add_argument('--chunk',type=int,default=50);p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int)
    a=p.parse_args();m=np.load(OUT/'pairings.npz')['matrices'];h=OUT/f'relax_{a.radius}';h.mkdir(exist_ok=True)
    indices=np.arange(a.start,a.stop or len(m))
    if a.sample:indices=indices[np.linspace(0,len(indices)-1,a.sample,dtype=int)]
    jobs=[]
    for k in range(0,len(indices),a.chunk):
        take=indices[k:k+a.chunk]
        dest=h/f's{a.sample}_{int(take[0]):05d}_{int(take[-1]):05d}.json'
        jobs.append((dest,take,a.radius))
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(batch,t) for t in jobs]):print(f.result(),flush=True)

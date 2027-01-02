"""Numerical full-dimensional Wilson search outside the two certified D neighborhoods."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
from functools import lru_cache
from itertools import combinations
import json
from time import perf_counter

import numpy as np
from flint import fmpz_mat
from numba import njit
from scipy.linalg import eigvalsh
from scipy.optimize import minimize

from flat_support import DATA
from optimize import FRAME,integer_reduce,normal_eval,start_form
from reduce_search import match_d

DGRAM=np.eye(5,dtype=np.int64)
for i in range(4):DGRAM[i+1,i]=-1
DGRAM[:,4]=[0,0,0,1,1]
DGRAM=DGRAM.T@DGRAM
PAIRS=[(i,i) for i in range(5)]+list(combinations(range(5),2))
SYMS=np.zeros((15,5,5),dtype=np.int64)
for i,(j,k) in enumerate(PAIRS):SYMS[i,j,k]=SYMS[i,k,j]=2 if j==k else 1
RADIUS=9/16


@njit(cache=True)
def ellipsoid(R,center,cut):
    # Standard backward completed squares in the 15 upper-triangular coordinates.
    n=len(center);z=np.zeros(n,np.int64);shift=np.zeros(n);remaining=np.zeros(n);last=np.zeros(n,np.int64)
    out=[];depth=n-1;remaining[depth]=cut**2;new=True
    while depth<n:
        if new:
            h=center[depth]
            for k in range(depth+1,n):h-=R[depth,k]*(z[k]-center[k])/R[depth,depth]
            shift[depth]=h;d=np.sqrt(max(remaining[depth],0.))/R[depth,depth]
            z[depth]=int(np.ceil(h-d-1.e-10));last[depth]=int(np.floor(h+d+1.e-10))
        if z[depth]>last[depth]:
            depth+=1;new=False
            if depth<n:z[depth]+=1
        elif depth==0:
            for v in range(z[0],last[0]+1):
                z[0]=v;out.append(z.copy())
            depth+=1;z[depth]+=1;new=False
        else:
            delta=remaining[depth]-(R[depth,depth]*(z[depth]-shift[depth]))**2
            if delta< -1.e-9:z[depth]+=1;new=False
            else:remaining[depth-1]=max(0.,delta);depth-=1;new=True
    return out


@lru_cache(10000)
def identify(key):
    raw=np.array(key,dtype=np.int64).reshape(5,5)
    U,_=match_d(raw*4.**(-.2),False)
    if U is None:return False
    assert abs(fmpz_mat(U.tolist()).det())==1 and np.array_equal(U.T@raw@U,DGRAM)
    return True


def nearby(H,radius):
    result=[];n=0
    for dual,m in enumerate([H,np.linalg.inv(H)]):
        B=m*4.**.2
        if np.min(np.diag(B))*np.exp(np.sqrt(.8)*radius)<2.-1.e-8:continue
        C=np.linalg.inv(np.linalg.cholesky(B));coords=np.r_[np.diag(B)/2,[B[i,j] for i,j in PAIRS[5:]]]
        phi=(C@SYMS@C.T).reshape(15,25)
        R=np.linalg.cholesky(phi@phi.T).T
        cap=np.expm1(np.sqrt(.8)*radius)/np.sqrt(.8)
        rows=ellipsoid(R,coords,cap+2.e-9);n+=len(rows)
        for z in rows:
            G=np.tensordot(z,SYMS,axes=1)
            if round(np.linalg.det(G))!=4 or np.linalg.eigvalsh(G)[0]<=0:continue
            dist=float(np.linalg.norm(np.log(eigvalsh(G,B))))
            if dist<=radius+1.e-8 and identify(tuple(G.flat)):
                ans=G*4.**(-.2)
                result.append(dict(dual=dual,gram=G.tolist(),dist=dist,H=np.linalg.inv(ans) if dual else ans))
    return result,n


class Local:
    def __init__(self,h,centers,trust,name,fine):
        self.h=h;self.v=np.linalg.cholesky(h).T;self.trust=trust;self.name=name;self.fine=fine
        self.R=np.array([self.v@np.linalg.inv(np.linalg.cholesky(z['H']).T) for z in centers]).reshape(-1,5,5)
        self.last=self.geolast=None

    def cost(self,x):
        if self.last is None or not np.array_equal(x,self.last):
            self.cache=normal_eval(x,self.v,self.name,4.75 if self.fine else 3.65,12 if self.fine else 9)
            self.last=x.copy()
        return self.cache[:2]

    def metric(self,x):
        w,U=np.linalg.eigh(np.einsum('k,kij->ij',x,FRAME));B=U.T@self.v
        return B.T@(np.exp(w)[:,None]*B)

    def geometry(self,x):
        if self.geolast is not None and np.array_equal(self.geolast,x):return self.geo
        w,U=np.linalg.eigh(np.einsum('k,kij->ij',x,FRAME));R=U.T@self.R
        e=np.exp(w);Y=np.swapaxes(R,1,2)@(e[:,None]*R)
        h,Q=np.linalg.eigh(Y);t=np.log(h)
        df=(Q*((2*t/h)[:,None,:]))@np.swapaxes(Q,1,2)
        adj=R@df@np.swapaxes(R,1,2)
        v=(w[:,None]-w)/2;g=np.ones_like(v);ok=abs(v)>1.e-5
        g[ok]=np.sinh(v[ok])/v[ok];g[~ok]+=v[~ok]**2/6
        g*=np.sqrt(e[:,None]*e)
        m=U@(adj*g)@U.T
        jac=np.einsum('aij,kij->ak',m,FRAME)
        values=np.r_[self.trust**2-x@x,(t*t).sum(axis=1)-RADIUS**2]
        self.geo=values,np.vstack([-2*x,jac]);self.geolast=x.copy();return self.geo


def initial(seed):
    rng=np.random.default_rng([3690,9187,seed]);rows=json.loads((DATA/'candidate_area_pilot.json').read_text())
    saddles=[json.loads(l) for l in (DATA/'stratum_hessians.jsonl').read_text().splitlines()]
    saddles=[z for z in saddles if z['objective']=='Wilson' and z['value']<28]
    mode=seed%3
    for attempt in range(150):
        if mode==0:h=start_form(int(rng.integers(10**8)))[0]
        elif mode==1:h=np.array(rows[int(rng.integers(len(rows)))]['best']['H'])
        else:h=np.array(saddles[int(rng.integers(len(saddles)))]['H'])
        if mode:
            u=rng.normal(size=14);u*=rng.uniform(.12,.60)/np.linalg.norm(u)
            w,U=np.linalg.eigh(np.einsum('k,kij->ij',u,FRAME));V=U.T@np.linalg.cholesky(h).T
            h=V.T@(np.exp(w)[:,None]*V);h=integer_reduce(h)[0]
        z,_=nearby(h,RADIUS+.002)
        if not z:return h,mode,attempt+1
    raise RuntimeError(('start selection',seed))


def run(seed,name,trust=.34):
    at=perf_counter();h,mode,attempt=initial(seed);start=h.copy();rounds=[]
    for it in range(20):
        fine=bool(rounds and (rounds[-1]['fine'] or rounds[-1]['length']<trust-.012))
        near,n=nearby(h,RADIUS+trust+.001)
        M=Local(h,near,trust,name,fine)
        res=minimize(M.cost,np.zeros(14),jac=True,method='SLSQP',bounds=[(-trust,trust)]*14,constraints=[dict(type='ineq',fun=lambda x:M.geometry(x)[0],jac=lambda x:M.geometry(x)[1])],
                     options=dict(ftol=2.e-11 if fine else 8.e-10,maxiter=100))
        nx=M.metric(res.x);rx=integer_reduce(nx)[0];length=float(np.linalg.norm(res.x));geo=M.geometry(res.x)[0]
        rounds.append(dict(value=float(res.fun),minimum_constraint=float(min(geo)),length=length,candidates=n,centers=len(near),fine=fine,
                           success=bool(res.success),steps=res.nit,status=res.message))
        if min(geo)<-2.e-5:break
        h=rx
        if fine and length<.002:break
    E,g,_=normal_eval(np.zeros(14),np.linalg.cholesky(h).T,name,6.,15)
    active,_=nearby(h,RADIUS+.015)
    return dict(seed=seed,mode=mode,attempts=attempt,objective=name,initial=start.tolist(),H=h.tolist(),rounds=rounds,value=E,
                normal_gradient=float(np.linalg.norm(g)),near=[{k:v for k,v in a.items() if k!='H'} for a in active],seconds=perf_counter()-at)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--count',type=int,default=3);p.add_argument('--start',type=int,default=0);p.add_argument('--jobs',type=int,default=1)
    p.add_argument('--objective',choices=['Wilson','E3'],default='Wilson');p.add_argument('--trust',type=float,default=.34);p.add_argument('--out',type=str,default='distance_pilot');a=p.parse_args()
    directory=DATA/a.out;directory.mkdir(exist_ok=True)
    with ProcessPoolExecutor(a.jobs) as pool:
        work=[pool.submit(run,i,a.objective,a.trust) for i in range(a.start,a.start+a.count) if not (directory/f'{a.objective}_{i:05d}.json').exists()]
        for fut in as_completed(work):
            r=fut.result();j=r['seed'];(directory/f'{a.objective}_{j:05d}.json').write_text(json.dumps(r,separators=(',',':'))+'\n');print(j,r['value'],r['normal_gradient'],len(r['rounds']),len(r['near']),r['seconds'],flush=True)

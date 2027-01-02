"""Fourier tests on the four shear coordinates transverse to a primitive dual vector."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor,as_completed
from functools import lru_cache
from itertools import product
from math import erfc,exp,pi,sqrt
from pathlib import Path
from time import perf_counter

import numpy as np
from flint import fmpz_mat
from numba import njit
from scipy.optimize import minimize

from ewald import X4,Z5,energy,examples,generic,lattice_vectors
from flat_support import DATA,REF
from optimize import integer_reduce,start_form


@lru_cache(100000)
def complement(v):
    b=fmpz_mat([[int(z)] for z in v]);h,t=b.hnf(transform=True)
    assert h[0,0]==1
    U=np.array(t.inv().tolist(),dtype=np.int64)
    assert tuple(U[:,0])==v and abs(round(np.linalg.det(U)))==1
    return U[:,1:]


def split(H):
    W,U=integer_reduce(np.linalg.inv(H))
    v=lattice_vectors(np.linalg.cholesky(W).T,np.sqrt(W.diagonal().min())+1.e-7)
    y=v[np.argmin((v@W*v).sum(1))]
    D=np.column_stack((y,complement(tuple(y))));W=D.T@W@D
    q=W[0,0];x=W[0,1:]/q;G=W[1:,1:]-q*np.outer(x,x)
    Q,A=integer_reduce(G)
    return q,Q,x@A


def metric(q,G,x):
    W=np.zeros((5,5));W[0,0]=q;W[0,1:]=W[1:,0]=q*x
    W[1:,1:]=G+q*np.outer(x,x)
    return np.linalg.inv(W)


@njit(cache=True)
def epstein2(M):
    scale=np.linalg.det(M)**(1/3)
    Q=M/scale
    total=.75
    for side in range(2):
        A=Q if side==0 else np.linalg.inv(Q)
        v=lattice_vectors(np.linalg.cholesky(A).T,sqrt(14.))
        for k in range(len(v)):
            val=0.
            for i in range(3):
                for j in range(3):val+=A[i,j]*v[k,i]*v[k,j]
            x=pi*val
            term=exp(-x)*(1+x)/x**2 if side==0 else 2*(exp(-x)-sqrt(pi*x)*erfc(sqrt(x)))
            total+=term
    return total/(X4*scale**2)


@njit(cache=True)
def ternaries(G,vec,comps):
    out=np.zeros(len(vec))
    for i in range(len(vec)):
        b=vec[i];A=comps[i]
        v=np.zeros(4)
        for j in range(4):
            for k in range(4):v[j]+=G[j,k]*b[k]
        q=0.
        for j in range(4):q+=v[j]*b[j]
        M=A.T@(G-np.outer(v,v)/q)@A
        out[i]=epstein2(M)/q**2
    return out


def coefficients(q,G,cut=28.):
    vec=lattice_vectors(np.linalg.cholesky(G).T,cut*np.sqrt(q)/(2*pi))
    g=np.gcd.reduce(abs(vec),axis=1)
    primitive,rev=np.unique(vec//g[:,None],axis=0,return_inverse=True)
    comps=np.array([complement(tuple(v)) for v in primitive],dtype=float)
    sums=ternaries(G,primitive,comps)
    length=np.sqrt((vec@G*vec).sum(1));z=2*pi*length/np.sqrt(q)
    div=np.array([[sum(d**(-r) for d in range(1,c+1) if not c%d) for r in (1,3)] for c in range(g.max()+1)])
    common=8*pi*pi/(3*Z5)*np.exp(-z)
    one=common*div[g,0]
    three=common*length/q**1.5*(1+1/z)*div[g,1]*sums[rev]
    return vec,np.stack([three,Z5*(one+pi*three/15)],axis=1)


def trigonometry(v,A,x):
    z=2*pi*(v@x);return np.cos(z)@A,-2*pi*((np.sin(z)*A)@v)


def explore(v,c,constant,N):
    half=np.array(list(product((0.,.5),repeat=4)))
    signs=1-2*((v@(2*half).astype(int).T)%2)
    hv=signs.T@c+constant
    grid=np.zeros((N,)*4,complex)
    for b,z in zip(v,c):
        grid[tuple(b%N)]+=z/2
        grid[tuple((-b)%N)]+=z/2
    values=np.fft.fftn(grid).real
    old=[]
    for j in np.argsort(values.ravel()):
        x=np.array(np.unravel_index(j,(N,)*4))/N
        if all(np.linalg.norm((x-y+.5)%1-.5)>.17 for y in old):
            old.append(x)
            if len(old)>=12:break
    best=(hv.min(),half[hv.argmin()]);out=[];seen=set()
    choose=c>2.e-10
    for x in [*old,half[hv.argmin()]]:
        r=minimize(lambda z:trigonometry(v[choose],c[choose],z),x,jac=True,method='BFGS',
                   options=dict(gtol=3.e-9,maxiter=100))
        p=r.x%1
        e,g=trigonometry(v,c,p);e+=constant
        if e<best[0]:best=e,p
        yt=tuple(np.round(p%1,5))
        if yt not in seen:out.append([e,np.linalg.norm(g),p.tolist()]);seen.add(yt)
    return dict(lowest=float(best[0]),at=best[1].tolist(),half_min=float(min(hv)),
                half=half[hv.argmin()].tolist(),half_distance=float(np.linalg.norm(best[1]*2-np.rint(2*best[1]))/2),
                stationary=out)


def get(sequence):
    E=examples()
    if sequence<len(E):return list(E.items())[sequence]
    if sequence==len(E):return 'generic',generic()
    j=sequence-len(E)-1
    f=DATA/'pivot_charts/14_0_0_least/profile2_samples.txt'
    from pivot_chart import base,metric_proxy
    d=np.loadtxt(f,ndmin=2)
    if j<len(d):return 'least_'+str(j),metric_proxy(base(14,0,0),d[j,1:])
    return f'random_{j}',start_form(j)


def trial(job):
    i,cut,N,folder=job
    t=perf_counter();name,H=get(i);q,G,x=split(H);v,c=coefficients(q,G,cut)
    F0=energy(metric(q,G,np.zeros(4)),4.5,11)[1:]
    k=F0-c.sum(0);got=k+np.cos(2*pi*v@x)@c
    actual=energy(H,4.5,11)[1:]
    t1=perf_counter();obj=[explore(v,c[:,o],k[o],N) for o in (0,1)]
    z=dict(index=i,name=name,q=q,G=G.tolist(),x=x.tolist(),cut=cut,modes=len(v),at_zero=F0.tolist(),
           from_modes=got.tolist(),direct=actual.tolist(),objectives=obj,seconds=perf_counter()-t,fourier_seconds=t1-t)
    folder.mkdir(exist_ok=True,parents=True);(folder/f'{i:04d}.json').write_text(json.dumps(z,separators=(',',':'))+'\n')
    return i,name,len(v),np.abs(got-actual).max(),[(round(s['lowest'],7),round(s['half_min']-s['lowest'],7),round(s['half_distance'],5)) for s in obj],round(z['seconds'],2)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('indices',type=int,nargs='*');p.add_argument('--cut',type=float,default=28.)
    p.add_argument('--jobs',type=int,default=1);p.add_argument('--grid',type=int,default=10)
    p.add_argument('--out',type=Path,default=DATA/'rank_one_shears');a=p.parse_args()
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(trial,(i,a.cut,a.grid,a.out)) for i in (a.indices or range(8))]):
            print(f.result(),flush=True)

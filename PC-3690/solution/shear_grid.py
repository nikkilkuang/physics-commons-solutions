"""Six-variable torus lower comparisons on dyadic grids with an interpolation remainder."""
import argparse
import json
from math import ceil
from pathlib import Path
from time import perf_counter

import numpy as np
from flint import arb, ctx, fmpz_mat
from numba import njit, types
from numba.typed import Dict

from ewald import energy, lattice_vectors
from flat_support import DATA
from parabolic23 import Expansion, gram
from parabolic32 import dual_modes, dual_constant
from rank23_survey import kz_basis

WG=1<<25
CG=1<<20


def minimum_section(H):
    # Propose a primitive least plane; completeness of this floating choice is unnecessary for a fibre test.
    best=1.e10
    mark=None
    for o,M in enumerate((H,np.linalg.inv(H))):
        v=np.asarray(lattice_vectors(np.linalg.cholesky(M).T,1.82))
        dots=v@M@v.T
        det=np.diag(dots)[:,None]*np.diag(dots)-dots**2
        det[np.tril_indices(len(v))]=1.e30
        i,j=np.unravel_index(np.argmin(det),det.shape)
        if det[i,j]>=best-1.e-9:
            continue
        ij=v[[i,j]].T.copy()
        z,op=fmpz_mat(ij.tolist()).hnf(transform=True)
        assert abs(z[0,0]*z[1,1]-z[1,0]*z[0,1])==1
        T=np.array(op.inv().tolist(),int)
        T[:,:2]=ij
        assert abs(round(np.linalg.det(T)))==1
        G=T.T@M@T
        B=G[:2,:2]
        C=np.linalg.inv(G)[2:,2:]
        U=kz_basis(B);V=kz_basis(C)
        Bn=U.T@B@U;Cn=V.T@C@V
        X=np.linalg.solve(U,np.linalg.solve(B,G[:2,2:]))@np.linalg.inv(V.T)
        X=X-np.rint(X)
        best=det[i,j]
        mark=dict(side=o,B=Bn.tolist(),C=Cn.tolist(),X=X.tolist(),area=float(np.sqrt(best)))
    return mark


@njit(cache=True)
def vertex(v, freq, load, cosines, cache):
    N=len(cosines)
    key=0
    for j in range(6):
        key=key*N+(v[j]&(N-1))
    if key in cache:
        return cache[key]
    total=np.int64(0)
    for k in range(len(freq)):
        h=0
        for j in range(6):
            h+=freq[k,j]*v[j]
        total+=load[k]*cosines[h&(N-1)]
    cache[key]=total
    return total


@njit(cache=True)
def box_grid(freq,load,cosines,level,required,cap):
    # Certify the finite cosine polynomial with nonnegative integral coefficients.
    N=len(cosines)
    cache=Dict.empty(key_type=types.int64,value_type=types.int64)
    moments=np.zeros(6,np.int64)
    for k in range(len(freq)):
        for j in range(6):
            moments[j]+=load[k]*freq[k,j]**2
    low_global=1<<61
    nodes=closed=unresolved=0
    depth=0
    initial=1<<level
    width=N//initial
    stack=[(np.zeros(6,np.int64),np.full(6,width,np.int64),0)]
    stack.pop()
    for cell in range(initial**6):
        lo=np.zeros(6,np.int64)
        code=cell
        for j in range(6):
            lo[j]=(code%initial)*width
            code//=initial
        stack.append((lo,lo+width,0))
    while stack:
        lo,hi,d=stack.pop()
        nodes+=1;depth=max(depth,d)
        loss=np.int64(0);k=0
        for j in range(6):
            # pi^2/2 < 5. CG/N^2 is integral in this benchmark.
            loss+=5*moments[j]*(hi[j]-lo[j])**2*(CG//(N*N))
            if (hi[j]-lo[j])**2*moments[j]>(hi[k]-lo[k])**2*moments[k]:
                k=j
        minv=np.int64(1<<61)
        v=lo.copy()
        for bits in range(64):
            for j in range(6):
                v[j]=hi[j] if bits>>j&1 else lo[j]
            a=vertex(v,freq,load,cosines,cache)
            minv=min(minv,a)
            if minv-loss<=required:
                break
        if minv-loss>required:
            closed+=1;low_global=min(low_global,minv-loss);continue
        if hi[k]-lo[k]<2 or nodes>=cap:
            unresolved+=1
            return nodes,closed,unresolved,len(cache),depth,low_global,lo,hi,minv-loss
        l=lo.copy();r=hi.copy()
        l[k]=(lo[k]+hi[k])//2;r[k]=l[k]
        stack.append((l,hi.copy(),d+1));stack.append((lo.copy(),r,d+1))
    return nodes,closed,unresolved,len(cache),depth,low_global,np.empty(0,np.int64),np.empty(0,np.int64),low_global


def cosine_table(N):
    ctx.prec=128
    assert N&(N-1)==0 and CG%(N*N)==0 and N**6<1<<60
    return np.array([int((arb(2*j)*arb.pi()/N).cos().lower().__mul__(CG).floor().unique_fmpz()) for j in range(N)],np.int64)


def run_polynomial(freq,load,constant,goal,N,level,cap):
    load=np.asarray(load,np.int64);freq=np.asarray(freq,np.int64)
    assert np.all(load>=0) and len(load)==len(freq) and N>=(1<<level)
    moments=sum(int(w)*sum(int(u)**2 for u in f) for f,w in zip(freq,load))
    assert sum(map(int,load))*(CG+1)+5*moments*CG<2**61
    cosines=cosine_table(N)
    required=ceil((goal-constant)*(WG*CG))
    tic=perf_counter()
    n,g,b,nv,depth,low,u,v,last=box_grid(freq,load,cosines,level,required,cap)
    res=dict(nodes=n,closed=g,open=b,vertices=nv,depth=depth,lower=constant+low/(WG*CG) if g else None,seconds=perf_counter()-tic)
    if b:res.update(l=u.tolist(),h=v.tolist(),last=constant+last/(WG*CG))
    return res


def demo(i,obj,cut,cap,N,level,goal,attenuation,section=None):
    if section is None:
        row=json.loads((DATA/'rank23_shapes.json').read_text())[i]
        H=np.array(row['H']);H=np.linalg.inv(H) if row['side'] else H
        section=minimum_section(H)
    tic=perf_counter();B=np.array(section['B']);C=np.array(section['C'])
    fs=Expansion(B,C,cut,16);o=section['side'];k=1+int(obj=='Wilson')
    if o:
        co=dual_modes(B,C,fs.freq)[:,k];ct=dual_constant(B,C)[k]
    else:
        co=fs.coeff[:,k];ct=fs.const[k]
    H0=gram(B,C,np.zeros((2,3)))
    zero=energy(np.linalg.inv(H0) if o else H0,5.5,13.)[k]
    idx=np.where(co>=attenuation)[0]
    load=np.floor(co[idx]*WG).astype(np.int64)
    const=2*ct-zero+load.sum()/WG
    build=perf_counter()-tic
    r=run_polynomial(fs.freq[idx],load,const,goal,N,level,cap)
    r.update(section=section,obj=obj,goal=goal,cut=cut,N=N,coeffs=len(load),origin=zero,constant=ct,
             mass_lost=zero-ct-load.sum()/WG,build=build,threshold=attenuation,index=i)
    return r


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--indices',nargs='+',type=int,default=[29])
    p.add_argument('--obj',choices=['E3','Wilson'],default='Wilson');p.add_argument('--N',type=int,default=256)
    p.add_argument('--level',type=int,default=2);p.add_argument('--cut',type=float,default=21.)
    p.add_argument('--cap',type=int,default=5000000);p.add_argument('--threshold',type=float,default=.00008)
    p.add_argument('--goal',type=float);p.add_argument('--out',type=Path)
    a=p.parse_args();res=[]
    for i in a.indices:
        r=demo(i,a.obj,a.cut,a.cap,a.N,a.level,a.goal or (26.23153 if a.obj=='Wilson' else 68.831071),a.threshold)
        print({k:v for k,v in r.items() if k!='section'},flush=True)
        res.append(r)
        if a.out:a.out.write_text(json.dumps(res)+'\n')

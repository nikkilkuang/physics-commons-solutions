"""Proposals uniform in the tangent direction of a rank-five geodesic using angular moments."""
import argparse
import json
from functools import lru_cache
from itertools import combinations
from math import comb
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy.linalg import qr
from scipy.optimize import linprog
from scipy.sparse import block_diag, csr_matrix, hstack, vstack

from angular_shells import cloud, orientations
from axis_functional import radial
from flat_support import DATA
from optimize_sections import tail
from shell_curvature import exterior
from spectral_bound import CONST1, CONST2, X4, X5, Z5, rel
from stationary_shell import shell_data, variation


def indices(K):
    return sorted([(a,b,c) for a in range(K+1) for b in range(K//2+1) for c in range(K//3+1)
                   if a+2*b+3*c<=K],key=lambda v:(v[0]+2*v[1]+3*v[2],v))


def features(h,k,k3,keys):
    return np.stack([h**a*k**b*k3**c for a,b,c in keys],axis=-1)


@lru_cache(16)
def sample_operators(count):
    rng=np.random.default_rng(3690035);R=orientations(count)
    L=rng.normal(size=(count,5))
    for j in range(min(24,count)):
        k=1+j%4
        L[j]=np.r_[np.ones(k)*(5-k),np.ones(5-k)*(-k)]*(-1 if j%8<4 else 1)
    L-=L.mean(axis=1,keepdims=True)
    L/=np.linalg.norm(L,axis=1)[:,None]
    pairs=np.array(list(combinations(range(5),2)))
    return [(R,L),(np.stack([exterior(m) for m in R]),L[:,pairs].sum(axis=2))]


@lru_cache(64)
def average_table(chart,side,p,marks,K,count):
    keys=indices(K)
    R,L=sample_operators(count)[p-1];L=(1-2*side)*L
    dim=R.shape[1];tri=np.triu_indices(dim)
    MM=[np.einsum('rij,rj,rkj->rik',R,L**k,R)[:,tri[0],tri[1]].T for k in (1,2,3)]
    ans=[];bp=np.sqrt(p*(5-p)/5)
    for v,w in cloud(chart,side,marks)[p-1]:
        v2=v[:,tri[0]]*v[:,tri[1]]*np.where(tri[0]==tri[1],1,2)[None,:]
        h,k,k3=[(v2@mm)/bp**j for j,mm in enumerate(MM,1)]
        row=np.stack([w@(h**a*k**b*k3**c) for a,b,c in keys],axis=1)
        assert np.max(abs(row[:,keys.index((1,0,0))]))<1e-10
        row[:,0]=1.;row[:,keys.index((1,0,0))]=0.
        row[:,keys.index((0,1,0))]=p*(5-p)/(20*bp**2)
        ans.append(row)
    return ans


def quadrature(H,T,W,rho):
    """Gauss and Lobatto quadrature for normalized support [-1,1] with three moments."""
    h=np.asarray(H);t=np.asarray(T);w=np.asarray(W)
    alpha=1+h;beta=1-h
    var=t*alpha*beta
    delta=t*beta-alpha+w*(1-t)*2
    disc=np.sqrt(delta**2+4*var)
    a=(delta-disc)/2;b=(delta+disc)/2
    c=t*(beta-2*w)
    with np.errstate(divide='ignore',invalid='ignore'):
        wg=b/disc
        wl=(var+c*beta)/((alpha+c)*2)
        wr=(var-c*alpha)/((beta-c)*2)
        wc=(alpha*beta-var)/((alpha+c)*(beta-c))
    fixed=var<1e-13
    xe=np.exp(rho*h);xap=np.exp(rho*(h+a));xbp=np.exp(rho*(h+b));xc=np.exp(rho*(h+c))
    y0=np.where(fixed,xe,wg*xap+(1-wg)*xbp)
    d0=np.where(fixed,h*xe,wg*(h+a)*xap+(1-wg)*(h+b)*xbp)
    two=t>1-1e-13
    wl=np.where(two,beta/2,wl);wr=np.where(two,alpha/2,wr);wc=np.where(two,0,wc)
    y1=np.where(fixed,xe,wl*np.exp(-rho)+wc*xc+wr*np.exp(rho))
    d1=np.where(fixed,h*xe,-wl*np.exp(-rho)+wc*(h+c)*xc+wr*np.exp(rho))
    assert np.all(np.isfinite(y0+y1+d0+d1)) and np.min(y1-y0)>-1.e-11 and np.min(d1-d0)>-1.e-11
    return h*h+var,h**3+3*h*var+var*delta,y0,np.maximum(y0,y1),d0,np.maximum(d0,d1)


def grids(nh,nt,nw):
    unique=set()
    for h in np.linspace(-1,1,nh):
        for t in np.linspace(0,1,nt):
            for w in np.linspace(0,1,nw):
                unique.add((h,0. if abs(h)==1 else t,0. if t in (0,1) or abs(h)==1 else w))
    return np.array(sorted(unique)).T


def solve(obj,chart,r,reverse=0,n=7,marks=9,K=3,count=80,grid=(19,5,3),dg=0,iso=True,
          floorpair=None,store=None,sense='energy',sectors=None):
    t0=perf_counter();keys=indices(K)
    H,T,W=grids(*grid)
    q=floorpair or [69/64 if obj=='E3' else 71/64]*2
    nc=2*n+2;ng=2*dg+1;nf=nc+ng
    ordinary=[];rhs0=[];rows=[];shells=[];mom=[];starts=[]
    def fn(s,rad):
        # All derivative columns refer to the same outward unit generator.
        p=1+(s>=2);A,f,_=rel((n,n),rad,s,obj)
        K=radial(p*np.pi*rad,s,obj,0,dg-1)[1]/p if dg else variation(s,rad**p,obj)[:,None]
        return A,f,K
    for s in range(4):
        p=1+(s>=2);side=s%2^reverse;bp=np.sqrt(p*(5-p)/5)
        low=q[s%2] if p==1 else max(513/512,np.sqrt(3)*q[s%2]/2)**2
        if sense=='zero' and p==2:low=(np.sqrt(3)*q[s%2]/2)**2
        spec=shell_data(chart,side,p)
        marked=min(marks,len(spec)-1)
        starts.append(p*np.pi*max(low,spec[marked][0]*np.exp(-bp*r))**(1/p))
        x=np.r_[np.arange(starts[-1],5*n+42,.16),np.geomspace(5*n+42,1200,40)]
        rad=x/(p*np.pi);A,f,D=fn(s,rad)
        for z in [-bp,bp]:
            M=np.column_stack([A,-D*z]);sc=np.maximum(1.,np.max(abs(M),axis=1))
            ordinary.append(csr_matrix(M/sc[:,None]))
            rhs0.append(((f if sense=='energy' else np.zeros_like(f))-.002/(1+x))/sc-1.e-8)
        k,k3,Y0,Y1,D0,D1=quadrature(H,T,W,r*bp)
        # A grid that interpolates between extremal squared norms and uses both
        # adverse derivative endpoints. Its finite samples propose multipliers.
        A0=np.column_stack([Y0,Y1]).ravel();E0=np.column_stack([D0,D1]).ravel()
        Y=np.repeat(A0,2);D=bp*np.tile(np.column_stack([D0,D1]),(1,2)).ravel()
        Z=np.repeat(features(H,k,k3,keys),4,axis=0)
        av=average_table(chart,side,p,marks,K,count)
        for j,(b,N) in enumerate(spec[:marked]):
            take=b*Y>=low-1.e-10
            if not np.any(take):return 'empty mark'
            y=Y[take];d=D[take]/y;v=Z[take];rad=(b*y)**(1/p);x=p*np.pi*rad
            A,f,dk=fn(s,rad);w=N*np.exp(-x)/rad**(p-1)
            C=np.column_stack([w[:,None]*A,-(w*d)[:,None]*dk])
            rows.append((csr_matrix(C),csr_matrix(v),w*f if sense=='energy' else np.zeros(len(w))))
            mom.append(av[j]);shells.append((s,b,N))
    nl=len(keys)*len(shells)
    AT=tail(n);ordinary.append(csr_matrix(np.column_stack([AT,np.zeros((len(AT),ng))])))
    rhs0.append(-2.e-8*np.ones(len(AT)))
    head=hstack([vstack(ordinary),csr_matrix((sum(len(v) for v in rhs0),nl+1))])
    body=hstack([vstack([x[0] for x in rows]),block_diag([x[1] for x in rows]),csr_matrix((sum(len(x[2]) for x in rows),1))])
    orientation=np.hstack(mom);eq=None;beq=None
    if iso:
        centered=orientation-orientation.mean(axis=0)
        count2=2 if K>=2 else 1
        # Leave the two exact quadratic Hessian representations unrestricted.
        # Higher homogeneous powers are kept constant on all sampled tangents.
        for j in range(len(keys)):
            a,b,c=keys[j]
            if a+2*b+3*c<=2:centered[:,j::len(keys)]=0.
        _,fac,idx=qr(centered.T,pivoting=True,mode='economic')
        rank=int(sum(abs(fac.diagonal())>3e-9))
        if rank:
            eq=hstack([csr_matrix((rank,nf)),csr_matrix(centered[idx[:rank]]),csr_matrix((rank,1))])
            beq=np.zeros(rank)
        # For the second degree use the exact two tangent sectors.
        from stationary_shell import moment_data
        orientation=np.tile(orientation[0],(2,1))
        marking=[0]*4
        for j,(s,b,N) in enumerate(shells):
            p=1+(s>=2);side=s%2^reverse;bp=np.sqrt(p*(5-p)/5)
            br,nr,alpha,beta=moment_data(chart,side,p)[marking[s]]
            assert abs(br-b)<1.e-8 and nr==N
            orientation[:,j*len(keys)+keys.index((2,0,0))]=[alpha/bp**2,beta/bp**2]
            marking[s]+=1
    bottom=hstack([csr_matrix((len(orientation),nf)),csr_matrix(-orientation),np.ones((len(orientation),1))])
    M=vstack([head,body,bottom],format='csr')
    rhs=np.r_[np.concatenate(rhs0),np.concatenate([x[2] for x in rows]),np.zeros(len(orientation))]
    cost=np.r_[rel((n,n),np.ones(1),0,obj)[2],np.zeros(ng+nl),1.]
    bounds=[(-1500.,1500.)]*nc+[(-60.,60.)]*ng+[(-40.,40.)]*nl+[(None,2000.)]
    result=linprog(-cost,A_ub=M,b_ub=rhs,A_eq=eq,b_eq=beq,bounds=bounds,method='highs',
                   options=dict(primal_feasibility_tolerance=1e-9,dual_feasibility_tolerance=1e-9))
    if not result.success:return result.message
    base=CONST2/(X4*X5) if obj=='E3' else Z5/X5*(CONST1+np.pi*CONST2/(15*X4))
    if sense=='zero':base=0.
    rec=dict(objective=obj,chart=chart,reverse=reverse,radius=r,degree=n,derivative=dg,marks=marks,power=K,
             count=count,grid=grid,isotropic=iso,floors=q,sense=sense,starts=starts,shells=shells,features=keys,
             coefficients=result.x[:nc].tolist(),gradient=result.x[nc:nf].tolist(),
             support=result.x[nf:-1].reshape(-1,len(keys)).tolist(),proposed=base-result.fun,seconds=perf_counter()-t0)
    if store:
        store=Path(store);store.parent.mkdir(exist_ok=True);store.write_text(json.dumps(rec,separators=(',',':'))+'\n')
    return round(rec['proposed'],9),round(rec['seconds'],2),M.shape


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('chart');ap.add_argument('obj');ap.add_argument('r',nargs='+',type=float)
    ap.add_argument('--degree',type=int,default=7);ap.add_argument('--marks',type=int,default=9);ap.add_argument('--power',type=int,default=3)
    ap.add_argument('--samples',type=int,default=80);ap.add_argument('--grid',type=int,nargs=3,default=[19,5,3]);ap.add_argument('--derivative',type=int,default=0)
    ap.add_argument('--reverse',type=int,default=0);ap.add_argument('--orientation-samples',action='store_true')
    ap.add_argument('--out',type=Path);ap.add_argument('--q',nargs=2,type=float);ap.add_argument('--sense',choices=['zero','energy'],default='energy')
    a=ap.parse_args()
    for r in a.r:
        out=a.out/f'{a.chart}_{a.obj}_{r}_{a.reverse}_{a.power}_{a.sense}.json' if a.out else None
        print(a.chart,a.obj,r,solve(a.obj,a.chart,r,a.reverse,a.degree,a.marks,a.power,a.samples,a.grid,a.derivative,
                                   not a.orientation_samples,a.q,out,a.sense),flush=True)

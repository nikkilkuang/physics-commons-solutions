"""Fit the rank-five comparison with binary sublattices from both successive-minimal bases."""
import argparse
from functools import lru_cache
from math import ceil
from time import perf_counter
import json

from flint import ctx
import numpy as np
from scipy.optimize import linprog

from flat_support import DATA
from two_axis_heat import Joint

AREA=151/128


def group_shapes(m,side,q,r,maximum,a):
    values=[]
    if a.rounded==side:
        grid=[q]
    else:
        grid=np.linspace(q,maximum,1+max(1,ceil((maximum-q)/a.length_step)))
    k=a.pair
    for t in grid:
        high=min(q/2,np.sqrt(max(0.,q*t-AREA**2)))
        if q*t<AREA**2-1.e-11:continue
        for h in range(-int(np.sqrt(r*t)+1.e-9),int(np.sqrt(r*t)+1.e-9)+1):
            if k==0 and h<0:continue
            low=0.
            # Positive semidefiniteness of the normalized three-vector Gram.
            prod=np.sqrt(max(0.,(q*r-k*k)*(t*r-h*h)))
            low=max(low,(k*h-prod)/r)
            top=min(high,(k*h+prod)/r)
            if low>top+1.e-10:continue
            for d in np.unique(np.linspace(min(low,top),top,1+max(1,ceil((top-low)/a.cross_step)))):
                values.append((t,d,h))
    return np.array(values)


def star(m,side,q,r,rows):
    """Each test uses all nonhorizontal vectors of one binary section in a fixed packet."""
    t,d,h=rows.T
    A=np.sqrt(q*t-d*d);pair=m.args.pair
    V=np.zeros((len(t),m.n));offset=np.zeros(len(t))
    def accumulate(slot,sizes,angles,counts,tags):
        x=np.pi*(1+slot//2)*sizes
        ar,pr,f,sl=m.make(slot,x)
        mass=counts*np.exp(-x)/sl/sizes**(slot//2)
        offset[:]+=mass*f
        for j in range(2):
            mu=angles[j]
            assert mu.min()>-1.e-9 and mu.max()<1+1.e-9,(side,j,mu.min(),mu.max())
            theta=mu[:,None]**np.arange(m.ms[0].S+1)
            table=ar[j]+pr[j]*tags[j][:,None,None]
            V[:]-=mass[:,None]*np.einsum('ik,ikn->in',theta,table)
    for b in range(1,4):
        for a in range(-3,4):
            sizes=a*a*q+2*a*b*d+b*b*t
            u=(a*q+b*d)**2/(q*sizes)
            w=(a*pair+b*h)**2/(r*sizes)
            own=np.full(len(t),int(a%2==1 and b%2==0))
            other=1-2*(np.asarray(a*pair+b*h,dtype=int)%2)
            angles=[u,w];tags=[own,other]
            if side:angles.reverse();tags.reverse()
            accumulate(side,sizes,angles,1.,tags)
    u=np.ones(len(t));w=(t*pair**2-2*d*h*pair+q*h*h)/(r*A*A)
    angles=[u,w] if side==0 else [w,u]
    tags=[np.zeros(len(t)),np.zeros(len(t))]
    for n,sigma in ((1,1),(2,3),(3,4)):
        accumulate(2+side,n*A,angles,sigma,tags)
    return V,offset


def radial_rows(m):
    a=m.args
    blocks=[];rhs=[]
    for s in range(4):
        p=1+s//2;l=m.ms[s%2]
        start=np.pi*p*(l.floors[s] if s<2 else l.areas[s%2])
        br=[]
        if p==1:
            br=[np.pi*k*k/m.hi[1-s] for k in range(1,10)]
            br.extend([3*np.pi*m.lo[s],16*np.pi*m.lo[s]])
        grids=[(np.unique(np.r_[start,np.arange(start,30,a.step),np.arange(30,a.tail,1.15),a.tail,
                                [v for v in br if start<=v<=a.tail]]),False),
               (np.r_[a.tail,np.arange(a.tail+2,138,4.),np.geomspace(139,1200,10)],True)]
        for grid,tail in grids:
            M,b=m.records(s,grid,tail)
            blocks.append(M);rhs.append(b)
    return np.vstack(blocks),np.hstack(rhs)


def prepare(m,a):
    groups=[([],[]) for _ in range(9)]
    naux=4
    axes=[np.unique(np.linspace(l,h,3)) for l,h in zip(m.lo,m.hi)]
    if a.baseline:
        groups=groups[:1]
    for q0 in axes[0]:
        for r0 in axes[1]:
            w,v=m.known(q0,r0)
            aux=np.zeros(naux)
            if not a.baseline:
                aux[:2]=-np.log(8/np.array([q0,r0]))
                if a.pair==0:aux[2:]=1
            groups[0][0].append(np.r_[w,aux][None,:]);groups[0][1].append(np.array([v]))
            if a.baseline:continue
            for s,(q,r) in enumerate([(q0,r0),(r0,q0)]):
                maxlen=8/q**4
                rows=group_shapes(m,s,q,r,maxlen,a)
                # Include each possible ordered upper endpoint even when the log-penalty grid misses it.
                for j in (2,3,4):
                    end=(8/q**(j-1))**(1/(6-j))
                    endrows=group_shapes(m,s,q,r,end,a)
                    if len(endrows):rows=np.vstack([rows,endrows[endrows[:,0]==endrows[-1,0]]])
                rows=np.unique(rows,axis=0)
                co,cs=star(m,s,q,r,rows)
                extra=np.zeros((len(co),naux));extra[:,s]=np.log(rows[:,0])
                if a.pair==0:extra[:,2+s]=-(np.rint(rows[:,2]).astype(int)%2)
                co=np.column_stack([co,extra])
                for j in range(2,6):
                    end=(8/q**(j-1))**(1/(6-j))
                    good=rows[:,0]<=end+2.e-11
                    assert good.any()
                    K=1+4*s+j-2
                    groups[K][0].append(co[good]);groups[K][1].append(cs[good])
    return [(np.vstack(c),np.hstack(d)) for c,d in groups]


def fit(m,a):
    M,b=radial_rows(m);groups=prepare(m,a)
    K=len(groups);n=m.n+4
    A=np.column_stack([M,np.zeros((len(M),4+K))]);del M
    la=[A];lb=[b];starts=[0,len(b)]
    for j,(C,D) in enumerate(groups):
        eye=np.zeros((len(D),K));eye[:,j]=1
        la.append(np.column_stack([-C,eye]));lb.append(D);starts.append(starts[-1]+len(D))
    A=np.vstack(la);b=np.hstack(lb)
    active=set()
    for j,(l,h) in enumerate(zip(starts,starts[1:])):
        active.update(range(l,h,max(1,(h-l)//(1600 if j==0 else 150))))
    bounds=m.bounds+[(0,0 if a.baseline else a.limit)]*2+[(0,a.limit if a.pair==0 and not a.baseline else 0)]*2+[(None,None)]*K
    obj=np.r_[np.zeros(n),-np.ones(K)]
    for it in range(70):
        ids=sorted(active)
        sol=linprog(obj,A_ub=A[ids],b_ub=b[ids],bounds=bounds,method='highs',
                    options=dict(primal_feasibility_tolerance=1.e-9,dual_feasibility_tolerance=1.e-9))
        if not sol.success:
            sol=linprog(obj,A_ub=A[ids],b_ub=b[ids],bounds=bounds,method='highs-ipm',options=dict(presolve=False))
        if not sol.success:return dict(status=sol.message,iteration=it)
        loss=A@sol.x-b
        if loss.max()<3.e-8:break
        nold=len(active)
        for j,(l,h) in enumerate(zip(starts,starts[1:])):
            stride=max(40,(h-l)//(300 if j==0 else 24))
            for low in range(l,h,stride):
                k=low+np.argmax(loss[low:min(low+stride,h)])
                if loss[k]>3.e-9:active.add(int(k))
        if len(active)==nold:break
    actual=[float(np.min(D+C@sol.x[:n])) for C,D in groups]
    return dict(status='sampled',proposal=sum(actual),groups=actual,weights=sol.x[:m.n].tolist(),
                extra=sol.x[m.n:n].tolist(),maximum_scaled_error=float(loss.max()),iterations=it,
                rows=starts,active=len(active))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('obj',choices=('E3','Wilson'));p.add_argument('q',type=float);p.add_argument('r',type=float)
    p.add_argument('pair',type=int,choices=(0,1));p.add_argument('--width',type=float,default=0.)
    p.add_argument('--rounded',type=int,choices=(-1,0,1),default=-1);p.add_argument('--degree',type=int,default=8)
    p.add_argument('--order',type=int,default=3);p.add_argument('--mixed',type=int,default=4)
    p.add_argument('--parity',type=int,default=-1);p.add_argument('--parity-order',type=int,default=1)
    p.add_argument('--step',type=float,default=.55);p.add_argument('--sub',type=int,default=2)
    p.add_argument('--tail',type=float,default=78.);p.add_argument('--margin',type=float,default=.004)
    p.add_argument('--limit',type=float,default=150.);p.add_argument('--length-step',type=float,default=.09)
    p.add_argument('--cross-step',type=float,default=.065);p.add_argument('--baseline',action='store_true')
    a=p.parse_args();ctx.prec=145;start=perf_counter();m=Joint(a);res=fit(m,a)
    res.update(arguments=vars(a),seconds=perf_counter()-start)
    out=DATA/'basis_pair_heat';out.mkdir(exist_ok=True)
    name=f'{a.obj}_{a.q:g}_{a.r:g}_{a.width:g}_{a.pair}_{a.rounded}_{a.degree}_{a.parity}_{int(a.baseline)}'
    (out/(name+'.json')).write_text(json.dumps(res)+'\n')
    print({k:v for k,v in res.items() if k!='weights'},flush=True)

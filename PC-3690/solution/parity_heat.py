"""Fit the coset Poisson identity at twice the lattice period for PC-003690."""
import argparse
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import json
from time import perf_counter

import numpy as np
from scipy.optimize import linprog
from flint import ctx

from polar_heat import Polar, zonal
from spectral_bound import rational_lag
from flat_support import DATA

C = 2.**-2.5


def coset_radials(order, degree):
    labels=[]
    coeff=[]
    for k in range(order+1):
        for j in range(degree+1-k):
            p=rational_lag(j,Q(5,2))
            for i in range(k):
                # Dilation against the full Gaussian e^{-y}.
                p=[a*(h-i)-(p[h-1] if h else 0) for h,a in enumerate(p+[Q(0)])]
            labels.append((k,j))
            coeff.append((p,zonal(k,1)))
    return labels,coeff


def inputs(args):
    m=Polar(args.obj,args.side,args.lo,args.hi,args.other,args.degree,args.order,args.mixed)
    m.areas=np.maximum(m.areas,151/128)
    N=len(m.labels)
    labels0,co=coset_radials(args.coset_order,args.coset_degree)
    labels=[(kind,k,j) for kind in range(3) for k,j in labels0]
    cols=len(labels0)
    pieces=[];rhs=[];T=args.tail
    def cosmat(s,xx):
        out=np.zeros((len(xx),m.S+1,len(labels)))
        if s>=2:return out
        for i,(kind,k,j) in enumerate(labels):
            poly,z=co[i%cols]
            if kind==0:
                f=(1 if s==m.o else -C*(-1)**j)
                radius=xx/2
            elif kind-1==s:
                f=1.
                radius=xx/2
            else:
                f=-(-1)**j/C*np.exp(-1.5*xx)
                radius=2*xx
            a=np.polynomial.polynomial.polyval(radius,np.asarray(poly,float))
            out[:,:len(z),i]=(f*a*(1-2*s)**k/(j+k+1)**k)[:,None]*np.array(z,float)
        return out
    def feature_rows(s,xx,tail):
        orig,values=m.radial(s,xx)
        remote=np.zeros((len(xx),m.S+1,len(labels))) if tail else cosmat(s,xx)
        slow=np.exp(-xx/2) if s<2 and not tail else np.ones(len(xx))
        arr=[];ff=[]
        for vi,x in enumerate(xx):
            own=s%2==m.o
            intervals=m.angles(s,x)
            if s==2 or s==3:choices=[(l,h,0) for l,h in intervals]
            elif not own:
                t=x/np.pi;choices=[]
                for n in range(int(np.sqrt(m.hi*t)+1.e-10)+1):
                    l=n*n/(m.hi*t);h=min(1.,n*n/(m.lo*t))
                    if l<h+1.e-10:choices.append((min(l,h),h,(-1)**n))
            else:
                t=x/np.pi;choices=[(l,h,0) for l,h in intervals]
                for l,h in intervals:
                    if l<1 or h<1:
                        limit=(t-3*m.lo)**2/(4*m.lo*t)
                        if t>=3*m.lo and l<=min(h,limit):choices.append((l,min(h,limit),1))
                    else:choices.append((l,h,1))
            if tail:choices=[(0,1,0)]
            for l,h,mark in choices:
                n=max(1,int(np.ceil((h-l)*args.sub)))
                edges=np.linspace(l,h,n+1)
                for lo,hi in zip(edges,edges[1:]):
                    for i in range(1 if lo==hi else m.S+1):
                        b=np.array([sum(comb(v,j)*comb(i,j)/comb(m.S,j)*(hi-lo)**j*lo**(v-j)
                                        for j in range(min(i,v)+1)) for v in range(m.S+1)])
                        right=b@remote[vi];right[:cols]*=mark
                        a=np.r_[b@orig[vi]*slow[vi],right]
                        scale=max(1.e-10,np.max(abs(a)),abs(values[vi]*slow[vi]))
                        arr.append(a/scale);ff.append((values[vi]-args.margin/(1+x))*slow[vi]/scale)
        return np.array(arr),np.array(ff)
    for s in range(4):
        k=1+s//2;start=np.pi*k*(m.floors[s] if k==1 else m.areas[s%2])
        br=[]
        if s<2:
            br.extend(np.pi*n*n/m.hi for n in range(1,9))
            if s==m.o:br.extend([3*np.pi*m.lo,16*np.pi*m.lo])
        grid=np.unique(np.r_[np.arange(start,30,args.step),np.arange(30,T,.85),T,
                             [w for w in br if start<=w<=T]])
        for x,tail in [(grid,False),(np.r_[T,np.arange(T+1,150,2),np.geomspace(151,1400,21)],True)]:
            a,b=feature_rows(s,x,tail);pieces.append(a);rhs.append(b)
    cons=[]
    for q in np.linspace(m.lo,m.hi,9):
        c,v=m.known(q)
        x=np.pi*q*np.arange(1,m.N+1)**2
        known=cosmat(m.o,x).sum(1)*np.exp(-x/2)[:,None]
        known[:,:cols]*=(np.arange(1,m.N+1)%2)[:,None]
        b=np.array([((C*(-1)**j/2) if kind==0 else (((-1)**j/C)-1)/2) if k==0 else 0. for kind,k,j in labels])-known.sum(0)
        cons.append((np.r_[c,b],v))
    return m,labels,np.vstack(pieces),np.hstack(rhs),cons


def fit(args):
    m,tags,A,b,cons=inputs(args)
    n=A.shape[1];seed=np.arange(0,len(A),max(1,len(A)//1000))
    active=set(map(int,seed))
    restrict=[(-120,120)]*n
    restrict[len(m.labels)-3:len(m.labels)]=[(0,120)]*3
    if args.baseline:restrict[len(m.labels):]=[(0,0)]*len(tags)
    extra=np.array([np.r_[-w,1.] for w,v in cons]);bounds=np.array([v for w,v in cons])
    for it in range(90):
        ids=np.array(sorted(active));mat=np.vstack([np.column_stack([A[ids],np.zeros(len(ids))]),extra])
        ans=linprog(np.r_[np.zeros(n),-1.],A_ub=mat,b_ub=np.r_[b[ids],bounds],bounds=restrict+([(20,32)] if args.obj=='Wilson' else [(58,83)]),method='highs',
                    options=dict(primal_feasibility_tolerance=1.e-9,dual_feasibility_tolerance=1.e-9))
        if not ans.success:
            ans=linprog(np.r_[np.zeros(n),-1.],A_ub=mat,b_ub=np.r_[b[ids],bounds],bounds=restrict+([(20,32)] if args.obj=='Wilson' else [(58,83)]),method='highs-ipm',options=dict(presolve=False))
            if not ans.success:return dict(status=ans.message,iterations=it)
        diff=A@ans.x[:-1]-b
        if diff.max()<4.e-8:break
        for i in range(0,len(A),160):
            j=i+int(np.argmax(diff[i:i+160]))
            if diff[j]>1.e-9:active.add(j)
    return dict(status='sampled',iterations=it,proposal=-ans.fun,residual=float(diff.max()),rows=len(A),selected=len(active),
                coset_tags=tags,weights=ans.x[:-1].tolist())


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('obj',choices=('E3','Wilson'));p.add_argument('side',type=int)
    p.add_argument('lo',type=float);p.add_argument('hi',type=float);p.add_argument('--other',type=float,default=39/32)
    p.add_argument('--degree',type=int,default=9);p.add_argument('--order',type=int,default=4);p.add_argument('--mixed',type=int,default=5)
    p.add_argument('--coset-degree',type=int,default=5);p.add_argument('--coset-order',type=int,default=2)
    p.add_argument('--sub',type=int,default=3);p.add_argument('--tail',type=float,default=96);p.add_argument('--step',type=float,default=.45)
    p.add_argument('--margin',type=float,default=.008);p.add_argument('--baseline',action='store_true');a=p.parse_args()
    ctx.prec=120;start=perf_counter();r=fit(a);r.update(arguments=vars(a),seconds=perf_counter()-start)
    out=DATA/'parity_heat';out.mkdir(exist_ok=True)
    name=f'{a.obj}_{a.side}_{a.lo:g}_{a.hi:g}_{a.other:g}_{a.coset_degree}_{a.degree}_{int(a.baseline)}'
    (out/(name+'.json')).write_text(json.dumps(r)+'\n')
    print({k:v for k,v in r.items() if k not in ('weights','coset_tags')},flush=True)

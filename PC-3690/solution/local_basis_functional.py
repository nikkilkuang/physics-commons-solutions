"""Fit all-height stationarity bounds using distinct charges in two short bases."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
from time import perf_counter
import json

import numpy as np
from flint import ctx
from scipy import sparse
from scipy.optimize import linprog

from polar_boxes import Stage
from polar_heat import Polar

OUT = Path(__file__).resolve().parent / 'data/local_basis_heat'


def groups(side, lo, hi, level=2):
    """Round upper arguments upwards in units of 1/256 using integer tests."""
    out = Counter()
    def add(slot, mode, square):
        den=256
        k=int(np.sqrt(float(square))*den)
        while k*k*square.denominator < square.numerator*den**2:k+=1
        while (k-1)**2*square.denominator >= square.numerator*den**2:k-=1
        out[slot,mode,k]+=1
    for j in [0,1]:
        u=[hi if j==side else min(Q(14523,10000),Q(199,100)/lo),
           Q(53,32),Q(7,4),Q(29,16),Q(11,6)]
        for i in range(int(j==side),5):add(j,'all',u[i]**2)
        for i,k in combinations(range(5),2):
            mode='all' if j!=side else ('in' if i==0 else 'out')
            add(2+j,mode,u[i]*u[k])
            if level>=1:add(j,'all',(u[i]+u[k])**2)
            if level>=2:
                for a in range(5):
                    if a==i or a==k:continue
                    kind='all' if j!=side else ('in' if a==0 else 'out')
                    add(2+j,kind,u[a]*(u[i]+u[k]))
    return [(*key,n) for key,n in sorted(out.items())]


def collocation(model, group, step, sub):
    s,mode,up,_=group;p=1+s//2;upper=up/256
    low=model.floors[s] if p==1 else model.areas[s%2]
    xx=np.linspace(p*np.pi*low,p*np.pi*upper,max(2,1+int(np.ceil((upper-low)/step))))
    if mode=='in':
        rr,f=model.radial(s,xx);rr=rr.sum(axis=1);ids=np.arange(len(xx))
    else:
        if mode=='out':
            ordinary=model.angles
            model.angles=lambda slot,x:[(a,b) for a,b in ordinary(slot,x) if a!=1.]
        try:
            rr,f,ids=model.angle_rows(s,xx,sub)
        finally:
            if mode=='out':model.angles=ordinary
    x=xx[ids];w=np.exp(-x)/(x/(p*np.pi))**(p-1)
    return w[:,None]*rr,w*f


def solve(side,i,den,height,degree,order,mixed,level,step,sub,margin):
    l,h=Q(i,den),Q(i+1,den)
    model=Polar('E3',side,float(l),float(h),float(l),degree,order,mixed,True)
    model.areas=np.maximum(model.areas,17/16)
    gs=groups(side,l,h,level)
    stages=[Stage(model,s,step,sub,90,[]) for s in range(4)]
    pts=[collocation(model,g,.022,sub) for g in gs]
    n=len(model.labels); ofs=np.cumsum([n]+[len(s.keys) for s in stages]);nv=ofs[-1]+len(gs)
    nb=ofs[-1];bounds=[(-2.e4,2.e4)]*(n-3)+[(0,2.e4)]*3+[(0,None)]*(nv-n+n)
    def whole(a):
        y=np.zeros((len(a),nv));y[:,:n]=a;return y
    base=[];rhs=[]
    def push(a,b):
        base.append(a);rhs.append(b)
    for s,g in enumerate(stages):
        push(whole(g.tail),np.full(len(g.tail),-3.e-11))
        for k,ww in enumerate(g.kerrows):
            for sign in (-1,1):
                a=whole(sign*ww);a[:,ofs[s]+k]=-1
                push(a,np.full(len(a),sign*g.physical[k]))
    vcs=[model.known(q) for q in np.linspace(float(l),float(h),13)]
    a=whole(np.stack([-v for v,f in vcs]));a[:,nb:]=-np.array([g[3] for g in gs])
    push(a,np.array([f+height-margin for v,f in vcs]))
    B=np.vstack(base);b=np.concatenate(rhs)
    active=[set(range(0,g.rows,max(1,g.rows//160))) for g in stages]
    activeg=[set(np.linspace(0,len(v)-1,min(4,len(v)),dtype=int)) for v,_ in pts]
    absrows=sparse.vstack([sparse.hstack([sg*sparse.eye(n),sparse.csr_matrix((n,nv-n)),-sparse.eye(n)]) for sg in (1,-1)],format='csr')
    for cycle in range(90):
        rows=[B];right=[b]
        for s,g in enumerate(stages):
            v,k,uf=g.get(np.array(sorted(active[s])));a=whole(v);a[:,ofs[s]:ofs[s+1]]=k
            rows.append(a);right.append(uf)
        for j,((v,f),mask) in enumerate(zip(pts,activeg)):
            ix=np.array(sorted(mask));a=whole(v[ix]);a[:,nb+j]=1
            rows.append(a);right.append(f[ix]-.000025)
        a=np.vstack(rows);b0=np.concatenate(right)
        X=sparse.vstack([sparse.hstack([a,sparse.csr_matrix((len(a),n))]),absrows],format='csr')
        objective=np.r_[np.zeros(n),np.full(nb-n,1.e-5),np.zeros(len(gs)),np.ones(n)]
        res=linprog(objective,A_ub=X,b_ub=np.r_[b0,np.zeros(2*n)],bounds=bounds,method='highs',
                    options=dict(primal_feasibility_tolerance=1.e-10,dual_feasibility_tolerance=1.e-10))
        if not res.success:
            return dict(error=res.message,cycles=cycle)
        co=res.x[:n];ys=res.x[nb:nv];updates=0;worst=0
        for s,g in enumerate(stages):
            v=g.losses(co,res.x[ofs[s]:ofs[s+1]]);worst=max(worst,v.max())
            blocks=np.pad(v,(0,(-len(v))%300),constant_values=-np.inf).reshape(-1,300)
            ix=blocks.argmax(axis=1)+300*np.arange(len(blocks));ix=ix[v[ix]>8e-11]
            orig=len(active[s]);active[s].update(ix);updates+=len(active[s])-orig
        for j,(v,f) in enumerate(pts):
            gap=v@co+ys[j]-f+.000025;ix=int(np.argmax(gap));worst=max(worst,gap[ix])
            if gap[ix]>1.e-10 and ix not in activeg[j]:activeg[j].add(ix);updates+=1
        if updates==0:break
    return dict(obj='E3',orientation=side,lo=float(l),hi=float(h),other=float(l),degree=degree,order=order,
                mixed=mixed,ceiling=True,coeff=co.tolist(),ceilings=[g[2] for g in gs],
                groups=gs,guarantees=np.maximum(0.,ys).tolist(),goal=height,margin=margin,level=level,
                value=max(-u@co-f-np.dot(ys,[g[3] for g in gs]) for u,f in vcs),
                cycles=cycle,worst=worst,rows=len(a))


if __name__=='__main__':
    a=ArgumentParser()
    a.add_argument('side',type=int);a.add_argument('bin',type=int);a.add_argument('height',type=float)
    a.add_argument('--den',type=int,default=64);a.add_argument('--degree',type=int,default=9)
    a.add_argument('--order',type=int,default=4);a.add_argument('--mixed',type=int,default=5)
    a.add_argument('--level',type=int,default=1);a.add_argument('--step',type=float,default=.48)
    a.add_argument('--sub',type=int,default=4);a.add_argument('--margin',type=float,default=.03)
    z=a.parse_args();ctx.prec=144;t=perf_counter()
    r=solve(z.side,z.bin,z.den,z.height,z.degree,z.order,z.mixed,z.level,z.step,z.sub,z.margin)
    r['seconds']=perf_counter()-t
    OUT.mkdir(exist_ok=True)
    path=OUT/('_'.join(map(str,[z.side,z.bin,z.den,z.height,z.degree,z.order,z.mixed,z.level]))+'.json')
    path.write_text(json.dumps(r,separators=(',',':'))+'\n')
    print({k:v for k,v in r.items() if k not in ('coeff','groups','guarantees','ceilings')},flush=True)

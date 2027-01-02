"""Fit heat identities whose residual kernels are convex in length or area."""
import argparse
from fractions import Fraction
import json
from math import pi
from pathlib import Path

import numpy as np
from scipy import special
from scipy.optimize import linprog

from ewald import CONST1, CONST2, X4, X5, Z5
from flat_support import DATA
from spectral_bound import sj


OUT = DATA/'marked_tree'/'convex_heat'


def scaled_kernel(s,x):
    if s in (0,1,1.5,2.5,4,-1):return sj(s,x)
    v=0 if int(s)==s else 1.5
    f=sj(v,x)
    while v<s:
        f=(1+v*f)/x
        v+=1
    return f


def signed_jets(x,degree,slot,obj):
    p=1+(slot>=2)
    d=2.5 if p==1 else 3.
    a=Z5/X5 if obj=='Wilson' else 0.
    b=Z5*pi/(15*X4*X5) if obj=='Wilson' else 1/(X4*X5)
    side=slot%2
    x=np.asarray(x)
    odd=(-1.)**np.arange(degree+1)
    poly=np.column_stack([special.eval_genlaguerre(j,d-1,2*x)/special.binom(j+d-1,j) for j in range(degree+1)])
    first=np.column_stack([np.zeros_like(x) if j<1 else -2*special.eval_genlaguerre(j-1,d,2*x)/special.binom(j+d-1,j) for j in range(degree+1)])
    second=np.column_stack([np.zeros_like(x) if j<2 else 4*special.eval_genlaguerre(j-2,d+1,2*x)/special.binom(j+d-1,j) for j in range(degree+1)])
    w=(p-1)/x;P=[poly,(1+w[:,None])*poly-first,
        (1+2*w+p*w/x)[:,None]*poly-2*(1+w[:,None])*first+second]
    c=[{2.5:a,1:b,1.5:-b/4},{0:a,1.5:b,1:-b/4},{-1:2*b},{4:2*b}][slot]
    def kernel(s,k):
        if k==0:return scaled_kernel(s,x)
        if k==1:return scaled_kernel(s+1,x)+w*scaled_kernel(s,x)
        return scaled_kernel(s+2,x)+2*w*scaled_kernel(s+1,x)+p*w/x*scaled_kernel(s,x)
    mats=[];val=[]
    for k in range(3):
        if slot<2:
            A=P[k]*(1 if side==0 else -odd)
            j,l=kernel(1,k)[:,None],kernel(1.5,k)[:,None]
            B=(j-odd*l)/2 if side==0 else (l-odd*j)/2
        else:
            A=np.zeros_like(P[k]);B=P[k]*(1 if side==0 else -odd)
        mats.append(np.column_stack((A,B)))
        val.append(sum(v*kernel(t,k) for t,v in c.items() if v))
    rhs=np.r_[(odd-1)/2,(1-odd)*(5/12-pi/12*(1+2*np.arange(degree+1)/3))]
    return np.array(mats),np.array(val),rhs


def base(obj):
    return Z5/X5*(CONST1+pi/(15*X4)*CONST2) if obj=='Wilson' else CONST2/(X4*X5)


def fit(obj,n,minimum,penalty,cut):
    from marked_heat_trial import FOLDER,norms
    sets=[]
    for s in range(4):
        lo=(1+(s>=2))*pi*minimum
        x=np.unique(np.r_[np.arange(lo,64,.085),np.linspace(64,145,120),np.geomspace(146,2100,85)])
        m,f,rhs=signed_jets(x,n,s,obj);scale=np.maximum(1e-8,np.abs(m).max(axis=-1))
        sets.append((m.reshape(-1,len(rhs))/scale.reshape(-1,1),
                     ((f-.0005/(1+x))/scale-2e-10).ravel()))
    correction=0
    if penalty:
        packet=np.load(FOLDER/'charges.npz')
        anchors=json.loads((FOLDER/'packets.json').read_text())
        target=np.zeros_like(rhs)
        # Penalize the loss in energy supports at a pair of positively inflated metrics.
        for i,row in enumerate(anchors):
            c=np.array(row['point'])
            piv=np.exp(np.r_[c[:4],-c[:4].sum()]);z=np.r_[piv,c[4:]]
            l,h=packet['offsets'][i:i+2]
            for s,_,_,r,w in norms(z,z,packet['rows'][l:h]):
                p=1+(s>=2);use=r<=(2*cut if p==1 else cut)
                r=r[use]*penalty;w=w[use]
                mat,ft,_=signed_jets(p*pi*r,n,s,obj)
                target+=(w*np.exp(-p*pi*r)/r**(p-1))@mat[0]/len(anchors)
        correction=target
    res=linprog(-(rhs-correction),A_ub=np.vstack([t[0] for t in sets]),b_ub=np.hstack([t[1] for t in sets]),
                bounds=(None,None),method='highs',options=dict(primal_feasibility_tolerance=1e-10,dual_feasibility_tolerance=1e-10))
    if not res.success:print(obj,n,res.message);return
    coeff=res.x
    B=base(obj)+rhs@coeff
    suffix=f'{obj}_{n}_m{minimum:.3f}_p{penalty:.3f}_c{cut:.2f}'
    OUT.mkdir(exist_ok=True,parents=True)
    data=dict(objective=obj,degree=n,minimum=minimum,penalty=penalty,cut=cut,coefficients=coeff.tolist(),lower_proposal=B)
    (OUT/(suffix+'.json')).write_text(json.dumps(data,indent=1)+'\n')
    print(obj,n,minimum,penalty,round(B,10),round(float(res.fun),7),np.abs(coeff).max(),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--degree',type=int,nargs='+',default=[3,5,7,9])
    p.add_argument('--objective',nargs='+',choices=['E3','Wilson'],default=['Wilson','E3'])
    p.add_argument('--minimum',type=float,default=1.)
    p.add_argument('--penalty',type=float,nargs='+',default=[0.])
    p.add_argument('--cut',type=float,default=2.7)
    a=p.parse_args()
    for obj in a.objective:
        for n in a.degree:
            for weight in a.penalty:fit(obj,n,a.minimum,weight,a.cut)

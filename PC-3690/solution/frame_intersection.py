"""Intersection-cut pilot in the fourteen-dimensional affine frame slice."""
import argparse
from collections import Counter
from itertools import combinations,product
import json
from math import sqrt
from time import perf_counter

import numpy as np
from scipy.linalg import qr
from scipy.optimize import linprog

from flat_support import DATA,REF
from frame_single_test import ALPHA,HIGH,LOW,frames,references
from single_gram import OneMetric,normalize

AXES=[(i,i) for i in range(4)]+list(combinations(range(5),2))
DER=np.zeros((14,5,5))
for k,(i,j) in enumerate(AXES):DER[k,i,j]=DER[k,j,i]=1.
BASE=np.zeros((5,5));BASE[4,4]=1.
ONE=np.r_[1.,np.zeros(14)]
ROWS=np.array([BASE,*DER])
EYE=np.eye(5)
ROOTS=np.array([EYE[i]+s*EYE[j] for i,j in combinations(range(5),2) for s in [-1,1]])
TRACES=np.r_[np.full(41,5*1.393/ALPHA),np.full(16,5.105)]
P,INV,SHAPE=references()


def affine(T):
    return T.reshape(*T.shape[:-2],25)@ROWS.reshape(15,25).T


def root_constraints():
    rows=[]
    for i in range(4):
        rows.append(affine(np.diag(EYE[i+1]-EYE[i])))
    for tail in product((-1.,1.),repeat=4):
        v=np.array([1.,*tail]);rows.append(affine(np.outer(v,v))-4*ONE)
    for j in range(1,5):
        f=np.zeros((5,5));f[0,j]=1.;rows.append(affine(f))
    rows.append(.27*ONE+affine(np.diag(EYE[0]-EYE[1])))
    for i,j in combinations(range(5),2):
        for s in (-1,1):
            f=np.zeros((5,5));f[i,i]=1.;f[i,j]=2*s
            rows.append(affine(f))
    return np.array(rows)


def region_constraints(V,bank,obj,rev,energy=True):
    g=np.linalg.det(V)**.2
    X=V/g;Y=np.linalg.inv(X)
    areas=[]
    def push(name,rows):
        t=np.array(rows).reshape(-1,5,5)
        margins=1-np.einsum('kij,ij->k',t,X)
        if min(margins)>2.e-8:areas.append((name,t,float(min(margins))))
    # Each row T encodes tr(T X)<1 in the normalized Gram metric.
    push('floor',[ALPHA*np.diag(EYE[0])/LOW])
    qd=np.einsum('ij,ki,kj->k',Y,ROOTS,ROOTS)/ALPHA
    for k in np.argsort(qd)[:2]:
        if qd[k]>=LOW:continue
        y=Y@ROOTS[k]
        t=(qd[k]/LOW)**.25*(Y-np.outer(y,y)/(ALPHA*qd[k]))/4
        push('dual_floor',[t])
    l=np.einsum('kij,ij->k',INV,X)
    r=np.einsum('kij,ij->k',P,Y)
    for k in np.argsort(l/TRACES)[:2]:
        push('trace',[INV[k]/TRACES[k]])
    for k in np.argsort(r/TRACES)[:2]:
        t=(r[k]/TRACES[k])**.25*(Y-Y@P[k]@Y/r[k])/4
        push('inverse_trace',[t])
    for k in np.argsort((l+r-10)/SHAPE)[:4]:
        gap=10+SHAPE[k]-l[k]-r[k]
        if gap<=1.e-8:continue
        for share in (.18,.5,.82):
            h=(r[k]/(r[k]+(1-share)*gap))**.25*(Y-Y@P[k]@Y/r[k])/4
            push('ball',[INV[k]/(l[k]+share*gap),h])
    if energy:
        c,T=bank.tangent(X,rev,obj)
        if c>REF[obj]:push('energy',[T/(c-REF[obj])])
    linear=[]
    def direct(T,cap,name):
        # tr(T X)<=cap, using the tangent to det^(1/5) of the unnormalized V.
        row=affine(cap*Y/5-T)
        if np.sum((cap*Y/5-T)*X)<-1.e-8:linear.append((name,row))
    direct(ALPHA*np.diag(EYE[0]),HIGH,'first_cap')
    direct(EYE,5*8**.2/LOW,'chart_trace')
    return areas,linear


def intersection(rows,point,labels,regions,linear,count=1):
    V=np.einsum('k,kij->ij',point,ROWS)
    g=np.linalg.det(V)**.2
    allrows=np.array(rows)
    diff=np.abs(allrows@point)/(np.linalg.norm(allrows[:,1:],axis=1)+1.e-12)
    active=np.flatnonzero(diff<1.e-7)
    order=qr(allrows[active,1:].T,pivoting=True,mode='economic')[2]
    marked=active[order[:14]]
    A=allrows[marked,1:]
    if len(marked)!=14 or np.linalg.cond(A)>3.e9:return [],'basis'
    inv=np.linalg.inv(A);norm=np.linalg.norm(inv,axis=0)
    dirs=inv.T/norm[:,None];dM=np.einsum('nk,kij->nij',dirs,DER)
    m=np.linalg.inv(np.linalg.cholesky(V));eigs=np.linalg.eigvalsh(m@dM@m.T)
    caps=np.minimum(2.e3,1/np.maximum(-eigs[:,0],1.e-90))
    choices=[]
    for name,row in linear:
        gap=-float(row@point)/np.linalg.norm(row[1:])
        choices.append((gap,name,row))
    for name,bodies,margin in sorted(regions,key=lambda q:-q[2]):
        alpha=np.einsum('aij,ij->a',bodies,V)/g
        beta=bodies.reshape(-1,25)@dM.reshape(14,25).T/g
        lo=np.zeros(14);hi=caps.copy()
        for _ in range(26):
            t=(lo+hi)/2;power=np.prod(1+t[:,None]*eigs,axis=1)
            right=(alpha[:,None]+beta*t).max(axis=0)
            ok=(power>0)&(power>right**5+1.e-12)
            lo=np.where(ok,t,lo);hi=np.where(ok,hi,t)
        if lo.min()<1.e-8:continue
        row=(norm/(lo*(1-1.e-7)))@allrows[marked]-ONE
        normrow=np.linalg.norm(row[1:])
        if normrow<1.e-12:continue
        gap=-float(row@point)/normrow
        choices.append((gap,name,row))
    if not choices:return [],'uncovered'
    choices.sort(key=lambda t:-t[0])
    return [(s,k,v/np.linalg.norm(v[1:])) for s,k,v in choices[:count]],None


def execute(args):
    at=perf_counter();rng=np.random.default_rng(args.seed);domain=root_constraints()
    labels=['root']*len(domain);rows=list(domain/(np.linalg.norm(domain[:,1:],axis=1)[:,None]))
    bank=OneMetric(frames(),[EYE],args.vector,args.area)
    if args.simplex is not None:
        from five_frame_cover import domain as raw
        V=raw(args.simplex,args.prism);Z=np.stack([np.r_[1.,[M[i,j] for i,j in AXES]] for M in V])
        C=np.linalg.inv(Z).T
        for v in C:rows.append(v/np.linalg.norm(v[1:]));labels.append('simplex')
    if args.input:
        rec=json.loads((DATA/args.input).read_text())
        rows.extend(map(np.array,rec['cuts']));labels+=['saved']*len(rec['cuts'])
    start=len(rows)
    if args.mode=='central':
        vec=np.r_[-np.ones(4),np.zeros(10)]
    else:vec=rng.normal(size=14)
    stats=Counter();min_gap=10.;hist=[];stop=None;last=None
    for it in range(args.steps):
        if it and args.rotate and it%args.rotate==0:vec=rng.normal(size=14)
        A=np.array(rows);res=linprog(vec,A_ub=-A[:,1:],b_ub=A[:,0],bounds=(None,None),
                                    method='highs-ds',options={'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9})
        if not res.success:
            stop=res.message;break
        point=np.r_[1.,res.x];M=np.einsum('k,kij->ij',point,ROWS)
        if np.linalg.eigvalsh(M)[0]<1.e-6:stop='singular';break
        regions,linear=region_constraints(M,bank,args.obj,args.rev)
        cuts,fail=intersection(A,point,labels,regions,linear,args.bulk)
        if fail:
            stop=fail;last=dict(point=point.tolist(),regions=[[k,m] for k,t,m in regions]);break
        for gap,name,cut in cuts:
            stats[name]+=1;rows.append(cut);labels.append(name);min_gap=min(min_gap,gap)
        if it<3 or it%100==99:
            ss=np.linalg.slogdet(M)[1];hist.append([it,float(res.fun),float(ss),float(cuts[0][0]),cuts[0][1],perf_counter()-at])
            print('progress',hist[-1],len(rows),flush=True)
    return dict(params=vars(args),steps=it+1 if args.steps else 0,initial=start,
                stop=stop,last=last,counts=dict(stats),min_gap=min_gap,elapsed=perf_counter()-at,
                history=hist,cuts=[r.tolist() for r in rows[start:]])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--steps',type=int,default=500);p.add_argument('--bulk',type=int,default=1)
    p.add_argument('--seed',type=int,default=369039);p.add_argument('--mode',default='random');p.add_argument('--rotate',type=int,default=0)
    p.add_argument('--simplex',type=int);p.add_argument('--prism',type=int,default=0)
    p.add_argument('--obj',type=int,default=1);p.add_argument('--rev',type=int,default=0)
    p.add_argument('--vector',type=float,default=8.);p.add_argument('--area',type=float,default=3.5)
    p.add_argument('--input');p.add_argument('--out',default='frame_intersection_pilot.json');a=p.parse_args()
    z=execute(a);(DATA/a.out).write_text(json.dumps(z)+'\n')
    print('end',{k:v for k,v in z.items() if k not in ['history','cuts']},flush=True)

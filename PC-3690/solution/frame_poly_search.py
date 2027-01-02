"""Separation tests for a low-energy form in a five-coordinate frame simplex."""
import argparse
import json
from itertools import combinations,product
from time import perf_counter

import numpy as np
from scipy.optimize import linprog

from area_affine import packet
from flat_support import CONST,DATA,DEN,MAXQ,REF,TABLE
from five_frame_cover import ALPHA,SYSTOLE,UPPER
from five_frame_trial import vertices
from frame_bernstein import (DEG,MULT,OFF,UP,at_scale,coeff_feature,controls,
                             entries,exterior,hodge,raw_domain)

HODGE=[hodge(p) for p in range(6)]


class GramPair:
    def __init__(self,X):
        b=np.eye(5);b[:,4]=.5
        G=ALPHA*b.T@X@b
        self.grams=[G,np.linalg.inv(G)]

    def floating_metric(self,point,du):
        return self.grams[du]


def scale_pair(A):
    return A/np.linalg.det(A)**.2


def signature_vector(du,y):
    if not du:return coeff_feature({1:y})
    h=HODGE[1]
    return coeff_feature({4:h@y@h.T})


def geometry():
    items=[]
    def add(label,v):
        items.append((label,v))
    det=coeff_feature({5:1,0:-1})
    add('det+',det);add('det-',-det)
    x=np.zeros((5,5));x[0,0]=1
    a=ALPHA*signature_vector(0,x)
    q=a.copy();q[0]-=SYSTOLE;add('first_floor',q)
    q=-a.copy();q[0]+=UPPER;add('first_cap',q)
    fs=np.concatenate((np.eye(5)[None],vertices()))
    for j,y in enumerate(fs):
        n=scale_pair(y)
        v=signature_vector(0,np.linalg.inv(n))+signature_vector(1,n)
        v[0]-=10+(17/25 if j==0 else (9/16)**2 if j<=40 else 1/4)
        add(f'distance_{j}',v)
    for i,j in combinations(range(5),2):
        for s in (-1,1):
            a=np.zeros(5);a[i]=1;a[j]=s
            v=signature_vector(1,np.outer(a,a))/ALPHA;v[0]-=SYSTOLE
            add(f'dual_floor_{i}_{j}_{s}',v)
    return [k for k,_ in items],np.stack([z for _,z in items])


class Charges:
    def __init__(self,anchors,vector,area):
        pools=[set() for _ in range(4)]
        for X in anchors:
            rows=packet(GramPair(scale_pair(X)),None,vector,area)
            for a,(z,w) in zip(pools,rows):
                a.update(map(tuple,z.tolist()))
        self.sets=[]
        b=np.eye(5);b[:,4]=.5
        table=np.load(TABLE,mmap_mode='r')
        self.table=table
        for du in (0,1):
            B=np.linalg.inv(b).T if du else b
            for p in (1,2):
                z=np.array(sorted(pools[2*du+p-1]));g=np.gcd.reduce(abs(z),axis=1)
                div=np.array([0]+[sum(i for i in range(1,k+1) if k%i==0) for k in range(1,int(g.max())+1)])
                weight=np.ones(len(z),np.int64) if p==1 else div[g]
                h=z@exterior(B,p).T
                if du:h=h@HODGE[p].T
                deg=5-p if du else p
                coeff=np.column_stack([(1+(i!=j))*h[:,i]*h[:,j] for i,j in UP[deg]])
                f=ALPHA**((1-2*du)*p)
                self.sets.append((du,p,deg,coeff*f,weight))

    def tangent(self,point,rev,obj):
        row=np.zeros(len(DEG));const=CONST[obj]
        for du,p,deg,A,w in self.sets:
            sl=slice(OFF[deg],OFF[deg+1]);q=A@point[sl];slot=2*(p-1)+(du^rev)
            ids=np.maximum(DEN if p==1 else DEN//2,np.rint(DEN*q).astype(np.int64))
            use=ids<=DEN*MAXQ
            alpha,beta=(self.table[slot,np.minimum(ids,DEN*MAXQ),obj,:]*(w*use)[:,None]).T
            row[sl]+=beta@A;const+=alpha.sum()
        row[0]=REF[obj]-const
        return row

    def bad_lengths(self,point,limit=6):
        bad=[]
        for du,p,deg,A,w in self.sets:
            sl=slice(OFF[deg],OFF[deg+1]);q=A@point[sl]
            floor=SYSTOLE if p==1 else (151/128)**2
            for i in np.argsort(q)[:limit]:
                if q[i]>floor-.0001:break
                v=np.zeros(len(DEG));v[sl]=A[i];v[0]=-floor
                bad.append((q[i]-floor,v))
        return [v for x,v in sorted(bad,key=lambda z:z[0])[:limit]]


def simplex_lp(A,active=None,maxit=100):
    n,d=A.shape
    if active is None:
        active=np.unique(np.r_[np.argmin(A,axis=0),np.argmax(A,axis=0),(np.arange(24)*197)%n])
    else:
        active=np.unique(active)
    scale=np.maximum(np.max(abs(A),axis=0),.01)
    # Only a small number of controls enter the auxiliary linear program.
    for it in range(maxit):
        ub=np.column_stack((A[active]/scale,-np.ones(len(active))))
        res=linprog(np.r_[np.zeros(d),1.],A_ub=ub,b_ub=np.zeros(len(active)),A_eq=[np.r_[np.ones(d),0.]],
                    b_eq=[1.],bounds=[(0,None)]*d+[(None,None)],method='highs')
        if not res.success:raise ValueError(res.message)
        prop=res.x[:-1]/scale
        val=A@prop
        if val.max() < -1e-9:
            return dict(separated=True,dual=prop,margin=-float(val.max()),active=active,it=it)
        if res.fun >= -1.e-9:
            w=np.maximum(0.,-res.ineqlin.marginals)
            ids=w>1e-11;w=w[ids];w/=w.sum()
            return dict(separated=False,ids=active[ids],weights=w,active=active,it=it,margin=res.fun)
        order=np.argpartition(-val,min(12,n-1))[:12]
        enlarged=np.unique(np.r_[active,order])
        if len(enlarged)==len(active):break
        active=enlarged
    return dict(separated=None,active=active,it=it,margin=float(val.max()))


def test(i,full,lo,hi,rev,obj,rounds=16):
    start=perf_counter();raw=raw_domain(i,full);cm,d=controls(raw);Z=at_scale(cm/d,lo,hi)
    names,geom=geometry();rows=list(geom)
    gram=scale_pair(raw.mean(axis=0)/12)
    bank=Charges([np.eye(5),gram],8,3.7)
    for a in [np.eye(5),gram]:
        rows.append(bank.tangent(entries(a),rev,obj));names.append('energy_anchor')
    vals=Z@np.stack(rows).T;ac=None;steps=[];proof=None
    for step in range(rounds):
        z=simplex_lp(vals,ac);ac=z['active'];st=dict(state=z['separated'],margin=z['margin'],iterations=z['it'],samples=len(ac));steps.append(st)
        if z['separated'] is not False:
            if z['separated']:proof=dict(coeff=z['dual'].tolist(),names=names,rows=[x.tolist() for x in rows])
            break
        x=z['weights']@Z[z['ids']]
        add=bank.bad_lengths(x);labels=['charge_floor']*len(add)
        v=bank.tangent(x,rev,obj);st['energy_lower']=float(REF[obj]-v@x)
        if v@x<-.000001:add.append(v);labels.append('energy_at_relaxed_moments')
        if not add:break
        vals=np.column_stack((vals,Z@np.stack(add).T));rows.extend(add);names.extend(labels)
    return dict(simplex=i,full=full,scale=[lo,hi],orientation=rev,objective=obj,seconds=perf_counter()-start,
                controls=len(Z),charge_counts=[len(s[4]) for s in bank.sets],steps=steps,proposal=proof)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--index',nargs='+',type=int,default=[0]);p.add_argument('--scale',nargs=2,type=float,default=[1.04,1.075])
    p.add_argument('--full',action='store_true');p.add_argument('--reverse',type=int,default=0);p.add_argument('--objective',type=int,default=1)
    p.add_argument('--rounds',type=int,default=16);a=p.parse_args()
    root=DATA/'frame_poly_pilots';root.mkdir(exist_ok=True)
    for i in a.index:
        result=test(i,a.full,*a.scale,a.reverse,a.objective,a.rounds)
        name=f'{i}_{int(a.full)}_{a.scale[0]:g}_{a.scale[1]:g}_{a.reverse}_{a.objective}'
        (root/(name+'.json')).write_text(json.dumps(result,separators=(',',':'))+'\n')
        print(name,result['controls'],result['charge_counts'],result['steps'][-1],round(result['seconds'],2),flush=True)

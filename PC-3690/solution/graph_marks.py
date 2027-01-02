"""Compulsory terminal cuts in the A5 perfect chart at a minimizing rank-five form."""
import argparse,json
from functools import lru_cache
from itertools import combinations,product
from math import comb,ceil
from pathlib import Path
from time import perf_counter
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from scipy.spatial import HalfspaceIntersection,ConvexHull

from polar_heat import Polar
from polar_boxes import Stage
from flat_support import DATA

EDGES=list(combinations(range(6),2))
EG=np.array([0 if j<2 else 1 if i<2 else 2 for i,j in EDGES])
COUNT=np.array([1,8,6])


def cut(mask):
    return np.array([((mask>>i)^(mask>>j))%2 for i,j in EDGES])


def edge_orbits(v):
    return np.bincount(EG,weights=v,minlength=3)/COUNT


def partition_type(groups):
    return tuple(sorted((s.bit_count(),(s&3).bit_count()) for s in groups))


@lru_cache(None)
def families():
    sets={}
    for s in range(1,32): # complement removes node 5 from this representative
        l=partition_type((s,63^s));q=cut(s)
        n=min(s.bit_count(),6-s.bit_count());pair=int((s&3).bit_count()==1)
        if l not in sets:sets[l]=[0,n,pair,np.zeros(3)]
        sets[l][0]+=1;sets[l][3]+=edge_orbits(q)
    vec=[dict(kind='cut',n=n,count=m,pair=d,mean=(h/m)[None,:],name=str(s))
         for s,(m,n,d,h) in sets.items()]
    planes={}
    # Choose an unordered partition into three nonempty parts. When two terminals
    # are separated use those two sectors first. The third is paired with neither.
    for i in range(1,63):
        for j in range(i+1,63):
            if i&j:continue
            k=63^i^j
            if k<=j:continue
            mask=[i,j,k];l=partition_type(mask);mask.sort(key=lambda a:-((a&3).bit_count()))
            sep=(mask[0]&3).bit_count()==1
            # For a same-sector terminal pair, choose the terminal sector last.
            if not sep:mask=mask[1:]+mask[:1]
            ca,cb,cc=[cut(m) for m in mask]
            # x=cut weight between the first two parts, y=capacity of the third.
            x=(ca+cb-cc)/2;v=np.stack([edge_orbits(x),edge_orbits(cc)])
            if l not in planes:planes[l]=[0,sep,np.zeros((2,3))]
            planes[l][0]+=1;planes[l][2]+=v
    pp=[dict(kind='partition',count=m,pair=sep,mean=h/m,name=str(s)) for s,(m,sep,h) in planes.items()]
    assert sum(r['count'] for r in vec)==31 and sum(r['count'] for r in pp)==90
    return vec,pp


def projected_poly(lo,hi,q,detcuts=True):
    # All upper halfspaces in the three totals: terminal edge, eight incident, six remaining.
    A=[*np.eye(3),*-np.eye(3),np.ones(3),-np.ones(3),-np.array([1,.25,0])]
    b=[*(COUNT/lo),0.,0.,0.,5/lo,-2.5*6**.2,-1/hi]
    for f in families()[0]:
        A.append(-f['mean'][0]);b.append(-q)
    if detcuts:
        vals=np.array([[2,.5,0.],[0,.25,2/3],[0,.75,0.]])
        mult=np.array([1,3,1])
        for x in (.02,.23,.45,.68):
            for y in (1.,1.65,2.2,2.8):
                for t in (.8,1.4,2.):
                    z=np.array([x,y,t]);e=vals@z;dr=(mult/e)@vals
                    A.append(-dr);b.append(mult@np.log(e)-np.log(6.)-dr@z)
                    f=np.array([[0,.25,0.],[0,.25,2/3]])
                    e=f@z;dr=(np.array([1,3])/e)@f
                    A.append(-dr);b.append(np.array([1,3])@np.log(e)-np.log(lo)-dr@z)
    A=np.array(A);b=np.array(b)
    center=linprog([0,0,0,-1],A_ub=np.column_stack([A,np.linalg.norm(A,axis=1)]),b_ub=b,
                   bounds=[(None,None)]*4,method='highs')
    if not center.success or center.x[3]<1.e-7:return None
    V=HalfspaceIntersection(np.column_stack([A,-b]),center.x[:3]).intersections
    return V


def radial_features(model,s,t,m,multiples,ns):
    n=len(model.labels);out=np.zeros((len(t),n+1));p=1+s//2
    for f,weight in zip(multiples,ns):
        tt=t*f;x=p*np.pi*tt
        R,phys=model.radial(s,x);feat=np.einsum('bkn,bk->bn',R,m[:,None]**np.arange(model.S+1))
        wt=weight*np.exp(-x)/tt**(p-1)
        out[:,:-1]+=feat*wt[:,None];out[:,-1]+=phys*wt
    return out


def known_groups(m,fs,stride):
    q=m.other;rlo=m.lo;rhi=m.hi
    result=[]
    for f in fs:
        if f['kind']=='cut':
            top=min(5/rlo,10/rlo-(6-f['n'])*q)
            t=np.linspace(q,top,stride*5+1);pieces=[]
            for r in np.unique(np.linspace(rlo,rhi,3)):
                ang=f['pair']/(r*t)
                feats=radial_features(m,1-m.o,t,ang,[1,4,9],[1,1,1])
                pieces.append((np.column_stack([np.ones(len(t)),t]),feats))
        else:
            # y>=q and x+y <= total conductance. Both terminal-side cuts are >=q.
            ds=[]
            for y in np.linspace(q,5/rlo,stride+1):
                lx=max(0.,q-y/2)
                if lx>5/rlo-y+1.e-12:continue
                for xw in np.linspace(lx,max(lx,5/rlo-y),stride+1):
                    lower=max(0.,q-xw)
                    for y1 in np.linspace(lower,y/2,ceil(stride/3)+1):
                        area=np.sqrt(xw*y+y1*(y-y1))
                        if area<m.areas[1-m.o]-1.e-10:continue
                        ds.append((xw,y,area))
            tab=np.array(ds);pieces=[]
            for r in np.unique(np.linspace(rlo,rhi,2)):
                ang=f['pair']*tab[:,1]/(r*tab[:,2]**2)
                mask=ang<1.00000001;rr=tab[mask]
                feats=radial_features(m,3-m.o,rr[:,2],ang[mask],[1,2,3],[1,3,4])
                pieces.append((np.column_stack([np.ones(mask.sum()),rr[:,:2]]),feats))
        pts,vals=(np.vstack(z) for z in zip(*pieces));result.append((pts,vals))
    return result


def fit(obj,o,lo,hi,q,goal,polys,heat,order,mixed,stride,step,ang,six=False,margin=0.,group_data=None):
    m=Polar(obj,o,lo,hi,q,heat,order,mixed)
    if group_data is None:
        V=projected_poly(lo,hi,q)
        if V is None:return dict(infeasible_poly=True)
        cut,planes=families();fs=cut+(planes if polys else [])
        if six:
            fs=[dict(v) for v in cut if v['n']==1]
            d=10/lo-6*q
            V=np.array([[q,q],[q+d/fs[0]['count'],q],[q,q+d/fs[1]['count']]])
            for i,f in enumerate(fs):f['mean']=np.eye(2)[i:i+1]
        zs=known_groups(m,fs,stride)
    else:
        V,fs,zs=group_data(m)
    stages=[Stage(m,s,step,ang,90,[]) for s in range(4)]
    for stage in stages:stage.f-=margin
    nc=len(m.labels);offset=np.cumsum([nc]+[len(v.keys) for v in stages]);nk=offset[-1]
    offs=np.cumsum([int(nk)]+[a.shape[1] for a,b in zs]);nv=int(offs[-1])
    mats=[];bs=[]
    def frame(z):
        out=np.zeros((len(z),nv));out[:,:nc]=z;return out
    for s,g in enumerate(stages):
        mats.append(frame(g.tail));bs.append(np.full(len(g.tail),-3.e-11))
        for j,ww in enumerate(g.kerrows):
            for sign in [-1,1]:
                rows=frame(sign*ww);rows[:,offset[s]+j]=-1;mats.append(rows);bs.append(np.full(len(ww),sign*g.physical[j]))
    # Scalar sum of the affine residual bounds at every aggregated vertex.
    M=np.zeros((len(V),nv))
    for j,f in enumerate(fs):
        M[:,offs[j]:offs[j+1]]=f['count']*np.column_stack([np.ones(len(V)),V@f['mean'].T])
    branches=[]
    for r in np.unique(np.linspace(lo,hi,7)):
        rc,base=m.known(r);rows=-M.copy();rows[:,:nc]=-rc
        branches.append((rows,base))
    if goal:
        for rows,base in branches:mats.append(rows);bs.append(np.full(len(rows),base-goal))
    baseA=np.vstack(mats);baseb=np.hstack(bs)
    active=[set(range(0,g.rows,max(1,g.rows//120))) for g in stages]
    marks=[set(range(0,len(g),max(1,len(g)//22))) for g,v in zs]
    options=dict(primal_feasibility_tolerance=1.e-9,dual_feasibility_tolerance=1.e-9)
    for it in range(90):
        mats=[baseA];bs=[baseb]
        for j,(g,ids) in enumerate(zip(stages,active)):
            X,k,Y=g.get(np.asarray(sorted(ids)));rows=frame(X);rows[:,offset[j]:offset[j+1]]=k
            mats.append(rows);bs.append(Y)
        for j,((pts,values),ids) in enumerate(zip(zs,marks)):
            ix=sorted(ids);rows=frame(values[ix,:-1]);rows[:,offs[j]:offs[j+1]]=pts[ix]
            mats.append(rows);bs.append(values[ix,-1]-.000001)
        A=sparse.csr_matrix(np.vstack(mats));b=np.hstack(bs)
        lim=[(-1.8e4,1.8e4)]*(nc-3)+[(0,1.8e4)]*3+[(0,None)]*(nk-nc)+[(-20.,20.)]*(nv-nk)
        if goal:
            I=sparse.eye(nc);O=sparse.csr_matrix((nc,nv-nc))
            A=sparse.vstack([sparse.hstack([A,sparse.csr_matrix((len(b),nc))]),sparse.hstack([I,O,-I]),sparse.hstack([-I,O,-I])])
            b=np.r_[b,np.zeros(2*nc)];cost=np.r_[np.zeros(nc),np.full(nk-nc,1.e-5),np.zeros(nv-nk),np.ones(nc)];lim.extend([(0,None)]*nc)
        else:
            A=sparse.vstack([sparse.hstack([A,sparse.csr_matrix((len(b),1))]),*[sparse.csr_matrix(np.column_stack([R,np.ones(len(R))])) for R,base in branches]])
            b=np.r_[b,np.hstack([np.full(len(R),base) for R,base in branches])];cost=np.r_[np.zeros(nv),-1.];lim.append((None,None))
        sol=linprog(cost,A_ub=A,b_ub=b,bounds=lim,method='highs',options=options)
        if not sol.success:return dict(error=sol.message,it=it,rows=len(b),nvertices=len(V))
        coeff=sol.x[:nv];ncuts=0;worst=0.
        for s,g in enumerate(stages):
            gap=g.losses(coeff[:nc],coeff[offset[s]:offset[s+1]]);worst=max(worst,gap.max())
            iz=np.pad(gap,(0,(-len(gap))%320),constant_values=-np.inf).reshape(-1,320)
            ids=iz.argmax(axis=1)+320*np.arange(len(iz));pre=len(active[s])
            active[s].update(map(int,ids[gap[ids]>2.e-10]));ncuts+=len(active[s])-pre
        for j,((pts,vals),ids) in enumerate(zip(zs,marks)):
            gap=vals[:,:-1]@coeff[:nc]+pts@coeff[offs[j]:offs[j+1]]-vals[:,-1]+.000001
            worst=max(worst,gap.max());iz=np.argsort(gap)[-12:];pre=len(ids)
            ids.update(map(int,iz[gap[iz]>2.e-10]));ncuts+=len(ids)-pre
        if ncuts==0:break
    z=min(base-(R@coeff).max() for R,base in branches)
    return dict(obj=obj,orientation=o,lo=lo,hi=hi,other=q,degree=heat,order=order,mixed=mixed,
                coeff=coeff[:nc].tolist(),lines=[coeff[offs[j]:offs[j+1]].tolist() for j in range(len(fs))],
                proposal=z,it=it,nvertices=len(V),worst=worst,rows=len(b),partitions=polys,singletons=six)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('obj');p.add_argument('side',type=int);p.add_argument('lo',type=float)
    p.add_argument('--hi',type=float);p.add_argument('--other',type=float,default=39/32);p.add_argument('--degree',type=int,default=9)
    p.add_argument('--order',type=int,default=4);p.add_argument('--mixed',type=int,default=5);p.add_argument('--stride',type=int,default=8)
    p.add_argument('--step',type=float,default=.42);p.add_argument('--angular',type=int,default=5);p.add_argument('--goal',type=float)
    p.add_argument('--planes',action='store_true');p.add_argument('--singletons',action='store_true');p.add_argument('--margin',type=float,default=0.);p.add_argument('--out',type=Path)
    a=p.parse_args();t=perf_counter();z=fit(a.obj,a.side,a.lo,a.hi or a.lo,a.other,a.goal,a.planes,a.degree,a.order,a.mixed,a.stride,a.step,a.angular,a.singletons,a.margin)
    z['seconds']=perf_counter()-t
    if a.out:a.out.write_text(json.dumps(z)+'\n')
    print({k:v for k,v in z.items() if k not in ('coeff','lines')},flush=True)

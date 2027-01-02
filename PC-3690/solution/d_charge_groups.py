"""Fits for compulsory D5* vectors and planes relative to a marked D5 root."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
from functools import partial
from itertools import combinations
import json
from pathlib import Path
from time import perf_counter

import numpy as np
from graph_marks import fit,radial_features
from flat_support import DATA

S,T,C=np.eye(3)


def poly_vertices(a,b,zlo,zhi,equal):
    # Coordinates S=z1+z2, T=z3+z4+z5 and c=A12; w=e1-e2.
    if equal:
        half=np.array([[1,0],[-1,0],[-.5,1],[-.5,-1],[-2,2],[1,0]],float)
        rhs=np.array([zhi,-zlo,0,0,-4/b,2/a])
        dim=2
    else:
        half=np.array([S+T,-S-T,-S,-T,2*C-S,-2*C-S,
                       2*C-S,-(S+T+2*C),-(S+T-2*C)])
        rhs=np.array([10/a,-5*1.393,-2*zlo,-3*zlo,-zlo,-zlo,-4/b,-4*zlo,-4*zlo])
        dim=3
    V=[]
    for ids in combinations(range(len(rhs)),dim):
        M=half[list(ids)]
        if abs(np.linalg.det(M))<1.e-8:continue
        u=np.linalg.solve(M,rhs[list(ids)])
        if np.all(half@u<rhs+1.e-8):
            V.append([2*u[0],3*u[0],u[1]] if equal else u)
    assert V
    return np.unique(np.round(V,12),axis=0)


def slab(m,slot,pts,mk,features,count,mean):
    assert pts.shape[0]==features.shape[0] and pts.shape[1]==len(mean)
    return dict(count=count,mean=np.array(mean),name=mk), (np.column_stack((np.ones(len(pts)),pts)),features)


def lines(m,r,t,k):
    return radial_features(m,1-m.o,t,k*k/(r*t),[1,4,9],[1,1,1])


def planes(m,r,area,proj):
    return radial_features(m,3-m.o,area,proj/r,[1,2,3],[1,3,4])


def collect(m,zhi,stride,equal,half_pairs):
    m.areas=np.maximum(m.areas,151/128)
    l,h=m.lo,m.hi;q=m.other
    V=poly_vertices(l,h,q,zhi,equal)
    rr=np.unique(np.linspace(l,h,3))
    upper=zhi if equal else 10/l-4*q
    halfmax=min(5/l,(2.5*zhi if equal else 5/l))
    out=[]
    for name,k,count,mean,top in [
        ('axis_pair',1,2,[S/2],upper),('axis_zero',0,3,[T/3],upper),
        ('half_pair',1,8,[(S+T-2*C)/4],halfmax),('half_zero',0,8,[(S+T+2*C)/4],halfmax)]:
        zz,r=np.meshgrid(np.linspace(q,top,6*stride+1),rr,indexing='ij')
        z=zz.ravel();r=r.ravel()
        out.append(slab(m,1-m.o,z[:,None],name,lines(m,r,z,k),count,mean))
    for group,count,ki,kj,avgx,avgy in [('tt',1,1,-1,S/2,S/2),('tn',6,1,0,S/2,T/3),('nn',3,0,0,T/3,T/3)]:
        ds=[]
        for x in np.linspace(q,upper,(max(3,stride//2) if equal else stride)+1):
            for y in ([x] if equal else np.linspace(q,upper,stride+1)):
                if not equal and x+y>10/l-3*q+1.e-10:continue
                cap=min(.5*x if equal else min(x,y),.5*(x+y-q))
                for c in np.linspace(-cap if group=='tt' else 0.,cap,2*stride+1):
                    area=np.sqrt(max(0.,x*y-c*c))
                    if area<m.areas[1-m.o]-1.e-9:continue
                    p=(ki*ki*y+kj*kj*x-2*ki*kj*c)/area**2
                    for r in rr:
                        if p>r+1.e-8:continue
                        ds.append((x,y,c,area,p,r))
        x,y,c,area,p,r=np.array(ds).T
        vals=planes(m,r,area,p)
        for i,j in [(1,1),(1,-1),(2,1),(2,-1),(1,2),(1,-2)]:
            z=i*i*x+j*j*y+2*i*j*c
            vals+=lines(m,r,z,i*ki+j*kj)
        if group=='tt':pts=np.array([x+y,c]);means=[S,C]
        elif group=='tn':pts=np.array([x,y]);means=[avgx,avgy]
        else:pts=np.array([x+y]);means=[2*avgx]
        out.append(slab(m,3-m.o,pts.T,group,vals,count,means))
    if half_pairs:
        for name,ki,kg,count,ax,bmean,umean in [
            ('terminal_half',1,.5,16,S/2,(S+T-S/2)/4,-C/2),
            ('zero_half_0',0,0.,12,T/3,(S+T-T/3+2*C)/4,0*C),
            ('zero_half_1',0,1.,12,T/3,(S+T-T/3-2*C)/4,0*C)]:
            ds=[]
            for x in np.linspace(q,upper,max(4,stride//2)+1):
                for B in np.linspace(q-x/4,halfmax-x/4,2*stride+1):
                    ucap=min(B+x/4-q,halfmax-(B+x/4),np.sqrt(max(0.,B*x-m.areas[1-m.o]**2)))
                    if ucap<0:continue
                    for u in np.linspace(-ucap if ki else 0.,ucap,stride+1):
                        area=np.sqrt(x*B-u*u)
                        if area<m.areas[1-m.o]-1.e-9:continue
                        proj=(ki*ki*B+kg*kg*x-2*ki*kg*u)/area**2
                        for r in rr:
                            if proj<=r+1.e-8:ds.append((x,B,u,area,proj,r))
            x,B,u,area,proj,r=np.array(ds).T
            vals=planes(m,r,area,proj)
            for sign in [-1,1]:
                z=B+2.25*x+3*sign*u
                vals+=lines(m,r,z,kg+1.5*sign*ki)
            pts=np.array([x,B,u] if ki else [x,B])
            out.append(slab(m,3-m.o,pts.T,name,vals,count,[ax,bmean,umean] if ki else [ax,bmean]))
    groups,zs=zip(*out)
    return V,list(groups),list(zs)


def run(t):
    obj,o,l,h,zlo,zhi,equal,extra,deg,order,mixed,stride,step,slack,folder=t
    at=perf_counter()
    cb=partial(collect,zhi=zhi,stride=stride,equal=equal,half_pairs=extra)
    goal=None if slack is None else slack+(26.231529092 if obj=='Wilson' else 68.831070127)
    z=fit(obj,o,l,h,zlo,goal,True,deg,order,mixed,stride,step,5,False,0.,cb)
    z.update(obj=obj,orientation=o,lo=l,hi=h,other=zlo,zhi=zhi,equal=equal,
             half_pairs=extra,area_floor=151/128,seconds=perf_counter()-at,goal=goal)
    name=f'{obj}_{o}_{l:g}_{h:g}_{zlo:g}_{int(equal)}_{int(extra)}.json'
    (folder/name).write_text(json.dumps(z)+'\n')
    return {k:v for k,v in z.items() if k not in ('coeff','lines')}


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--objectives',nargs='+',default=['Wilson','E3']);p.add_argument('--orientations',nargs='+',type=int,default=[0,1])
    p.add_argument('--bands',nargs='+',default=['1.30,1.34']);p.add_argument('--z',nargs=2,type=float,default=[1.393,1.414125])
    p.add_argument('--general',action='store_true');p.add_argument('--half-pairs',action='store_true')
    p.add_argument('--degree',type=int,default=9);p.add_argument('--order',type=int,default=4);p.add_argument('--mixed',type=int,default=6)
    p.add_argument('--stride',type=int,default=9);p.add_argument('--step',type=float,default=.36);p.add_argument('--goal-margin',type=float)
    p.add_argument('--jobs',type=int,default=2);p.add_argument('--folder',type=Path,default=DATA/'d_charge_groups')
    a=p.parse_args();a.folder.mkdir(exist_ok=True)
    tasks=[(obj,o,*map(float,b.split(',')),*a.z,not a.general,a.half_pairs,a.degree,a.order,a.mixed,
            a.stride,a.step,a.goal_margin,a.folder) for b in a.bands for o in a.orientations for obj in a.objectives]
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(run,t) for t in tasks]):print(f.result(),flush=True)

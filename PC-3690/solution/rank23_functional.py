"""Proposal on a fixed binary Levi and its physical ternary annihilator."""
import argparse
from collections import Counter
from itertools import combinations, product
from math import ceil, comb, gcd
import json
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy.optimize import linprog
from scipy import sparse

from rank23_heat import PlaneHeat
from flat_support import DATA


def divisors(n):
    return sum(v for v in range(1,n+1) if n%v==0)


def lengths(G,cut,wedge=False):
    rad = np.ceil(np.sqrt(cut*np.diag(np.linalg.inv(G)))).astype(int)
    x = np.array([z for z in product(*[range(-a,a+1) for a in rad])
                  if any(z) and next(v for v in z if v)!=0 and next(v for v in z if v)>0])
    if not len(x):
        return np.empty(0),np.empty(0)
    g = np.einsum('ai,ij,aj->a',x,G,x)
    x = x[g<=cut+1.e-9]
    g = g[g<=cut+1.e-9]
    w = np.array([divisors(int(np.gcd.reduce(abs(row)))) for row in x]) if wedge else np.ones(len(g))
    return g,w


def distinct(x):
    return np.array(sorted(set(round(float(y),10) for y in x)))


class Section:
    def __init__(self,q,b,x,C,side,other,heat,cut):
        self.side = side
        self.heat = heat
        self.B = np.array([[q,q*x],[q*x,b+q*x*x]])
        self.D = q*b
        self.C = C*(self.D/np.linalg.det(C))**(1/3)
        self.floor = np.array([other,other]); self.floor[side] = q
        self.area = np.maximum(513/512,np.sqrt(3)*self.floor/2)
        self.cut = cut
        self.knowns = []
        self.foreign = {}
        # Projected vector lengths and projected full plane squares.
        for slot,G,ann in [(side,self.B,self.C),(1-side,self.C,self.B)]:
            isbinary = slot==side
            Q,w = lengths(G,cut/np.pi)
            self.knowns.append((slot,Q,w,1. if isbinary else 0.,0.))
            D = np.linalg.det(G)
            maxsq = (cut/(2*np.pi))**2
            if isbinary:
                j = np.arange(1,int(np.sqrt(maxsq/D))+1)
                A = j*np.sqrt(D)
                mult = np.array([divisors(i) for i in j])
            else:
                Q,mult = lengths(D*np.linalg.inv(G),maxsq,True)
                A = np.sqrt(Q)
            self.knowns.append((slot+2,A,mult,2. if isbinary else 0.,1. if isbinary else 0.))
            Q0 = distinct(lengths(np.linalg.inv(ann),max(cut/np.pi,2*maxsq))[0])
            own = distinct(lengths(G,2*maxsq)[0])
            rank_one = distinct([u*v for u in own for v in Q0[Q0<=maxsq/u+1.e-8]])
            if isbinary:
                full = distinct(lengths(self.C/self.D,maxsq)[0])
            else:
                ks = np.arange(1,int(np.sqrt(self.D*maxsq))+1)
                full = ks**2/self.D
            self.foreign[slot] = (Q0,rank_one,full)

    def known(self):
        co = self.heat.rhs.copy()
        const = float(self.heat.base.mid())
        for s,t,w,M,N in self.knowns:
            x = np.pi*(1+s//2)*t
            R,f = self.heat.radial(s,x)
            W = w*np.exp(-x)/t**(s//2)
            co -= W @ np.einsum('a,ban->bn',self.heat.moments(M,N),R)
            const += W @ f
        return co,const

    def domains(self,s,x,grouped=(0.,0.)):
        # Return an affine segment in (trace,determinant) for each possible
        # projection rank and projected squared covolume.
        p = 1+s//2
        t = x/(p*np.pi)
        binary = s%2==self.side
        vectors,rank1,full = self.foreign[s%2]
        if p==1:
            if t < grouped[0]-1.e-10:
                return []
            z = vectors[vectors<=t+1.e-8]/t
            if binary:
                z=1-z
            return [(v,0.,v,0.) for v in np.clip(z,0,1)]
        z = np.clip(rank1[rank1<=t*t+1.e-8]/t**2,0,1)
        if binary:
            segments = [(2-r,1-r,2-r,1-r) for r in z]
        else:
            segments = [(r,0.,r,0.) for r in z]
        if t < grouped[1]-1.e-10:
            segments = []
        for v in np.clip(full[full<=t*t+1.e-8]/t**2,0,1):
            if binary:
                b = (1-np.sqrt(v))**2
                segments.append((1-v,0.,1-v+b,b))
            else:
                segments.append((2*np.sqrt(v),v,1+v,v))
        return segments


def all_angles(model,rank,sub):
    x = np.linspace(0,1,sub+1)
    if rank==1:
        return model.moments(x,0.)
    l,r=np.array([(l,r) for l in x for r in x if l<=r]).T
    return model.moments(l+r,l*r)


def constraints(section,step,sub,delta=.002,grouped=(0.,0.)):
    model = section.heat
    n = len(model.labels)
    tables = []
    for s in range(4):
        rank = 1+s//2
        lo = np.pi*rank*(section.floor[s%2] if rank==1 else section.area[s%2])
        # All low radial projection thresholds used to remove a jump in the row set.
        v,z,h = section.foreign[s%2]
        breaks = np.pi*rank*(v if rank==1 else np.sqrt(np.r_[z,h]))
        breaks = breaks[(breaks>=lo)&(breaks<section.cut)]
        xs = np.unique(np.r_[lo,np.arange(lo,section.cut,step),breaks,section.cut,
                             np.arange(section.cut+.1,83,.6),np.arange(83,134,2),np.geomspace(135,1100,22)])
        rr,f = model.radial(s,xs)
        full = all_angles(model,rank,sub+2)
        ids = []
        cm = []
        for i,x in enumerate(xs):
            if x>=section.cut-1.e-10:
                vals = full
            else:
                dom = section.domains(s,x,grouped)
                if not dom:
                    continue
                # A diagnostic collocation in the one remaining angular parameter.
                v = np.array(dom)
                point = (abs(v[:,0]-v[:,2])+abs(v[:,1]-v[:,3]))<1.e-10
                pts = [v[point,:2]]
                if (~point).any():
                    a,b = v[~point,:2],v[~point,2:]
                    pts.extend((1-t)*a+t*b for t in np.linspace(0.,1.,sub+1))
                y = np.vstack(pts)
                vals = model.moments(y[:,0],y[:,1])
            ids.extend([i]*len(vals))
            cm.extend(vals)
        ids = np.array(ids,dtype=int)
        cm = np.array(cm)
        mat = np.vstack([np.einsum('ba,ban->bn',cm[i:i+1600],rr[ids[i:i+1600]])
                         for i in range(0,len(ids),1600)])
        scale = np.maximum(1.,np.abs(mat).max(axis=1))
        tables.append((mat/scale[:,None],(f[ids]-delta/(1+xs[ids]))/scale-3.e-10))
    return np.vstack([v for v,_ in tables]),np.concatenate([v for _,v in tables])


def trial(section,step,sub,goal,delta=.002):
    model=section.heat
    n=len(model.labels)
    M,f=constraints(section,step,sub,delta)
    ids = set(range(0,len(f),max(1,len(f)//700)))
    co,offset = section.known()
    H = set(model.hessian)
    bounds = [(0 if i in H else -1.e4,1.e4) for i in range(n)]
    eye = sparse.eye(n,format='csr')
    options=dict(primal_feasibility_tolerance=1.e-10,dual_feasibility_tolerance=1.e-10)
    for k in range(100):
        idx = list(sorted(ids));R=M[idx];b=f[idx]
        if goal is None:
            lp = linprog(-co,A_ub=R,b_ub=b,bounds=bounds,method='highs',options=options)
        else:
            R=np.vstack([R,-co]);b=np.r_[b,offset-goal]
            G=sparse.vstack([sparse.hstack([R,sparse.csr_matrix(R.shape)]),
                             sparse.hstack([eye,-eye]),sparse.hstack([-eye,-eye])],format='csr')
            lp=linprog(np.r_[np.zeros(n),np.ones(n)],A_ub=G,b_ub=np.r_[b,np.zeros(2*n)],
                       bounds=bounds+[(0,None)]*n,method='highs',options=options)
        if not lp.success:
            return dict(error=lp.message,iteration=k,rows=len(M),active=len(ids))
        mult=lp.x[:n]
        gap=M@mult-f
        if gap.max()<=1.5e-9:
            break
        count=len(ids)
        blocks=160;num=(len(gap)+blocks-1)//blocks
        worst=np.pad(gap,(0,num*blocks-len(gap)),constant_values=-np.inf).reshape(num,blocks)
        pick=blocks*np.arange(num)+np.argmax(worst,axis=1)
        ids.update(map(int,pick[gap[pick]>2.e-10]))
        if len(ids)==count:
            break
    return dict(proposal=offset+co@mult,coeff=mult.tolist(),sample_gap=gap.max(),iteration=k,
                norm=sum(abs(mult)),active=len(ids),rows=len(M),known_offset=offset)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('objective',choices=['Wilson','E3'])
    ap.add_argument('--side',type=int,default=0)
    ap.add_argument('--q',type=float,default=1.35)
    ap.add_argument('--b',type=float,default=1.20)
    ap.add_argument('--x',type=float,default=.40)
    ap.add_argument('--other',type=float,default=1.33)
    ap.add_argument('--ann',choices=['fcc','bcc','cubic'],default='fcc')
    ap.add_argument('--gram',type=float,nargs=6)
    ap.add_argument('--heat',type=int,default=9)
    ap.add_argument('--order',type=int,default=4)
    ap.add_argument('--mixed',type=int,default=5)
    ap.add_argument('--cut',type=float,default=27.)
    ap.add_argument('--step',type=float,default=.22)
    ap.add_argument('--angles',type=int,default=7)
    ap.add_argument('--goal',type=float)
    ap.add_argument('--plain',action='store_true')
    ap.add_argument('--out',type=Path)
    a=ap.parse_args();at=perf_counter()
    model=PlaneHeat(a.objective,a.heat,a.order,a.mixed,not a.plain)
    C=np.eye(3)+np.ones((3,3)) if a.ann=='fcc' else (4*np.eye(3)-np.ones((3,3)) if a.ann=='bcc' else np.eye(3))
    if a.gram:
        d,e,f,g,h,i=a.gram;C=np.array([[d,g,h],[g,e,i],[h,i,f]])
    m=Section(a.q,a.b,a.x,C,a.side,a.other,model,a.cut)
    z=trial(m,a.step,a.angles,a.goal)
    z.update(B=m.B.tolist(),C=m.C.tolist(),seconds=perf_counter()-at,side=a.side,objective=a.objective,heat=a.heat,order=a.order,mixed=a.mixed,block=not a.plain)
    if a.out:a.out.write_text(json.dumps(z)+'\n')
    print({k:v for k,v in z.items() if k not in ('coeff','B','C')},flush=True)

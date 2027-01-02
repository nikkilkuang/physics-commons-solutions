"""Vector and plane heat constraints at the index-two neighbor of a marked lattice."""
import argparse
import json
from fractions import Fraction as F
from functools import lru_cache
from math import ceil, comb
from pathlib import Path
from time import perf_counter

import numpy as np
from flint import arb
from scipy import sparse
from scipy.optimize import linprog

from check_axis_functional import Radial
from flat_support import DATA
from polar_heat import Polar, make_feature, radial_power, zonal
from spectral_bound import rational_lag, sj
from verify_spectral import A


def new_kernel(p, same, family, j):
    sign = (-1) ** j
    if family == 0:
        if p == 2:
            return Radial()
        factor = 1 if same else -2 * sign
        return Radial([A(factor * v) for v in rational_lag(j, F(5, 2))])
    if p == 1:
        terms = {1: arb(1) / 2, 1.5: -sign} if same else {1.5: 1, 1: -2 * sign}
        return Radial(terms={k: arb(v) for k, v in terms.items()})
    factor = 1 if same else -4 * sign
    return Radial([A(factor * v) for v in rational_lag(j, F(3))])


class Neighbor:
    def __init__(self, obj, orientation, low, high, other, degree=9, order=4,
                 mixed=5, neighbor=6, polar=2, cross=3, multiples=5):
        self.base = Polar(obj, orientation, low, high, other, degree, order, mixed)
        self.base.N = multiples
        self.o = orientation
        self.d = max(self.base.S, polar)
        self.tags = [(k, family, j) for k in range(polar + 1)
                     for family in (0, 1)
                     for j in range((neighbor if k == 0 else max(0, cross + 1-k))+1)]
        self.n0 = len(self.base.labels)
        self.n = self.n0 + len(self.tags)
        self.right = []
        for k, family, j in self.tags:
            sign = (-1) ** j
            rhs = ((2 * sign - 1) / 2 if family == 0 else
                   (4 * sign - 1) * np.pi / 12 * (1 + 2*j/3) + 7/12 - 4*sign/3)
            self.right.append(rhs if k == 0 else 0.)
        self.arrays = []
        self.exact = []
        for s in range(4):
            p = 1 + s//2
            sigma = 1 - 2*(s % 2)
            rows = []
            for k, family, j in self.tags:
                raw = new_kernel(p, s % 2 == self.o, family, j)
                fun = radial_power(raw, p, k)
                factor = F(sigma ** k, (j+k+1) ** k)
                rows.append(make_feature(fun, [factor*z for z in zonal(k,p)], self.d))
            self.exact.append(rows)
            size = max(1, max(len(r.p) for row in rows for r in row))
            keys = sorted({t for row in rows for r in row for t in r.k})
            P = np.zeros((size,self.d+1,len(rows)))
            K = np.zeros((len(keys),self.d+1,len(rows)))
            for i,row in enumerate(rows):
                for a,r in enumerate(row):
                    for j,c in enumerate(r.p):
                        P[j,a,i] = float(c.mid())
                    for j,c in r.k.items():
                        K[keys.index(j),a,i] = float(c.mid())
            self.arrays.append((P,keys,K))

    def raw(self,s,x):
        P,j,K = self.arrays[s]
        shape = (len(x),self.d+1,len(self.tags))
        v = (np.vander(x,len(P),increasing=True) @ P.reshape(len(P),-1)).reshape(shape)
        if j:
            v += (np.column_stack([sj(k,x) for k in j]) @ K.reshape(len(j),-1)).reshape(shape)
        return v

    def scales(self,s,label):
        same = s % 2 == self.o
        if s < 2:
            if same:
                return (1., .25) if label else (1.,)
            return () if label else (1.,)
        if same:
            return (.5,) if label else (1.,)
        return (2.,) if label else (1.,)

    def radial(self,s,label,x):
        old, f = self.base.radial(s,x)
        factors = self.scales(s,label)
        small = min(1., *factors) if factors else 1.
        w = np.exp((small - 1)*x)
        out = np.zeros((len(x), self.d+1, self.n))
        out[:,:self.base.S+1,:self.n0] = w[:,None,None]*old
        for factor in factors:
            scale = np.exp((small-factor)*x) / factor**(s//2)
            out[:,:,self.n0:] += scale[:,None,None]*self.raw(s,x*factor)
        return out, f*w, small

    def domains(self,s,label,x):
        m=self.base
        p=1+s//2
        t=x/(p*np.pi)
        same=s%2==self.o
        if p==1 and not same:
            for j in range(label,int(np.sqrt(m.hi*t)+1.e-9)+1,2):
                a=j*j/(m.hi*t); b=min(1.,j*j/(m.lo*t))
                if a<=b+1.e-9:
                    yield min(a,b),b
            return
        if p==1:
            high=min(1.,1-m.areas[self.o]**2/(m.hi*t))
            for j in range(1,5):
                high=min(high,max((t+(j*j-1)*q)**2/q for q in (m.lo,m.hi))/(4*j*j*t))
            if label:
                if t < 3*m.lo-1.e-10:
                    high=-1.
                else:
                    high=min(high,max((t-3*q)**2/q for q in (m.lo,m.hi))/(4*t))
            if high >= 0.:
                yield 0.,high
            j=m.N+1
            j+=int((j%2)!=label)
            if t >= j*j*m.lo-1.e-10:
                yield 1.,1.
        elif same:
            if label:
                yield 1.,1.
            high=1.-(4 if label else 1)*m.areas[1-self.o]**2/(m.hi*t*t)
            if high>=0.:
                yield 0.,min(1.,high)
        else:
            if not label:
                yield 0.,0.
            low=(1 if label else 4)*m.other/(m.hi*t*t)
            if low<=1.+1.e-10:
                yield min(low,1.),1.

    def known(self,q):
        coeff,c=self.base.known(q)
        v=np.array(self.right)
        for n in range(1,self.base.N+1):
            x=np.array([np.pi*n*n*q])
            for h in self.scales(self.o,n%2):
                v-=np.exp(-x[0]*h)*self.raw(self.o,h*x)[0].sum(axis=0)
        return np.r_[coeff,v],c

    def stage(self,s,label,step,sub,margin):
        p=1+s//2
        m=self.base
        floor=m.floors[s%2] if p==1 else m.areas[s%2]
        low=p*np.pi*floor; stop=75.
        pts=[*np.arange(low,stop,step),stop,*np.arange(stop+1,160,1.),*np.geomspace(160.5,8000,34)]
        if p==1:
            pts.extend(np.pi*j*j/m.hi for j in range(1,13))
            pts.extend(np.pi*j*j*m.lo for j in range(1,m.N+3));pts.append(3*np.pi*m.lo)
        else:
            pts.extend(2*np.pi*k*m.areas[1-self.o]/np.sqrt(m.hi) for k in [1,2])
            pts.extend(2*np.pi*k*np.sqrt(m.other/m.hi) for k in [1,2])
        xs=np.unique([v for v in pts if v>=low])
        r,f,scale=self.radial(s,label,xs)
        index=[]; controls=[]
        for j,x in enumerate(xs):
            rr=self.domains(s,label,x) if x<165 else [(0.,1.)]
            for l,h in rr:
                nn=max(1,ceil((h-l)*sub))
                edges=np.linspace(l,h,nn+1)
                for a,b in zip(edges,edges[1:]):
                    for i in range(1 if a==b else self.d+1):
                        index.append(j)
                        controls.append([sum(comb(k,t)*comb(i,t)/comb(self.d,t)*(b-a)**t*a**(k-t)
                                             for t in range(min(k,i)+1)) for k in range(self.d+1)])
        ids=np.array(index,int)
        z=np.einsum('ba,ban->bn',controls,r[ids])
        denom=np.maximum(1.,abs(z).max(axis=1))
        allowance=margin/(1+xs[ids])*np.exp((scale-1.)*xs[ids])
        return z/denom[:,None],(f[ids]-allowance)/denom-1e-11

    def fit(self,step=.32,sub=3,goal=None,margin=.008,limit=8000):
        data=[self.stage(s,lab,step,sub,margin) for s in range(4) for lab in (0,1)]
        A=np.vstack([z for z,h in data]);b=np.hstack([h for z,h in data])
        known=[self.known(q) for q in np.unique(np.linspace(self.base.lo,self.base.hi,9))]
        rows=np.stack([-v for v,c in known]);bounds=np.array([c for v,c in known])
        limits=[(-limit,limit)]*self.n
        for j in range(self.n0-3,self.n0):
            limits[j]=(0.,limit)
        start=np.cumsum([0]+[len(x[1]) for x in data]);active=set()
        for i in range(8):
            active.update(range(start[i],start[i+1],max(1,(start[i+1]-start[i])//120)))
        for it in range(65):
            ids=np.array(sorted(active));C=np.vstack([A[ids],rows]);h=np.r_[b[ids],bounds]
            if goal is None:
                M=np.column_stack([C,np.r_[np.zeros(len(ids)),np.ones(len(known))]])
                c=np.r_[np.zeros(self.n),-1];lb=limits+[(None,None)]
            else:
                M=sparse.vstack([sparse.hstack([C,sparse.csr_matrix(C.shape)]),
                                 sparse.hstack([sparse.eye(self.n),-sparse.eye(self.n)]),
                                 sparse.hstack([-sparse.eye(self.n),-sparse.eye(self.n)])])
                h=np.r_[b[ids],bounds-goal,np.zeros(2*self.n)]
                c=np.r_[np.zeros(self.n),np.ones(self.n)];lb=limits+[(0,None)]*self.n
            v=linprog(c,A_ub=M,b_ub=h,bounds=lb,method='highs',
                      options=dict(dual_feasibility_tolerance=1.e-9,primal_feasibility_tolerance=1.e-9))
            if not v.success:
                return dict(error=v.message,it=it)
            co=v.x[:self.n];gap=A@co-b;block=120
            keys=np.pad(gap,(0,(-len(gap))%block),constant_values=-np.inf).reshape(-1,block)
            key=keys.argmax(axis=1)+block*np.arange(len(keys))
            old=len(active);active.update(map(int,key[gap[key]>3e-10]))
            if old==len(active):
                break
        return dict(coeff=co.tolist(),proposal=min(bounds-rows@co),iterations=it,active=len(active),
                    worst=gap.max(),rows=len(A),l1=sum(abs(co)))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('obj');p.add_argument('side',type=int);p.add_argument('lo',type=float)
    p.add_argument('--hi',type=float);p.add_argument('--other',type=float)
    for name,default in [('degree',9),('order',4),('mixed',5),('neighbor',6),('polar',2),('cross',3),
                         ('multiples',5),('sub',3)]:
        p.add_argument('--'+name,type=int,default=default)
    p.add_argument('--step',type=float,default=.32);p.add_argument('--margin',type=float,default=.008)
    p.add_argument('--goal',type=float);p.add_argument('--out',type=Path)
    a=p.parse_args();t=perf_counter();cfg={k:v for k,v in vars(a).items() if k not in ['out','step','sub','margin','goal']}
    cfg['hi']=a.hi or a.lo;cfg['other']=a.other or a.lo
    m=Neighbor(a.obj,a.side,a.lo,cfg['hi'],cfg['other'],a.degree,a.order,a.mixed,a.neighbor,a.polar,a.cross,a.multiples)
    z={**cfg,**m.fit(a.step,a.sub,a.goal,a.margin),'seconds':perf_counter()-t}
    if a.out:
        a.out.write_text(json.dumps(z)+'\n')
    print({k:v for k,v in z.items() if k!='coeff'},flush=True)

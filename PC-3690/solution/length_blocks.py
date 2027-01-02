"""Extra fixed-locus exclusions from the reviewed stationary length floor."""
from functools import lru_cache
from itertools import product

import numpy as np
import sympy as sp
from flint import arb
from numba import njit

from ambient import bounds
from flat_support import STABLE
from stationary_blocks import StationaryChart,prepare,unipotents


LENGTH=19/16


def stronger_prefixes(m):
    rows=list(m.bounds_poly)
    k=0
    for prefs in product(*(range(len(g)+1) for g in m.groups)):
        chosen=[i for group,p in zip(m.groups,prefs) for i in group[:p]]
        rank=sum(int(m.ranks[j]) for j in chosen)
        if rank in (0,5):continue
        a,b=rows[k]
        need=arb(19)/16 if rank in (1,4) else 3*(arb(19)/16)**2/4
        inc=(need/STABLE**2).log()
        rows[k]=a,bounds(arb(b)+inc)[0];k+=1
    return rows


@njit(cache=True)
def check_vectors(model,logV,matrices,probes,unit,floor):
    # Integral physical probes are stored before the corresponding common
    # coordinate denominator. unit is an upward bound on scale/denominator^2.
    for d in range(2):
        # Choose candidates at a midpoint, solely to order the necessary tests.
        scores=np.empty(len(probes[d]))
        for k in range(len(probes[d])):
            t=probes[d][k];q=0.
            for i in range(5):
                h=t[i]*model[d,i,i]
                for j in range(i):h+=2*t[j]*model[d,i,j]
                q+=h*t[i]
            scores[k]=q*unit[d]
        for z in np.argsort(scores)[:3]:
            if scores[z]>floor+1.e-7:break
            v=probes[d][z]
            err=2.**-39*(1.+np.sum(np.abs(v))**2)
            high=0.
            for k in range(len(matrices)):
                a=matrices[k,d]@v
                for j in range(len(logV)):
                    h=0.
                    for i in range(5):h+=logV[j,d,i]*(a[i]*a[i]+err)
                    high=max(high,h)
                if high*unit[d]>=floor:break
            if high*unit[d]*(1.+2.**-42)+2.**-800<floor:return d,z
    return -1,-1


class LengthChart(StationaryChart):
    def extra_geometry(self,lo,hi):
        V=self.clip(lo,hi)
        if not len(V):return ['clipped']
        middle=(lo+hi)*.5
        if np.max((hi-lo)*self.width_weights)>2.8:return None
        N=unipotents(self.axeskey,tuple(lo[self.n:]),tuple(hi[self.n:]))
        center=unipotents(self.axeskey,tuple(middle[self.n:]),tuple(middle[self.n:]))[0]
        w=self.slopes@middle[:self.n]
        gram=np.stack([center[d].T@(np.exp((1-2*d)*w)[:,None]*center[d]) for d in (0,1)])
        side,j=check_vectors(gram,V,N,self.probes,self.upper_units,LENGTH)
        if side>=0:return ['short',int(side),self.coordinates[side][j].tolist()]
        return None

    def geometry(self,lo,hi):
        base=super().geometry(lo,hi)
        if base:return base
        return self.extra_geometry(lo,hi)


def make(m):
    model=LengthChart(m.record,m.index)
    # Keep the old box and splitting order so certificates with a common
    # prefix are interchangeable. Only the necessary inequalities change.
    model.bounds_poly=stronger_prefixes(model)
    model.pm=np.array([a for a,b in model.bounds_poly],float)
    model.pb=np.array([b for a,b in model.bounds_poly])
    prepare(model)
    model.coordinates=[]
    raw=[];units=[]
    for d,P in enumerate((model.b,model.b.inv().T)):
        den=int(sp.ilcm(1,*[sp.denom(c) for c in P]));A=np.array(den*P,np.int64)
        # Probe the short physical cosets independently of integral chart bases.
        Z=np.array([v for v in product(range(-3,4),repeat=5) if any(v) and next(a for a in v if a)>0],np.int64)
        phys=Z@A.T
        ix=np.argsort(np.sum(phys*phys,axis=1),kind='stable')[:96]
        model.coordinates.append(Z[ix]);raw.append(phys[ix])
        units.append(bounds(model.scale**(1-2*d)/den**2)[1])
    model.probes=np.ascontiguousarray(np.stack(raw),dtype=float)
    assert np.max(abs(model.probes))<64
    model.upper_units=np.array(units)
    return model

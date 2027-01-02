"""Enumerate the integral pairings of the two successive-minimal bases in rank five."""
import argparse
from itertools import combinations,permutations
from pathlib import Path
from time import perf_counter
import json

import numpy as np
from numba import njit

OUT=Path(__file__).parent/'data'/'successive_pairings'
PERMS=list(permutations(range(5)))
MAP=np.array([[sum(((c>>old)&1)<<new for new,old in enumerate(p)) for c in range(32)] for p in PERMS],np.uint8)
SIGN=[(-1)**sum(p[j]<p[i] for i,j in combinations(range(5),2)) for p in PERMS]

def independent(cols):
    span=1
    for c in cols:
        if (span>>c)&1:return False
        add=0
        for i in range(32):
            if (span>>i)&1:add|=1<<(i^c)
        span|=add
    return True

def patterns():
    seen=set()
    for x in combinations(range(1,32),5):
        if x in seen or not independent(x):continue
        a=MAP[:,x];ordered=np.sort(a,axis=1)
        orb={tuple(map(int,row)) for row in ordered}
        assert min(orb)==x and not seen.intersection(orb)
        seen.update(orb)
        ids=np.flatnonzero(np.all(ordered==x,axis=1))
        colorders=np.argsort(a[ids],axis=1)
        yield x,list(zip([PERMS[i] for i in ids],colorders)),len(orb)
    assert len(seen)==83328

class SignGauge:
    def __init__(self,cols):
        self.edges=[(i,j) for i in range(5) for j,c in enumerate(cols) if c>>i&1]
        cc=list(range(10))
        self.tree=[];self.extra=[]
        for i,j in self.edges:
            a,b=cc[i],cc[5+j]
            if a==b:self.extra.append((i,j));continue
            self.tree.append((i,j))
            cc=[a if c==b else c for c in cc]
        self.components=sorted(set(cc))
        directions=[(u,5+v) for u,v in self.tree]
        self.forest=[]
        for r in self.components:
            reached={r}
            for _ in range(9):
                for u,v in directions:
                    if (u in reached)==(v in reached):continue
                    par,child=(u,v) if u in reached else (v,u)
                    self.forest.append((par,child,u,v-5));reached.add(child)
    def signs(self,key):
        a=np.zeros((5,5),np.int8)
        for i,j in self.edges:a[i,j]=1
        for k,(i,j) in enumerate(self.extra):
            if key>>k&1:a[i,j]=-1
        return a
    def encode(self,m):
        sign=[1]*10
        for a,b,i,j in self.forest:sign[b]=int(m[i,j])*sign[a]
        assert all(sign[i]*sign[5+j]*m[i,j]>0 for i,j in self.tree)
        return sum(int(sign[i]*sign[5+j]*m[i,j]<0)<<k for k,(i,j) in enumerate(self.extra))
    def determinants(self):
        p={e:k for k,e in enumerate(self.extra)}
        base=np.zeros(1<<len(p),np.int16)
        valid=set(self.edges)
        for perm,sg in zip(PERMS,SIGN):
            e=list(enumerate(perm))
            if all(ij in valid for ij in e):
                base[sum(1<<p[ij] for ij in e if ij in p)]+=sg
        for k in range(len(p)):
            v=base.reshape(-1,2,1<<k)
            x,y=v[:,0].copy(),v[:,1].copy()
            v[:,0]=x+y;v[:,1]=x-y
        return base
    def reduce(self,group):
        d=len(self.extra);ids=np.arange(1<<d)
        keys=ids.copy()
        generators=[self.signs(1<<k) for k in range(d)]
        for rows,cols in group:
            lookup=np.arange(1,dtype=np.int32)
            for m in generators:
                k=self.encode(m[np.ix_(rows,cols)])
                lookup=np.r_[lookup,lookup^k]
            keys=np.minimum(keys,lookup)
        det=self.determinants()
        return np.flatnonzero((ids==keys)&(abs(det)==1)),det,keys

def build():
    reports=[];signed=0;uni=0;start=perf_counter();mat=[];multiplicity=[]
    for c,group,n in patterns():
        gauge=SignGauge(c);rep,det,key=gauge.reduce(group)
        sizes=np.bincount(key,minlength=len(key))
        norm=2**(10-len(gauge.components))*n*120
        mult=(sizes[rep]*norm)
        assert sum(mult)==norm*np.count_nonzero(abs(det)==1)
        signed+=len(det)*norm;uni+=int(sum(mult))
        reports.append(dict(support=list(c),orbit=n,signs=rep.tolist(),count=mult.tolist()))
        mat.extend(gauge.signs(int(s)) for s in rep);multiplicity.extend(mult.tolist())
    allm=np.array(mat,dtype=np.int8)
    OUT.mkdir(exist_ok=True)
    np.savez_compressed(OUT/'pairings.npz',matrices=allm,multiplicities=np.array(multiplicity,np.int64))
    result=dict(supports=len(reports),paired_orbits=len(mat),raw_binary_invertible_signings=signed,
                raw_unimodular=uni,reports=reports)
    (OUT/'pairings.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
    print({k:v for k,v in result.items() if k!='reports'},'seconds',perf_counter()-start,flush=True)

if __name__=='__main__':
    build()

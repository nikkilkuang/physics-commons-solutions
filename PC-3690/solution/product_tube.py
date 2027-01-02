"""Convex vertex tests on the high-product charts using the stationary center and reflection bounds."""
import argparse
from collections import Counter
from functools import lru_cache
from math import gcd
from pathlib import Path
from time import perf_counter
import json

import numpy as np
from flint import fmpq as Q

from product_cover import Bounds, CAP, array, split_cell
from product_geometry import Section, physical


class Tube(Bounds):
    def __init__(self,chart,floor,reflection):
        super().__init__(chart,floor)
        self.original=len(self.rows)
        self.reference=np.array([r==9/16 for _,r in self.centers])
        self.radii[self.reference]=.85
        self.dscale=(4/np.linalg.det(self.C))**.2
        self.rows += [['center_stationary',int(i)] for i in np.flatnonzero(self.reference)]
        self.reflection=reflection
        v=self.axes[0];w=self.axes[1]
        self.pair=np.empty((0,2),int)
        if reflection>0:
            vc=[r[1] for r in self.rows[:len(v)]];wc=[r[1] for r in self.rows[len(v):len(v)+len(w)]]
            masks=(np.array([gcd(*z)==1 for z in vc])[:,None]&np.array([gcd(*z)==1 for z in wc]))
            pairs=np.argwhere((np.abs(np.rint(v@w.T))==2)&masks)
            near=np.full(len(pairs),np.inf)
            for C,Ci in zip(self.C,self.Ci):
                a=np.einsum('bi,ij,bj->b',v,C,v);b=np.einsum('bi,ij,bj->b',w,Ci,w)
                near=np.minimum(near,a[pairs[:,0]]*b[pairs[:,1]])
            self.pair=pairs[near<5.26]
            self.rows += [['reflect',vc[i],wc[j]] for i,j in self.pair]

    @lru_cache(maxsize=6000)
    def ordinate(self,m,d):
        V=array(physical(self.chart,m,d))
        ev=np.linalg.eigvalsh(V)
        if ev[0]<1e-9:raise ArithmeticError(('nonpositive vertex',self.chart,d,ev))
        S=np.linalg.inv(V);v,w=self.axes
        n=np.einsum('bi,ij,bj->b',v,V,v);r=np.einsum('bi,ij,bj->b',w,S,w)
        a=np.einsum('cij,ji->c',self.Ci,V);b=np.einsum('cij,ji->c',self.C,S)
        old=np.r_[n-1,1/self.p-1/r,self.max_det**.2-ev.prod()**.2,
                  a-(5+self.radii**2/2)**2/b]
        if self.chart=='D':
            mu=4**.2;old=np.r_[old,self.high*np.trace(V)/mu+mu*np.trace(S)/self.low-10.76]
        assert len(old)==self.original
        x=a/self.dscale;y=b*self.dscale
        # Jointly convex at each fixed q and convex in q at fixed V.
        z=np.maximum(self.low*x+y/self.low,self.high*x+y/self.high)-10.76
        i,j=self.pair.T
        out=np.r_[old,z[self.reference],n[i]-self.reflection/r[j]]
        assert len(out)==len(self.rows)
        return V,S,out


def run(chart,index,floor,reflection,depth,rounds):
    probe=Tube(chart,Q(floor),reflection);count=Counter();start=perf_counter();open_scores=[]
    def visit(s,k):
        proof,score,w=probe.check(s,rounds)
        if proof is not None:
            count['closed']+=1
            return dict(w=proof,proposal=score)
        if k>=depth:
            count['open']+=1;open_scores.append(score);return dict(open=score)
        cut=split_cell(s,w,True)
        return dict(split=cut,children=[visit(Section.from_child(chart,t),k+1) for t in s.children(cut)])
    result=visit(Section(chart,index,Q(floor)),0)
    probe.ordinate.cache_clear()
    rec=dict(chart=chart,index=index,floor=floor,cap=str(CAP),reflection=reflection,
             pairs=len(probe.pair),tree=result,counts=count,seconds=perf_counter()-start)
    print(chart,index,floor,reflection,len(probe.pair),count,
          (min(open_scores),max(open_scores)) if open_scores else [],rec['seconds'],flush=True)
    return rec


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('chart',choices=('D','Aext'));p.add_argument('indices',type=int,nargs='+')
    p.add_argument('--floor',required=True);p.add_argument('--reflection',type=float,default=0.)
    p.add_argument('--depth',type=int,default=5);p.add_argument('--rounds',type=int,default=3);p.add_argument('--out',type=Path)
    a=p.parse_args()
    for j in a.indices:
        z=run(a.chart,j,a.floor,a.reflection,a.depth,a.rounds)
        if a.out:
            a.out.mkdir(parents=True,exist_ok=True)
            (a.out/f'{a.chart}_{j}.json').write_text(json.dumps(z,separators=(',',':'))+'\n')

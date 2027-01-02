"""Convex product-chart certificates using hypotheses at arbitrary third-weight minima."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from pathlib import Path
from time import perf_counter
import json

import numpy as np
from flint import fmpq as Q

from product_cover import Bounds, array, split_cell
from product_geometry import Section, physical


class Local(Bounds):
    def __init__(self, chart, floor, radius_d, radius_a):
        super().__init__(chart,floor)
        self.high=1.4534
        self.low=self.p/self.high
        self.min_det=4/self.high**5
        self.max_det=4/self.low**5
        self.radii=np.where(self.radii==9/16,float(radius_d),float(radius_a))
        if chart=='D':
            assert self.rows[-1]==['shape']
            self.rows.pop()

    @lru_cache(maxsize=12000)
    def ordinate(self,m,d):
        V=array(physical(self.chart,m,d))
        S=np.linalg.inv(V)
        assert np.linalg.eigvalsh(V)[0]>0
        q=np.einsum('bi,ij,bj->b',self.axes[0],V,self.axes[0])
        u=np.einsum('bi,ij,bj->b',self.axes[1],S,self.axes[1])
        tr=np.einsum('vij,ji->v',self.Ci,V)
        ti=np.einsum('vij,ji->v',self.C,S)
        z=np.r_[q-1,1/self.p-1/u,self.max_det**.2-np.linalg.det(V)**.2,
                tr-(5+self.radii**2/2)**2/ti]
        assert len(z)==len(self.rows)
        return V,S,z


def run(chart,index,floor,depth,rounds,radius_d,radius_a,old=None):
    b=Local(chart,floor,radius_d,radius_a)
    stat=Counter();start=perf_counter()
    def visit(sec,k,prior=None):
        if prior is not None and 'w' in prior:
            stat['closed']+=1
            return prior
        if prior is not None and 'split' in prior:
            cut=prior['split']
            return dict(split=cut,children=[visit(Section.from_child(chart,ch),k+1,c)
                        for ch,c in zip(sec.children(cut),prior['children'])])
        w,score,mix=b.check(sec,rounds)
        if w is not None:
            stat['closed']+=1
            return dict(w=w)
        if k>=depth:
            stat['open']+=1
            return dict(open=score)
        cut=split_cell(sec,mix,True)
        return dict(split=cut,children=[visit(Section.from_child(chart,ch),k+1) for ch in sec.children(cut)])
    tree=visit(Section(chart,index,floor),0,old)
    b.ordinate.cache_clear()
    return dict(chart=chart,index=index,floor=str(floor),cap='7267/5000',radii=[str(radius_d),str(radius_a)],
                tree=tree,counts=stat,seconds=perf_counter()-start)


if __name__=='__main__':
    a=ArgumentParser()
    a.add_argument('chart',choices=['D','Aext']);a.add_argument('indices',nargs='+',type=int)
    a.add_argument('--floor',default='199/100');a.add_argument('--depth',default=18,type=int)
    a.add_argument('--rounds',default=6,type=int);a.add_argument('--root',type=Path)
    a.add_argument('--resume',action='store_true');a.add_argument('--radius-d',default='17/32');a.add_argument('--radius-a',default='1/8')
    z=a.parse_args()
    for i in z.indices:
        prior=None
        if z.resume:
            prior=json.loads((z.root/f'{z.chart}_{i}.json').read_text())
            assert prior['chart']==z.chart and prior['index']==i and Q(prior['floor'])==Q(z.floor)
            assert tuple(map(Q,prior['radii']))==(Q(z.radius_d),Q(z.radius_a))
        d=run(z.chart,i,Q(z.floor),z.depth,z.rounds,Q(z.radius_d),Q(z.radius_a),None if prior is None else prior['tree'])
        if z.root:
            z.root.mkdir(exist_ok=True,parents=True)
            dest=z.root/f'{z.chart}_{i}.json'
            temp=dest.with_suffix('.pending')
            temp.write_text(json.dumps(d,separators=(',',':'))+'\n');temp.replace(dest)
        print(i,d['counts'],d['seconds'],flush=True)

"""Pilot shared-matrix subdivisions on a marked reciprocal perfect-cone pair."""
import argparse
import json
from functools import lru_cache
from pathlib import Path
from time import perf_counter

import numpy as np

from marked_products import proposal
from product_refinements import Refine
from check_simultaneous_charts import FOLDER


class Common(Refine):
    def __init__(self,s,t,i,m,box,reflection):
        super().__init__(s,t,i,m)
        self.box=box
        self.reflection=reflection
        self.state=None
        self.R=np.square(self.uv[0][:100]@self.V.T)
        self.S=np.square(self.uv[1][:100]@self.Z.T)
        ref=self.uv[0][:100]@self.uv[1][:100].T
        self.pairs=np.abs(ref)==2

    def initialize(self,push):
        super().initialize(push)
        for side,z,l,h in self.box:
            V=self.V if side==0 else self.Z
            row=(V@np.array(z))**2
            scale=int(row.max())
            row=row/scale
            for j in range(len(self.Z) if side==0 else len(self.V)):
                for lr,v in [(0,row-l),(1,h-row)]:
                    M=np.zeros(self.p.shape)
                    if side==0:M[:,j]=v
                    else:M[j]=v
                    push(['common',side,z,j,lr,l,h,scale],M)

    def update(self,push,g,it):
        super().update(push,g,it)
        self.state=g.copy()
        if self.reflection<=0:return
        values=self.R@g@self.S.T
        bad=np.argwhere(self.pairs & (values<self.reflection-1.e-7))
        if not len(bad):return
        ix=np.argsort(values[bad[:,0],bad[:,1]],kind='stable')[:18]
        for h,k in bad[ix]:
            push(['reflection',self.uv[0][h].tolist(),self.uv[1][k].tolist()],self.R[h,:,None]*self.S[k],-self.reflection)

    def split(self):
        g=self.state
        if g is None:return None
        best=None
        windows={(side,tuple(v)):(l,h) for side,v,l,h in self.box}
        for side,gg,bank,vec in [(0,g,self.R,self.uv[0]),(1,g.T,self.S,self.uv[1])]:
            wt=gg.sum(0)
            vals=np.divide(bank@gg,wt[None,:],out=np.zeros((len(bank),len(wt))),where=wt[None,:]>1.e-15)
            vals/=np.maximum(1,bank.max(1))[:,None]
            mass=wt/wt.sum()
            mean=vals@mass
            std=np.sqrt(np.maximum(0,(vals-mean[:,None])**2@mass))
            for k,j in enumerate(std):
                low,high=windows.get((side,tuple(vec[k])),(0.,1.))
                middle=float(np.clip(round(16*mean[k])/16,low+(high-low)/4,high-(high-low)/4))
                score=j
                if j>.00002 and (best is None or score>best[0]):best=(score,side,list(map(int,vec[k])),low,middle,high)
        return best


def run(s,t,i,j,depth,reflection,cap,rounds):
    tag=s+'_'+t
    marks=json.loads((FOLDER/(tag+'_marks.json')).read_text())
    m=marks[str(i)]['reps'][j]
    todo=[('',[])];out=[];start=perf_counter()
    while todo and len(out)<cap:
        path,box=todo.pop()
        f=Common(s,t,i,m,box,reflection)
        result=proposal(s,t,i,m,rounds,58,f)
        split=f.split() if result['status'] not in ('excluded','solver') else None
        row=dict(path=path,box=box,status=result['status'],margin=result.get('margin'),split=split,sec=perf_counter()-start,iterations=result['iterations'])
        out.append(row)
        if split and len(path)<depth:
            _,d,v,l,h,u=split
            todo.extend([(path+'1',box+[(d,v,h,u)]),(path+'0',box+[(d,v,l,h)])])
        print(path or 'root',row['status'],row['margin'],None if not split else tuple(split[:3]),row['sec'],flush=True)
    print('done',len(todo),len(out),flush=True)
    return dict(pair=[s,t],i=i,j=j,depth=depth,reflection=reflection,pending=len(todo),results=out)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('s');p.add_argument('t');p.add_argument('i',type=int);p.add_argument('j',type=int)
    p.add_argument('--reflection',type=float,default=0.);p.add_argument('--depth',type=int,default=3);p.add_argument('--nodes',type=int,default=31);p.add_argument('--rounds',type=int,default=38);a=p.parse_args()
    v=run(a.s,a.t,a.i,a.j,a.depth,a.reflection,a.nodes,a.rounds)
    dest=FOLDER/'common_matrix';dest.mkdir(exist_ok=True)
    (dest/f'{a.s}_{a.t}_{a.i}_{a.j}_{a.depth}_{a.reflection}.json').write_text(json.dumps(v)+'\n')

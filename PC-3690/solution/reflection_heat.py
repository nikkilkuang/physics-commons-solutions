"""Heat bounds conditional on an integral rank-one reflection and its axial length."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor,as_completed
from pathlib import Path
from time import perf_counter

import numpy as np

from flat_support import DATA
from polar_heat import Polar

FOLDER=DATA/'reflection_axial'
SYS=19/16


class Reflection(Polar):
    def __init__(self,obj,lo,hi,heat,order,mix,full=False):
        super().__init__(obj,0,lo,hi,lo,heat,order,mix)
        self.axlo=(lo,4/hi)
        self.axhi=(hi,4/lo)
        self.sys=(39/32 if full else SYS)
        self.floors=[self.sys]*2
        self.areas=[151/128 if full else max(513/512,self.sys*np.sqrt(3.)/2)]*2
        if not full:
            # The reflection-odd tangent consists of the four cross shears.
            self.tables=[(p.copy(),k,K.copy()) for p,k,K in self.tables]
            for p,k,K in self.tables:
                p[:,:,-2]=0.
                K[:,:,-2]=0.

    def angles(self,s,x):
        p=1+s//2;d=s%2;o=1-d;t=x/(np.pi*p)
        h,H=self.axlo[d],self.axhi[d];r,R=self.axlo[o],self.axhi[o]
        if p==1:
            out=[]
            for j in range(int(np.sqrt(R*t)+1.e-10)+1):
                # If j is even the perpendicular component itself is integral.
                perp=self.sys if not j%2 else max(self.sys/4,self.sys-H/4)
                perp=max(perp,self.areas[d]**2/H)
                l=j*j/(R*t)
                u=min(1.,j*j/(r*t),1-perp/t)
                if l<=u+1.e-12:out.append((min(l,max(0.,u)),max(0.,u)))
            if t>=16*h-1.e-10:out.append((1.,1.))
            return out
        l=self.sys/(R*t*t);u=1-self.areas[o]**2/(H*t*t)
        return [(0.,0.),(1.,1.)]+([(l,u)] if l<=u else [])

    def known(self,q):
        row=self.rhs_float.copy();val=float(self.base.mid())
        for d,h in enumerate((q,4/q)):
            x=np.pi*h*np.arange(1,self.N+1)**2
            A,f=self.radial(d,x);w=np.exp(-x)
            row-=w@A.sum(axis=1)
            val+=w@f
        return row,val

    def thresholds(self):
        ret={}
        for d in (0,1):
            h,H=self.axlo[d],self.axhi[d]
            req=[]
            for j in range(12):
                perp=self.sys if not j%2 else max(self.sys/4,self.sys-H/4)
                req.append(np.pi*(max(perp,self.areas[d]**2/H)+j*j*h/4))
            ret[d]=req+[np.pi*16*h]
        return ret


def job(t):
    obj,l,h,degree,order,mix,full,goal,step=t
    start=perf_counter();m=Reflection(obj,l,h,degree,order,mix,full)
    z=m.fit(goal,step,3,limit=5000,extra=m.thresholds())
    if 'coeff' in z and not full:z['coeff'][-2]=0.
    z.update(seconds=perf_counter()-start,full=full,axis=[l,h],objective=obj)
    FOLDER.mkdir(exist_ok=True)
    target=FOLDER/f'{obj}_{l:g}_{h:g}_{degree}_{order}_{int(full)}_{goal or 0:g}.json'
    target.write_text(json.dumps(z)+'\n')
    return obj,l,h,z.get('proposal'),z.get('error'),round(z['seconds'],2)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('objective');p.add_argument('q',type=float,nargs='+');p.add_argument('--width',type=float,default=0.)
    p.add_argument('--heat',type=int,default=10);p.add_argument('--order',type=int,default=5);p.add_argument('--mix',type=int,default=6)
    p.add_argument('--goal',type=float);p.add_argument('--full',action='store_true');p.add_argument('--step',type=float,default=.35)
    p.add_argument('--jobs',type=int,default=1);a=p.parse_args()
    tasks=[(a.objective,q,q+a.width,a.heat,a.order,a.mix,a.full,a.goal,a.step) for q in a.q]
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(job,t) for t in tasks]):print(f.result(),flush=True)

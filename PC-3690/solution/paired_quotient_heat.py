"""Test both marked four-dimensional Poisson identities on the two-axis angular domains."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from fractions import Fraction
from itertools import product
import json
from math import pi
from time import perf_counter

import numpy as np

from paired_polar import AngularStage, Paired
from quotient_heat import OUT, section_features


class PairSections(Paired):
    def __init__(self, obj, lo, hi, k, heat, order, mixed, section, scales, margin=.04):
        super().__init__(obj, lo, hi, k, heat, order, mixed)
        self.base_common=self.common
        self.samples=list(scales)
        self.section=section
        self.slots=len(scales)*(section+1)
        self.common+=2*self.slots
        self.n+=2*self.slots
        self.bounds[self.base_common:self.base_common]=[(-2.e4,2.e4)]*(2*self.slots)
        self.area=np.maximum(self.area,151/128)
        self.margin=margin

    def known(self,qs):
        a=self.base_common;d=self.order
        ang=self.k**2/np.prod(qs)
        right=np.r_[self.m.rhs_float[:a],np.zeros(self.n-a)]
        offset=float(self.m.base.mid())
        eps=(-1.)**np.arange(self.section+1)
        for o,q in enumerate(qs):
            b=1-o
            for t0,t in enumerate(self.samples):
                j=a+o*self.slots+t0*(self.section+1)
                right[j:j+self.section+1]+=(eps/(q**.5*t*t)-1)/2
            x=pi*q*np.arange(1,4)**2
            R,f=self.m.radial(o,x)
            phi=np.exp(-x)
            right[:a]-=phi@R[:,0,:a]
            part=R[:,:,a:]
            for side in (0,1):
                u=1. if o==side else ang
                j=self.common+side*self.each
                right[j:j+self.each]-=phi@np.einsum('rik,i->rk',part,u**np.arange(d+1))
            if self.k==0 and self.slots:
                j=a+b*self.slots
                right[j:j+self.slots]-=phi@section_features(o,b,x,qs[b],self.section,self.samples)
            offset+=phi@f
        return right,offset

    def stages(self,step,sub,ng,extra=None):
        stages=[]
        for s in range(4):
            rank=1+s//2;o=s%2;b=1-o;mark=b if s<2 else o
            lo=rank*pi*(self.lo[o] if s<2 else self.area[o])
            end=4*self.m.degree+31
            div=([16*pi*self.lo[o],*[pi*j*j/self.hi[b] for j in range(1,13)]] if s<2 else [])
            xx=np.unique(np.r_[lo,np.arange(lo,end,step),end,np.arange(end+1,125,1.75),
                               np.geomspace(126,1100,17),[x for x in div if lo<=x<end]])
            R,physical=self.m.radial(s,xx)
            physical=physical-self.margin/(1+xx)
            qs=np.unique(np.linspace(self.lo[mark],self.hi[mark],3)) if s>=2 else [self.lo[mark]]
            sect=[section_features(s,mark,xx,q,self.section,self.samples) for q in qs] if self.slots else []
            shared=[];each=[];phys=[];ids=[];bounds=[]
            a=self.base_common
            for ix,x in enumerate(xx):
                inputs={}
                for row in self.domains(s,x,ng):
                    r=row[2*mark:2*mark+2]
                    special=r==(0.,0.) if isinstance(r,tuple) else r==[0.,0.]
                    if s>=2:special=abs(r[0]-1)<1.e-12 and abs(r[1]-1)<1.e-12
                    for tag in range(len(qs)) if special and self.slots else [-1]:
                        if tag not in inputs:
                            j=len(shared);inputs[tag]=j
                            v=np.zeros(self.common);v[:a]=R[ix,0,:a]
                            if tag>=0:v[a+mark*self.slots:a+(mark+1)*self.slots]=sect[tag][ix]
                            axis=R[ix,:,a:];scale=max(1.,abs(v).max(),np.abs(axis).sum(axis=0).max())
                            shared.append(v/scale);each.append(axis/scale);phys.append(physical[ix]/scale-4.e-11)
                        ids.append(inputs[tag]);bounds.append(row)
            stages.append(AngularStage(np.asarray(shared),np.asarray(each),np.asarray(phys),
                                       np.array(ids),np.array(bounds),sub,self.order))
        return stages


def case(job):
    a,obj,k=job
    obj=str(obj)
    at=perf_counter();qs=[a.q,a.r];hi=[x+a.width for x in qs]
    m=PairSections(obj,qs,hi,k,a.heat,a.order,a.mixed,a.section,a.scales,a.margin)
    z=m.fit(a.goal,a.step,a.sub,a.ng)
    z.update(section=a.section,scales=a.scales,margin=a.margin,step=a.step,seconds=perf_counter()-at)
    d=OUT/'pairs';d.mkdir(exist_ok=True)
    f=d/f'{obj}_{a.q}_{a.r}_{a.width}_{k}_{a.heat}_{a.section}_{a.step}_{a.goal}.json'
    f.write_text(json.dumps(z,separators=(',',':'))+'\n')
    return f.name,z.get('proposal'),z.get('error'),z.get('worst'),round(z['seconds'],3)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('q',type=float);p.add_argument('r',type=float)
    p.add_argument('--objective',choices=('Wilson','E3'),nargs='+',default=['Wilson','E3'])
    p.add_argument('--dots',type=int,nargs='+',default=[0,1]);p.add_argument('--width',type=float,default=1/128)
    p.add_argument('--heat',type=int,default=9);p.add_argument('--order',type=int,default=4)
    p.add_argument('--mixed',type=int,default=5);p.add_argument('--section',type=int,default=6)
    p.add_argument('--scales',type=float,nargs='+',default=[1.]);p.add_argument('--step',type=float,default=.23)
    p.add_argument('--ng',type=int,default=3);p.add_argument('--sub',type=int,default=3)
    p.add_argument('--margin',type=float,default=.032);p.add_argument('--goal',type=float);p.add_argument('--jobs',type=int,default=1)
    a=p.parse_args()
    with ProcessPoolExecutor(a.jobs) as e:
        for f in as_completed([e.submit(case,(a,obj,k)) for obj,k in product(a.objective,a.dots)]):
            print(*f.result(),flush=True)

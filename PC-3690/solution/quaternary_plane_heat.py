"""Rank-two heat identities on the quaternary perpendicular to a marked shortest vector."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from fractions import Fraction
import json
from math import pi
from time import perf_counter

import numpy as np
from sympy import mobius

from paired_polar import controls
from quotient_heat import MarkedSection, OUT, section_features
from spectral_bound import laguerres


def constant(j, tau):
    eps=(-1)**j
    return (1-eps/tau**2)/2+(pi/12)*(1+j)*(eps/tau**3-tau)


def features(branch, x, q, specs):
    """Coefficients divided by the rank-five ambient weight at radial coordinate x."""
    b=q**(-.25)
    if branch=='orthogonal_plane':
        values=[]
        for j,tau in specs:
            first=tau*b*x
            second=b*x/tau
            values.append((np.exp(x-first)*laguerres(first,j,2)[:,j]-
                           (-1)**j/tau**2*np.exp(x-second)*laguerres(second,j,2)[:,j])/b)
        return np.column_stack(values)
    if branch=='orthogonal_vector':
        raw=np.exp((1-b)*x)/(b*x)
    elif branch=='containing_plane':
        area=x/(2*pi)
        y=pi*q**(-.75)*area**2
        raw=np.zeros(len(x))
        for i in range(1,11):
            mu=int(mobius(i))
            if mu:
                raw+=mu*area*np.exp(x-i*i*y)/(i*y)
    else:
        return np.zeros((len(x),len(specs)))
    return raw[:,None]*np.array([(1-(-1)**j/tau**2)/2 for j,tau in specs])


class SectionPlanes(MarkedSection):
    def __init__(self,obj,side,lo,hi,heat,order,mixed,section,scales,plane_specs,other=None):
        super().__init__(obj,side,lo,hi,lo if other is None else other,heat,order,mixed,section,scales)
        self.vector_slots=self.extra
        self.specs=plane_specs
        self.extra+=len(plane_specs)

    def known(self,q):
        known,f=super().known(q)
        return np.r_[known,[constant(j,t) for j,t in self.specs]],f

    def stage(self,s,step,sub,margin):
        m=self.polar
        rank=1+s//2
        low=(m.floors[s] if s<2 else m.areas[s%2])*rank*pi
        top=max(56,4*m.degree+24)
        jump=[pi*j*j/m.hi for j in range(1,13)] if s<2 else []
        x=np.unique(np.r_[np.arange(low,top,step),top,np.arange(top+1,141,2.),np.geomspace(144,360,6),
                          [j for j in jump if j>=low]])
        base,f=m.radial(s,x)
        domains={}
        for k,r in enumerate(x):
            for a,b in m.angles(s,r):
                branch='ordinary'
                if s==1-m.o and a==b==0.:branch='orthogonal_vector'
                if s==2+m.o and a==b==1.:branch='containing_plane'
                if s==3-m.o and a==b==0.:branch='orthogonal_plane'
                domains.setdefault(branch,[]).append((k,a,b))
        result=[]
        for branch,records in domains.items():
            keys,lo,hi=zip(*records);ids=np.array(keys)
            angular=controls(lo,hi,m.S,sub if branch=='ordinary' else 1)
            old=np.einsum('bjk,bkn->bjn',angular,base[ids]);length=old.shape[1]
            ix=np.repeat(ids,length)
            old=old.reshape(len(ix),-1)
            for q in np.unique(np.linspace(m.lo,m.hi,3)) if branch!='ordinary' else [m.lo]:
                v=(section_features(s,m.o,x[ids],q,self.section,self.scales)
                   if self.vector_slots and branch in ('orthogonal_vector','containing_plane')
                   else np.zeros((len(ids),self.vector_slots)))
                z=features(branch,x[ids],q,self.specs) if self.specs else np.zeros((len(ids),0))
                A=np.column_stack([old,np.repeat(np.column_stack([v,z]),length,axis=0)])
                norms=np.maximum(1.,np.abs(A).max(axis=1))
                result.append((A/norms[:,None],(f[ix]-margin/(1+x[ix]))/norms-2.e-11))
        return result


def case(task):
    a,o,s=task
    at=perf_counter();J=[(j,t) for t in a.plane_scales for j in range(a.degree+1) if t!=1 or j%2]
    m=SectionPlanes(o,s,a.lo,a.hi,a.heat,a.order,a.mixed,a.section,a.scales,J,a.other)
    z=m.fit(a.step,a.sub,a.margin,a.goal)
    z.update(parameters=dict(objective=o,orientation=s,lo=a.lo,hi=a.hi,other=a.other or a.lo,
                             heat=a.heat,order=a.order,mixed=a.mixed,section=a.section,scales=a.scales,
                             specs=J,step=a.step,sub=a.sub,margin=a.margin,goal=a.goal),seconds=perf_counter()-at)
    dest=OUT/'rank_two';dest.mkdir(exist_ok=True)
    f=dest/f'{o}_{s}_{a.lo}_{a.hi}_{a.degree}_{a.heat}_{a.step}_{a.goal}_{"-".join(map(str,a.plane_scales))}.json'
    f.write_text(json.dumps(z,separators=(',',':'))+'\n')
    return f.name,z.get('sampled_minimum'),z.get('error'),z.get('maximum_violation'),round(z['seconds'],2)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('lo',type=float);p.add_argument('hi',type=float)
    p.add_argument('--other',type=float);p.add_argument('--heat',type=int,default=10);p.add_argument('--order',type=int,default=5)
    p.add_argument('--mixed',type=int,default=6);p.add_argument('--section',type=int,default=7)
    p.add_argument('--scales',type=float,nargs='+',default=[1.,1.25]);p.add_argument('--degree',type=int,default=9)
    p.add_argument('--plane-scales',type=float,nargs='+',default=[1.]);p.add_argument('--step',type=float,default=.17)
    p.add_argument('--sub',type=int,default=3);p.add_argument('--margin',type=float,default=.028);p.add_argument('--goal',type=float)
    p.add_argument('--objectives',nargs='+',default=['Wilson','E3']);p.add_argument('--orient',type=int,nargs='+',default=[0,1]);p.add_argument('--jobs',type=int,default=2)
    a=p.parse_args()
    with ProcessPoolExecutor(a.jobs) as ex:
        futures=[ex.submit(case,(a,o,s)) for o in a.objectives for s in a.orient]
        for f in as_completed(futures):print(*f.result(),flush=True)

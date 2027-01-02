"""Proposal LP for the rank-four section at a marked shortest line in PC-003690."""
import argparse
from math import pi
from pathlib import Path
import json
from time import perf_counter

import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from sympy import mobius

from flat_support import DATA
from paired_polar import controls
from polar_heat import Polar
from spectral_bound import laguerres


OUT = DATA/'quotient_heat'


def section_features(slot, marked, x, q, degree, scales):
    """Rank-four vector Poisson after divisor inversion on planes containing the mark."""
    if slot == 1-marked:
        return np.column_stack([laguerres(t*x, degree, 2)*np.exp((1-t)*x)[:,None] for t in scales])
    assert slot == 2+marked
    area = x/(2*pi)
    sign = (-1.)**np.arange(degree+1)
    result = []
    for t in scales:
        value = np.zeros((len(x), degree+1))
        for d in range(1, 12):
            mu = int(mobius(d))
            if mu:
                y = (pi*d*d/(t*q))*area**2
                value += (mu*d*np.exp(x-y))[:,None]*laguerres(y, degree, 2)
        result.append(-sign*value*(area/(np.sqrt(q)*t*t))[:,None])
    return np.column_stack(result)


class MarkedSection:
    def __init__(self, objective, orientation, lo, hi, other, heat, order, mixed, section, scales, local_ceiling=False, local_energy=-1):
        self.polar = Polar(objective, orientation, lo, hi, other, heat, order, mixed, local_ceiling, local_energy)
        self.polar.areas = np.maximum(self.polar.areas, 1. if local_ceiling else 151/128)
        self.section = section
        self.scales = list(scales) if section >= 0 else []
        self.extra = len(self.scales)*(section+1)
        self.fibres = False
        self.vector_cut = 4.
        self.area_cut = 2.8
        self.group_step = .10

    def known(self,q):
        coeff, constant = self.polar.known(q)
        eps = (-1.)**np.arange(self.section+1)
        features = [(eps/(np.sqrt(q)*t**2)-1)/2 for t in self.scales]
        return np.r_[coeff, np.concatenate(features) if features else []], constant

    def stage(self, slot, step, sub, margin):
        m = self.polar
        rank = 1+slot//2
        first = (m.floors[slot] if rank==1 else m.areas[slot%2])*rank*pi
        end = max(56,4*m.degree+24)
        cuts = [pi*j*j/m.hi for j in range(1,11)] if rank==1 else []
        x = np.unique(np.r_[np.arange(first,end,step),end,np.arange(end+1,118,2.),
                            np.geomspace(120,1000,20),[t for t in cuts if t>=first]])
        base, phys = m.radial(slot,x)
        n = len(m.labels)
        blocks = []
        for active in (False, True):
            klist,lo,hi = [],[],[]
            for k,r in enumerate(x):
                for a,b in m.angles(slot,r):
                    inside = (slot==1-m.o and a==b==0.) or (slot==2+m.o and a==b==1.)
                    if self.fibres and ((slot==m.o and r<pi*self.vector_cut and a<1) or
                                        (slot==2+m.o and inside and r<2*pi*self.area_cut)):
                        continue
                    if inside==active:
                        klist.append(k);lo.append(a);hi.append(b)
            if not klist:
                continue
            ids = np.array(klist)
            # Using repeated controls at a point does not change a constraint.
            angular = controls(lo,hi,m.S,sub if not active else 1)
            rows = np.einsum('bjk,bkn->bjn',angular,base[ids])
            f = np.broadcast_to((phys[ids]-margin/(1+x[ids]))[:,None],rows.shape[:2])
            for q in (np.unique(np.linspace(m.lo,m.hi,3)) if active and self.extra and rank==2 else [m.lo]):
                if active and self.extra:
                    new = section_features(slot,m.o,x,q,self.section,self.scales)[ids,None]
                    more = np.broadcast_to(new,(*rows.shape[:2],self.extra))
                else:
                    more = np.zeros((*rows.shape[:2],self.extra))
                A = np.concatenate([rows,more],axis=-1).reshape(-1,n+self.extra)
                norm = np.maximum(1,abs(A).max(axis=1))
                blocks.append((A/norm[:,None],f.ravel()/norm-2.e-11))
        return blocks

    def grouped(self, margin):
        m = self.polar
        Bmax = max(self.vector_cut,self.area_cut**2/m.lo)
        output = []
        for q in np.unique(np.linspace(m.lo,m.hi,4)):
            bmin = max(3*q/4,m.areas[m.o]**2/q)
            ba = np.unique(np.r_[np.arange(bmin,Bmax,self.group_step),Bmax,q])
            B,phase = np.meshgrid(ba[ba>=bmin-1.e-13],np.linspace(0,.5,17),indexing='ij')
            phase = np.sqrt(np.maximum(0,1-B/q))+(1-2*np.sqrt(np.maximum(0,1-B/q)))*phase
            B = B.ravel();phase=phase.ravel()
            A = np.sqrt(q*B)
            base = np.minimum(pi*B,2*pi*A)
            C = np.zeros((len(B),len(m.labels)+self.extra));f=np.zeros(len(B))
            for j in (1,2,3):
                for n in range(-3,4):
                    component = q*(j*phase+n)**2
                    length = j*j*B+component
                    x = pi*length
                    mat,c = m.radial(m.o,x)
                    mu = (component/length)[:,None]**np.arange(m.S+1)
                    w = np.exp(base-x)
                    C[:,:len(m.labels)] += w[:,None]*np.einsum('bin,bi->bn',mat,mu)
                    f += w*c
                x = 2*pi*j*A
                mat,c = m.radial(2+m.o,x)
                # Number of index-j sublattices of the saturation.
                divisor_sum = sum(h for h in range(1,j+1) if j%h==0)
                w = divisor_sum*np.exp(base-x)/(j*A)
                C[:,:len(m.labels)] += w[:,None]*mat.sum(axis=1)
                if self.extra:
                    sec = section_features(2+m.o,m.o,x,q,self.section,self.scales)
                    C[:,len(m.labels):] += w[:,None]*sec
                f+=w*c
            norm=np.maximum(1.,abs(C).max(axis=1))
            output.append((C/norm[:,None],(f-margin/(1+base))/norm-2.e-11))
        return output

    def fit(self, step, sub, margin, goal):
        m = self.polar
        blocks = [cell for slot in range(4) for cell in self.stage(slot,step,sub,margin)]
        if self.fibres:
            blocks.extend(self.grouped(margin))
        A = np.vstack([r for r,b in blocks])
        b = np.hstack([b for r,b in blocks])
        known = [self.known(q) for q in np.unique(np.linspace(m.lo,m.hi,11))]
        vals = np.stack([-v for v,f in known])
        offsets = np.array([f for v,f in known])
        n = A.shape[1]
        limits = m.optbounds + [(-1.e4,1.e4)]*self.extra
        start = np.cumsum([0]+[len(h) for z,h in blocks])
        active = set()
        for l,h in zip(start,start[1:]):
            active.update(range(l,h,max(1,(h-l)//140)))
        for it in range(75):
            ids = sorted(active)
            rows = np.vstack([A[ids],vals])
            rhs = np.r_[b[ids],offsets]
            if goal is None:
                M = np.column_stack([rows,np.r_[np.zeros(len(ids)),np.ones(len(vals))]])
                cost = np.r_[np.zeros(n),-1.]
                bd = limits+[(None,None)]
            else:
                rhs[-len(vals):] -= goal
                ident = sparse.eye(n)
                M = sparse.vstack([sparse.hstack([rows,sparse.csr_matrix(rows.shape)]),
                                   sparse.hstack([ident,-ident]),sparse.hstack([-ident,-ident])])
                rhs = np.r_[rhs,np.zeros(2*n)]
                cost = np.r_[np.zeros(n),np.ones(n)]
                bd = limits+[(0,None)]*n
            ans = linprog(cost,A_ub=M,b_ub=rhs,bounds=bd,method='highs',
                          options=dict(dual_feasibility_tolerance=1.e-9,primal_feasibility_tolerance=1.e-9))
            if not ans.success:
                return dict(error=ans.message,iterations=it)
            co = ans.x[:n]
            loss = A@co-b
            chunk = 160
            by = np.pad(loss,(0,(-len(loss))%chunk),constant_values=-np.inf).reshape(-1,chunk)
            pick = by.argmax(axis=1)+np.arange(len(by))*chunk
            old = len(active)
            active.update(map(int,pick[loss[pick]>7.e-10]))
            if len(active)==old:
                break
        return dict(coefficients=co.tolist(),sampled_minimum=min(v@co+f for v,f in known),
                    nrows=len(b),active=len(active),iterations=it+1,maximum_violation=float(loss.max()))


if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('objective',choices=('Wilson','E3'));p.add_argument('orientation',type=int,choices=(0,1))
    p.add_argument('lo',type=float);p.add_argument('hi',type=float);p.add_argument('--other',type=float)
    p.add_argument('--heat',type=int,default=8);p.add_argument('--order',type=int,default=4)
    p.add_argument('--mixed',type=int,default=4);p.add_argument('--section',type=int,default=6)
    p.add_argument('--scales',type=float,nargs='+',default=[1.]);p.add_argument('--step',type=float,default=.45)
    p.add_argument('--sub',type=int,default=3);p.add_argument('--margin',type=float,default=.008)
    p.add_argument('--goal',type=float);p.add_argument('--out',type=Path)
    p.add_argument('--fibres',action='store_true');p.add_argument('--group-step',type=float,default=.10)
    p.add_argument('--vector-cut',type=float,default=4.);p.add_argument('--area-cut',type=float,default=2.8)
    a=p.parse_args();start=perf_counter()
    m=MarkedSection(a.objective,a.orientation,a.lo,a.hi,a.other or a.lo,a.heat,a.order,a.mixed,a.section,a.scales)
    m.fibres=a.fibres;m.group_step=a.group_step;m.vector_cut=a.vector_cut;m.area_cut=a.area_cut
    r=m.fit(a.step,a.sub,a.margin,a.goal)
    r['parameters']={k:v for k,v in vars(a).items() if k!='out'};r['seconds']=perf_counter()-start
    if a.out:
        a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(r)+'\n')
    print({k:v for k,v in r.items() if k!='coefficients'},flush=True)

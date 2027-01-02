"""Positive residuals of a marked binary plane and a line in its rank-four annihilator."""
import argparse
from fractions import Fraction
import json
from pathlib import Path

import numpy as np
from flint import ctx
from scipy.special import eval_genlaguerre, poch

from quotient_heat import OUT
from quotient_heat_proof import SectionProof
from spectral_bound import sj


def convert(radials):
    degree=max(len(r.p) for r in radials)
    keys=sorted({key for r in radials for key in r.k})
    P=np.zeros((degree,len(radials)))
    K=np.zeros((len(keys),len(radials)))
    for i,r in enumerate(radials):
        for j,v in enumerate(r.p):P[j,i]=float(v.mid())
        for key,v in r.k.items():K[keys.index(key),i]=float(v.mid())
    return P,keys,K


class Fibre:
    def __init__(self,rec):
        self.raw=rec
        self.proof=SectionProof(rec)
        self.o=self.proof.o
        self.rows=[convert(v) for v in self.proof.residual]
        self.section=[]
        for t,v,w,*_ in self.proof.quot:
            self.section.append((float(t.mid()),[float(c.mid()) for c in v],[float(c.mid()) for c in w]))

    def residual(self,s,t,m,q,special):
        t,m,q=np.broadcast_arrays(t,m,q)
        out=np.zeros(t.shape)
        active=t*(1+s//2)*np.pi<60
        if not np.any(active):return out
        size=t[active];ang=m[active];scale=q[active];x=(1+s//2)*np.pi*size
        P,keys,K=self.rows[s]
        poly=np.polynomial.polynomial.polyval(x,P)
        if len(keys):poly+=K.T@np.array([sj(k,x) for k in keys])
        rad=np.zeros(len(x))
        for row in reversed(poly):rad=rad*ang+row
        rad*=np.exp(-x)/(size if s>=2 else 1.)
        if special:
            if s==1-self.o:
                for u,v,w in self.section:
                    rad-=np.exp(-u*x)*np.polynomial.polynomial.polyval(x,v)
            else:
                assert s==2+self.o
                for u,v,w in self.section:
                    for d,mu in ((1,1),(2,-1),(3,-1),(5,-1),(6,1),(7,-1),(10,1),(11,-1)):
                        y=d*d*x*x/(4*np.pi*u*scale)
                        rad+=mu*d*np.exp(-y)*np.polynomial.polynomial.polyval(y,w)/(np.sqrt(scale)*u*u)
        out[active]=rad
        return out

    def binary(self,q,s,a):
        q,s,a=np.broadcast_arrays(q,s,a)
        value=np.zeros(q.shape);parts=np.zeros((2,*q.shape))
        for j in range(1,4):
            for k in range(-4,5):
                t=j*j*s+q*(k+j*a)**2
                m=q*(k+j*a)**2/t
                parts[0]+=np.maximum(0.,self.residual(self.o,t,m,q,False))
        for d,wt in ((1,1),(2,3),(3,4),(4,7)):
            area=d*np.sqrt(s*q)
            parts[1]+=wt*np.maximum(0.,self.residual(2+self.o,area,1.,q,True))
        return parts

    def perpendicular(self,q,r):
        value=0.
        for k in range(1,5):
            value+=np.maximum(0.,self.residual(1-self.o,k*k*r,0.,q,True))
        return value


def load_bins(obj,o):
    census=json.loads((OUT/'census.json').read_text())
    cat=next(c for c in census['classes'] if (c['objective'],c['side'])==(obj,o))
    for z in cat['pieces']:
        row=census['witnesses'][z['witness']]
        data=json.loads((OUT/row['source']).read_text())
        yield float(Fraction(z['lo'])),float(Fraction(z['hi'])),row,data['witness']


def pilot(obj,o,indices,mesh):
    result=[]
    for i,(l,h,src,rec) in enumerate(load_bins(obj,o)):
        if indices and i+156 not in indices:continue
        f=Fibre(rec);low=src['lower']
        q=np.linspace(l,h,5)[:,None,None]
        amin=151/128
        ll=np.maximum(amin**2/q,.75*q)
        direction=np.linspace(0.,1.,mesh)[None,:,None]
        phase=np.linspace(0.,1.,mesh)[None,None,:]
        sums=[];labels=[]
        for cap in [np.sqrt(2.)/q**.25,111/64,111/64,16/9]:
            s=ll+(cap-ll)*direction
            a0=np.sqrt(np.maximum(0.,1.-s/q))
            a=a0+(.5-a0)*phase
            parts=f.binary(q,s,a)
            val=parts.sum(0);sums.append(val.min(axis=(1,2)))
            ix=np.unravel_index(val.argmin(),val.shape)
            labels.append([float(np.broadcast_to(k,val.shape)[ix]) for k in [q,s,a]]+[float(parts[j][ix]) for j in range(2)])
        t=np.linspace(0.,1.,180)[None,:]
        qq=q[:,:,0]
        rr=qq+(np.sqrt(2.)*qq**.25-qq)*t
        perp=f.perpendicular(qq,rr).min(axis=1)
        tot=np.sum(sums,axis=0)+perp
        row=dict(i=i+156,objective=obj,orientation=o,baseline=low,increment=float(tot.min()),projection=labels,
                 components=[float(s.min()) for s in sums],perpendicular=float(perp.min()),trial=low+float(tot.min()))
        result.append(row)
        print(i+156,obj,o,low,row['components'],row['perpendicular'],row['trial'],flush=True)
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--objective',default='Wilson');p.add_argument('--orient',type=int,default=0)
    p.add_argument('--bins',type=int,nargs='*');p.add_argument('--mesh',type=int,default=25);p.add_argument('--out',type=Path);a=p.parse_args()
    ctx.prec=128
    data=pilot(a.objective,a.orient,a.bins,a.mesh)
    if a.out:a.out.write_text(json.dumps(data)+'\n')

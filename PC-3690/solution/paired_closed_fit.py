"""Propose two-axis heat multipliers using radial and angular Bernstein controls."""
import argparse
import json
from math import ceil, comb
from pathlib import Path
from time import perf_counter

import numpy as np

from paired_polar import AngularStage, Paired
from polar_boxes import radial_conversion
from spectral_bound import sj


class ClosedPair(Paired):
    def rectangles(self, s, left, right, subdivisions):
        p = 1 + s//2
        o, b = s%2, 1-s%2
        tl, th = left/(p*np.pi), right/(p*np.pi)
        if p == 1:
            mx = min(1., 1-self.area[o]**2/(self.hi[o]*th))
            for i in range(1,5):
                limits = (tl/self.hi[o], th/self.lo[o])
                mx = min(mx,max((u+i*i-1)**2/(4*i*i*u) for u in limits))
            own = [(0.,mx)] if mx >= 0 else []
            if th >= 16*self.lo[o]-1.e-12:
                own.append((1.,1.))
            opposite = []
            for j in range(int(np.sqrt(self.hi[b]*th)+1.e-10)+1):
                l = j*j/(self.hi[b]*th)
                h = min(1.,j*j/(self.lo[b]*tl))
                if l <= h+1.e-12:
                    opposite.append((min(l,h),h))
        else:
            own = [(1.,1.)]
            upper = 1-self.area[b]**2/(self.hi[o]*th**2)
            if upper >= 0:
                own.append((0.,min(1.,upper)))
            opposite = [(0.,0.)]
            lower = self.lo[o]/(self.hi[b]*th**2)
            if lower <= 1:
                t = np.linspace(lower,1.,subdivisions+1)
                opposite.extend(zip(t[:-1],t[1:]))
        for l,h in opposite:
            low = max(0.,self.clo*np.sqrt(l)-self.shi*np.sqrt(1-l))**2
            if p == 1:
                high = min(1.,(self.chi*np.sqrt(h)+self.shi*np.sqrt(1-l))**2)
            else:
                high = 1-max(0.,self.clo*np.sqrt(1-h)-self.shi*np.sqrt(h))**2
            for a,z in own:
                u,v=max(a,low),min(z,high)
                if u <= v+1.e-12:
                    row=(min(u,v),v,l,h)
                    yield row if o == 0 else row[2:]+row[:2]

    def stages(self,step,sub,ng,extra=None):
        stages=[]
        tail=94.
        for s in range(4):
            p=1+s//2
            o,b=s%2,1-s%2
            start=p*np.pi*(self.lo[o] if p==1 else self.area[o])
            disc=([16*np.pi*self.lo[o],*[np.pi*j*j/self.hi[b] for j in range(1,10)]] if p==1
                  else [2*np.pi*np.sqrt(self.lo[o]/self.hi[b])])
            pivot=4*self.m.degree+19
            edges=np.unique(np.r_[start,np.arange(start,pivot,step),pivot,np.arange(pivot,tail,1.5*step),
                                  [v for v in disc if start<v<tail],tail])
            left,right=edges[:-1],edges[1:]
            P,keys,ker=self.m.tables[s]
            D,na,n=P.shape
            trans=radial_conversion(left,right,D-1)
            shape=(len(left),D,na,n)
            rows=(trans@P.reshape(D,-1)).reshape(shape)
            allkeys=sorted(set(keys)|set(self.m.physical[s].k))
            src=np.zeros((len(allkeys),na,n))
            for j,part in zip(keys,ker):
                src[allkeys.index(j)]=part
            phys=np.array([float(self.m.physical[s].k.get(j,0)) for j in allkeys])
            yl=np.stack([sj(j,left) for j in allkeys],axis=-1)
            yr=np.stack([sj(j,right) for j in allkeys],axis=-1)
            alpha=np.linspace(0.,1.,D)
            chords=yl[:,None,:]+alpha[None,:,None]*(yr-yl)[:,None,:]
            rows+=(chords@src.reshape(len(allkeys),-1)).reshape(shape)
            f=chords@phys-.028/(1+left[:,None])
            rows=rows.reshape(-1,na,n)
            f=f.ravel()
            ids=[];ranges=[]
            for ix,(l,h) in enumerate(zip(left,right)):
                ds=list(self.rectangles(s,l,h,ng)) if l<pivot else [(0.,1.,0.,1.)]
                for a in ds:
                    ids.extend(range(ix*D,(ix+1)*D))
                    ranges.extend([a]*D)
            # At the tail endpoint require a positive constant and positive
            # translated powers. The independent verifier also pays all kernels.
            translated=np.array([[comb(j,i)*tail**(j-i) if j>=i else 0. for j in range(D)]
                                 for i in range(D)])@P.reshape(D,-1)
            translated=translated.reshape(D,na,n)
            for i,R in enumerate(translated):
                if abs(R).max()<1.e-12:continue
                ids.append(len(rows));ranges.append((0.,1.,0.,1.))
                rows=np.concatenate([rows,R[None]])
                f=np.r_[f,(-.003 if i==0 else 0.)]
            A=rows[:,0,:self.common];V=rows[:,:,self.common:]
            norm=np.maximum(1.e-16,np.maximum(abs(A).max(axis=1),np.abs(V).sum(axis=1).max(axis=1)))
            norm[:len(left)*D]=np.maximum(norm[:len(left)*D],1.)
            stages.append(AngularStage(A/norm[:,None],V/norm[:,None,None],f/norm-2.e-10,
                                       np.array(ids),np.array(ranges),sub,self.order))
        return stages


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('objective');p.add_argument('q',type=float);p.add_argument('r',type=float);p.add_argument('k',type=int)
    p.add_argument('--width',type=float,required=True);p.add_argument('--goal',type=float)
    p.add_argument('--step',type=float,default=.45);p.add_argument('--sub',type=int,default=3)
    p.add_argument('--ng',type=int,default=4);p.add_argument('--heat',type=int,default=9)
    p.add_argument('--order',type=int,default=4);p.add_argument('--mixed',type=int,default=5)
    p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    start=perf_counter()
    lo=np.maximum(39/32,[a.q,a.r]);hi=np.minimum(11313/8000,np.array([a.q,a.r])+a.width)
    m=ClosedPair(a.objective,lo,hi,a.k,a.heat,a.order,a.mixed)
    m.area=np.maximum(m.area,151/128)
    result=m.fit(a.goal,a.step,a.sub,a.ng)
    result.update(seconds=perf_counter()-start,method='closed radial Bernstein and gamma chords',
                  area_floor='151/128',step=a.step)
    a.out.write_text(json.dumps(result)+'\n')
    print({k:v for k,v in result.items() if k!='coeff'},flush=True)

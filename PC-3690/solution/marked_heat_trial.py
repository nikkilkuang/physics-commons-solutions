"""Sample the positive scalar heat remainders on the comparison boxes; numerical estimates only."""
from itertools import combinations
from pathlib import Path
import argparse
import json

import numpy as np
from spectral_bound import rel
from verify_spectral import Functional
from pivot_chart import OUT


FOLDER=OUT/'14_0_0_least'
AXES=list(combinations(range(5),2))
I,J=np.array(AXES).T


def norms(lo,hi,labels):
    mid=(lo+hi)/2
    for i in range(4,-1,-1):mid[i]=np.clip(mid[i]/np.prod(mid[:5]),lo[i],hi[i])
    top=np.eye(5);rad=np.zeros((5,5))
    top[I,J]=mid[5:];rad[I,J]=(hi-lo)[5:]/2
    inv=np.linalg.inv(top)
    dr=np.zeros_like(rad)
    for h in range(1,5):
        for i in range(5-h):
            j=i+h
            dr[i,j]=sum(abs(top[i,k])*dr[k,j]+rad[i,k]*(abs(inv[k,j])+dr[k,j]) for k in range(i+1,j+1))
    result=[]
    for s,N,R,pl,ph,pc in [(0,top,rad,lo[:5],hi[:5],mid[:5]),(1,inv.T,dr.T,1/hi[:5],1/lo[:5],1/mid[:5])]:
        for p in (1,2):
            slot=s+2*(p-1);z=labels[labels[:,0]==slot,1:1+(5 if p==1 else 10)]
            if p==1:
                V,D=N,R;l,h,C=pl,ph,pc
            else:
                V=N[I[:,None],I]*N[J[:,None],J]-N[I[:,None],J]*N[J[:,None],I]
                D=np.zeros_like(V)
                for a,b in [(I,J),(J,I)]:
                    D+=abs(N[I[:,None],a])*R[J[:,None],b]+R[I[:,None],a]*(abs(N[J[:,None],b])+R[J[:,None],b])
                l,h,C=pl[I]*pl[J],ph[I]*ph[J],pc[I]*pc[J]
            n=z@V.T;d=abs(z)@D.T
            a=np.maximum(abs(n)-d,0.)**2 @ l;b=(abs(n)+d)**2@h;c=n**2@C
            if p==2:a,b,c=np.sqrt([a,b,c])
            wt=np.ones(len(z))
            if p==2:
                g=np.gcd.reduce(abs(z),axis=1)
                for t in np.unique(g):wt[g==t]=sum(i for i in range(1,t+1) if t%i==0)
            result.append((slot,a,b,c,wt))
    return result


class RMQ:
    def __init__(self,func,slot,degree):
        self.d=128
        self.r=np.arange(self.d,16*self.d+1)/self.d
        p=slot//2+1
        M,z,_=rel((degree,degree),self.r,slot,func.obj)
        f=(z-M@np.array(func.coeff,dtype=float))*np.exp(-p*np.pi*self.r)/self.r**(p-1)
        self.layers=[f];k=1
        while 2*k<=len(f):
            old=self.layers[-1];self.layers.append(np.minimum(old[:-k],old[k:]));k*=2
    def minimum(self,a,b):
        a=np.clip(np.floor((a-1)*self.d).astype(int),0,len(self.r)-1)
        b=np.clip(np.ceil((b-1)*self.d).astype(int),0,len(self.r)-1)
        width=b-a+1;level=np.floor(np.log2(width)).astype(int);v=np.zeros(len(a))
        for k in np.unique(level):
            use=level==k;tab=self.layers[k];v[use]=np.minimum(tab[a[use]],tab[b[use]-(1<<k)+1])
        return v


if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('boxes',type=Path);a.add_argument('--samples',type=int,default=3)
    a.add_argument('--degrees',nargs='+',type=int,default=[7,11,19]);a.add_argument('--out',type=Path,required=True)
    args=a.parse_args();dd=np.load(FOLDER/'charges.npz');anchors=np.array([a['point'] for a in json.loads((FOLDER/'packets.json').read_text())])
    src=np.loadtxt(args.boxes,ndmin=2);out=[]
    for deg in args.degrees:
        for obj in ['Wilson','E3']:
            func=Functional(OUT.parent/('lower_Wilson_' if obj=='Wilson' else 'lower_E3_compact_').__add__(str(deg)+'.json'))
            target=(26.231529092 if obj=='Wilson' else 68.831070127)-float(func.lower.mid())
            t=[RMQ(func,s,deg) for s in range(4)]
            for level in np.unique(src[:,0]):
                if level<16:continue
                use=src[src[:,0]==level]
                for j in np.linspace(0,len(use)-1,min(args.samples,len(use)),dtype=int):
                    row=use[j];lo,hi=row[1:31].reshape(2,15)
                    x=(lo+hi)/2;x=np.r_[np.log(x[:4]),x[5:]]
                    idx=np.argmin(((anchors-x)**2).sum(1));i,k=dd['offsets'][idx:idx+2]
                    info=norms(lo,hi,dd['rows'][i:k]);v=np.zeros((2,2))
                    for s,l,h,c,wt in info:
                        for rev in (0,1):
                            floor=(159/128 if obj=='Wilson' else 79/64) if s<2 else 151/128
                            v[rev,0]+=wt@t[s^rev].minimum(np.maximum(floor,np.minimum(h,l)),np.maximum(floor,h))
                            v[rev,1]+=wt@t[s^rev].minimum(c,c)
                    out.append(dict(degree=deg,objective=obj,level=int(level),sample=int(j),target=target,ratios=(v/target).tolist()))
    args.out.write_text(json.dumps(out)+'\n')
    for d in args.degrees:
        for obj in ['Wilson','E3']:
            a=np.array([v['ratios'] for v in out if v['degree']==d and v['objective']==obj])
            print(d,obj,a.shape,np.round(np.median(a,axis=(0,1)),3),int((a[:,:,0]>1).sum()),flush=True)

"""Probe stationary radius and direct values over retained physical comparison boxes."""
import argparse
from itertools import product
import json
from pathlib import Path
from time import perf_counter

import numpy as np
from ewald import energy
from flat_support import REF
from pivot_chart import base


def vertices(l,h,axes):
    piv=[]
    for d in range(5):
        indices=[i for i in range(5) if i!=d]
        for v in product(*[(l[j],h[j]) for j in indices]):
            g=1/np.prod(v)
            if l[d]-1.e-12<=g<=h[d]+1.e-12:
                p=np.zeros(5);p[indices]=v;p[d]=g;piv.append(p)
    P=np.array(piv);t=np.array(list(product(*zip(l[5:],h[5:]))));N=np.tile(np.eye(5),(len(t),1,1))
    ix,iy=np.array(axes).T;N[:,ix,iy]=t
    return P,N,np.linalg.inv(N).transpose(0,2,1)


def trial(args):
    f,d,j,take=args;m=base(d,0,j);rows=np.loadtxt(f,ndmin=2);out=[]
    for level in np.unique(rows[:,0]):
        use=rows[rows[:,0]==level];use=use[np.linspace(0,len(use)-1,min(take,len(use)),dtype=int)]
        for z in use:
            l,h=z[1:].reshape(2,-1);piv,n,ni=vertices(l,h,m.axes)
            mid=(l+h)/2
            for i in range(4,-1,-1):mid[i]=np.clip(mid[i]/np.prod(mid[:5]),l[i],h[i])
            N=np.eye(5);xx,yy=np.array(m.axes).T;N[xx,yy]=mid[5:]
            G=N.T@np.diag(mid[:5])@N;G/=np.linalg.det(G)**.2
            qa=np.einsum('bij,jk,bik->bi',n,np.linalg.inv(G),n)
            qb=np.einsum('bij,jk,bik->bi',ni,G,ni)
            rad=np.max(qa@piv.T+qb@(1/piv.T))-10
            H=m.floating_metric(np.r_[np.log(mid[:4]),mid[5:]],0)
            vals=energy(H,3.5,8)[1:]-REF
            out.append(dict(level=int(level),squared_radius=float(rad),gaps=vals.tolist(),curvature=(2*vals/rad).tolist(),widths=(h-l).tolist()))
        us=[v for v in out if v['level']==level];print(int(level),len(us),'distance',np.quantile([u['squared_radius']**.5 for u in us],[0,.5,1]),'median curvature',np.median([u['curvature'] for u in us],axis=0),flush=True)
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('samples',type=Path);p.add_argument('--dimension',type=int,default=14);p.add_argument('--chart',type=int,default=0);p.add_argument('--take',type=int,default=12);p.add_argument('--out',type=Path,required=True);a=p.parse_args();q=trial((a.samples,a.dimension,a.chart,a.take));a.out.write_text(json.dumps(q,separators=(',',':'))+'\n')

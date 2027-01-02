"""Compare an individual area support with recentered binary area tensors at sampled pivots."""
import argparse,json
from collections import defaultdict
from pathlib import Path
from time import perf_counter

import numpy as np
from ewald import energy
from pivot_chart import Metric,OUT,base,metric_proxy
from area_affine import coefficients,packet
from flat_support import REF


def rows(folder):
    ds=np.load(folder/'charges.npz');vectors=ds['rows']
    anchors=np.array([t['point'] for t in json.loads((folder/'packets.json').read_text())])
    offsets=ds['offsets'];packs=[]
    for l,h in zip(offsets[:-1],offsets[1:]):
        group=[]
        for slot in (0,2,1,3):
            arr=vectors[l:h];v=arr[arr[:,0]==slot,1:6 if slot<2 else 11]
            if slot<2:w=np.ones(len(v),np.int64)
            else:
                g=np.gcd.reduce(np.abs(v),axis=1)
                w=np.array([0]+[sum(i for i in range(1,n+1) if not n%i) for n in range(1,int(g.max())+1)])[g]
            group.append((v,w))
        packs.append(group)
    piv=np.exp(np.c_[anchors[:,:4],-anchors[:,:4].sum(1)])
    return packs,np.c_[piv,anchors[:,4:]]


def run(folder,samples,dim,fam,chart,each,levels):
    model=base(dim,fam,chart);metric=Metric()
    P,X=rows(folder);r=np.loadtxt(samples,ndmin=2)
    if not levels:r=np.c_[np.zeros(len(r)),r]
    result=[]
    for lev in sorted(set(r[:,0])):
        ids=np.flatnonzero(r[:,0]==lev);ids=ids[np.linspace(0,len(ids)-1,min(each,len(ids)),dtype=int)]
        for j in ids:
            x=r[j,1:];d=X-x;d[:,:5]/=(X[:,:5]+x[:5])/2
            p=P[np.argmin((d*d).sum(1))]
            H=metric_proxy(model,x);G=np.array([H,np.linalg.inv(H)])
            k=perf_counter();c,T=coefficients(metric,p,H);cost=perf_counter()-k
            t=c-(T*G).sum(axis=(1,2,3))-REF
            if dim==14:
                q=packet(metric,H,9,3.65);c,B=coefficients(metric,q,H)
                more=c-(B*G).sum(axis=(1,2,3))-REF
            else:more=t
            truth=energy(H,3.75,9)[1:]-REF
            result.append(dict(level=lev,row=int(j),fixed_list=t.tolist(),fresh=more.tolist(),actual=truth.tolist(),seconds=cost))
        z=[v for v in result if v['level']==lev]
        print(lev,*(np.median([np.array(k['actual'])-k[n] for k in z],axis=0).tolist() for n in ('fixed_list','fresh')),
              np.median([k['seconds'] for k in z]),flush=True)
    return result


if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('folder',type=Path);a.add_argument('samples',type=Path)
    a.add_argument('--dim',type=int,default=14);a.add_argument('--chart',type=int,default=0)
    a.add_argument('--family',type=int,default=0);a.add_argument('--each',type=int,default=12)
    a.add_argument('--levels',action='store_true');a.add_argument('--out',required=True,type=Path);p=a.parse_args()
    z=run(p.folder,p.samples,p.dim,p.family,p.chart,p.each,p.levels)
    p.out.write_text(json.dumps(z)+'\n')

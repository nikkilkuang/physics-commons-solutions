"""Inspect geometric caps of the five-coordinate frame region."""
import argparse
from itertools import combinations
from collections import Counter
import json
import numpy as np

from five_frame_trial import DATA, vertices, root_maps, in_cone


def domain(cap):
    vs=list(vertices())
    for k in range(1,5):
        a=np.eye(5);a[range(k),range(k)]=1-1/k;vs.append(a)
    d=[1.0-z[0,0] for z in vs]
    out=[z for z,t in zip(vs,d) if t<=cap]
    for i,j in combinations(range(len(vs)),2):
        lo,hi=sorted([i,j],key=lambda a:d[a])
        if d[lo]<cap<d[hi]:
            t=(cap-d[lo])/(d[hi]-d[lo]);out.append((1-t)*vs[lo]+t*vs[hi])
    return np.array(out)


def normalized(v):
    return v/np.linalg.det(v)[...,None,None]**.2


def shapes(v,ref):
    n=normalized(v);inv=np.linalg.inv(n)
    return n.reshape(-1,25)@np.linalg.inv(ref).reshape(-1,25).T+inv.reshape(-1,25)@ref.reshape(-1,25).T-10


def run(limit,cap,use_cone=False):
    allv=domain(cap);ref=normalized(np.concatenate((np.eye(5)[None],vertices())))
    r=np.array([limit]+[(9/16)**2]*40+[.25]*16)
    s=shapes(allv,ref)
    c=s[:,0]>limit
    ranks=(s[:,1:]-r[None,1:]).argmin(axis=1)
    print('bad',c.sum(),'off balls',sum(c&(np.min(s[:,1:]-r[None,1:],axis=1)>0)),Counter(ranks[c]))
    x=np.linspace(0,1,65);max_open=0;edges=[];maxs=0
    for i,v in enumerate(allv):
        if not c[i]:continue
        ids=[j for j in range(len(allv)) if j!=i and (not c[j] or j>i)]
        if not ids:continue
        a=(1-x[None,:,None,None])*v+x[None,:,None,None]*allv[ids,None]
        t=shapes(a.reshape(-1,5,5),ref).reshape(len(ids),-1,len(r))
        margin=t-r
        winner=np.min(margin,axis=2)
        for jj,j in enumerate(ids):
            mask=winner[jj]>1e-8
            if mask.any():
                mx=winner[jj].argmax();edges.append((int(i),int(j),float(x[mx]),float(winner[jj,mx]),float(t[jj,mx,0])))
                max_open=max(max_open,winner[jj].max())
                maxs=max(maxs,t[jj,mask,0].max())
    print('open edges',len(edges),'worst margin',max_open,'max central shape',maxs)
    return dict(limit=limit,cap=cap,closed_candidates=int(c.sum()),open_edges=len(edges),worst=sorted(edges,key=lambda r:-r[3])[:12],highest=sorted(edges,key=lambda r:-r[-1])[:12])

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--cap',type=float,default=.27);p.add_argument('--limit',type=float,default=.86)
    a=p.parse_args();out=run(a.limit,a.cap)
    (DATA/f'frame_cap_{a.limit:g}.json').write_text(json.dumps(out,indent=2)+'\n')

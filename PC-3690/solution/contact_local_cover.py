"""Exclude ambient third-weight minima on the high-contact projective simplices."""
from argparse import ArgumentParser
from collections import Counter
from itertools import product
import gzip
import json
from time import perf_counter

import numpy as np
from flint import arb,ctx

from contact_local_domain import OUT,ball_matrix,mix,signs
from contact_local_jets import parameters,polynomial,scale_rates
from hermitian_chebyshev import rebase


def split_box(lo,hi,j):
    mid=(lo[j]+hi[j])/2
    assert arb(mid)==(arb(lo[j])+arb(hi[j]))/2
    left=hi.copy();left[j]=mid
    right=lo.copy();right[j]=mid
    return ((lo,left),(right,hi))


def signed(B,E,live):
    d=B.ndim-1;ix=(0,)*d
    center=B[ix]
    mass=abs(B);mass[ix]=0
    rad=(mass.sum(axis=tuple(range(d)))+E+abs(center)*2.**-44+2.**-740)*(1+(mass.size+8)*2.**-47)
    margins=abs(center)-rad
    out=[]
    for o in live:
        j=int(np.argmax(margins[24*o:24*(o+1)]))+24*o
        if margins[j]>1.e-10:
            out.append([o,j%24,float(np.nextafter(margins[j],-np.inf))])
    return out


def halves(B,E,j):
    d=B.ndim-1;n=B.shape[j];a=np.moveaxis(B,j,0);shape=a.shape;x=a.reshape(n,-1)
    for side in (-1,1):
        t=rebase(n,side);y=t@x
        er=np.moveaxis((abs(t)@abs(x)).reshape(shape),0,j).sum(axis=tuple(range(d)))
        yield np.moveaxis(y.reshape(shape),0,j),(E+er*2.**-43+2.**-735)*(1+2.**-42)


def solve(section,cell,threshold=13,n=10,depth=16,fine=False):
    ctx.prec=148
    z=json.loads((OUT/f"domain_{threshold}.json").read_text())[section]
    verts=[ball_matrix(np.array(v)/4) for v in z["matrices4"]]
    vertices=[verts[k] for k in z["simplices"][cell]]
    center_tests=[(v,v.inv(),arb(19)/32 if k==0 else arb(151)/1024) for v,k in zip(verts,z["types"]) if k>=0]
    data=[];patches=[];counter=Counter();start=perf_counter();d=z["dimension"]
    def store(key,kind,*values):
        counter[kind]+=1;data.append([key,kind,*values])
    def subpoly(B,E,l,h,live,key,lev):
        exits=signed(B,E,live)
        if exits:
            live=[o for o in live if o not in {q[0] for q in exits}]
            store(key,"sign",exits)
            if not live:return
            key=key+"s"
        geo=signs(l,h,vertices,center_tests)
        if geo:store(key,"geometry",*geo);return
        if lev>=5:
            root(l,h,live,key+"r")
            store(key,"refine")
            return
        mod=abs(B)
        variations=[mod.take(np.arange(1,n),axis=j).max() for j in range(d)]
        j=int(np.argmax(variations))
        store(key,"polynomial_split",j)
        for bit,((a,b),(y,e)) in enumerate(zip(split_box(l,h,j),halves(B,E,j),strict=True)):
            subpoly(y,e,a,b,live,key+str(bit),lev+1)
    def root(lo,hi,live,key):
        geo=signs(lo,hi,vertices,center_tests)
        if geo:store(key,"geometry",*geo);return
        widths=hi-lo
        if np.min(widths)<2.**(-depth) or len(data)>150000:
            store(key,"open",lo.tolist(),hi.tolist(),live);return
        rates=scale_rates(vertices,lo,hi)
        size=np.array([float(k.upper())*w for k,w in zip(rates,widths)])
        j=int(np.argmax(size))
        pack=None
        if size[j]<.55:
            vc,rc=(12,5.25) if max(size)<.040 or fine else (10,4.5)
            pack,rem=parameters(vertices,lo,hi,n,vc,rc)
            if rem+pack.tail<(.16 if not fine else .5):
                B,E=polynomial(vertices,lo,hi,n,pack,rem)
                patches.append([key,rem,pack.tail,float(E.max()),n,vc,rc])
                store(key,"model",len(patches)-1)
                subpoly(B,E,lo,hi,live,key+"m",0)
                return
        store(key,"split",j)
        for bit,(l,h) in enumerate(split_box(lo,hi,j)):root(l,h,live,key+str(bit))
    root(np.zeros(d),np.ones(d),[0,1],"")
    ans=dict(section=section,vertices=z["simplices"][cell],cell=cell,threshold=threshold,
             records=data,patches=patches,tally=dict(counter),seconds=perf_counter()-start)
    path=OUT/f"n{n}_{threshold}"/f"{section:03d}_{cell:03d}.json.gz";path.parent.mkdir(exist_ok=True)
    path.write_bytes(gzip.compress(json.dumps(ans,separators=(",",":")).encode()))
    print(section,cell,dict(counter),len(patches),round(ans["seconds"],3),flush=True)
    return ans


if __name__=="__main__":
    p=ArgumentParser();p.add_argument("sections",type=int,nargs="+");p.add_argument("--threshold",default=13,type=int)
    p.add_argument("--n",default=10,type=int);p.add_argument("--depth",default=14,type=int);p.add_argument("--fine",action="store_true")
    p.add_argument("--cell",type=int);a=p.parse_args()
    dd=json.loads((OUT/f"domain_{a.threshold}.json").read_text())
    for i in a.sections:
        for c in range(len(dd[i]["simplices"])):
            if a.cell is None or c==a.cell:solve(i,c,a.threshold,a.n,a.depth,a.fine)

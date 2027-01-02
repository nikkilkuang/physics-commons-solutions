"""Evaluate the directional second derivatives in the accepted mirror rectangles."""
from argparse import ArgumentParser
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb, factorial
import json

from flint import arb,ctx
import numpy as np

from ambient import bounds
from certify import PI,X4,X5
from check_hermitian_samples import signed_sum
from check_three_directions import kernels_at
from critical_three_cover import read
from hermitian_local_cover import OUT,name
from hermitian_local_space import model
from tail_bounds import split_upper


def powers(exponents,variables,direction,order):
    s=arb(0)
    for counts in product(range(order+1),repeat=len(variables)):
        if sum(counts)!=order or any(n>k for n,k in zip(counts,exponents)):continue
        z=arb(factorial(order))
        for k,t,v,n in zip(exponents,variables,direction,counts):
            z*=comb(k,n)*int(v)**n*t**(k-n)
        s+=z
    return s


def interval_norm(chart,slot,row,l,h,v):
    label,weights,si,mi,scale,_=row
    x=[arb(a).union(arb(b)) for a,b in zip(l,h)]
    exps={s:sum(int(n)*z for n,z in zip(s,x)).exp()*scale for s,p in chart.active[slot]}
    full = len(v) == 4
    shear = v[chart.n:] if full else v
    scale = v[:chart.n] if full else [0]*chart.n
    pol={(p,d):powers(p,x[chart.n:],shear,d) for _,p in chart.active[slot] for d in range(3)}
    def row_derivatives(s,p):
        rate = sum(int(a)*int(b) for a,b in zip(s,scale,strict=True))
        return [bounds(exps[s]*sum(comb(d,j)*rate**(d-j)*pol[p,j] for j in range(d+1)))
                for d in range(3)]
    E=np.array([row_derivatives(s,p) for s,p in chart.active[slot]])
    pos=np.maximum(0.,label);neg=np.maximum(0.,-label)
    lo=pos@E[...,0]-neg@E[...,1];hi=pos@E[...,1]-neg@E[...,0]
    gross=(pos+neg)@np.max(abs(E),axis=-1)
    assert len(E)<128 and np.all(gross<1.e15)
    eps=gross*2.**-43+2.**-800
    return np.nextafter(lo-eps,-np.inf),np.nextafter(hi+eps,np.inf)


def check_box(c,l,h,v,source,vc,rc):
    total=arb(0);mass=[arb(0),arb(0)]
    for s,row in enumerate(source):
        lo,hi=interval_norm(c,s,row,l,h,v);wt=row[1];p=1+s//2
        if np.any(lo[:,0]<.125):return None
        _,ex=np.frexp(lo[:,0]);ex=ex-1
        mass[p-1]+=sum(int(wt[ex==k].sum())*arb(2)**(-3*int(k)) for k in np.unique(ex))
        small=np.maximum(0.,np.maximum(lo[:,1],-hi[:,1]));large=np.maximum(-lo[:,1],hi[:,1])
        a=np.maximum(0.,np.nextafter(small*small,-np.inf));b=np.nextafter(large*large,np.inf)
        terms=[(0,-.25 if s else 1.),(1,1. if s else -.25)] if p==1 else [(s,1.)]
        for k,scale in terms:
            near,_=kernels_at(k,hi[:,0]);_,far=kernels_at(k,lo[:,0])
            first=signed_sum((lo[:,2],hi[:,2]),near[:,0],far[:,0],wt)
            second=signed_sum((a,b),near[:,1],far[:,1],wt)
            total+=scale*(arb(second[0]).union(arb(second[1]))-arb(first[0]).union(arb(first[1])))/(X4*X5)
    V,P=split_upper(*mass,vc,rc)
    M=max(arb(1),((arb(h[0])-arb(l[1]))/2).exp().upper(),arb(int(max(c.ranks[:-1])))/2)
    error=float(sum(abs(v)))**2*M**2*(25*(PI*(vc+1)+1)*V/2+250*P)/(X4*X5)
    return total+arb(0,error.upper())


def rectangle(rows, key, chart):
    parent = key
    while parent and rows[parent[:-1]][0] not in ("contract","direct"):
        parent = parent[:-1]
    assert parent
    method, args = rows[parent[:-1]]
    assert parent[-1] == ("c" if method == "contract" else "d")
    lo, hi = map(np.array, args)
    for bit in key[len(parent):]:
        assert rows[parent][0] == "direct_split" and bit in "01"
        lo, hi = chart.split(lo, hi)[int(bit)]
        parent += bit
    return lo, hi


def run(families):
    ctx.prec=160;records=[]
    for mode in ('models','bernstein'):
        for i in families:
            for f in sorted((OUT/mode).glob(f'chart_{i:02d}_*/*.json.gz')):
                z=read(f)
                if 'mirror' not in z['tally']:continue
                rows={k:(t,s) for k,t,*s in z['records']};j=z['j'];c=model(i,j)
                for k,(kind,s) in rows.items():
                    if kind!='mirror':continue
                    original=rectangle(rows,k,c)
                    l,h,V=c.mirror_hull(*original,s[0]);assert len(V)==1
                    vc,rc=13.,5.75
                    low,_=c.lower_metrics(l,h);pkt=c.packet((l+h)/2,False,rc,vc,lower_pair=low)
                    cells=[];stack=[('',l,h)]
                    while stack:
                        key,a,b=stack.pop();res=check_box(c,a,b,V[0],pkt,vc,rc)
                        if res is not None and (res>0 or res<0):
                            cells.append([key,*map(float,bounds(res))]);continue
                        assert len(key)<16,(f,k,key,res)
                        for bit,(aa,bb) in enumerate(c.split(a,b)):stack.append((key+str(bit),aa,bb))
                    lowv=min(r[1] for r in cells);highv=max(r[2] for r in cells);assert highv<0 or lowv>0
                    rec=dict(mode=mode,family=i,chart=j,patch=z['head'],key=k,mirror=s[0],direction=V[0].tolist(),
                             interval=[lowv,highv],cells=cells)
                    records.append(rec);print(mode,i,j,z['head'],k,len(cells),lowv,highv,flush=True)
    path=OUT/('mirror_check_'+''.join(map(str,families))+'.json')
    path.write_text(json.dumps(records,separators=(',',':'))+'\n')


if __name__=='__main__':
    p=ArgumentParser();p.add_argument('families',type=int,nargs='+');a=p.parse_args()
    run(a.families)

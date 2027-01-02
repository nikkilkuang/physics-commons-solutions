"""Search the possible large-area section of a competing global minimizer's compact domain."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path
from time import perf_counter

import numpy as np
from numba import njit

from least_plane_fibre import EPS,SHORT,scales,solve_mask,table,test_rows
from plane_phase_cover import ar,binary_table,bound_node,phase_test
from flag_center_bounds import centers,shape_limits


@njit(cache=True)
def cover(lo0,hi0,Alo,Ahi,v,t3,t4,t5,ends,caps,bmax,tabs8,tabs16,tabs32,tabs64,ref,limits,marks,ix,depth,cap):
    counts=np.zeros(20,np.int64);nodes=edges=deep=0
    dim=np.array([2.,2.,1.3,1.,1.2,1.7,.95])
    D=np.array([1/Ahi**2-EPS,1/Alo**2+EPS])
    unused=np.zeros((1,2,1),np.uint64);dummy=np.zeros((1,3))
    stack=[(lo0,hi0,0)]
    while stack:
        lo,hi,n=stack.pop();nodes+=1;deep=max(deep,n)
        rank4_floor=max(SHORT,(4/9)*Alo**4-EPS)
        r=bound_node(lo[:5],hi[:5],v[:13],t3,t4,t5,Alo,D,rank4_floor-EPS,ends,caps,bmax,True,unused,dummy)
        if r:
            counts[r]+=1;continue
        r,P,q,st,lens,d=scales(lo,hi,Alo,Ahi,v)
        if r:
            counts[8]+=1;continue
        bad=False
        for a in d:
            if phase_test(a[:13],t3) or phase_test(a[:13],t4) or phase_test(a[:13],t5):
                bad=True;break
        if bad:
            counts[9]+=1;continue
        widths=(hi-lo)*dim;w=widths.max()
        if w<=.136:
            mesh=8 if w>.055 else 16 if w>.023 or tabs32.shape[1]==2 else 32 if w>.009 or tabs64.shape[1]==2 else 64
            grid=tabs8 if mesh==8 else tabs16 if mesh==16 else tabs32 if mesh==32 else tabs64
            allowed=shape_limits(lo,hi,Alo,Ahi,P,ref,limits)[ix]
            use=allowed>0
            z,cost=solve_mask(lo,hi,Alo,Ahi,v,mesh,grid,P,q,st,lens,d,w<.070,120000,marks[use],allowed[use])
            edges+=cost
            if z:
                counts[z+5]+=1;continue
        if n>=depth or nodes>=cap:
            counts[-1]+=1
            return counts,nodes,edges,deep,lo,hi
        j=np.argmax(widths);mid=(lo[j]+hi[j])/2
        l=lo.copy();l[j]=mid;h=hi.copy();h[j]=mid
        stack.append((l,hi,n+1));stack.append((lo,h,n+1))
    return counts,nodes,edges,deep,lo0,hi0


def run(low,high,prefix,depth,cap,n):
    at=perf_counter();v,cy=test_rows()
    ends,caps,bmax=binary_table(low)
    A=ar(low);maxA=ar(high)
    assert (ar(F(9,8)))**3>ar(F(4,3))**3/A**2 and ar(F(15,16))**2>ar(F(4,3))/A**2
    assert ar(F(29,32))*maxA<ar(F(39,32)) and ar(F(37,32))**2>ar(F(4,3))
    lo=np.array([1,.75,0.,-.5,0.,29/32,0.]);hi=np.array([9/8,15/16,.5,.5,.5,37/32,.5])
    base=[lo.tolist(),hi.tolist()];ds=np.array([2.,2.,1.3,1.,1.2,1.7,.95])
    for bit in prefix:
        j=np.argmax((hi-lo)*ds);mid=(hi[j]+lo[j])/2
        if bit=='0':hi[j]=mid
        else:lo[j]=mid
    z=cover(lo,hi,float(low)-EPS,float(high)+EPS,v,cy[3],cy[4],cy[5],ends,caps,bmax,
            table(v,8),table(v,16),table(v,32) if n>=32 else np.zeros((1,2,1),np.uint64),
            table(v,64) if n>=64 else np.zeros((1,2,1),np.uint64),*centers(),depth,cap)
    cc,m,e,d,l,h=z
    return dict(low=str(low),high=str(high),prefix=prefix,base=base,counts=cc.tolist(),open=bool(cc[-1]),
                nodes=m,pairs=e,depth=d,seconds=perf_counter()-at,witness=[l.tolist(),h.tolist()] if cc[-1] else None)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--low',type=F,default=F(21,16));p.add_argument('--high',type=F,default=F(4,3))
    p.add_argument('--prefix',default='');p.add_argument('--mesh',type=int,default=16);p.add_argument('--depth',type=int,default=69)
    p.add_argument('--cap',type=int,default=60000);p.add_argument('--out',type=Path);a=p.parse_args()
    r=run(a.low,a.high,a.prefix,a.depth,a.cap,a.mesh)
    if a.out:a.out.write_text(json.dumps(r)+'\n')
    print(r)

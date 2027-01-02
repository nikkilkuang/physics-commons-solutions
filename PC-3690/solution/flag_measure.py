"""Certified Haar-volume upper bounds for the two rank-five comparison sublevels."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from math import ceil
from time import perf_counter

import numpy as np
from flint import arb
from numba import njit

from ambient import bounds
from certify import xi
from flag_residuals import DATA, SDEN, TDEN, TMIN
from flat_support import REF, STABLE
from kernel_table import down, up


C5=np.array([[min(i,j)*5-i*j for j in range(1,5)] for i in range(1,5)],dtype=np.int64)
KZ=np.array([[0]*i+list(range(p-1,0,-1))+[0]*(6-p-i) for p in range(2,6)
             for i in range(6-p)],dtype=np.int64)
HERM=[(arb(4)/3).log(),arb(2).log(),arb(4).log(),arb(8).log()]
SHIFT=62


def pos(x):
    return arb(max(arb(0),x.lower()))


def lower_distance(t):
    return pos(1-(-t).exp()).sqrt().lower() if t>0 else arb(0)


def upper_distance(t):
    if t<=0:return arb(0)
    z=1-(-t).exp()
    return min(arb(1)/2,arb(z.upper()).sqrt().upper())


def interval_weights(grid,left,right):
    """Upper integral of exp(w*t) times the admissible adjacent shear length."""
    result=np.zeros((2,right-left))
    upper=HERM[0]
    for i in range(left,right):
        for k,w in enumerate((2,3)):
            mass=arb(0)
            for j in range(64):
                a=arb(64*i+j)/(64*grid);b=arb(64*i+j+1)/(64*grid)
                if a>=upper:continue
                if b>upper:b=upper
                mass+=(arb(1)/2-lower_distance(a))*((w*b).exp()-(w*a).exp())/w
            result[k,i-left]=bounds(mass)[1]
    return result


def pair_factor(a,b,c,d):
    """Additional admissible length for the shear two places above the diagonal."""
    # u is the first adjacent shear, v the second. t=v_min+(1/2-v_min)*y.
    umin=lower_distance(a)
    small=lower_distance(c);large=upper_distance(d)
    e=(-a).exp();p=(-(a+c)).exp()
    ans=arb(0)
    for z in range(16):
        l=small+(arb(1)/2-small)*z/16
        h=large+(arb(1)/2-large)*(z+1)/16
        r0=pos(1-p-e*h*h).sqrt().lower()
        r1=pos(1-p-e*(1-l)**2).sqrt().lower()
        both=r0+r1
        # Upper bound by the two complementary arc gaps, or a single excluded arc.
        first=max(arb(0),(umin-both).upper())
        second=max(arb(0),(1-umin-both).upper())
        cap=min(arb(1), (1-2*r0).upper(), (1-2*r1).upper(), (first+second).upper())
        ans+=max(arb(0),cap)/16
    return min(1.,bounds(ans)[1])


@lru_cache(4)
def preparation(grid):
    left=-grid//2;right=int((HERM[0]*grid).upper().ceil().unique_fmpz())
    assert grid in (32,64,128,256,512)
    a=2*STABLE.log()
    for j in range(4):
        best=max(((5*a-(int(C5[k].sum())-int(C5[k,j]))*HERM[0])/int(C5[k,j])).lower() for k in range(4))
        assert best>arb(left)/grid
    flag=int((5*a*grid).lower().floor().unique_fmpz())
    ks=np.array([int((t*grid).upper().ceil().unique_fmpz()) for p,t in zip(range(2,6),HERM)
                 for i in range(6-p)])
    weights=interval_weights(grid,left,right)
    # Reuse a coarser upward bound for the conditional arc factors on fine grids.
    cg=min(grid,64)
    c0=left*cg//grid;c1=-((-right*cg)//grid)
    coarse=np.zeros((c1-c0,c1-c0))
    for i in range(c0,c1):
        for j in range(c0,c1):
            coarse[i-c0,j-c0]=pair_factor(arb(i)/cg,arb(i+1)/cg,arb(j)/cg,arb(j+1)/cg)
    indices=np.array([i*cg//grid-c0 for i in range(left,right)])
    arcs=coarse[np.ix_(indices,indices)].copy()
    bins=[];planes=[];bases=[]
    for obj in ('E3','Wilson'):
        b=[];p=[];a=[]
        for n in range(2):
            data=np.load(DATA/f'flag_envelope_{obj}_{n}.npz')
            b.append(data['binary']);p.append(data['plane']);a.append(float(data['base']))
        bins.append(b);planes.append(p);bases.append(a)
    vol=arb(1)
    for n in range(2,6):vol*=xi(arb(n))
    norm=bounds(1/(5*vol))[1]
    return left,right,flag,ks,weights,arcs,np.array(bins),np.array(planes),np.array(bases),norm


@njit(cache=True)
def integrate(first,grid,left,right,cut,herm,scales,arc,binary,plane,bases,norm):
    m=right-left
    bounds_min=np.full(2,1e40)
    total=np.zeros(3,np.int64);counts=np.zeros(4,np.int64)
    low=np.zeros(4,np.int64);low[0]=first
    C=C5
    for b in range(left,right):
        low[1]=b
        for c in range(left,right):
            low[2]=c
            for d in range(left,right):
                low[3]=d
                bad=False
                for t in range(len(herm)):
                    z=0
                    for j in range(4):z+=KZ[t,j]*low[j]
                    if z>herm[t]:bad=True;break
                if bad:continue
                ids=np.zeros(4,np.int64)
                for k in range(4):
                    q=0
                    for j in range(4):q+=C[k,j]*(low[j]+1)
                    if q<=cut:bad=True;break
                    ids[k]=-((-q*SDEN)//(5*grid))
                if bad:continue
                counts[0]+=1
                ia=(first*TDEN)//grid-int(TMIN*TDEN)
                ib=(d*TDEN)//grid-int(TMIN*TDEN)
                xs=np.full(2,-1e100)
                for o in range(2):
                    for n in range(2):
                        z=down(bases[o,n]+binary[o,n,0,ids[0],ia])
                        z=down(z+binary[o,n,1,ids[3],ib])
                        z=down(z+plane[o,n,0,ids[1]])
                        z=down(z+plane[o,n,1,ids[2]])
                        xs[o]=max(xs[o],z)
                    bounds_min[o]=min(bounds_min[o],xs[o])
                a,b1,c1,d1=first-left,b-left,c-left,d-left
                mass=up(up(scales[0,a]*scales[1,b1])*up(scales[1,c1]*scales[0,d1]))
                mass=up(up(mass*arc[a,b1])*up(arc[b1,c1]*arc[c1,d1]))
                mass=up(mass*norm)
                units=int(np.ceil(np.ldexp(mass,SHIFT)))
                for o in range(3):
                    if o==2 or xs[o]<=REF[o]:
                        counts[o+1]+=1
                        assert max(total[o],units)<2**60
                        total[o]+=units
    return total,bounds_min,counts


def run(grid,jobs):
    start=perf_counter();pre=preparation(grid);left,right=pre[:2]
    # Fork workers after constructing the read-only numerical inputs.
    with ProcessPoolExecutor(jobs) as pool:
        results=list(pool.map(row,[(i,grid) for i in range(left,right)]))
    totals=[sum(int(r[0][i]) for r in results) for i in range(3)]
    mins=np.min(np.stack([r[1] for r in results]),axis=0).tolist()
    counts=np.sum(np.stack([r[2] for r in results]),axis=0).tolist()
    record=dict(grid=grid,range=[left,right],counts=counts,units=totals,unit_power=-SHIFT,
                volume_upper=[bounds(arb(s)*arb(2)**(-SHIFT))[1] for s in totals],
                lower_values=mins,seconds=perf_counter()-start)
    (DATA/f'flag_measure_{grid}.json').write_text(json.dumps(record,indent=2)+'\n')
    return record


def row(arg):
    first,grid=arg
    return integrate(first,grid,*preparation(grid))


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--grid',type=int,default=128);ap.add_argument('--jobs',type=int,default=4)
    a=ap.parse_args();print(run(a.grid,a.jobs),flush=True)

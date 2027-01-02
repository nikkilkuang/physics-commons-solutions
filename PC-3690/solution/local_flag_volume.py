"""Directed flag integral for the geometric domain of a further third-weight minimum."""
from argparse import ArgumentParser
from pathlib import Path
import json

from flint import arb, ctx
from numba import njit
import numpy as np

from ambient import bounds
from certify import xi
from flag_measure import C5,HERM,KZ,interval_weights,pair_factor

OUT=Path(__file__).resolve().parent/'data/local_frames'
SCALE=2**46


def ceiling(x):
    return int(x.upper().ceil().unique_fmpz())


def floor(x):
    return int(x.lower().floor().unique_fmpz())


def parameters(grid,smaller):
    q=arb(73)/64
    maxq=(arb(199)/100).sqrt() if smaller else arb(14523)/10000
    floors=[q.log(),2*(arb(17)/16).log(),2*(arb(17)/16).log(),q.log()]
    bottom=[]
    for i in range(4):
        bottom.append(max(((5*floors[k]-(int(C5[k].sum())-int(C5[k,i]))*HERM[0])/int(C5[k,i])).lower()
                          for k in range(4)))
    left=min(floor(z*grid) for z in bottom);right=ceiling(HERM[0]*grid)
    assert right-left<1024
    # Each row is integer coeff*d <= constant. Rounding out expands all cells.
    A=[];b=[]
    for row,ub in zip(KZ,[HERM[p-2] for p in range(2,6) for _ in range(6-p)]):
        assert row[4]==0
        A.append(row[:4]);b.append(ceiling(ub*grid))
    for row,lb in zip(C5,floors):
        A.append(-row);b.append(int(row.sum())-floor(lb*(5*grid))-1)
    A.append(C5[0]);b.append(ceiling(maxq.log()*(5*grid)))
    if smaller:
        # s1 <= s4 because 1/p5 is a dual squared length.
        row=C5[0]-C5[3];A.append(row);b.append(-int(np.minimum(row,0).sum()))
    return left,right,np.array(A,np.int64),np.array(b,np.int64)


def data(grid,cgrid,smaller):
    left,right,A,b=parameters(grid,smaller)
    weights=interval_weights(grid,left,right)
    lo=left*cgrid//grid
    hi=-((-right*cgrid)//grid)
    coarse=np.empty((hi-lo,hi-lo))
    for i in range(lo,hi):
        for j in range(lo,hi):
            coarse[i-lo,j-lo]=pair_factor(arb(i)/cgrid,arb(i+1)/cgrid,arb(j)/cgrid,arb(j+1)/cgrid)
    ids=np.arange(left,right)*cgrid//grid-lo
    arc=coarse[np.ix_(ids,ids)]
    # Multiplication before rounding uses Arb; the exact prefix sums can then be differenced.
    entries=np.array([[ceiling(arb(w)*arb(float(a))*SCALE) for w,a in zip(weights[0],row)] for row in arc],np.int64)
    assert entries.max()*len(entries)<2**50
    prefix=np.c_[np.zeros(len(arc),np.int64),np.cumsum(entries,axis=1)]
    vol=arb(1)
    for n in range(2,6):vol*=xi(arb(n))
    return left,right,A,b,weights,arc,prefix,bounds(1/(5*vol))[1]


@njit(cache=True)
def part(x,L,U,mat,rhs,weight,arc,prefix,norm):
    px=x-L
    tot=0;cells=0;rounds=0
    for y in range(L,U):
        py=y-L
        for z in range(L,U):
            pz=z-L;low=L;high=U-1
            for row in range(len(rhs)):
                m=mat[row];d=m[3];b=rhs[row]-m[0]*x-m[1]*y-m[2]*z
                if d>0:high=min(high,b//d)
                elif d<0:low=max(low,-((-b)//d))
                elif b<0:high=low-1
                if high<low:break
            if low>high:continue
            count=prefix[pz,high+1-L]-prefix[pz,low-L]
            val=weight[0,px]*weight[1,py]*weight[1,pz]*arc[px,py]*arc[py,pz]*norm*(count/SCALE)
            # All seven factors are nonnegative upper endpoints.
            scaled=int(np.ceil(val*(1+2.0**-44)*2.0**60))+1
            assert 0<scaled<2**58 and tot<2**61
            tot+=scaled; cells+=high+1-low; rounds+=1
    return tot,cells,rounds


def run(grid,cgrid):
    assert grid%cgrid==0
    results=[]
    for smaller in [False,True]:
        L,U,A,b,W,A2,P,N=data(grid,cgrid,smaller)
        totals=[part(x,L,U,A,b,W,A2,P,N) for x in range(L,U)]
        mass,cells,ranges=[sum(g) for g in zip(*totals)]
        scaled=mass*(2 if smaller else 1)
        result=dict(shorter_side=smaller,grid=grid,arc_grid=cgrid,domain=[L,U],mass_units=mass,
                    power=-60,interval_cells=cells,last_gap_ranges=ranges,probability_upper=bounds(arb(scaled)/2**60)[1])
        print(result,flush=True);results.append(result)
    OUT.mkdir(exist_ok=True)
    (OUT/f'volume_{grid}_{cgrid}.json').write_text(json.dumps(results,indent=2)+'\n')


if __name__=='__main__':
    p=ArgumentParser();p.add_argument('--grid',type=int,default=128);p.add_argument('--arc-grid',type=int,default=64)
    a=p.parse_args();ctx.prec=170;run(a.grid,a.arc_grid)

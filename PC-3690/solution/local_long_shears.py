"""Haar integral for the remaining third-weight candidates, including the three long shears."""
from argparse import ArgumentParser
from math import isqrt
from pathlib import Path
import json

from flint import arb, ctx
from numba import njit
import numpy as np

from ambient import bounds
from check_local_flag_volume import C, D, arcs, down, times, up, weights
from flag_measure import interval_weights, pair_factor

OUT = Path(__file__).resolve().parent / 'data' / 'local_frames'
UNIT = 1 << 20


def ceil_product(x, y):
    # All inputs represent nonnegative upper endpoints on the scale UNIT.
    assert x.max() * int(y.max()) < 2**62
    return (x * y + UNIT - 1) // UNIT


def covering(t, direct):
    """Upper bound for the squared covering radius with first pivot one."""
    s = (-t).exp()
    h = arb(0) if t <= 0 else (1 - s).sqrt().lower()
    if not direct:
        w = h * (1 - h)
        return (1 + (s - w)**2 / s) / 4
    # In the reduced middle parallelogram the triangle has vertices
    # 0,(1,0),(u,sqrt(s)). The two nontrivial squared sides are
    # anti-correlated. Cover u in 64 directed intervals, keeping that dependence.
    upper = arb(0)
    for k in range(64):
        l = h + (arb(1)/2 - h) * k / 64
        r = h + (arb(1)/2 - h) * (k+1) / 64
        candidate = (s + r*r) * (1 + (1-l)**2/s) / 4
        upper = max(upper, candidate.upper())
    return upper


def factors(L, U, g, direct):
    cells = [arb(i) / g for i in range(L, U)]
    e = np.array([up(UNIT * (-t).exp()) for t in cells], dtype=np.int64)
    cover = np.array([up(UNIT * covering(t, direct)) for t in cells], dtype=np.int64)
    pair = ceil_product(e[:,None],e[None,:])
    triple = ceil_product(pair[:,:,None],e[None,None,:])
    quadruple = ceil_product(triple[:,:,:,None],e[None,None,None,:])
    first_pair = ceil_product(e[:,None],cover[None,:])
    last_pair = ceil_product(pair[:,:,None],cover[None,None,:])
    two = first_pair[:,:,None] + triple
    three = np.minimum(first_pair[:,:,None]+(triple+3)//4, (e[:,None,None]+3)//4 + last_pair)
    three = three[:,:,:,None]+quadruple
    # UNIT - 2*floor(sqrt(UNIT*(UNIT-m))) bounds the allowed arc length.
    arc = np.array([max(0,UNIT-2*isqrt(UNIT*(UNIT-m))) for m in range(UNIT+1)],
                   dtype=np.int64)
    return arc[np.minimum(two,UNIT)], arc[np.minimum(three,UNIT)]


def setup(grid, arc_grid, long_grid, inverse, primary):
    assert grid % arc_grid == grid % long_grid == 0
    q, dual = arb(73)/64, arb(37)/32
    if inverse:
        q, dual = dual, q
    area2=(arb(17)/16)**2
    floors=[q,area2,area2,dual]
    h=[(arb(4)/3).log(),arb(2).log(),arb(4).log(),arb(8).log()]
    bot=[max((5*floors[k].log()-(sum(map(int,C[k]))-int(C[k,j]))*h[0]).lower()/int(C[k,j])
             for k in range(4)) for j in range(4)]
    L,U=min(down(x*grid) for x in bot),up(h[0]*grid)
    def coarse(g):
        return L*g//grid,-((-U*g)//grid)
    lo,hi=coarse(arc_grid)
    if primary:
        w=interval_weights(grid,L,U)
        w=np.array([[up(arb(float(z))*grid*D) for z in row] for row in w],np.int64).T.copy()
        a=np.array([[up(arb(float(pair_factor(arb(i)/arc_grid,arb(i+1)/arc_grid,
                                                arb(j)/arc_grid,arb(j+1)/arc_grid)))*D)
                     for j in range(lo,hi)] for i in range(lo,hi)],np.int64)
    else:
        w=np.array([weights(i,grid) for i in range(L,U)],np.int64)
        a=np.array([[arcs(i,j,arc_grid) for j in range(lo,hi)] for i in range(lo,hi)],np.int64)
    ix=np.arange(L,U)*arc_grid//grid-lo
    arc=a[np.ix_(ix,ix)]
    start,end=coarse(long_grid)
    local=np.arange(L,U)*long_grid//grid-start
    f3,f4=factors(start,end,long_grid,direct=not primary)
    assert np.all(w>=0) and w.max()<=D and np.all(arc>=0) and arc.max()<=D
    assert np.all((f3>=0)&(f3<=UNIT)) and np.all((f4>=0)&(f4<=UNIT))
    assert (U-L)**4*D<2**63 and (U-L)*D**2+D<2**63
    cuts=np.array([down(x.log()*5*grid) for x in floors],np.int64)
    qcap=up((arb(14523)/10000).log()*5*grid)
    return L,U,w,arc,local,f3*(D//UNIT),f4*(D//UNIT),cuts,qcap,np.array([up(z*grid) for z in h])


@njit(cache=True)
def sum_cells(L,U,w,arc,local,f3,f4,cuts,qcap,herm):
    width=U-L
    S=np.zeros((width,width+1),np.int64)
    last=np.empty(width,np.int64)
    for i in range(width):
        for j in range(width):
            S[i,j+1]=S[i,j]+times(arc[i,j],w[j,0])
    for i in range(width-1,-1,-1):
        last[i]=last[i+1] if i+1<width and local[i]==local[i+1] else i
    total=cells=0
    for a in range(L,U):
        ac=local[a-L]
        for b in range(L,U):
            if max(a,b)>herm[0] or 2*a+b>herm[1]:
                continue
            bc=local[b-L]
            w12=times(times(w[a-L,0], w[b-L,1]), arc[a-L,b-L])
            for c in range(L,U):
                if c>herm[0] or 2*b+c>herm[1] or 3*a+2*b+c>herm[2]:
                    continue
                high=min(U-1,herm[0],herm[1]-2*c,herm[2]-3*b-2*c,herm[3]-4*a-3*b-2*c,
                         qcap-4*a-3*b-2*c)
                low=L
                for k in range(4):
                    rhs=cuts[k]+1-C[k].sum()-C[k,0]*a-C[k,1]*b-C[k,2]*c
                    low=max(low,-((-rhs)//C[k,3]))
                if low>high:
                    continue
                cells+=high-low+1
                cc=local[c-L]
                w123=times(times(times(w12,w[c-L,1]),arc[b-L,c-L]),f3[ac,bc,cc])
                start=low-L
                while start<=high-L:
                    end=min(high-L,last[start])
                    dc=local[start]
                    tail=S[c-L,end+1]-S[c-L,start]
                    long=times(f3[bc,cc,dc],f4[ac,bc,cc,dc])
                    total+=times(w123,times(tail,long))
                    start=end+1
    return total,cells


@njit(cache=True)
def direct_cells(L,U,w,arc,local,f3,f4,cuts,qcap,herm):
    # Loop through each accepted final gap index. Use the explicit four
    # prefix rows in place of the generic linear-inequality contraction.
    total=cells=0
    for x in range(L,U):
        for y in range(L,U):
            if max(x,y)>herm[0] or 2*x+y>herm[1]:
                continue
            for z in range(L,U):
                heads=(4*x+3*y+2*z,3*x+6*y+4*z,2*x+4*y+6*z,x+2*y+3*z)
                if z>herm[0] or 2*y+z>herm[1] or 3*x+2*y+z>herm[2]:
                    continue
                low=max(L,cuts[0]-9-heads[0],
                        -((heads[1]+14-cuts[1])//2),-((heads[2]+14-cuts[2])//3),
                        -((heads[3]+9-cuts[3])//4))
                high=min(U-1,qcap-heads[0],herm[0],herm[1]-2*z,herm[2]-3*y-2*z,
                         herm[3]-4*x-3*y-2*z)
                if high<low:
                    continue
                cells+=high-low+1
                a,b,c=x-L,y-L,z-L
                ac,bc,cc=local[a],local[b],local[c]
                v=times(times(w[a,0],w[b,1]),times(w[c,1],arc[a,b]))
                v=times(v,times(arc[b,c],f3[ac,bc,cc]))
                for d in range(low-L,high-L+1):
                    dc=local[d]
                    tail=times(w[d,0],arc[c,d])
                    tail=times(tail,times(f3[bc,cc,dc],f4[ac,bc,cc,dc]))
                    total+=times(v,tail)
    return total,cells


def run(args):
    ctx.prec=166
    p=args.mode=='circumcenter'
    data=setup(args.grid,args.arc_grid,args.long_grid,args.inverse,p)
    total,cells=(sum_cells if p else direct_cells)(*data)
    v=arb(1)
    for n in range(2,6):
        x=arb(n)/2
        v*=x.gamma()*arb(n).zeta()/arb.pi()**x
    upper=bounds(arb(total)/(D*args.grid**4*5*v))[1]
    result=dict(options=vars(args),domain=data[:2],cells=cells,units=total,scale=D,upper=upper)
    path=OUT/('long_%s_%d_%d_%d_%d.json'%(args.mode,args.grid,args.arc_grid,args.long_grid,args.inverse))
    path.write_text(json.dumps(result,indent=2)+'\n')
    print(result,flush=True)


if __name__=='__main__':
    ap=ArgumentParser()
    ap.add_argument('mode',choices=('circumcenter','sides'))
    ap.add_argument('--grid',type=int,default=512)
    ap.add_argument('--arc-grid',type=int,default=128)
    ap.add_argument('--long-grid',type=int,default=64)
    ap.add_argument('--inverse',action='store_true')
    run(ap.parse_args())

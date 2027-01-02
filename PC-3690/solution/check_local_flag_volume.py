"""Independently integrate an outer domain for an extra third-weight minimum."""
from argparse import ArgumentParser
import json
from pathlib import Path

from flint import arb, ctx
from numba import njit
import numpy as np

from ambient import bounds

D = 1 << 24
C = np.array([[4, 3, 2, 1], [3, 6, 4, 2], [2, 4, 6, 3], [1, 2, 3, 4]], dtype=np.int64)


def down(x):
    return int(x.lower().floor().unique_fmpz())


def up(x):
    return int(x.upper().ceil().unique_fmpz())


def pos(x):
    return max(arb(0), x)


def adjacent_range(t):
    if t <= 0:
        return arb(0), arb(0)
    x = (1-(-t).exp()).sqrt()
    return max(arb(0), x.lower()), min(arb(1)/2, x.upper())


def weights(i, grid):
    areas = [arb(0), arb(0)]
    end = (arb(4)/3).log()
    for j in range(48):
        a = arb(48*i+j)/(48*grid)
        b = min(arb(48*i+j+1)/(48*grid), end.upper())
        if a >= b:
            continue
        available = arb(1)/2 - adjacent_range(a)[0]
        for k, w in enumerate([2, 3]):
            areas[k] += available*((w*b).exp()-(w*a).exp())/w
    return [up(x*grid*D) for x in areas]


def arcs(i, j, g):
    t, u, high = arb(i)/g, arb(j)/g, arb(j+1)/g
    h = adjacent_range(t)[0]
    vmin, vmax = adjacent_range(u)[0], adjacent_range(high)[1]
    ratio, end = (-t).exp(), (-(t+u)).exp()
    total = arb(0)
    for k in range(32):
        a = vmin + (arb(1)/2-vmin)*k/32
        b = vmax + (arb(1)/2-vmax)*(k+1)/32
        r = pos((1-end-ratio*b*b).lower()).sqrt().lower()
        s = pos((1-end-ratio*(1-a)**2).lower()).sqrt().lower()
        available = min((1-2*r).upper(), (1-2*s).upper(),
                        pos((h-r-s).upper())+pos((1-h-r-s).upper()))
        total += pos(available.upper())
    return min(D, up(D*total/32))


@njit(cache=True)
def times(a, b):
    return (a*b+D-1)//D


@njit(cache=True)
def integrate(L, U, w, arc, cuts, qcap, herm):
    # Store upper sums of the exact entire last-coordinate ranges.
    n = U-L
    S = np.zeros((n, n+1), np.int64)
    for i in range(n):
        for j in range(n):
            S[i,j+1] = S[i,j] + times(arc[i,j], w[j,0])
    cells = 0
    atoms = 0
    for a in range(L, U):
        for b in range(L, U):
            if max(a,b)>herm[0] or 2*a+b>herm[1]:
                continue
            first = times(times(w[a-L,0],w[b-L,1]), arc[a-L,b-L])
            for c in range(L,U):
                if c>herm[0] or 2*b+c>herm[1] or 3*a+2*b+c>herm[2]:
                    continue
                hi = min(U-1, herm[0], herm[1]-2*c, herm[2]-3*b-2*c,
                         herm[3]-4*a-3*b-2*c, qcap-(4*a+3*b+2*c))
                lo = L
                for k in range(4):
                    head = C[k,0]*a+C[k,1]*b+C[k,2]*c
                    rhs = cuts[k]+1-C[k].sum()-head
                    lo = max(lo,-((-rhs)//C[k,3]))
                if hi < lo:
                    continue
                count = S[c-L,hi+1-L]-S[c-L,lo-L]
                weight = times(times(first,w[c-L,1]),arc[b-L,c-L])
                atoms += times(weight,count)
                cells += hi-lo+1
    return atoms, cells


def run(grid, coarse):
    assert grid%coarse==0
    floor = [arb(73)/64,(arb(17)/16)**2,(arb(17)/16)**2,arb(73)/64]
    logs = [(arb(4)/3).log(),arb(2).log(),arb(4).log(),arb(8).log()]
    # At each row keep the most restrictive prefix lower inequality.
    bot = [max((5*floor[k].log()-(sum(map(int,C[k]))-int(C[k,j]))*logs[0]).lower()/int(C[k,j])
               for k in range(4)) for j in range(4)]
    L, U = min(down(x*grid) for x in bot), up(logs[0]*grid)
    w = np.array([weights(i,grid) for i in range(L,U)],dtype=np.int64)
    left, right = L*coarse//grid, -((-U*coarse)//grid)
    raw = np.array([[arcs(i,j,coarse) for j in range(left,right)] for i in range(left,right)],dtype=np.int64)
    ix = np.arange(L,U)*coarse//grid-left
    arc = raw[np.ix_(ix,ix)]
    assert np.all(w>=0) and int(w.max())<=D and np.all(arc>=0) and int(arc.max())<=D
    assert (U-L)**4*D<2**63 and (U-L)*D**2+D<2**63
    caps=np.array([down(x.log()*5*grid) for x in floor],np.int64)
    qcap=up((arb(14523)/10000).log()*5*grid)
    H=np.array([up(x*grid) for x in logs],dtype=np.int64)
    total,cells=integrate(L,U,w,arc,caps,qcap,H)
    volume=arb(1)
    for k in range(2,6):
        t=arb(k)/2
        volume*=t.gamma()*arb(k).zeta()/arb.pi()**t
    mass=arb(total)/(D*grid**4*5*volume)
    result=dict(grid=grid,coarse=coarse,domain=[L,U],atoms=total,scale=D,
                accepted_cells=cells,total_measure=bounds(volume),upper=bounds(mass)[1])
    path=Path(__file__).resolve().parent/'data/local_frames'/f'volume_integer_{grid}_{coarse}.json'
    path.write_text(json.dumps(result,indent=2)+'\n')
    print(result,flush=True)


if __name__ == '__main__':
    ap=ArgumentParser()
    ap.add_argument('--grid',type=int,default=512)
    ap.add_argument('--coarse',type=int,default=128)
    z=ap.parse_args()
    ctx.prec=164
    run(z.grid,z.coarse)

"""Enclose the change of a marked exterior eigenvalue at fixed paired shape."""
from fractions import Fraction
from functools import lru_cache

from flint import arb, ctx
from matrix_sector import Support, outer
from verify_spectral import A


def nonnegative(interval):
    return max(arb(0), interval.lower()).union(max(arb(0), interval.upper()))


def rectangles(p, low, high, count=240, parts=12):
    """Rectangle enclosures for pure spectral pairs (y,y'), before shell averaging."""
    n = 5-p
    a, b = A(Fraction(str(low))), A(Fraction(str(high)))
    h = (4*b/5).sqrt()
    cap = (p*n*b/5).sqrt()
    z0, z1 = outer(-cap)[0], outer(cap)[1]
    cm = ((h.sinh()-h)/2).upper()
    global_c = (-cm).union(cm)
    grid = [z0+(z1-z0)*i/count for i in range(count+1)]
    boxes = []
    for l, u in zip(grid, grid[1:]):
        x = A(l).union(A(u))
        mu = -x/n
        mean = x/p
        baseline = 2*(p*mean.cosh()+n*mu.cosh()-5)
        if baseline > b:
            continue
        slack = nonnegative(a.union(b)-baseline)
        y = x.exp()
        rates = []
        for j in range(parts if p==2 else 1):
            share = (arb(j)/parts).union(arb(j+1)/parts) if p==2 else arb(0)
            delta = 1+share*slack/(4*mean.cosh()) if p==2 else arb(1)
            rest = (1-share)*slack
            deviation = ((n-1)*rest.upper()/n).sqrt().upper()
            left = max(-h.upper(), (mu.lower()-deviation).lower())
            right = min(h.upper(), (mu.upper()+deviation).upper())
            if left > right:
                continue
            curvature = left.tanh().union(right.tanh())
            center = (2*(p*mean.sinh()*delta+n*mu.sinh())+curvature*rest)/5
            if not global_c.overlaps(center):
                continue
            center = center.intersection(global_c)
            v = y*(2*p*mean.sinh()*delta-p*center)
            rates.append(v)
        if rates:
            vl = min(t.lower() for t in rates)
            vh = max(t.upper() for t in rates)
            il, ih = outer(y)
            jl, jh = outer(vl.union(vh))
            boxes.append((il,ih,jl,jh))
    return boxes


def proposal_knots(support):
    """Breaks of the two affine envelopes, used only to select a proposal grid."""
    from math import inf
    knots = set()
    for sign, pairs in zip((1,-1),support.lines):
        lines = sorted((float(sign*m),float(sign*b)) for m,b in pairs)
        active = []
        for m,b in lines:
            start = -inf
            while active:
                n,c,v = active[-1]
                start = (c-b)/(m-n)
                if start > v:
                    break
                active.pop()
            active.append((m,b,start if active else -inf))
        for (m,b,v),(n,c,t) in zip(active,active[1:]):
            if n-m > .035 and float(support.lo) < t < float(support.hi):
                knots.add(t)
    return sorted(knots)


@lru_cache(32)
def conditioned(low, high):
    with ctx.workprec(max(136,ctx.prec)):
        result = []
        for p in (1,2):
            boxes = rectangles(p,low,high)
            points = {(y,v) for l,h,a,b in boxes for y in (l,h) for v in (a,b)}
            result.append(Support(sorted(points)))
        return [result[0],result[0],result[1],result[1]]


if __name__ == '__main__':
    import numpy as np
    from itertools import combinations
    from time import perf_counter
    from scipy.optimize import brentq
    rng = np.random.default_rng(369040)
    for band in [(.7,.72),(.82,1.04)]:
        start=perf_counter()
        Q=conditioned(*band)
        print(band,[(float(z.lo),float(z.hi),len(z.lines[0])) for z in Q[::2]],perf_counter()-start)
        worst=1.
        for j in range(300):
            u=rng.normal(size=5);u-=u.mean();u/=np.linalg.norm(u)
            target=rng.uniform(*band)
            t=brentq(lambda t:4*np.sum(np.sinh(t*u/2)**2)-target,0,2.5)
            x=t*u;C=2*np.sinh(x).mean()
            for p in (1,2):
                comb=list(combinations(range(5),p));ids=np.array(comb)
                y=np.exp(x[ids].sum(axis=1));v=y*(2*np.sinh(x[ids]).sum(axis=1)-p*C)
                l,h=Q[2*(p-1)].bounds(y)
                worst=min(worst,min(v-l),min(h-v))
        print('minimum sampled slack',worst)
        assert worst>0

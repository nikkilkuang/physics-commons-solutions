"""Count degree-constrained unlabeled graphs independently by Burnside's lemma."""
from collections import Counter
from functools import lru_cache
from fractions import Fraction
from math import comb, factorial, gcd
import argparse
import json
from pathlib import Path


def partitions(n, largest=None):
    if n == 0:
        yield ()
        return
    for first in range(min(n, largest or n),0,-1):
        for tail in partitions(n-first,first):
            yield (first,)+tail


def fixed_counts(mindeg,maxdeg=4,bits_per_degree=0,multigraph=False,degree_weights=None,
                 vertex_factors=None):
    def ways(orbits,k):
        if multigraph:
            return comb(orbits+k-1,k) if orbits else int(k==0)
        return comb(orbits,k)

    @lru_cache(maxsize=None)
    def fixed(state):
        if not state:
            return 1
        # A state is a sorted tuple of (cycle length, degree already used).
        length, used = state[-1]
        rest = state[:-1]
        cap = maxdeg-used
        total = 0
        # Internal orbits at cyclic distances smaller than half the cycle
        # add two neighbors per vertex. A diameter orbit adds one.
        diam_max=(cap if multigraph else min(1,cap)) if length%2==0 else 0
        ordinary=(length-1)//2
        for diameter in range(diam_max+1):
            cap_pairs=(cap-diameter)//2
            max_pairs=cap_pairs if multigraph and ordinary else min(ordinary,cap_pairs)
            for k in range(max_pairs+1):
                delta = diameter+2*k
                mult = ways(ordinary,k)
                total += mult * distribute(length,used+delta,rest,0,())
        return total

    @lru_cache(maxsize=400000)
    def distribute(length,used,rest,index,updated):
        if used==maxdeg or index==len(rest):
            if used < mindeg:
                return 0
            smaller = fixed(tuple(sorted(updated+rest[index:])))
            if vertex_factors is not None:
                smaller *= vertex_factors[used] ** length
            weight = used if degree_weights is None else degree_weights[used]
            return smaller << (bits_per_degree*length*weight)
        other, prior = rest[index]
        g = gcd(length,other)
        step, other_step = other//g, length//g
        total = 0
        largest = min((maxdeg-used)//step,(maxdeg-prior)//other_step)
        if not multigraph:
            largest=min(g,largest)
        for k in range(largest+1):
            total += ways(g,k)*distribute(
                length,used+k*step,rest,index+1,updated+((other,prior+k*other_step),))
        return total

    return fixed


def counts(n,fixed):
    total = Fraction()
    labeled = None
    for partition in partitions(n):
        centralizer = 1
        for length, mult in Counter(partition).items():
            centralizer *= length**mult * factorial(mult)
        value = fixed(tuple(sorted((length,0) for length in partition)))
        if partition == (1,)*n:
            labeled = value
        total += Fraction(value,centralizer)
    assert total.denominator == 1
    return int(total),labeled


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("last",type=int)
    parser.add_argument("--min",type=int,default=2)
    parser.add_argument("--out",type=Path)
    parser.add_argument("--by-edges",action="store_true",help="count by total degree using packed integer coefficients")
    args=parser.parse_args()
    bits = args.last*(args.last-1)//2+1 if args.by_edges else 0
    fixed=fixed_counts(args.min,bits_per_degree=bits)
    result={}
    for n in range(1,args.last+1):
        u,l=counts(n,fixed)
        if args.by_edges:
            mask = (1<<bits)-1
            degrees = [(u>>(d*bits)) & mask for d in range(4*n+1)]
            assert all(v==0 for v in degrees[1::2]) and u>>((4*n+1)*bits)==0
            result[n] = {str(m):v for m,v in enumerate(degrees[::2]) if v}
            print(n,sum(result[n].values()),flush=True)
        else:
            print(n,u,l,flush=True)
            result[n]={"unlabeled":u,"labeled":l}
        if args.out: args.out.write_text(json.dumps(result,indent=2)+"\n")

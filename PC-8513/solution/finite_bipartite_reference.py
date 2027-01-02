"""A standard-library finite audit of bipartite cores at orders seventeen to nineteen."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import permutations
import json
from math import comb, factorial, gcd, prod

from burnside import partitions
from finite_reference import DATA, analyze, biclique, comparator, components, decode, induced


RECT=DATA/'structured/rectangular-bipartite'
PAIRS=tuple((a,n-a) for n in (17,18,19) for a in range(2,n//2+1) if n-a<=2*a)
BITS=1+max(a*b for a,b in PAIRS)
MASK=(1<<BITS)-1


@cache
def cycle_divisor(lengths):
    return prod(k**c*factorial(c) for k,c in Counter(lengths).items())


@cache
def row_extensions(length, columns):
    states={(0,()):1}
    for size,deg in columns:
        g=gcd(length,size)
        per_row,per_column=size//g,length//g
        next_states=Counter()
        for (r,processed),w in states.items():
            limit=min(g,(4-r)//per_row,(4-deg)//per_column)
            for t in range(limit+1):
                updated=tuple(sorted((*processed,(size,deg+t*per_column))))
                next_states[r+t*per_row,updated]+=w*comb(g,t)
        states=next_states
    return tuple((r,cols,w) for (r,cols),w in states.items() if r>=2)


@cache
def fixed(left,columns):
    if not left:
        if any(d<2 for j,d in columns):
            return 0,0
        branch=sum(j for j,d in columns if d>=3)
        return 1,1<<(BITS*branch)
    need=sum(j*max(2-d,0) for j,d in columns)
    cap=sum(j*(4-d) for j,d in columns)
    if need>4*sum(left) or cap<2*sum(left):
        return 0,0
    edges=branches=0
    l=left[0]
    for r,cols,count in row_extensions(l,columns):
        other,marked=fixed(left[1:],cols)
        edges+=(count*other)<<(BITS*l*r)
        branches+=(count*marked)<<(BITS*l*(r>=3))
    return edges,branches


def digits(value):
    result=Counter()
    i=0
    while value:
        v=value&MASK
        if v:
            result[i]=v
        value>>=BITS
        i+=1
    return result


@cache
def inventory(a,b):
    if min(a,b)<2 or b>2*a or a>2*b:
        return Counter(),Counter()
    edge=Fraction(); branch=Fraction()
    for left in partitions(a):
        for right in partitions(b):
            den=cycle_divisor(left)*cycle_divisor(right)
            x,y=fixed(left,tuple(sorted((j,0) for j in right)))
            edge+=Fraction(x,den)
            branch+=Fraction(y,den)
    assert edge.denominator==branch.denominator==1
    edges,branches=digits(edge.numerator),digits(branch.numerator)
    assert sum(edges.values())==sum(branches.values())
    return edges,branches


def histogram(seq):
    return Counter({i:v for i,v in enumerate(seq) if v})


def companion(code,a,b,benchmark):
    g=decode(code)
    assert len(g)==a+b and all(2<=r.bit_count()<=4 for r in g)
    shore=(1<<a)-1
    assert all((row&shore)==0 if i<a else (row&~shore)==0 for i,row in enumerate(g))
    parts=[v for v in components(g) if biclique(induced(g,v))]
    assert len(parts)==1
    removed=set(parts[0])
    left=[i for i in range(a) if i not in removed]
    right=[j for j in range(a,a+b) if j not in removed]
    assert (len(left),len(right))==(a-4,b-4)
    # Identical small shores can be permuted; sorting the columns forgets the order on the other shore.
    form=min(tuple(sorted(sum(((g[j]>>v)&1)<<k for k,v in enumerate(order)) for j in right))
             for order in permutations(left))
    p,copies,_=analyze(g,benchmark)
    assert copies==1
    return form,sum(row.bit_count()>=3 for row in g),p


def audit():
    benchmark=comparator()
    results=[]
    for a,b in PAIRS:
        edges,branch=inventory(a,b)
        saved=json.loads((RECT/f'edges-{a}-{b}.json').read_bytes())
        assert edges=={int(k):v for k,v in saved['by_edges'].items()}
        total=sum(edges.values()); assert total==saved['count']
        restricted=Counter(); restricted_edges=Counter(); low={}
        area=RECT/'finite-branch-replay'
        for i in range(16):
            row=json.loads((area/f'{a}-{b}-r{i:03d}-of-016.json').read_bytes())
            assert (row['a'],row['b'],row['residue'],row['parts'])==(a,b,i,16)
            assert row['total']==sum(row['by_branches'])==sum(row['by_edges'])
            assert not any(row['by_branches'][11:])
            restricted.update(histogram(row['by_branches']))
            restricted_edges.update(histogram(row['by_edges']))
            for t in row['exceptions']:
                form,k,p=companion(t['graph6'],a,b,benchmark)
                assert k<=10 and t['multiplicity']==1 and tuple(t['coefficients'])==p and form not in low
                low[form]=p
        assert restricted=={k:v for k,v in branch.items() if k<=10}
        assert all(v<=edges[k] for k,v in restricted_edges.items())
        forms=set(); low_in_full=set(); raw=Counter(); full_edges=Counter()
        if a==6:
            # At most a+(4a-2b) vertices can have degree at least three.
            assert 5*a-2*b<=10 and restricted_edges==edges and not low
        else:
            parts=128 if a==9 else 16
            for i in range(parts):
                row=json.loads((RECT/'residues'/f'{a}-{b}-r{i:03d}-{parts:03d}.json').read_bytes())
                assert (row['a'],row['b'],row['residue'],row['parts'])==(a,b,i,parts)
                v=row['stats']; assert not row['exceptional']
                assert sum(row['by_edges'])==v.get('bounded branch count',0)+v.get('ordinary polynomials',0)+len(row['components'])
                full_edges.update(histogram(row['by_edges']))
                raw.update(v)
                for code in row['components']:
                    form,k,_=companion(code,a,b,benchmark)
                    assert form not in forms
                    forms.add(form)
                    if k<=10:
                        low_in_full.add(form)
            assert full_edges==edges
            assert low_in_full==set(low)
            assert sum(restricted.values())==raw['bounded branch count']+len(low)
        remainder_count=sum(inventory(a-4,b-4)[0].values())
        assert len(forms)==remainder_count
        results.append((a,b,total,sum(restricted.values()),len(forms)))
        print(f'{a} x {b}: {total} classes, {sum(restricted.values())} low-branch polynomial replays, {len(forms)} biclique components.',flush=True)
    print('Totals:',*(sum(r[i] for r in results) for i in (2,3,4)),flush=True)
    return results


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    audit()

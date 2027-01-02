"""Faces of the 56-vertex off-diagonal section in the five-coordinate frame."""
from functools import lru_cache
from itertools import permutations,product
from collections import Counter

import numpy as np
from index_two_survey import vertices

V=np.rint(4*vertices()).astype(np.int64)
SIGNS=np.array([(1,*s) for s in product([-1,1],repeat=4)])
FACETS=[]
for s in SIGNS:
    q=np.einsum('i,nij,j->n',s,V,s)
    assert q.min()==16
    FACETS.append(sum(1<<int(i) for i in np.flatnonzero(q==16)))
FULL=(1<<56)-1


@lru_cache(None)
def facets(face):
    tests={face&f for f in FACETS}-{0,face}
    return tuple(sorted(v for v in tests if not any(v!=w and v&w==v for w in tests)))


@lru_cache(None)
def flag_count(face):
    pieces=facets(face)
    if not pieces:
        assert face.bit_count()==1
        return 1
    return sum(flag_count(f) for f in pieces)


def actions():
    lookup={tuple(v.flat):i for i,v in enumerate(V)}
    out=[]
    for p0 in permutations(range(4)):
        p=(*p0,4)
        for s in SIGNS:
            y=V[:,p,:][:,:,p]*s[None,None,:]*s[None,:,None]
            out.append([lookup[tuple(a.flat)] for a in y])
    return np.array(out,np.int64)


def census():
    layer={FULL}
    for d in reversed(range(11)):
        print(d,len(layer),Counter(i.bit_count() for i in layer))
        layer={x for f in layer for x in facets(f)}
    print('flags',flag_count(FULL),'per reduction group',flag_count(FULL)/384)


if __name__=='__main__':
    census()

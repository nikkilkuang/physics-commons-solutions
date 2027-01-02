"""Match three-dimensional flat patches by exact integral block permutations."""
import argparse
from itertools import permutations, product
from pathlib import Path

import numpy as np
import sympy as sp

from binary_chart_maps import automorphisms
from critical_flat_cover import allrows
from critical_three_cover import OUT, key, read, write
from flat_support import integral_blocks, saturated_basis
from rational_flats import exact_model


def normalizer(row):
    form, blocks = exact_model(row)
    blocks = sorted(blocks, key=lambda pair: pair[0])
    assert [r for r, _ in blocks] == [1, 1, 1, 2]
    parts = integral_blocks([form * p for _, p in blocks])
    Gram = sum(parts, sp.zeros(5))
    basis = sp.Matrix.hstack(*(saturated_basis(Gram - m, r)
                               for m, (r, _) in zip(parts, blocks)))
    physical = basis.T * Gram * basis
    assert physical == sp.diag(*[physical[i,i] for i in range(3)], physical[3:,3:])
    K = physical[3:,3:]
    binary = automorphisms(tuple(map(tuple, K.tolist())))
    inverse = basis.inv()
    den = sp.S.One/sp.ilcm(1, *(v.q for v in inverse))
    inv = inverse/den
    assert all(t.is_Integer for t in inv)
    out = []
    for perm in permutations(range(3)):
        if any(physical[i,i] != physical[j,j] for i,j in enumerate(perm)):
            continue
        for sign, tail in product(product((-1,1), repeat=3), binary):
            signed = sp.zeros(3)
            for i,j in enumerate(perm):
                signed[j,i] = sign[i]
            U = den * basis * sp.diag(signed, tail) * inv
            if not all(v.is_Integer for v in U):
                continue
            U *= U.det()
            assert U.det() == 1
            # The new coordinate x'_i is x_{perm[i]}.
            assert all(U.T*parts[j]*U == parts[i] for i,j in enumerate(perm))
            assert U.T*parts[3]*U == parts[3]
            out.append(dict(perm=list(perm), U=U.tolist()))
            break
    return out


def box_key(lo,hi):
    return tuple(lo)+tuple(hi)


def process(i, row, out, materialize):
    indices = normalizer(row)
    name = key('flat', i, 0)
    manifest = read(out/(name+'.json.gz'))
    patches = {p:(np.array(l),np.array(h)) for p,k,*data in manifest['records']
               if k=='patch' for l,h in [data]}
    lookup = {box_key(l,h):p for p,(l,h) in patches.items()}
    assert len(lookup)==len(patches)
    linked = {}
    for p,(l,h) in patches.items():
        matches = [(lookup[q],j) for j,d in enumerate(indices)
                   if (q:=box_key(l[d['perm']],h[d['perm']])) in lookup]
        dest, j = min(matches)
        if dest != p:
            assert dest < p
            linked[p] = [dest,j]
    assert not any(dst in linked for dst,_ in linked.values())
    record = dict(i=i, name=row['id'], matrices=indices, patches=len(patches), aliases=linked)
    write(out/'symmetry'/(name+'.json.gz'),record)
    created=0
    for p,(dest,j) in linked.items():
        path=out/name/(p+'.json.gz')
        if path.exists() or not materialize:
            continue
        write(path,dict(mode='flat',i=i,j=0,head=p,format=5,floor=manifest['floor'],
                        box=[a.tolist() for a in patches[p]],alias=dict(target=dest,matrix=j),
                        roots=[[],[]],records=[[],[]],models=[],open=0,seconds=0))
        created+=1
    return name,len(indices),len(patches),len(linked),created


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('ids',nargs='*',type=int)
    p.add_argument('--out',type=Path,default=OUT)
    p.add_argument('--materialize',action='store_true')
    a=p.parse_args()
    rows=allrows()
    for i in a.ids or range(len(rows)):
        print(*process(i,rows[i],a.out,a.materialize),flush=True)

"""Identify exact quaternary quotients of the marked rank-five symmetric forms."""
import json
from itertools import permutations,product

import numpy as np
import sympy as sy
from flint import arb

from certify import all_vectors,integer_multiple,lattices
from flat_support import DATA
from lines import ball
from optimize import integer_reduce
from reduce_search import exact_vectors
from shear_rank_one import complement

OUT=DATA/'rank_one_torus'


def integer_rows(m):
    return [[int(x) for x in row] for row in m.tolist()]


def match(A,B):
    if A.det()!=B.det():return None
    table=list(exact_vectors(integer_rows(A),max(int(t) for t in B.diagonal())))
    bank={int(q):[] for q in B.diagonal()}
    for q,v in table:
        if q in bank:
            a=sy.Matrix(v);bank[q].extend((a,-a))
    def columns(v):
        i=len(v)
        if i==4:
            P=sy.Matrix.hstack(*v)
            if abs(P.det())==1 and P.T*A*P==B:return P
            return None
        for u in bank[B[i,i]]:
            if all((w.T*A*u)[0]==B[j,i] for j,w in enumerate(v)):
                found=columns(v+[u])
                if found is not None:return found
        return None
    return columns([])


def build():
    collected=[];raw=[]
    for name,L in lattices().items():
        G=integer_multiple((L.T*L).inv())
        vectors=all_vectors(G,int(min(G.diagonal())))
        q=((vectors@np.asarray(G,dtype=np.int64))*vectors).sum(axis=1)
        least=int(q.min());picked=vectors[q==least]
        for mark in picked:
            v=sy.Matrix(mark);W=sy.Matrix(complement(tuple(map(int,mark))))
            basis=v.row_join(W)
            assert abs(basis.det())==1 and (v.T*G*v)[0]==least
            U=integer_multiple(least*W.T*G*W-(W.T*G*v)*(v.T*G*W))
            change=sy.Matrix(integer_reduce(np.asarray(U,float))[1])
            assert abs(change.det())==1
            B=change.T*U*change
            for j,A in enumerate(raw):
                P=match(A,B)
                if P is not None:break
            else:
                j=len(raw);raw.append(B);P=sy.eye(4)
                collected.append(dict(raw=integer_rows(B),labels=[],marks=[]))
            ck=collected[j]
            if name not in ck['labels']:ck['labels'].append(name)
            ck['marks'].append(dict(name=name,vector=mark.tolist(),basis=integer_rows(basis),
                                    reduction=integer_rows(change),congruence=integer_rows(P),
                                    norm=least,gram=integer_rows(G)))
    OUT.mkdir(exist_ok=True)
    for i,z in enumerate(collected):
        A=raw[i]
        print(i,z['labels'],len(z['marks']),A.det(),str(A.tolist()),flush=True)
    (OUT/'shapes.json').write_text(json.dumps(collected,indent=1)+'\n')


if __name__=='__main__':build()

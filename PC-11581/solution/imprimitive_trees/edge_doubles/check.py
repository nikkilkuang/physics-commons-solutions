"""Check the marked-involution parity identity in matrices and actual double covers."""
from pathlib import Path
import random
import sys

import numpy as np

HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parents[1]),str(HERE.parent)]
from gallery import gallery
from verify import decode


def generators(action,c,x):
    n=len(action[0])
    ordinary=[]
    signed=[]
    double=[]
    for j,row in enumerate(action):
        p=np.eye(n,dtype=np.int64)[:,row]
        v=p.copy()
        if j==c:
            assert row[x]==x
            v[x,x]=-1
        ordinary.append(p)
        signed.append(v)
        double.append(tuple(2*row[a]+(sheet^(j==c and a==x)) for a in range(n) for sheet in (0,1)))
    return ordinary,signed,double


def transport_matrices(gens,w):
    t=np.eye(len(gens[0]),dtype=np.int64)
    for c in w:
        t=gens[c]@t
    return t


def evaluate(gens,word,i):
    for c in word:
        i=gens[c][i]
    return i


def checks(name,action):
    n=len(action[0])
    # This unused additional color also tests a switched identity on the quotient.
    action=[*action,list(range(n))]
    rng=random.Random(11581+n)
    words=[()] + [tuple(rng.randrange(len(action)) for _ in range(j)) for j in range(1,10)]
    tests=negative=0
    for c,row in enumerate(action):
        for x in range(n):
            if row[x]!=x:
                continue
            p,v,double=generators(action,c,x)
            ps=[transport_matrices(p,w) for w in words]
            vs=[transport_matrices(v,w) for w in words]
            for i,g in enumerate(words):
                marked=evaluate(action,g,x)
                s=ps[i]@p[c]@ps[i].T
                vsigned=vs[i]@v[c]@vs[i].T
                for j in range(len(action)):
                    if j==c:
                        continue
                    for k,h in enumerate(words):
                        t=ps[k]@p[j]@ps[k].T
                        tsigned=vs[k]@v[j]@vs[k].T
                        delta=int(np.trace(s@t)-np.trace(vsigned@tsigned))
                        # Words below are applied in chronological order.
                        w=h[::-1]+(j,)+h+g[::-1]+(c,)+g
                        fixed_after_flip=sum(evaluate(double,w,a)==(a^1) for a in range(2*n))
                        expected=(evaluate(action,h[::-1]+(j,)+h,marked)==marked)
                        assert delta==fixed_after_flip and delta%4==2*int(expected)
                        tests+=1
                        negative+=int(expected)
    print(name,'tiles',n,'tests',tests,'odd parity',negative)


if __name__=='__main__':
    for side in (0,1):
        checks(f'propeller {side}',next(gallery(side))[1])
    for side,key in enumerate((2844915,8631725)):
        checks(f'imprimitive witness {side}',decode(key,14,False))

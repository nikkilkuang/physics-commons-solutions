"""Four-shear Fourier rows on a scaled quaternary D section, in both orientations."""
from argparse import ArgumentParser
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product
from math import gcd, isqrt, pi
from pathlib import Path
import json

import numpy as np
from flint import arb,ctx,fmpz_mat
from scipy.special import kv
import sympy as sp

from lines import ball, levi, key, lll
from ambient import bounds

OUT=Path(__file__).resolve().parent/'data'/'d4_local_shears'
B=sp.eye(4)
B[:,3]=sp.ones(4,1)/2


def integer_kernel(v):
    v=sp.Matrix(v)
    c=B.T*v
    assert all(x.is_Integer for x in c)
    content=gcd(*map(int,c))
    h,t=fmpz_mat([[int(x)] for x in c]).hnf(transform=True)
    assert list(h.entries())==[content,0,0,0] and abs(int(t.det()))==1
    basis=B*sp.Matrix(t.tolist())[1:,:].T
    assert v.T*basis==sp.zeros(1,3)
    gram=basis.T*basis
    assert gram.det()==v.dot(v)/(4*content**2)
    return gram,content


def rows(radius):
    R=radius
    tags=[v for v in combinations_with_replacement(range(R+1),4)
          if 0<sum(x*x for x in v)<=R**2 and not sum(v)%2]
    rows=[]
    for v in tags:
        gram,c=integer_kernel(v)
        reduced=lll(gram)
        h=ball(reduced.det()).root(3)
        value=[]
        for k in (1,2):
            z=levi(3,k,4,key(reduced))/h**(2*k)
            assert z>0
            div=sum(F(1,d**(k+1)) for d in range(1,c+1) if c%d==0)
            value.append(bounds(ball(div)*z))
        rows.append(dict(v=v,gram=[[str(x) for x in row] for row in reduced.tolist()],
                         divisor=c,squared=sum(x*x for x in v),coefficient=value))
    doc=dict(radius=R,rows=rows)
    (OUT/f'shells_{R}.json').write_text(json.dumps(doc,separators=(',',':'))+'\n')
    print('shells',R,len(rows),flush=True)
    return doc


def cosine_packet(doc):
    bank=[]
    for k,row in enumerate(doc['rows']):
        for f in sorted(set(permutations(row['v']))):
            if f[3]:
                bank.append((k,*f,2**(sum(bool(j) for j in f)-1)*f[3]))
    return np.array(bank,dtype=int)


def normalized(doc, scale, p):
    r=np.sqrt([s['squared'] for s in doc['rows']])
    coeff=np.array([sum(s['coefficient'][p-2])/2 for s in doc['rows']])
    z=4*pi/scale**2.5*r
    c=coeff*r**(p/2)*kv(p/2,z)
    return c/c[r==np.sqrt(2.)][0]


def trial(doc):
    from scipy.optimize import differential_evolution
    packet=cosine_packet(doc)
    R=doc['radius']
    for p in (2,3):
        for a in (1.46,1.50,1.54,1.58,1.63):
            coeff=normalized(doc,a,p)[packet[:,0]]*packet[:,5]
            def evaluate(x):
                u=np.sort(x[:3])*x[3]
                u=np.r_[u/max(1.,u.sum()/max(x[3],1e-100)),x[3]]
                phase=2*pi*u
                c=np.cos(phase)
                U=np.ones(R+1)
                if R:U[1]=2*c[3]
                for j in range(2,R+1):U[j]=2*c[3]*U[j-1]-U[j-2]
                return np.dot(coeff*U[packet[:,4]-1],np.prod(np.cos(packet[:,1:4]*phase[:3]),axis=1))
            fit=differential_evolution(evaluate,[(0.,1.)]*3+[(0.,.5)],seed=3690,popsize=8,tol=.0001,polish=False)
            loss=sum(coeff*packet[:,4]*(np.array([doc['rows'][i]['squared'] for i in packet[:,0]])>2))
            print(p,a,'minimum',fit.fun,fit.x.tolist(),'absolute tail after roots',loss,flush=True)


if __name__=='__main__':
    s=ArgumentParser();s.add_argument('--radius',type=int,default=7);s.add_argument('--trial',action='store_true')
    z=s.parse_args();ctx.prec=152;OUT.mkdir(exist_ok=True,parents=True)
    path=OUT/f'shells_{z.radius}.json'
    doc=json.loads(path.read_text()) if path.exists() else rows(z.radius)
    if z.trial:trial(doc)

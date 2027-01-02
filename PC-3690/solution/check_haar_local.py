"""Check normalized sampled flags in exact dyadic arithmetic and identify every endpoint."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from functools import reduce
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path
import json

from flint import arb,ctx,fmpz_mat
import numpy as np

from ambient import bounds
from check_three_descents import amat, detone, trace
from ewald import energy
from reduce_search import dyadic_form, exact_vectors

OUT=Path(__file__).resolve().parent/'data/haar_local'


def integer_matrix(M):
    g=reduce(gcd,(abs(int(x)) for x in M.entries()),0)
    return [[int(M[i,j])//g for j in range(M.ncols())] for i in range(M.nrows())]


def projection(K):
    a=K[0][0]
    S=fmpz_mat([[a*K[i][j]-K[i][0]*K[j][0] for j in range(1,len(K))]
                for i in range(1,len(K))])
    return integer_matrix(S)


def min_binary(K):
    # Any coordinate plane is an upper witness for the least squared area.
    n=len(K);lim=min(K[i][i]*K[j][j]-K[i][j]**2 for i,j in combinations(range(n),2))
    m=min(z for z,_ in exact_vectors(K,min(K[i][i] for i in range(n))))
    top=max(isqrt(4*lim//3), (4*lim+m*m)//(4*m))
    vectors=list(exact_vectors(K,top));best=lim
    for j,(b,v) in enumerate(vectors):
        Mv=[sum(x*y for x,y in zip(row,v)) for row in K]
        for a,u in vectors[:j]:
            c=sum(x*y for x,y in zip(u,Mv))
            d=a*b-c*c
            if 0<d<best:best=d
    return m,best,int(fmpz_mat(K).det())


def exponents(K):
    m,b,det=min_binary(K)
    assert m>0 and b>0 and det>0
    return Q(m**5,det),Q(b**5,det**2)


def verify_start(row):
    H=integer_matrix(fmpz_mat(dyadic_form(row['H'])))
    K=H
    for n in range(5,1,-1):
        a=K[0][0]
        short=list(exact_vectors(K,a))
        assert short==[(a,(1,)+(0,)*(n-1))],(row['index'],n,short)
        K=projection(K)
    adj,den=fmpz_mat(H).inv().numer_denom()
    assert den>0
    q,A=exponents(H);r,B=exponents(integer_matrix(adj))
    assert Q(73,64)**5<min(q,r) and max(q,r)<Q(14523,10000)**5 and q*r<Q(199,100)**5
    assert Q(17,16)**10<min(A,B)<Q(21,16)**10
    vals=[(arb(x.numerator)/x.denominator).root(d) for x,d in [(q,5),(r,5),(min(A,B),10)]]
    delta=max(abs(float(y)-v) for y,v in zip(vals,[*row['q'],row['area']]))
    assert delta<1.e-10
    return int(q<r),delta


def starts(seed):
    folder=OUT/f'seed_{seed}';s=json.loads((folder/'starts.json').read_text());count=s['count']
    rows=s['rows'];assert len(rows)==count
    assert [r['index'] for r in rows]==list(range(count))
    props=[r['proposal'] for r in rows]
    assert props==sorted(set(props)) and props[-1]+1==s['proposals']
    totals=0;error=0.
    for row in rows:
        shorter,dev=verify_start(row);totals+=shorter;error=max(error,dev)
    report=dict(count=count,proposals=s['proposals'],primal_shorter=totals,max_invariant_error=error)
    (folder/'start_check.json').write_text(json.dumps(report,indent=2)+'\n');print(report,flush=True)


def ends(seed):
    d=OUT/f'seed_{seed}';source=json.loads((d/'starts.json').read_text());c=Counter();stops=Counter()
    B=np.eye(5,dtype=int)
    for i in range(4):B[i+1,i]=-1
    B[:,4]=[0,0,0,1,1]
    D=amat((B.T@B).tolist())/arb(4).root(5)
    radii=[];rounded=[];gnorm=[];pairs=[]
    for r in source['rows']:
        z=json.loads((d/f"end_{r['index']:05d}.json").read_text())
        assert z['index']==r['index'] and z['proposal']==r['proposal']
        tag=z.get('orbit','unmatched');c[tag]+=1
        if tag=='unmatched':continue
        assert detone(z['change']) and detone(z['minkowski'])
        H=amat(z['H']);H=(H+H.transpose())/2
        for k in range(1,6):
            assert amat([[H[i,j] for j in range(k)] for i in range(k)]).det()>0
        H/=H.det().root(5)
        C=D if tag=='D5' else D.inv();U=amat(z['change']);V=U.transpose()*H*U
        variance=trace(C.inv()*V+C*V.inv())-10
        radii.append(bounds(max(arb(0),variance.upper()).sqrt())[1])
        gnorm.append(z['gradient']);stops[z['stages'][-1]['stop']]+=1
        # Compare the single-pair energy implementation at a distinct cutoff.
        ref=energy(np.array(z['H']),5.7,14.5)[1]
        rounded.append(abs(ref-z['energy']))
        pairs.append([r['index'],tag,radii[-1]])
    z=dict(count=len(source['rows']),orbits=dict(c),maximum_distance=max(radii),max_gradient=max(gnorm),
           max_finer_change=max(rounded),stops=dict(stops),matches=pairs)
    (d/'end_check.json').write_text(json.dumps(z,separators=(',',':'))+'\n')
    print({k:v for k,v in z.items() if k!='matches'},flush=True)


if __name__=='__main__':
    p=ArgumentParser();p.add_argument('action',choices=['starts','ends']);p.add_argument('--seed',type=int,default=1)
    a=p.parse_args();ctx.prec=170
    (starts if a.action=='starts' else ends)(a.seed)

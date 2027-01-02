"""Shear frequencies on an A4 section of shortest roots, in either orientation."""
from argparse import ArgumentParser
from fractions import Fraction
from itertools import combinations_with_replacement, permutations
from math import gcd, isqrt
from pathlib import Path
import json

from flint import ctx, fmpz_mat
import numpy as np
import sympy as sp
from scipy.special import kv

from ambient import bounds
from lines import ball, key, levi, lll

OUT = Path(__file__).resolve().parent / 'data' / 'a4_local_shears'
B = sp.eye(5)[:, :4] - sp.eye(5)[:, [4]] * sp.ones(1, 4)


def representatives(radius):
    rows = []
    for tail in combinations_with_replacement(range(isqrt(2*radius**2)+1), 4):
        u = (0, *tail)
        norm5 = 5*sum(j*j for j in u)-sum(u)**2
        if 0 < norm5 <= 5*radius**2:
            rows.append((norm5, u))
    return sorted(rows)


def shells(radius):
    out = []; memo = {}
    for norm5, u in representatives(radius):
        v = sp.Matrix(u); c = B.T * v
        content = gcd(*map(int, c))
        h,t = fmpz_mat([[int(n)] for n in c]).hnf(transform=True)
        assert list(h.entries()) == [content,0,0,0] and abs(int(t.det()))==1
        basis = B * sp.Matrix(t.tolist())[1:,:].T
        gram = basis.T*basis
        assert v.T*basis == sp.zeros(1,3) and gram.det()*content**2==norm5
        other = tuple(u[-1]-j for j in reversed(u))
        if other in memo:
            entries = memo[other]
        else:
            reduced=lll(gram); unit=ball(reduced.det()).root(3)
            entries=[]
            for k in (1,2):
                mass=levi(3,k,4,key(reduced))/unit**(2*k)
                divisors=sum(Fraction(1,j**(k+1)) for j in range(1,content+1) if content%j==0)
                assert mass>0
                entries.append(list(map(float,bounds(ball(divisors)*mass))))
        memo[u]=entries
        out.append(dict(u=list(u),norm5=norm5,content=content,weight=entries))
    return dict(radius=radius,rows=out)


def read(radius):
    path=OUT/f'shells_{radius}.json';OUT.mkdir(exist_ok=True)
    if not path.is_file():
        doc=shells(radius);path.write_text(json.dumps(doc,separators=(',',':'))+'\n')
    return json.loads(path.read_text())


def normalized(doc,q,p):
    rho=np.sqrt([r['norm5']/5 for r in doc['rows']]);a=q/2
    b=2*np.pi/(np.sqrt(5)*a**2.5)
    c=np.array([np.mean(r['weight'][p-2]) for r in doc['rows']])*rho**(p/2)*kv(p/2,b*rho)
    return c/c[0]


def packets(doc,inner):
    freq=[];idx=[]
    for k,row in enumerate(doc['rows']):
        if row['norm5']>inner:continue
        for v in sorted(set(permutations(row['u']))):
            if v[0]>v[1]:
                freq.append(v);idx.append(k)
    return np.array(freq,dtype=int),np.array(idx)


def signed(t,freq,weights,i,j):
    order=[i,j]+[k for k in range(5) if k!=i and k!=j];x=t[:,order]*np.pi
    diff=freq[:,0]-freq[:,1]
    u=np.sinc((x[:,[0]]-x[:,[1]])*diff/np.pi)/np.sinc((x[:,[0]]-x[:,[1]])/np.pi)
    tag=2*freq.copy();tag[:,:2]=(freq[:,0]+freq[:,1])[:,None]
    return (np.cos(x@tag.T)*u)@(weights*diff**2)


def trial(doc,n=96,inner=20):
    from itertools import combinations
    freq,idx=packets(doc,inner)
    rng=np.random.default_rng(3690004)
    for m in [1,2]:
        t=np.array([y for y in rng.dirichlet(np.ones(5),n*1000)*m if max(y)<1]);t=np.sort(t,axis=1)
        for q in (1.385,1.405,1.43,1.4523):
            a=q/2;h=16/(5*q**4)
            d=t.copy();d[:,-m:]-=1
            allowed=((d*d).sum(axis=1)*a+h>=q)&((.8/a+np.minimum(t,1-t)**2/h).min(axis=1)>=73/64)&(1/h>=73/64)
            x=t[allowed][:n*6]
            if not len(x):continue
            for p in (2,3):
                c=normalized(doc,q,p);w=c[idx]
                outside=np.array([sum((v[0]-v[1])**2 for v in set(permutations(row['u'])) if v[0]>v[1]) for row in doc['rows']])
                loss=np.dot(c,outside*(np.array([r['norm5'] for r in doc['rows']])>inner))
                G=np.stack([signed(x,freq,w,i,j) for i,j in combinations(range(5),2)],axis=1)
                best=np.max(abs(G),axis=1);low=np.argmin(best)
                print(m,q,p,len(x),'best edge',best[low],'x',x[low].round(3).tolist(),'extreme range',np.min(G[:,3]),np.max(G[:,3]),'loss',loss,flush=True)


if __name__=='__main__':
    p=ArgumentParser();p.add_argument('--radius',type=int,default=5);p.add_argument('--trial',action='store_true');p.add_argument('--inner',type=int,default=20);p.add_argument('--n',type=int,default=96)
    z=p.parse_args();ctx.prec=160;doc=read(z.radius)
    print('frequency classes',len(doc['rows']),'first',doc['rows'][0],flush=True)
    if z.trial:trial(doc,z.n,z.inner)
